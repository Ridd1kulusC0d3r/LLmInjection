#!/usr/bin/env python3
"""Detection coverage matrix for the Explorer's "Detecção e defesa" page (stdlib + the maturity module).

Rows are techniques (data/techniques.json), columns are the log sources of scripts/detection_maturity.py, and a cell
holds every detection that detects the technique and reads that log source, with the best maturity level (N0-N4) among
them. Nothing is dropped: a detection whose telemetry matches no log source lands in the "other" column, and one that
detects no technique lands in the `unmapped` list, so every record in data/detections.json is reachable from the grid.

Gap rule (the same one the graph uses): a technique linked to a campaign or an incident with no detection at N2 or
above. It is read only from `maturity_level`, which scripts/detection_maturity.py derives from the repository.

    python scripts/build_detection_matrix.py --json _site/detection-matrix.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_data  # noqa: E402

# kept in sync with detection_maturity.LOG_SOURCES (asserted below); duplicated here so the site build does not need PyYAML
SOURCE_KEYS = ["process", "file", "network", "web", "cloud", "identity", "llm", "agent", "code", "email"]
OTHER = "other"
LEVELS = ["N0", "N1", "N2", "N3", "N4"]
STRONG = {"N2", "N3", "N4"}


def log_sources() -> list[tuple[str, str, str]]:
    """(key, Portuguese name, pattern) for each log source of the maturity document."""
    try:
        from detection_maturity import LOG_SOURCES  # noqa: PLC0415
    except ImportError:  # PyYAML missing: read the table straight from the module source
        src = (Path(__file__).resolve().parent / "detection_maturity.py").read_text(encoding="utf-8")
        body = src.split("LOG_SOURCES = [", 1)[1].split("\n]", 1)[0]
        LOG_SOURCES = [(a, b) for a, b in re.findall(r'\("([^"]+)", r"([^"]+)"\)', body)]
    assert len(LOG_SOURCES) == len(SOURCE_KEYS), "add a key to SOURCE_KEYS for every new log source"
    return [(k, name, pat) for k, (name, pat) in zip(SOURCE_KEYS, LOG_SOURCES, strict=True)]


def det_sources(det: dict, sources: list[tuple[str, str, str]]) -> list[str]:
    """Log-source keys a detection reads, by the same match detection_maturity.py uses; [OTHER] when none match."""
    tele = " ".join(det.get("telemetry", [])) + " " + det.get("category", "")
    keys = [k for k, _, pat in sources if re.search(pat, tele, re.I)]
    return keys or [OTHER]


def best(levels: list[str]) -> str | None:
    return max(levels, key=LEVELS.index) if levels else None


def build(dets: list[dict], techs: list[dict], rels: list[dict], event_ids: set[str]) -> dict:
    sources = log_sources()
    tech_ids = {t["id"] for t in techs}
    det_by_id = {d["id"]: d for d in dets}
    detects: dict[str, list[str]] = {}
    events: dict[str, set[str]] = {t: set() for t in tech_ids}
    for r in rels:
        if r["relationship"] == "detects" and r["source"] in det_by_id and r["target"] in tech_ids:
            detects.setdefault(r["target"], [])
            if r["source"] not in detects[r["target"]]:
                detects[r["target"]].append(r["source"])
        elif r["target"] in tech_ids and r["source"] in event_ids:
            events[r["target"]].add(r["source"])
        elif r["source"] in tech_ids and r["target"] in event_ids:
            events[r["source"]].add(r["target"])
    src_of = {d["id"]: det_sources(d, sources) for d in dets}
    cols = [k for k, _, _ in sources] + [OTHER]
    rows = []
    for t in techs:
        ids = sorted(detects.get(t["id"], []))
        cells = {}
        for c in cols:
            hit = [i for i in ids if c in src_of[i]]
            if hit:
                cells[c] = {"best": best([det_by_id[i]["maturity_level"] for i in hit]), "detections": hit}
        lv = best([det_by_id[i]["maturity_level"] for i in ids])
        linked = sorted(events[t["id"]])
        rows.append({"id": t["id"], "name": t["name"], "category": t.get("category", ""), "best": lv, "detections": ids,
                     "events": len(linked), "strong": sum(det_by_id[i]["maturity_level"] in STRONG for i in ids),
                     "gap": bool(linked) and not any(det_by_id[i]["maturity_level"] in STRONG for i in ids), "cells": cells})
    col_rows = []
    for c in cols:
        in_col = sorted({i for r in rows for i in r["cells"].get(c, {}).get("detections", [])} |
                        {d["id"] for d in dets if c in src_of[d["id"]]})
        col_rows.append({"key": c, "name": next((n for k, n, _ in sources if k == c), "Outra"), "detections": len(in_col),
                         "techniques": sum(c in r["cells"] for r in rows),
                         "strong": sum(det_by_id[i]["maturity_level"] in STRONG for i in in_col),
                         "rule": sum(det_by_id[i]["maturity_level"] != "N0" for i in in_col)})
    mapped = {i for ids in detects.values() for i in ids}
    return {"columns": col_rows, "rows": rows, "levels": {lv: sum(d["maturity_level"] == lv for d in dets) for lv in LEVELS},
            "detections": {d["id"]: {"name": d["name"], "level": d["maturity_level"], "sources": src_of[d["id"]],
                                     "category": d.get("category", ""), "severity": d.get("severity", "")} for d in dets},
            "unmapped": sorted(set(det_by_id) - mapped),
            "summary": {"techniques": len(rows), "gaps": sum(r["gap"] for r in rows), "detections": len(dets),
                        "covered": sum(bool(r["detections"]) for r in rows)}}


def from_data() -> dict:
    events = {x["id"] for x in load_data("campaigns")} | {x["id"] for x in load_data("incidents")}
    return build(load_data("detections"), load_data("techniques"), load_data("relationships"), events)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json", required=True)
    args = ap.parse_args()
    Path(args.json).write_text(json.dumps(from_data(), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
