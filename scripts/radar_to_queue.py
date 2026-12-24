#!/usr/bin/env python3
"""Turn source-radar hits on agentic offensive tooling into research-queue candidates.

The radar (scripts/source_radar.py) collects and scores leads but never writes to the research queue, so
collected items about AI pentest agents, offensive frameworks and exploitation models could sit in
data/radar.json without anyone triaging them. This step closes that gap:

  1. re-reads every radar item and keeps those that match the offensive-agent vocabulary or a tracked tool
     name (source_radar.offensive_hits, the same rule the radar uses for its "agentic-offensive" tag);
  2. drops items already known: same canonical URL in data/sources.json or the research queue, or every
     CVE/GHSA identifier already in data/vulnerabilities.json;
  3. keeps items published within --days (default 45) and adds the rest as status "candidate",
     original_read false, so an analyst reads the original before anything is promoted.

IDs are stable (RQ-RAD- plus a hash of the canonical URL), so re-running adds nothing new. --check exits 1
when the queue is missing candidates the radar already holds.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import source_radar as radar  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FEED_ID = "FEED-SOURCE-RADAR"
KIND = "radar-agentic-offensive"


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def queue_id(curl: str) -> str:
    return "RQ-RAD-" + hashlib.sha1(curl.encode("utf-8")).hexdigest()[:12].upper()


def candidates(radar_state: dict, config: dict, queue: dict, sources: list, vulns: list, *, days: int, today: dt.date) -> list[dict]:
    known_urls = {radar.canonical_url(s["url"]) for s in sources if s.get("url")}
    known_urls |= {radar.canonical_url(i["url"]) for i in queue.get("items", []) if i.get("url")}
    known_ids = {i["id"] for i in queue.get("items", [])}
    known_vulns = {x.upper() for v in vulns for x in [v["id"], *v.get("identifiers", [])]}
    cutoff = today - dt.timedelta(days=days)
    out = []
    for it in radar_state.get("items", []):
        curl = it.get("canonical_url") or radar.canonical_url(it["url"])
        hits = radar.offensive_hits(config, f"{it.get('title', '')} {it.get('summary', '')}")
        if not hits or curl in known_urls:
            continue
        vuln_ids = [i.upper() for i in it.get("identifiers", []) if i.upper().startswith(("CVE-", "GHSA-"))]
        if vuln_ids and all(i in known_vulns for i in vuln_ids):
            continue
        published = (it.get("published") or "")[:10]
        if not published or dt.date.fromisoformat(published) < cutoff:
            continue
        qid = queue_id(curl)
        if qid in known_ids:
            continue
        feeds = ", ".join(sorted({s.get("feed_id", "") for s in it.get("sources", [])}))
        out.append({
            "id": qid, "status": "candidate", "source_feed_id": FEED_ID, "source_grade": it.get("source_grade", "D"),
            "kind": KIND, "title": it["title"], "url": it["url"], "published": published,
            "observed_at": it.get("first_seen") or radar.iso(radar.utc_now()),
            "relevance_score": int(it.get("score", 0)), "matched_terms": hits,
            "summary": (it.get("summary") or "")[:500], "identifiers": it.get("identifiers", []),
            "review": {"decision": "pending", "notes": f"Radar hit {it['id']} via {feeds}. Read the original before promoting."},
            "original_read": False,
        })
    return sorted(out, key=lambda x: (x["published"], x["relevance_score"]), reverse=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--days", type=int, default=45, help="only radar items published in the last N days")
    ap.add_argument("--today", help="reference date (YYYY-MM-DD); defaults to the radar's generated_at")
    ap.add_argument("--check", action="store_true", help="exit 1 if the queue is missing candidates")
    a = ap.parse_args()
    state = load(DATA / "radar.json")
    queue_path = DATA / "research-queue.json"
    queue = load(queue_path)
    ref = a.today or (state.get("meta", {}).get("generated_at") or radar.iso(radar.utc_now()))[:10]
    new = candidates(state, load(DATA / "radar-feeds.json"), queue, load(DATA / "sources.json"), load(DATA / "vulnerabilities.json"),
                     days=a.days, today=dt.date.fromisoformat(ref))
    if a.check:
        if new:
            print(f"radar_to_queue: {len(new)} radar hit(s) on agentic offensive tooling not in the research queue; run python3 scripts/radar_to_queue.py")
            return 1
        print("radar_to_queue: research queue covers every recent agentic-offensive radar hit")
        return 0
    if new:
        queue["items"].extend(new)
        queue_path.write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"radar_to_queue: added {len(new)} candidate(s)")
    for c in new:
        print(f"  {c['id']}  {c['published']}  {c['source_grade']}  {c['title'][:90]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
