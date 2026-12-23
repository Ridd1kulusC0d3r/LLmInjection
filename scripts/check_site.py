#!/usr/bin/env python3
"""Smoke check of a built Explorer, without a browser (stdlib only). It fails when:

- an HTML page links to a local file (href or src) that the build did not produce, e.g. a link to
  actors-by-country.json when the file lives at api/v1/actors-by-country.json (QA F-02);
- a script fetches or lazy-loads a local file that is not there (fetch("x.json"), the LAZY table in app.js, static
  href="..." in templates);
- a data-i18n or data-i18n-attr key used by a page is missing from any of the five dictionaries;
- a page of a versioned build (build.json present) loads a local script or stylesheet without ?v=<build> (QA F-01).

    python scripts/build_site.py --out _site && python scripts/check_site.py _site

The Pages workflow runs it after the build. scripts/site_smoke.js is the browser counterpart (console errors, raw keys
on screen, masthead counters), run locally.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

LOCALES = ("en", "pt", "es", "zh", "ru")
ATTR = re.compile(r'\s(?:href|src)="([^"]*)"')
JS_TARGETS = (
    re.compile(r'fetch\(\s*["\'`]([^"\'`$]+)["\'`]'),        # fetch("news.json")
    re.compile(r'^\s*\w+:\["([^"$]+\.[a-z]+)",', re.M),       # LAZY entries: key:["file.json",fn] (a file name, not a VIEW_NEEDS key)
    re.compile(r'\shref="([^"$]+)"'),                          # static links in templates
)
SKIP = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//|#|\?|$)", re.I)


def _local(ref: str) -> str | None:
    ref = ref.strip()
    if SKIP.match(ref) or "{" in ref or "${" in ref:
        return None
    return unquote(ref.split("#", 1)[0].split("?", 1)[0]) or None


def missing_targets(out: Path) -> list[str]:
    problems = []
    for page in sorted(out.rglob("*.html")):
        text = page.read_text(encoding="utf-8", errors="replace")
        for ref in ATTR.findall(text):
            rel = _local(ref)
            if rel and not (page.parent / rel).resolve().exists():
                problems.append(f"{page.relative_to(out)}: link to missing {ref}")
    for script in sorted(out.glob("*.js")):
        text = script.read_text(encoding="utf-8")
        for rx in JS_TARGETS:
            for ref in rx.findall(text):
                rel = _local(ref)
                if rel and not (out / rel).exists():
                    problems.append(f"{script.name}: fetches or links missing {ref}")
    return sorted(set(problems))


def i18n_keys(html: str) -> set[str]:
    used = set(re.findall(r'data-i18n="([\w.-]+)"', html))
    for attr in re.findall(r'data-i18n-attr="([^"]+)"', html):
        used |= {pair.split(":", 1)[1].strip() for pair in attr.split(";") if ":" in pair}
    return used


def missing_keys(out: Path) -> list[str]:
    dicts = {c: json.loads((out / "i18n" / f"{c}.json").read_text(encoding="utf-8")) for c in LOCALES}
    problems = []
    for page in sorted(out.glob("*.html")):
        for key in sorted(i18n_keys(page.read_text(encoding="utf-8"))):
            for code, d in dicts.items():
                if key not in d:
                    problems.append(f"{page.name}: data-i18n key {key} missing from i18n/{code}.json")
    return problems


ASSET_TAG = re.compile(r'<(?:script|link)\b[^>]*?\s(?:src|href)="([^"#:]+\.(?:js|css)(?:\?[^"]*)?)"')


def unversioned_assets(out: Path) -> list[str]:
    build = out / "build.json"
    if not build.exists():
        return []
    bid = json.loads(build.read_text(encoding="utf-8")).get("build", "")
    problems = []
    for page in sorted(out.rglob("*.html")):
        for ref in ASSET_TAG.findall(page.read_text(encoding="utf-8", errors="replace")):
            if not ref.endswith(f"?v={bid}"):
                problems.append(f"{page.relative_to(out)}: {ref} is not versioned with build {bid}")
    return problems


def check(out: Path) -> list[str]:
    return missing_targets(out) + missing_keys(out) + unversioned_assets(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("out", nargs="?", default="_site", type=Path)
    a = ap.parse_args()
    problems = check(a.out)
    for p in problems:
        print(p)
    print(f"check_site: {len(problems)} problem(s) in {a.out}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
