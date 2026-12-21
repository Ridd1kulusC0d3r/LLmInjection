import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_site  # noqa: E402
import check_site  # noqa: E402


class SiteSpacesTests(unittest.TestCase):
    def test_report_index_lists_every_report_with_the_platform_first(self):
        platform = {"path": "reports/platform-report.md", "title": "Platform report", "kind": "platform", "date": "", "github": ""}
        rows = build_site.report_index(platform)
        self.assertEqual(rows[0]["kind"], "platform")
        paths = {r["path"] for r in rows}
        for md in (ROOT / "reports").rglob("*.md"):
            if md.parent.name == "reports" and md.name == "README.md":
                continue
            self.assertIn(md.relative_to(ROOT).as_posix(), paths)
        kinds = [r["kind"] for r in rows]
        self.assertEqual(kinds[-kinds.count("template"):], ["template"] * kinds.count("template"))

    def test_every_new_tab_has_a_panel_and_a_label(self):
        html = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
        en = json.loads((ROOT / "site" / "i18n" / "en.json").read_text(encoding="utf-8"))
        for tab in re.findall(r'data-tab="([\w-]+)"', html):
            self.assertIn(f'<section id="{tab}"', html, tab)
            self.assertIn(f"tab.{tab}", en, tab)

    def test_site_build_publishes_reports_and_rule_files(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "site"
            build_site.build(out)
            index = json.loads((out / "reports.json").read_text(encoding="utf-8"))
            for row in index["reports"]:
                self.assertTrue((out / row["path"]).is_file(), row["path"])
            for det, files in index["rule_files"].items():
                self.assertTrue(det.startswith("DET-AI-"))
                for f in files:
                    self.assertTrue((ROOT / f).is_file(), f)
            # the same build: no link or fetch to a file it did not produce, no data-i18n key missing in a locale
            self.assertEqual(check_site.check(out), [])
            # one build id across HTML, scripts and data (QA F-01)
            bid = json.loads((out / "build.json").read_text(encoding="utf-8"))["build"]
            self.assertRegex(bid, r"^[0-9a-f]{12}$")
            self.assertIn(f'const LLMI_BUILD="{bid}";', (out / "i18n.js").read_text(encoding="utf-8"))
            html = (out / "index.html").read_text(encoding="utf-8")
            refs = re.findall(r'<(?:script|link)\b[^>]*\s(?:src|href)="([^"#:]+\.(?:js|css)(?:\?[^"]*)?)"', html)
            self.assertGreater(len(refs), 5)
            for ref in refs:
                self.assertTrue(ref.endswith(f"?v={bid}"), ref)

    def test_build_id_follows_the_content(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            (out / "i18n.js").write_text('const LLMI_BUILD="dev";\n', encoding="utf-8")
            (out / "index.html").write_text('<link rel="stylesheet" href="style.css"><script src="i18n.js"></script>'
                                            '<script src="https://cdn.example/x.js"></script><a href="a.js">a</a>', encoding="utf-8")
            (out / "data.json").write_text("{}", encoding="utf-8")
            first = build_site.build_id(out)
            self.assertEqual(first, build_site.build_id(out))
            (out / "data.json").write_text('{"x": 1}', encoding="utf-8")
            self.assertNotEqual(first, build_site.build_id(out))
            bid = build_site.version_assets(out)
            html = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn(f'href="style.css?v={bid}"', html)
            self.assertIn(f'src="i18n.js?v={bid}"', html)
            self.assertIn('src="https://cdn.example/x.js"', html)  # remote scripts untouched
            self.assertIn('<a href="a.js">', html)  # only script and stylesheet tags
            self.assertEqual(json.loads((out / "build.json").read_text(encoding="utf-8")), {"build": bid})

    def test_versioning_runtime_loads_first(self):
        """i18n.js wraps fetch with ?v=<build> and checks build.json, so it must run before any other script."""
        html = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
        scripts = re.findall(r'<script src="([^"]+)"', html)
        self.assertEqual(scripts[0], "i18n.js")
        js = (ROOT / "site" / "i18n.js").read_text(encoding="utf-8")
        self.assertIn('const LLMI_BUILD="dev";', js)
        self.assertIn("window.fetch=", js)
        self.assertIn('cache:"reload"', js)
        self.assertIn("s.src=vurl(u)", (ROOT / "site" / "app.js").read_text(encoding="utf-8"))  # lazy page scripts too


if __name__ == "__main__":
    unittest.main()


class SelectionReportTests(unittest.TestCase):
    def test_report_page_loads_its_scripts_and_every_key_exists(self):
        site = Path(__file__).resolve().parents[1] / "site"
        html = (site / "report.html").read_text(encoding="utf-8")
        self.assertIn('src="i18n.js"', html)
        self.assertIn('src="report.js"', html)
        en = json.loads((site / "i18n" / "en.json").read_text(encoding="utf-8"))
        used = set()
        for name in ("report.js", "app.js", "graph.js"):
            used |= set(re.findall(r't\("(srp\.[\w.]+)"', (site / name).read_text(encoding="utf-8")))
        used |= set(re.findall(r'data-i18n="(srp\.[\w.]+)"', html))
        self.assertGreater(len(used), 30)
        self.assertEqual(sorted(k for k in used if k not in en), [])

    def test_graph_links_to_the_report_page(self):
        site = Path(__file__).resolve().parents[1] / "site"
        app = "".join((site / n).read_text(encoding="utf-8") for n in ("app.js", "graph.js"))  # the graph page lives in graph.js
        self.assertIn("report.html#ids=", app)
        self.assertIn("data-pick", app)
