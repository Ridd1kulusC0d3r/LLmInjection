"""Static guards for the site QA findings F-01, F-02 and F-04 (dossier of 2026-12-21), without building the site.

tests/test_site_spaces.py builds the whole Explorer and runs scripts/check_site.py on it; this file reads only site/ and
the generators' source, so it runs in well under a second and fails on the same regressions earlier:

- F-02: a local href/src in site/*.html (or a static href in a site script template) that neither site/ nor a build step
  produces, such as actors-by-country.json at the root when the file lives at api/v1/actors-by-country.json;
- the UI: a data-i18n / data-i18n-attr / t("...") key used by any page or script that site/i18n/en.json lacks;
- F-01: a fetch, script load or stylesheet that bypasses the build-id versioning (?v=<build> from site/i18n.js and
  scripts/build_site.py version_assets);
- F-04: a Diamond Model field the English UI renders whose English twin is missing from the data the site loads, or that
  the renderer (dmLocal in site/explore.js) does not read.
"""

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import build_api  # noqa: E402
import build_site  # noqa: E402

PAGES = sorted(SITE.glob("*.html"))
JS = sorted(SITE.glob("*.js"))
EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//|#|\?|$)", re.I)


def local_refs() -> set[str]:
    refs = set()
    for page in PAGES:
        refs |= set(re.findall(r'\s(?:href|src)="([^"]*)"', page.read_text(encoding="utf-8")))
    for js in JS:
        refs |= set(re.findall(r'\shref="([^"$]+)"', js.read_text(encoding="utf-8")))
    return {r.split("#", 1)[0].split("?", 1)[0] for r in refs if not EXTERNAL.match(r) and "{" not in r} - {""}


def published_names() -> set[str]:
    """First path segment of everything a build step writes into the site directory: out / "x" in any generator, and
    the (source, name) copy table of build_site.py."""
    names = set()
    for py in SCRIPTS.glob("*.py"):
        names |= set(re.findall(r'\bout\s*/\s*"([^"/]+)"', py.read_text(encoding="utf-8")))
    names |= set(re.findall(r'\("(?:dist|data)/[^"]+",\s*"([^"]+)"\)', (SCRIPTS / "build_site.py").read_text(encoding="utf-8")))
    return names


def api_names() -> set[str]:
    names = set(build_api.FILES)
    for py in ("build_api.py", "build_explorer_data.py"):
        text = (SCRIPTS / py).read_text(encoding="utf-8")
        names |= set(re.findall(r'"([\w.-]+\.json)"', text))
    return names


class LinkTargets(unittest.TestCase):
    """QA F-02."""

    def test_every_local_link_is_in_site_or_published_by_the_build(self):
        published, api = published_names(), api_names()
        self.assertIn("api", published)
        missing = []
        for ref in sorted(local_refs()):
            if (SITE / ref).exists():
                continue
            head = ref.split("/", 1)[0]
            if ref.startswith("api/v1/"):
                if ref[len("api/v1/"):] not in api:
                    missing.append(ref)
            elif head not in published:
                missing.append(ref)
        self.assertEqual(missing, [], "links to files neither site/ nor a build step produces")

    def test_api_files_are_linked_under_api_v1(self):
        """A file the static API publishes is linked at api/v1/<name>, never at the site root (the F-02 404)."""
        api_only = {n for n in build_api.FILES if not (SITE / n).exists()} - published_names()
        self.assertIn("actors-by-country.json", api_only)
        bad = sorted(r for r in local_refs() if r in api_only)
        self.assertEqual(bad, [], "API files linked at the root")


class I18nKeys(unittest.TestCase):
    def test_every_key_used_by_pages_and_scripts_is_in_english(self):
        en = json.loads((SITE / "i18n" / "en.json").read_text(encoding="utf-8"))
        used: dict[str, set[str]] = {}
        for f in [*PAGES, *JS]:
            text = f.read_text(encoding="utf-8")
            keys = set(re.findall(r'data-i18n="([\w.-]+)"', text))
            for attr in re.findall(r'data-i18n-attr="([^"$]+)"', text):
                keys |= {pair.split(":", 1)[1].strip() for pair in attr.split(";") if ":" in pair}
            keys |= set(re.findall(r'\bt\("([\w.-]+)"\s*[,)]', text))  # t("key") or t("key",{...}); not t("prefix."+x)
            for k in keys:
                used.setdefault(k, set()).add(f.name)
        self.assertGreater(len(used), 500)
        missing = sorted(f"{k} ({', '.join(sorted(v))})" for k, v in used.items() if k not in en)
        self.assertEqual(missing, [], "keys used but not in site/i18n/en.json")


