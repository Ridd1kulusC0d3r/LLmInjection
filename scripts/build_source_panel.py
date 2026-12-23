#!/usr/bin/env python3
"""Quality panel for the Sources page: what the ~700 sources hold up, and how well.

One row per source in data/sources.json, with the numbers the panel on the Sources page needs, plus the aggregates
the panel draws. Everything is derived from data/, nothing is typed:

- Admiralty grid: reliability (A-F) x credibility (1-6);
- concentration: facts (actors, campaigns, incidents, tools, vulnerabilities, the same datasets as data/quality.json)
  and relationships (data/relationships.json evidence_sources) that rest on a single source, and which sources carry
  the most citations or are the only support of a fact;
- age: days from the source's publication date to the reference day (the newest last_verified in sources.json, so
  the file does not change with the calendar); sources without a publication date are their own bucket;
- "alta" confidence: sources cited by a dossier judgment with confidence "alta", or by a record or relationship whose
  ICD 203 confidence is "high";
- type mix: the source role, grouped in families, and whether an automated feed (data/radar-feeds.json,
  data/source-feeds.json) reads the same publisher host.

The browser filters the source list with the per-source rows, so a click on any cell or bar shows exactly the sources
it counts.

    python scripts/build_source_panel.py --check          # build in memory and validate (make check)
    python scripts/build_source_panel.py --json out.json  # write the file the Sources page loads lazily
    python scripts/build_source_panel.py --unverified out.json  # sources not read in the original (opt-in list)

The opt-in list is every research-queue item with a URL that was not read in the original (original_read false),
still open (candidate or reviewing) and whose URL is not already a source: secondary coverage, leads and claims the
site shows only when the reader asks for them, each marked as not verified.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DATASETS = ("actors", "campaigns", "incidents", "tools", "vulnerabilities")
RELIABILITY = ["A", "B", "C", "D", "E", "F"]
CREDIBILITY = [1, 2, 3, 4, 5, 6]
# (key, upper bound in days); a source past the last bound is "old", one without a publication date is "undated"
AGE_BUCKETS = [("d30", 30), ("d90", 90), ("d180", 180), ("d365", 365), ("y2", 730), ("old", None)]
FAMILIES = {
    "advisory": {"security-advisory", "vulnerability-database", "vulnerability-research", "malicious-package-feed"},
    "threat-intel": {"threat-report", "threat-research", "incident-disclosure", "incident-report", "supply-chain-report",
                     "threat-landscape", "exposure-tracker"},
    "government": {"government-advisory", "government-statement"},
    "research": {"research-report", "research-paper", "defensive-research", "security-evaluation", "code-analysis",
                 "protocol-security"},
    "vendor": {"vendor-documentation", "vendor-blog", "vendor-research", "vendor-open-source-tooling"},
    "code": {"project-repository", "package-registry", "community-detection-rules"},
    "press": {"journalism", "secondary-analysis", "aggregator"},
}
# hosts that serve many unrelated publishers: a feed there does not mean the publisher is followed
GENERIC_HOSTS = {"github.com", "api.github.com", "huggingface.co", "hn.algolia.com", "export.arxiv.org", "rss.arxiv.org",
                 "api.openalex.org", "services.nvd.nist.gov", "feeds.feedburner.com", "infosec.exchange"}
COLS = ["id", "rel", "cred", "role", "family", "published", "verified", "age", "cites", "facts", "rels", "sole", "alta", "feed", "sole_in"]


def _load(rel: str):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def family(role: str) -> str:
    return next((f for f, roles in FAMILIES.items() if role in roles), "reference")


def _host(url: str) -> str:
    return (urlparse(url or "").hostname or "").removeprefix("www.")


def age_bucket(published: str, ref: date) -> tuple[int | None, str]:
    p = (published or "")[:10]
    p = p + "-01" if len(p) == 7 else p + "-01-01" if len(p) == 4 else p  # month or year only: count from its first day
    try:
        d = date.fromisoformat(p)
    except ValueError:
        return None, "undated"
    days = (ref - d).days
    for key, top in AGE_BUCKETS:
        if top is None or days <= top:
            return days, key
    return days, "old"


def build() -> dict:
    sources = _load("data/sources.json")
    by_url = {s["url"]: s["id"] for s in sources}
    ids = {s["id"] for s in sources}
    ref = date.fromisoformat(max(s["last_verified"] for s in sources if s.get("last_verified")))

    cites, facts, rels, sole, alta, sole_in = Counter(), Counter(), Counter(), Counter(), defaultdict(set), defaultdict(set)
    per_dataset, fact_total, fact_single = {}, 0, 0
    for name in DATASETS:
        recs = _load(f"data/{name}.json")
        single = 0
        for r in recs:
            sids = list(dict.fromkeys(r.get("source_ids") or [by_url[x["url"]] for x in r.get("sources") or [] if x.get("url") in by_url]))
            sids = [s for s in sids if s in ids]
            for s in sids:
                cites[s] += 1
                facts[s] += 1
                if r.get("confidence") == "high":
                    alta[s].add(r["id"])
            if len(sids) == 1:
                single += 1
                sole[sids[0]] += 1
                sole_in[sids[0]].add(name)
        per_dataset[name] = {"records": len(recs), "single": single}
        fact_total += len(recs)
        fact_single += single

    rel_rows = _load("data/relationships.json")
    rel_single = 0
    for e in rel_rows:
        sids = [s for s in dict.fromkeys(e.get("evidence_sources") or []) if s in ids]
        for s in sids:
            cites[s] += 1
            rels[s] += 1
            if e.get("confidence") == "high":
                alta[s].add(e["id"])
        if len(sids) == 1:
            rel_single += 1
            sole[sids[0]] += 1
            sole_in[sids[0]].add("relationships")

    judgments = 0
    for p in sorted((ROOT / "data" / "tool-dossiers").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        for n, j in enumerate(d.get("judgments") or []):
            if j.get("confidence") == "alta":
                judgments += 1
                for s in j.get("source_ids") or []:
                    if s in ids:
                        alta[s].add(f"{d['meta']['slug']}#kj{n + 1}")

    feeds = _load("data/radar-feeds.json")["feeds"] + _load("data/source-feeds.json")["feeds"]
    feed_hosts = {_host(f.get("url", "")) for f in feeds if f.get("enabled", True)} - GENERIC_HOSTS - {""}

    rows = []
    for s in sources:
        days, bucket = age_bucket(s.get("published", ""), ref)
        rows.append([s["id"], s.get("reliability") or "", s.get("credibility"), s.get("role") or "", family(s.get("role") or ""),
                     s.get("published") or "", s.get("last_verified") or "", bucket, cites[s["id"]], facts[s["id"]], rels[s["id"]],
                     sole[s["id"]], len(alta[s["id"]]), 1 if _host(s["url"]) in feed_hosts else 0,
                     [k for k in (*DATASETS, "relationships") if k in sole_in[s["id"]]]])
    rows.sort(key=lambda r: r[0])

    grid = {f"{r}{c}": 0 for r in RELIABILITY for c in CREDIBILITY}
    for r in rows:
        grid[f"{r[1]}{r[2]}"] = grid.get(f"{r[1]}{r[2]}", 0) + 1
    ages = Counter(r[7] for r in rows)
    fams = Counter(r[4] for r in rows)
    return {
        "meta": {"ref_day": ref.isoformat(), "sources": len(rows), "datasets": list(DATASETS),
                 "age_buckets": [k for k, _ in AGE_BUCKETS] + ["undated"], "families": [*FAMILIES, "reference"],
                 "roles": {f: sorted(r for r in {x[3] for x in rows} if family(r) == f) for f in [*FAMILIES, "reference"]},
                 "feed_hosts": len(feed_hosts), "generated_by": "scripts/build_source_panel.py"},
        "grid": grid,
        "concentration": {"facts": fact_total, "facts_single": fact_single, "rels": len(rel_rows), "rels_single": rel_single,
                          "by_dataset": per_dataset, "sources_sole": sum(1 for r in rows if r[11]),
                          "uncited": sum(1 for r in rows if not r[8])},
        "ages": {k: ages.get(k, 0) for k in [k for k, _ in AGE_BUCKETS] + ["undated"]},
        "alta": {"sources": sum(1 for r in rows if r[12]), "judgments": judgments},
        "families": {k: fams.get(k, 0) for k in [*FAMILIES, "reference"]},
        "feed": sum(r[13] for r in rows),
        "cols": COLS, "rows": rows,
    }


UNVERIFIED_COLS = ["id", "title", "url", "kind", "grade", "published", "status", "summary"]


def unverified() -> dict:
    held = {x["url"] for x in _load("data/sources.json")}
    items = [x for x in _load("data/research-queue.json")["items"]
             if x.get("url") and not x.get("original_read") and x.get("status") in ("candidate", "reviewing") and x["url"] not in held]
    items.sort(key=lambda x: (x.get("published") or "", x["id"]), reverse=True)
    rows = [[x["id"], x.get("title") or "", x["url"], x.get("kind") or "", x.get("source_grade") or "", x.get("published") or "",
             x["status"], (x.get("summary") or "")[:400]] for x in items]
    return {"meta": {"generated_by": "scripts/build_source_panel.py", "count": len(rows),
                     "rule": "research-queue items with a URL, original_read false, status candidate or reviewing, URL not in data/sources.json"},
            "cols": UNVERIFIED_COLS, "rows": rows}


def check(b: dict) -> list[str]:
    errs = []
    ids = [s["id"] for s in _load("data/sources.json")]
    got = [r[0] for r in b["rows"]]
    if sorted(got) != sorted(ids) or len(got) != len(set(got)):
        errs.append("rows must hold every source in data/sources.json exactly once")
    n = len(ids)
    for name, total in (("grid", sum(b["grid"].values())), ("ages", sum(b["ages"].values())), ("families", sum(b["families"].values()))):
        if total != n:
            errs.append(f"{name} counts {total} sources, expected {n}")
    bad = [k for k in b["grid"] if k[0] not in RELIABILITY or int(k[1:]) not in CREDIBILITY]
    if bad:
        errs.append(f"Admiralty cells outside A-F x 1-6: {bad}")
    c = b["concentration"]
    if not 0 <= c["facts_single"] <= c["facts"] or not 0 <= c["rels_single"] <= c["rels"]:
        errs.append("single-source counts out of range")
    if sum(r[11] for r in b["rows"]) != c["facts_single"] + c["rels_single"]:
        errs.append("sole-support counts do not add up to the single-source facts and relationships")
    roles = {r for v in b["meta"]["roles"].values() for r in v}
    if roles != {r[3] for r in b["rows"]}:
        errs.append("every role must sit in exactly one family")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--json", type=Path)
    ap.add_argument("--unverified", type=Path)
    a = ap.parse_args()
    b = build()
    errs = check(b)
    for e in errs:
        print("source-panel:", e, file=sys.stderr)
    if errs:
        return 1
    u = unverified()
    held = {x["url"] for x in _load("data/sources.json")}
    if any(r[2] in held for r in u["rows"]) or len({r[0] for r in u["rows"]}) != len(u["rows"]):
        print("source-panel: unverified list repeats an id or holds a URL that is already a source", file=sys.stderr)
        return 1
    b["meta"]["unverified"] = u["meta"]["count"]
    if a.unverified:
        a.unverified.write_text(json.dumps(u, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    if a.json:
        a.json.write_text(json.dumps(b, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    if a.check or not a.json:
        c = b["concentration"]
        print(f"source panel ok: {b['meta']['sources']} sources, {c['facts_single']}/{c['facts']} facts and "
              f"{c['rels_single']}/{c['rels']} relationships on one source, {b['alta']['sources']} sources behind 'alta', "
              f"{u['meta']['count']} unverified leads")
    return 0


if __name__ == "__main__":
    sys.exit(main())
