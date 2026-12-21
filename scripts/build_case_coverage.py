#!/usr/bin/env python3
"""Defensive coverage for curated case lanes (AI malware, Brazil and Latin America, AI fraud).

Reads data/case-lanes.json and, for each case, collects from the graph:
  - techniques the case uses or demonstrates;
  - direct detections: detections that name the case, plus the IOA detections of an intel-hub family whose
    sources overlap the case's sources;
  - technique-level detections: detections of those techniques (relationship "detects"), with how many have a rule file;
  - hunts that list a direct detection.
Status per case: "direct" (a direct detection exists), "technique" (only technique-level), "gap" (no detection at all).

    python3 scripts/build_case_coverage.py --check
    python3 scripts/build_case_coverage.py --json OUT.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANES = ROOT / "data" / "case-lanes.json"


def load(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def build() -> dict:
    sys.path.insert(0, str(ROOT / "scripts"))
    from coverage_model import rule_files  # noqa: PLC0415
    lanes = json.loads(LANES.read_text(encoding="utf-8"))
    recs = {r["id"]: r for name in ("incidents.json", "campaigns.json") for r in load(name)}
    dets = {d["id"]: d for d in load("detections.json")}
    det_text = {i: json.dumps(d, ensure_ascii=False) for i, d in dets.items()}
    rules = set(rule_files())
    rels = load("relationships.json")
    hunts = load("hunts.json")["hunts"]
    hub = load("intel-hub.json")["families"]
    techs = {t["id"]: t["name"] for t in load("techniques.json")}

    by_case_tech: dict[str, set[str]] = {}
    det_by_tech: dict[str, set[str]] = {}
    for r in rels:
        if r["relationship"] in ("uses", "demonstrates") and r["target"].startswith("LLMI-T"):
            by_case_tech.setdefault(r["source"], set()).add(r["target"])
        if r["relationship"] == "detects" and r["source"] in dets:
            det_by_tech.setdefault(r["target"], set()).add(r["source"])

    out_lanes = []
    for lane in lanes["lanes"]:
        cases = []
        for cid in lane["cases"]:
            rec = recs[cid]
            srcs = set(rec.get("source_ids", []))
            direct = {i for i, txt in det_text.items() if cid in txt}
            fams = [f for f in hub if srcs & set(f.get("ioc_source_ids", [])) or
                    srcs & {s for io in f.get("ioas", []) for s in io.get("source_ids", [])}]
            for f in fams:
                for io in f.get("ioas", []):
                    direct |= {d for d in io.get("detections", []) if d in dets}
            tlist = sorted(by_case_tech.get(cid, set()))
            via = set().union(*(det_by_tech.get(t, set()) for t in tlist)) - direct if tlist else set()
            hl = sorted(h["id"] for h in hunts if direct & set(h.get("detections", [])))
            status = "direct" if direct else ("technique" if via else "gap")
            cases.append({
                "id": cid, "type": rec["type"], "name": rec["name"],
                "date": rec.get("first_seen") or rec.get("date") or rec.get("reported", ""),
                "regions": rec.get("regions", []), "confidence": rec.get("confidence", ""),
                "techniques": [{"id": t, "name": techs.get(t, t)} for t in tlist],
                "hub_families": [f["id"] for f in fams],
                "direct": [{"id": d, "name": dets[d]["name"], "rule": d in rules} for d in sorted(direct)],
                "via_technique": len(via), "via_technique_rules": len(via & rules),
                "hunts": hl, "status": status,
            })
        cases.sort(key=lambda c: (c["date"], c["id"]), reverse=True)
        out_lanes.append({**{k: lane[k] for k in ("id", "title", "desc")}, "cases": cases,
                          "counts": {s: sum(1 for c in cases if c["status"] == s) for s in ("direct", "technique", "gap")}})
    return {"meta": lanes["meta"], "lanes": out_lanes}


def validate() -> list[str]:
    lanes = json.loads(LANES.read_text(encoding="utf-8"))
    recs = {r["id"] for name in ("incidents.json", "campaigns.json") for r in load(name)}
    errors, seen = [], set()
    for lane in lanes["lanes"]:
        for k in ("title", "desc"):
            if set(lane.get(k, {})) != {"en", "pt"}:
                errors.append(f"{lane.get('id')}: {k} needs en and pt")
        for cid in lane["cases"]:
            if cid not in recs:
                errors.append(f"{lane['id']}: unknown case {cid}")
            if cid in seen:
                errors.append(f"{lane['id']}: {cid} listed twice")
            seen.add(cid)
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--json", type=Path)
    a = ap.parse_args()
    errors = validate()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    data = build()
    if a.json:
        a.json.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    n = sum(len(lane["cases"]) for lane in data["lanes"])
    print(f"case coverage OK: {len(data['lanes'])} lanes, {n} cases")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
