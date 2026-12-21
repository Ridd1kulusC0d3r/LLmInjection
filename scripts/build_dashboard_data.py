#!/usr/bin/env python3
"""Write the CSV files behind the LLmInjection dashboard (Claude artifact, type Data). Stdlib only.

The dashboard reads attached files, not the repository, so a refresh is: run this script, upload the CSVs to the
artifact and update each dataset's url and updated.at. The scheduled daily task does that after its digest.

    python3 scripts/build_dashboard_data.py --out dist/dashboard
"""

from __future__ import annotations

import argparse
import collections
import csv
import glob
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name: str):
    return json.loads((ROOT / "data" / f"{name}.json").read_text(encoding="utf-8"))


def write(out: Path, name: str, rows: list[dict], cols: list[str]) -> None:
    with (out / name).open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


def build(out: Path, since: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    tech, dets, rel = load("techniques"), load("detections"), load("relationships")
    queue = load("research-queue")["items"]
    det_by, ev_by = collections.Counter(), collections.Counter()
    for r in rel:
        tgt = r.get("target", "")
        if not tgt.startswith("LLMI-T"):
            continue
        if r["relationship"] == "detects":
            det_by[tgt] += 1
        elif r["relationship"] in ("uses", "demonstrates", "conducts"):
            ev_by[tgt] += 1
    open_q = collections.Counter(t for x in queue if x["status"] in ("candidate", "reviewing")
                                 for t in x.get("matched_terms", []) if str(t).startswith("LLMI-T"))
    write(out, "techniques.csv", [{"technique": t["id"], "name": t["name"], "evidence_links": ev_by[t["id"]],
                                   "detections": det_by[t["id"]], "open_candidates": open_q[t["id"]]} for t in tech],
          ["technique", "name", "evidence_links", "detections", "open_candidates"])
    days = collections.Counter()
    for x in queue:
        m = re.match(r"RQ-DIG-(\d{4})(\d{2})(\d{2})-", x["id"])
        if m:
            days["-".join(m.groups())] += 1
    write(out, "digest_intake.csv", [{"date": k, "candidates": v} for k, v in sorted(days.items())], ["date", "candidates"])
    write(out, "queue_status.csv", [{"status": k, "items": v} for k, v in
                                    collections.Counter(x["status"] for x in queue).most_common()], ["status", "items"])
    wz = (ROOT / "detections/wazuh/COVERAGE.md").read_text(encoding="utf-8")
    sigma = {re.match(r"det-ai-(\d{3})", Path(p).name).group(1) for p in glob.glob(str(ROOT / "detections/sigma/det-ai-*.yml"))}
    write(out, "detections.csv", [{"detection": d["id"], "name": d["name"], "category": d.get("category", ""),
                                   "severity": d.get("severity", ""), "sigma": "yes" if d["id"][-3:] in sigma else "no",
                                   "wazuh": "yes" if re.search(rf"\| {d['id']} \|[^\n]*\| converted", wz) else "no"}
                                  for d in dets], ["detection", "name", "category", "severity", "sigma", "wazuh"])
    items = []
    for p in sorted((ROOT / "intake/digests").glob("*.json")):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.stem):
            continue
        j = json.loads(p.read_text(encoding="utf-8"))
        if j["date"] < since:
            continue
        for i in j["items"]:
            items.append({"date": j["date"], "id": i["id"], "title": i["title"], "seal": i["seal"],
                          "grade": i["source_grade"], "kind": i["kind"],
                          "brazil_latam": "yes" if i.get("brazil_latam") else "no", "url": i["url"]})
    items.sort(key=lambda i: (i["date"], i["id"]), reverse=True)
    write(out, "digest_items.csv", items, ["date", "id", "title", "seal", "grade", "kind", "brazil_latam", "url"])
    names = [("Técnicas", "techniques"), ("Atores", "actors"), ("Campanhas", "campaigns"), ("Incidentes", "incidents"),
             ("Vulnerabilidades", "vulnerabilities"), ("Detecções", "detections"), ("Fontes", "sources"),
             ("Relações", "relationships")]
    write(out, "dataset_counts.csv", [{"dataset": k, "records": len(load(n))} for k, n in names], ["dataset", "records"])
    ioc = collections.Counter()
    for p in sorted((ROOT / "detections/iocs").glob("*.csv")):
        with p.open(encoding="utf-8", newline="") as fh:
            ioc.update(r["type"] for r in csv.DictReader(fh))
    write(out, "iocs_by_type.csv", [{"type": k, "indicators": v} for k, v in ioc.most_common()], ["type", "indicators"])


def main() -> int:
    import datetime as dt
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=str(ROOT / "dist/dashboard"))
    ap.add_argument("--since", default=(dt.date.today() - dt.timedelta(days=14)).isoformat(),
                    help="first digest date in digest_items.csv (default: 14 days ago)")
    args = ap.parse_args()
    build(Path(args.out), args.since)
    print(f"build_dashboard_data: wrote 7 CSV files to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