class Versioning(unittest.TestCase):
    """QA F-01: one build per page view."""

    def test_i18n_js_wraps_fetch_and_loads_first(self):
        js = (SITE / "i18n.js").read_text(encoding="utf-8")
        self.assertIn('const LLMI_BUILD="dev";', js)  # build_site.version_assets replaces it; "dev" leaves URLs alone
        self.assertIn('if(LLMI_BUILD==="dev"', js)
        self.assertIn("window.fetch=", js)
        for page in PAGES:
            local = [s for s in re.findall(r'<script\b[^>]*\ssrc="([^"]+)"', page.read_text(encoding="utf-8")) if not EXTERNAL.match(s)]
            if any(s.endswith(".js") and s != "i18n.js" for s in local):
                self.assertEqual(local[0], "i18n.js", f"{page.name}: i18n.js must load before any other local script")

    def test_no_request_bypasses_the_versioning(self):
        for f in JS:
            text = f.read_text(encoding="utf-8")
            if f.name != "i18n.js":
                self.assertNotIn("rawFetch", text, f.name)
            self.assertNotRegex(text, r"XMLHttpRequest|navigator\.sendBeacon|\bimport\(|new Worker\(", f.name)
            # scripts added at run time take their URL through vurl()
            for m in re.finditer(r"\.src\s*=\s*([^;,)]+)", text):
                rhs = m.group(1).strip()
                if "createElement(\"script\")" in text[max(0, m.start() - 200):m.start()]:
                    self.assertTrue(rhs.startswith("vurl("), f"{f.name}: script src {rhs!r} is not versioned")

    def test_build_versions_every_local_script_and_stylesheet(self):
        """Source pages carry no hand-written ?v=; the build's regex matches each local script and stylesheet, including
        the report pages' ../style.css."""
        sources = {p.name: p.read_text(encoding="utf-8") for p in PAGES}
        tpl = (SCRIPTS / "build_report_pages.py").read_text(encoding="utf-8")
        sources["build_report_pages.py"] = "\n".join(re.findall(r"<(?:script|link)\b[^>]*>", tpl))
        for name, html in sources.items():
            tags = [t for t in re.findall(r"<(?:script|link)\b[^>]*?\s(?:src|href)=\"[^\"]+\"[^>]*>", html)
                    if re.search(r'(?:src|href)="(?![a-z]+:|//)[^"]+\.(?:js|css)"', t)]
            for tag in tags:
                self.assertNotIn("?v=", tag, f"{name}: hand-written version")
                self.assertRegex(tag, build_site.ASSET_REF, f"{name}: {tag} would not be versioned")


class DiamondEnglish(unittest.TestCase):
    """QA F-04: the English UI renders the *_en fields; the renderer reads every one the data carries."""

    VERTICES = ("adversary", "capability", "infrastructure", "victim")

    def test_site_payload_carries_english_for_every_rendered_field(self):
        import build_explorer_data  # noqa: PLC0415

        a = build_explorer_data.analysis()
        meta = a["meta"]["diamonds"]
        for k in ("method", "caveat"):
            self.assertTrue(meta.get(k + "_en"), f"meta.{k}_en")
        self.assertTrue(a["diamonds"])
        for d in a["diamonds"]:
            for k in ("title", "bluf", "socio_political", "technological"):
                if d.get(k):
                    self.assertTrue(d.get(k + "_en"), f"{d['id']}.{k}_en")
            for v in self.VERTICES:
                if d[v].get("text"):
                    self.assertTrue(d[v].get("text_en"), f"{d['id']}.{v}.text_en")

    def test_renderer_reads_each_english_field(self):
        js = (SITE / "explore.js").read_text(encoding="utf-8")
        body = js[js.index("function dmLocal("):js.index("function dmMarkLang(")]
        data = json.loads((ROOT / "data" / "diamond-model.json").read_text(encoding="utf-8"))
        rendered = {k[:-3] for d in data["diamonds"] for k in d if k.endswith("_en")}
        for k in sorted(rendered):
            self.assertIn(f'"{k}"', body, f"dmLocal does not read {k}_en")
        self.assertIn('tx(d[k],"text")', body)
        self.assertIn('"method"', body)
        self.assertIn('"caveat"', body)
        # whatever stays Portuguese is marked lang="pt" and the page says so
        self.assertIn('e.lang="pt"', js)
        en = json.loads((SITE / "i18n" / "en.json").read_text(encoding="utf-8"))
        self.assertIn("Portuguese", en["dm.lang"])


if __name__ == "__main__":
    unittest.main()
