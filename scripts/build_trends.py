#!/usr/bin/env python3
"""Trends payload for the Explorer (Threats → Trends): month series by event date and by ingestion date (stdlib only).

QA C-02, 2026-12-21. Rules in docs/TRADECRAFT.md section 9.

Before this script the Trends page counted campaigns, incidents and vulnerabilities by `reported` first (the date of
the report that brought the record in), compared the last three months with the three before, and included the
current, unfinished month. In December 2026 that window took 21 days of a month in which the intake also back-filled
older cases, so it read as growth (LLMI-T015: 34 → 62). Now:

* **Event date** decides the month: incident `date`, campaign `first_seen`, vulnerability `published`. A record dated
  to the year only has no month and is counted as undated.
* **Ingestion date** is a separate series: the day the record first appeared in this repository, from git history
  (data/ingestion-dates.json, refreshed with --refresh-ingestion). A record not yet in that file falls back to its
  `reported` date and is counted as such.
* The **current month is partial** until its last day (as_of = data/stats.json `as_of`). It is flagged, drawn
  hatched, and left out of the window comparison: the comparison is the last three complete months against the three
  before, by event date.

    python3 scripts/build_trends.py --json OUT.json          # write the payload (build_site.py does this)
    python3 scripts/build_trends.py --refresh-ingestion      # add first-commit dates for records not in the file yet
    python3 scripts/build_trends.py --check                  # build in memory and check the invariants
"""
from __future__ import annotations

import argparse
import calendar
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, ROOT, load_data, write_json  # noqa: E402

INGESTION = DATA / "ingestion-dates.json"
EVIDENCE = ("campaign", "incident", "vulnerability")
DATASETS = {"campaign": "campaigns", "incident": "incidents", "vulnerability": "vulnerabilities"}
EVENT_FIELD = {"incident": "date", "campaign": "first_seen", "vulnerability": "published"}
_MONTH = re.compile(r"^(\d{4})-(\d{2})")


def month_of(value) -> str:
    m = _MONTH.match(str(value or ""))
    return f"{m.group(1)}-{m.group(2)}" if m else ""


def months_back(last: str, n: int) -> list[str]:
    y, m = map(int, last.split("-"))
    out = []
    for k in range(n - 1, -1, -1):
        yy, mm = divmod((y * 12 + m - 1) - k, 12)
        out.append(f"{yy:04d}-{mm + 1:02d}")
    return out


def load_ingestion() -> dict[str, str]:
    if not INGESTION.exists():
        return {}
    return json.loads(INGESTION.read_text(encoding="utf-8")).get("dates", {})


def refresh_ingestion() -> int:
    """First commit date (YYYY-MM-DD, committer date) on which each record id appears in its data file."""
    known = load_ingestion()
    first: dict[str, str] = {}
    for name in DATASETS.values():
        path = f"data/{name}.json"
        log = subprocess.run(["git", "-C", str(ROOT), "log", "--format=%H %cs", "--", path], capture_output=True, text=True, check=True)
        for line in log.stdout.split("\n"):
            if not line.strip():
                continue
            sha, day = line.split()
            show = subprocess.run(["git", "-C", str(ROOT), "show", f"{sha}:{path}"], capture_output=True, text=True)
            if show.returncode:
                continue
            try:
                ids = [r.get("id") for r in json.loads(show.stdout)]
            except (ValueError, AttributeError):
                continue
            for rid in ids:
                if rid and (rid not in first or day < first[rid]):
                    first[rid] = day
    added = {k: v for k, v in first.items() if k not in known}
    dates = {**known, **added}
    write_json(INGESTION, {"meta": {"rule": "First commit date (committer date, YYYY-MM-DD) on which the record id appears in "
                                            "data/campaigns.json, data/incidents.json or data/vulnerabilities.json. Written by "
                                            "scripts/build_trends.py --refresh-ingestion; existing dates are never rewritten.",
                                    "count": len(dates)},
                           "dates": dict(sorted(dates.items()))})
    print(f"ingestion dates: {len(added)} added, {len(dates)} total")
    return 0


