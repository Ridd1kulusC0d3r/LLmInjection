#!/usr/bin/env python3
"""The 2026 threat landscape (data/threat-landscape-2026.json): metric semantics and the cut-off date (stdlib only).

QA C-01 and C-09, 2026-12-21. Rules in docs/TRADECRAFT.md section 8.

* Every key metric says what kind of number it is (`metric_kind`), whether it is about AI at all (`ai_specific`) and
  what was checked (`citation_status`). `citation_status: verified` means the cited page states the figure as written
  here; it says nothing about whether the phenomenon is confirmed. `relayed` means the cited page itself repeats
  another party's figure (for example a vendor blog citing its incident-response arm).
* Sector signals carry `ai_specific` too.
* An item whose `source.url` is a record in data/sources.json gets `source.source_id`, so the site can show its
  Admiralty code and the build can date it.
* `meta.as_of` is computed, never typed: the newest `published` date of the sources the landscape items link to.

    python3 scripts/landscape.py           # link source ids, recompute meta.as_of and write the file
    python3 scripts/landscape.py --check   # exit 1 if the file disagrees with the rules
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, write_json  # noqa: E402

PATH = DATA / "threat-landscape-2026.json"
METRIC_KINDS = ("survey", "telemetry", "incident-count", "estimate", "other")
CITATION_STATUS = ("verified", "relayed")
DATED_SECTIONS = ("key_metrics", "notable_cases")
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def load_sources() -> list[dict]:
    return json.loads((DATA / "sources.json").read_text(encoding="utf-8"))


def link_sources(land: dict, sources: list[dict]) -> dict:
    """Add `source.source_id` where the item's URL is a registered source (never overwrites an existing id)."""
    by_url = {s.get("url"): s["id"] for s in sources if s.get("url")}
    for section in DATED_SECTIONS:
        for item in land.get(section, []):
            src = item.get("source") or {}
            if "source_id" not in src and src.get("url") in by_url:
                src["source_id"] = by_url[src["url"]]
    return land


def computed_as_of(land: dict, sources: list[dict]) -> str | None:
    """Newest `published` date among the sources the landscape items link to."""
    pub = {s["id"]: s.get("published") or "" for s in sources}
    dates = [pub.get((item.get("source") or {}).get("source_id"), "") for section in DATED_SECTIONS for item in land.get(section, [])]
    dates = [d for d in dates if _DATE.fullmatch(d)]
    return max(dates) if dates else None


def apply(land: dict, sources: list[dict]) -> dict:
    land = link_sources(json.loads(json.dumps(land)), sources)
    as_of = computed_as_of(land, sources)
    if as_of:
        land.setdefault("meta", {})["as_of"] = as_of
    return land


def check(land: dict, sources: list[dict]) -> list[str]:
    errors: list[str] = []
    for i, m in enumerate(land.get("key_metrics", [])):
        where = f"threat-landscape-2026.key_metrics[{i}] {m.get('id')}"
        if m.get("metric_kind") not in METRIC_KINDS:
            errors.append(f"{where}: metric_kind must be one of {', '.join(METRIC_KINDS)}")
        if not isinstance(m.get("ai_specific"), bool):
            errors.append(f"{where}: ai_specific must be true or false")
        if m.get("citation_status") not in CITATION_STATUS:
            errors.append(f"{where}: citation_status must be one of {', '.join(CITATION_STATUS)}")
    for i, s in enumerate(land.get("sector_signals", [])):
        if not isinstance(s.get("ai_specific"), bool):
            errors.append(f"threat-landscape-2026.sector_signals[{i}]: ai_specific must be true or false")
    known = {s["id"] for s in sources}
    for section in DATED_SECTIONS:
        for item in land.get(section, []):
            sid = (item.get("source") or {}).get("source_id")
            if sid and sid not in known:
                errors.append(f"threat-landscape-2026.{section} {item.get('id')}: unknown source_id {sid}")
    if apply(land, sources) != land:
        errors.append("threat-landscape-2026: meta.as_of or a source_id is stale (run python3 scripts/landscape.py)")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    land = json.loads(PATH.read_text(encoding="utf-8"))
    sources = load_sources()
    if a.check:
        errors = check(land, sources)
        for e in errors:
            print(e)
        print("landscape " + ("FAILED" if errors else f"OK: as_of {land.get('meta', {}).get('as_of')}"))
        return 1 if errors else 0
    out = apply(land, sources)
    write_json(PATH, out)
    print(f"landscape: as_of {out['meta'].get('as_of')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
