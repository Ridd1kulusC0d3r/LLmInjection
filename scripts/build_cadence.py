#!/usr/bin/env python3
"""Activity cadence per actor and tool, for hunting: intervals, median gap, last seen, expected-next window.

Every dated observation the repository holds for an entity is collected:

* actors: campaigns and incidents the actor `conducts` (data/relationships.json);
* tools: campaigns and incidents that `uses-tool` the tool, plus the tool's own `first_seen`;
* for each of those records: incident `date`, campaign `first_seen`/`last_seen`, `reported`, and the `published`
  date of every source in `source_ids` (data/sources.json).

Dates with day precision are used as given; month precision (YYYY-MM) is placed on the 15th and counted as
approximate; year-only dates are ignored. Observations within ``EPISODE_DAYS`` of each other form one episode, so a
week of vendor write-ups about one operation counts once. Intervals are the quiet gaps between episodes (end of one
to start of the next), so a long burst does not stretch the cadence.

Per entity the output gives the episode dates, intervals, median gap, last seen, the expected-next window
(end of the last episode + the 25th to 75th percentile of the intervals; with a single interval, 0.5x to 1.5x of it), and a
status as of the latest date in the data (or ``--as-of``):

* ``insufficient``: fewer than two episodes, no cadence;
* ``active``: the last episode is still open (seen within ``EPISODE_DAYS``) or the next is not yet expected;
* ``due``: inside the expected-next window;
* ``overdue``: past the window;
* ``quiet``: past the window by more than ``QUIET_FACTOR`` x the median gap and at least ``QUIET_MIN_DAYS``;
* ``burst`` (flag): an episode with ``BURST_MIN`` or more observations; ``recent_burst`` when it ended within
  ``RECENT_DAYS`` of the as-of date.

These are reporting rhythms, not telemetry. A quiet actor may simply be unreported; an overdue one is a prompt to
look, not a forecast. The brief says so.

    python3 scripts/build_cadence.py           # write data/cadence.json and docs/CADENCE-HUNT.md
    python3 scripts/build_cadence.py --check   # exit 1 if either is stale
    python3 scripts/build_cadence.py --as-of 2027-01-31   # print the brief for another date, write nothing
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, ROOT, load_data  # noqa: E402

OUT_JSON = DATA / "cadence.json"
OUT_MD = ROOT / "docs/CADENCE-HUNT.md"
EPISODE_DAYS = 14
BURST_MIN = 3
RECENT_DAYS = 60
QUIET_FACTOR = 3
QUIET_MIN_DAYS = 180
BRIEF_ROWS = 10

DAY = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
MONTH = re.compile(r"^(\d{4})-(\d{2})$")


def parse_date(value) -> tuple[date, str] | None:
    """(date, precision) for YYYY-MM-DD or YYYY-MM; None for year-only, empty or malformed values."""
    s = str(value or "").strip()
    try:
        if m := DAY.match(s):
            return date(int(m[1]), int(m[2]), int(m[3])), "day"
        if m := MONTH.match(s):
            return date(int(m[1]), int(m[2]), 15), "month"
    except ValueError:
        return None
    return None


def record_dates(rec: dict, sources: dict[str, dict]) -> list[tuple[date, str, str]]:
    """(date, precision, field) observations of one incident, campaign or tool record."""
    out = []
    for field in ("date", "first_seen", "last_seen", "reported"):
        if (d := parse_date(rec.get(field))) is not None:
            out.append((d[0], d[1], f"{rec['id']}.{field}"))
    for sid in rec.get("source_ids", []):
        if (d := parse_date(sources.get(sid, {}).get("published"))) is not None:
            out.append((d[0], d[1], f"{sid}.published"))
    return out


def observations(data: dict) -> dict[str, list[tuple[date, str, str]]]:
    """Entity id -> dated observations, from the datasets in `data`."""
    sources = {s["id"]: s for s in data["sources"]}
    records = {r["id"]: r for r in data["incidents"] + data["campaigns"]}
    obs: dict[str, list] = defaultdict(list)
    for actor in data["actors"]:
        obs[actor["id"]]  # every actor appears, even without dated activity
    for tool in data["tools"]:
        obs[tool["id"]] += record_dates({"id": tool["id"], "first_seen": tool.get("first_seen")}, sources)
    for rel in data["relationships"]:
        src, kind, dst = rel["source"], rel["relationship"], rel["target"]
        if kind == "conducts" and src.startswith("ACTOR-") and dst in records:
            obs[src] += record_dates(records[dst], sources)
        elif kind == "uses-tool" and dst.startswith("TOOL-") and src in records:
            obs[dst] += record_dates(records[src], sources)
    return {k: sorted(set(v)) for k, v in sorted(obs.items())}


def episodes(dates: list[date]) -> list[list[date]]:
    """Group sorted dates: a new episode starts when the gap to the previous date exceeds EPISODE_DAYS."""
    out: list[list[date]] = []
    for d in sorted(dates):
        if out and (d - out[-1][-1]).days <= EPISODE_DAYS:
            out[-1].append(d)
        else:
            out.append([d])
    return out


def cadence(obs: list[tuple[date, str, str]], as_of: date) -> dict:
    days = sorted({d for d, _, _ in obs if d <= as_of})
    eps = episodes(days)
    starts = [e[0] for e in eps]
    # quiet gap between episodes: end of one to start of the next (a long burst does not inflate the cadence)
    gaps = [(b[0] - a[-1]).days for a, b in zip(eps, eps[1:], strict=False)]
    bursts = [{"start": e[0].isoformat(), "end": e[-1].isoformat(), "observations": sum(1 for d, _, _ in obs if e[0] <= d <= e[-1])}
              for e in eps if sum(1 for d, _, _ in obs if e[0] <= d <= e[-1]) >= BURST_MIN]
    last = days[-1] if days else None
    out = {
        "observations": len(obs),
        "approximate_observations": sum(1 for _, p, _ in obs if p == "month"),
        "episodes": [s.isoformat() for s in starts],
        "intervals_days": gaps,
        "median_gap_days": round(float(statistics.median(gaps)), 1) if gaps else None,
        "first_seen": days[0].isoformat() if days else None,
        "last_seen": last.isoformat() if last else None,
        "days_since_last": (as_of - last).days if last else None,
        "expected_next": None,
        "status": "insufficient",
        "bursts": bursts,
        "recent_burst": any((as_of - date.fromisoformat(b["end"])).days <= RECENT_DAYS for b in bursts),
    }
    if not gaps:
        return out
    if len(gaps) == 1:
        lo, hi = round(gaps[0] * 0.5), round(gaps[0] * 1.5)
        basis = "single-interval"
    else:
        q = statistics.quantiles(gaps, n=4, method="inclusive")
        lo, hi = round(q[0]), round(q[2])
        basis = "interquartile"
    lo = max(lo, 1)
    hi = max(hi, lo)
    start, end = eps[-1][-1] + timedelta(days=lo), eps[-1][-1] + timedelta(days=hi)
    out["expected_next"] = {"from": start.isoformat(), "to": end.isoformat(), "basis": basis}
    since_end = (as_of - end).days
    median = out["median_gap_days"]
    if as_of < start or out["days_since_last"] <= EPISODE_DAYS:  # not yet expected, or the last episode is still open
        out["status"] = "active"
    elif as_of <= end:
        out["status"] = "due"
    elif since_end > QUIET_FACTOR * median and out["days_since_last"] >= QUIET_MIN_DAYS:
        out["status"] = "quiet"
    else:
        out["status"] = "overdue"
    out["days_past_window"] = max(since_end, 0)
    return out


def load_all() -> dict:
    return {n: load_data(n) for n in ("actors", "tools", "incidents", "campaigns", "sources", "relationships")}


def build(data: dict, as_of: date | None = None) -> dict:
    obs = observations(data)
    all_days = [d for v in obs.values() for d, _, _ in v]
    as_of = as_of or max(all_days)
    names = {r["id"]: r["name"] for r in data["actors"] + data["tools"]}
    entities = []
    for eid, o in obs.items():
        entities.append({"entity": eid, "name": names.get(eid, eid), "kind": "actor" if eid.startswith("ACTOR-") else "tool",
                         **cadence(o, as_of)})
    counts = defaultdict(int)
    for e in entities:
        counts[e["status"]] += 1
    return {
        "generated_by": "scripts/build_cadence.py",
        "as_of": as_of.isoformat(),
        "method": {"episode_days": EPISODE_DAYS, "burst_min_observations": BURST_MIN, "recent_days": RECENT_DAYS,
                   "quiet_factor": QUIET_FACTOR, "quiet_min_days": QUIET_MIN_DAYS,
                   "note": "Reporting cadence from public sources, not telemetry; a gap can mean no reporting."},
        "summary": {"entities": len(entities), **dict(sorted(counts.items())),
                    "recent_bursts": sum(e["recent_burst"] for e in entities)},
        "entities": entities,
    }


def _row(e: dict) -> str:
    win = e["expected_next"]
    window = f"{win['from']} → {win['to']}" if win else "—"
    return (f"| {e['entity']} | {e['name'].replace('|', '/')} | {len(e['episodes'])} | {e['median_gap_days'] if e['median_gap_days'] is not None else '—'} | "
            f"{e['last_seen'] or '—'} | {window} | {e['status']} |")


def brief(result: dict) -> str:
    ents = result["entities"]
    head = "| Entity | Name | Episodes | Median gap (days) | Last seen | Expected next | Status |\n| --- | --- | --- | --- | --- | --- | --- |"
    s = result["summary"]

    def section(title: str, rows: list[dict], empty: str) -> list[str]:
        return [f"## {title}", "", *([head, *map(_row, rows[:BRIEF_ROWS])] if rows else [empty]), ""]

    overdue = sorted((e for e in ents if e["status"] == "overdue"), key=lambda e: -e["days_past_window"])
    quiet = sorted((e for e in ents if e["status"] == "quiet"), key=lambda e: -e["days_since_last"])
    due = sorted((e for e in ents if e["status"] == "due"), key=lambda e: e["expected_next"]["to"])
    bursts = sorted((e for e in ents if e["recent_burst"]), key=lambda e: e["bursts"][-1]["end"], reverse=True)
    L = ["# Cadence hunt brief", "",
         f"Generated by `scripts/build_cadence.py` from incidents, campaigns, tools, relationships and source dates, as of "
         f"{result['as_of']} (the latest date in the data). Do not edit by hand. Full output: `data/cadence.json`.", "",
         f"{s['entities']} actors and tools: {s.get('due', 0)} due, {s.get('overdue', 0)} overdue, {s.get('quiet', 0)} quiet, "
         f"{s.get('active', 0)} active, {s.get('insufficient', 0)} with too few dated episodes for a cadence. "
         f"{s['recent_bursts']} had a reporting burst (3+ observations in one episode) in the last {RECENT_DAYS} days.", "",
         "**Read this as a reporting rhythm, not telemetry.** Dates come from public reporting; a gap may mean nobody published, "
         "not that the actor stopped. Use it to choose where to look first, then hunt in your own logs.", ""]
    L += section(f"Due now: hunt for the next episode (first {BRIEF_ROWS} of {len(due)})" if len(due) > BRIEF_ROWS
                 else "Due now: hunt for the next episode", due, "None.")
    L += section(f"Overdue: past the expected window (top {BRIEF_ROWS} of {len(overdue)})" if len(overdue) > BRIEF_ROWS
                 else "Overdue: past the expected window", overdue, "None.")
    L += section("Quiet: well past the cadence", quiet, "None.")
    L += ["## Recent bursts", ""]
    L += ([f"- {e['entity']} ({e['name']}): {b['observations']} observations {b['start']} → {b['end']}"
           for e in bursts[:BRIEF_ROWS] for b in e["bursts"][-1:]] or ["None."])
    L += ["", "## What to do", "",
          "1. **Due**: run the hunts and detections linked to the actor or tool now; the next public report may trail activity.",
          "2. **Overdue**: check for renamed tooling or a new alias before concluding it stopped; search sources and the radar.",
          "3. **Quiet**: lower the priority of its hunts, keep the detections, and review the record at the next quarterly update.",
          "4. **Burst**: activity or attention spiked; confirm the new reports are about new activity, not one event retold.", ""]
    return "\n".join(L)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--as-of", type=date.fromisoformat, help="evaluate status at this date (default: latest date in the data)")
    a = ap.parse_args(argv)
    result = build(load_all(), a.as_of)
    text = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    md = brief(result)
    if a.check:
        if a.as_of:
            ap.error("--check uses the default as-of date")
        stale = [str(p.relative_to(ROOT)) for p, t in ((OUT_JSON, text), (OUT_MD, md))
                 if not p.exists() or p.read_text(encoding="utf-8") != t]
        if stale:
            print(f"build_cadence: {', '.join(stale)} stale: run python3 scripts/build_cadence.py")
            return 1
        return 0
    if a.as_of:  # a what-if date is printed, never written over the committed outputs
        print(md)
        return 0
    OUT_JSON.write_text(text, encoding="utf-8")
    OUT_MD.write_text(md, encoding="utf-8")
    print(f"wrote {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}: {result['summary']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