def build(as_of: str | None = None) -> dict:
    as_of = as_of or load_data("stats")["as_of"]
    today = date.fromisoformat(as_of)
    current = as_of[:7]
    days_in_month = calendar.monthrange(today.year, today.month)[1]
    partial = today.day < days_in_month
    months = months_back(current, 12)
    complete = [m for m in months if not (partial and m == current)]
    recent, prior = complete[-3:], complete[-6:-3]

    ingestion = load_ingestion()
    recs = [r for kind in EVIDENCE for r in load_data(DATASETS[kind])]
    rels = load_data("relationships")
    actors = {a["id"]: a for a in load_data("actors")}
    techs, conductors = defaultdict(set), defaultdict(set)
    for e in rels:
        if e["relationship"] in ("uses", "demonstrates") and e["target"].startswith("LLMI-T"):
            techs[e["source"]].add(e["target"])
        if e["relationship"] == "conducts" and e["source"] in actors:
            conductors[e["target"]].add(e["source"])

    rows, basis = [], Counter()
    for r in recs:
        ev = month_of(r.get(EVENT_FIELD[r["type"]]))
        ing = ingestion.get(r["id"])
        if ing:
            basis["git"] += 1
        else:
            ing = r.get("reported") or ""
            basis["reported-fallback" if ing else "none"] += 1
        acts = [actors[a] for a in sorted(conductors.get(r["id"], ()))]
        rows.append({"id": r["id"], "type": r["type"], "event": ev, "ingested": month_of(ing),
                     "techniques": sorted(techs.get(r["id"], ())),
                     "roles": sorted({x for a in acts for x in a.get("ai_role") or []}),
                     "nexus": sorted({str(a.get("nexus") or "").split(" (")[0].strip() for a in acts} - {""})})

    def per_month(key: str) -> list[dict]:
        c = Counter((x[key], x["type"]) for x in rows)
        return [{"month": m, "partial": partial and m == current, **{k: c[(m, k)] for k in EVIDENCE}} for m in months]

    def window(field: str) -> list[dict]:
        c: dict[str, dict] = {}
        for x in rows:
            for k in x[field]:
                v = c.setdefault(k, {"key": k, "prior": 0, "recent": 0, "current": 0})
                if x["event"] in recent:
                    v["recent"] += 1
                elif x["event"] in prior:
                    v["prior"] += 1
                elif partial and x["event"] == current:
                    v["current"] += 1
        out = [v for v in c.values() if v["prior"] or v["recent"] or v["current"]]
        return sorted(out, key=lambda v: (-(v["recent"] - v["prior"]), -v["recent"], v["key"]))

    return {"meta": {"as_of": as_of, "generated_by": "scripts/build_trends.py", "rules": "docs/TRADECRAFT.md#9-trends-event-date-ingestion-date-and-the-partial-month",
                     "current_month": current, "partial": partial, "days_covered": today.day, "days_in_month": days_in_month,
                     "event_fields": EVENT_FIELD, "window_basis": "event",
                     "recent": recent, "prior": prior,
                     "undated_event": sum(1 for x in rows if not x["event"]),
                     "ingestion_basis": dict(basis)},
            "event": per_month("event"), "ingestion": per_month("ingested"),
            "techniques": window("techniques"), "roles": window("roles"), "nexus": window("nexus")}


def check(p: dict) -> list[str]:
    m, errors = p["meta"], []
    if m["partial"] and m["current_month"] in m["recent"] + m["prior"]:
        errors.append("the partial current month must not be in the comparison windows")
    if len(m["recent"]) != 3 or len(m["prior"]) != 3:
        errors.append("windows must be three months each")
    if [x["month"] for x in p["event"]] != [x["month"] for x in p["ingestion"]]:
        errors.append("event and ingestion series must cover the same months")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--refresh-ingestion", action="store_true")
    a = ap.parse_args()
    if a.refresh_ingestion:
        return refresh_ingestion()
    p = build()
    errors = check(p)
    for e in errors:
        print(e)
    if a.json:
        Path(a.json).write_text(json.dumps(p, ensure_ascii=False), encoding="utf-8")
    m = p["meta"]
    print(f"trends {'FAILED' if errors else 'OK'}: as of {m['as_of']}, {m['current_month']} partial={m['partial']} "
          f"({m['days_covered']}/{m['days_in_month']} days), windows {m['prior'][0]}..{m['prior'][-1]} vs {m['recent'][0]}..{m['recent'][-1]}, "
          f"ingestion {m['ingestion_basis']}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
