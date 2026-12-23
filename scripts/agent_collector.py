#!/usr/bin/env python3
"""Agent 1, the collector: turns source-radar leads into cases for the CTI evaluator.

It does not fetch anything new. The radar (scripts/source_radar.py, data/radar.json) already reads 51 feeds every
morning; the collector starts from what the radar kept and adds what the evaluator needs to judge a lead:

  * who published it, one entry per publisher (two feeds of the same publisher are not two sources);
  * which entries of the consultation catalog (data/feed-catalog.json) the lead or its cited links point to, with
    their verification status and caveats (an address the catalog marked not-found or ambiguous travels with the case);
  * whether the URL or an identifier is already known in data/ (a registered source, a queued or rejected candidate,
    a vulnerability record), so known items are routed to enrichment instead of being explained as new;
  * a first guess of what kind of item it is (vulnerability, paper, repository, news, incident, regulation, research).

Only leads at or above a score floor are taken, highest score first, up to a limit per run and a quota per kind. A lead whose radar entry
did not change since the last run keeps its earlier case (same fingerprint), so its verdict is not recomputed.

    python scripts/radar_pipeline.py --stage collect --dry-run     # normally run through the pipeline
"""

from __future__ import annotations

import hashlib
import json
import re
import urllib.parse
from typing import Any

DISCOVERY_CATEGORIES = {"community", "tooling"}            # Hacker News, new GitHub repositories (grade D)
SECONDARY_CATEGORIES = {"news"}                             # outlets relaying someone else's finding
AGGREGATOR_CATEGORIES = {"incident", "index"}               # AIID, CSA Labs notes (AI-assisted index)
PAPER_CATEGORIES = {"paper"}
# at most this many cases of each kind per run, so a day of 40 NVD entries does not crowd out reports and papers
KIND_QUOTA = {"vulnerability": 12, "paper": 8, "repository": 4, "news": 8, "research": 14, "incident": 6, "regulation": 2}


def proximity(category: str) -> str:
    """How close a feed usually is to the fact: primary, secondary, aggregator or discovery (QA C-07)."""
    if category in DISCOVERY_CATEGORIES:
        return "discovery"
    if category in SECONDARY_CATEGORIES:
        return "secondary"
    if category in AGGREGATOR_CATEGORIES:
        return "aggregator"
    return "primary"


def fingerprint(item: dict) -> str:
    """What, in a radar item, can change the verdict: its sources, score, identifiers, tags and summary."""
    key = {"sources": sorted(s["feed_id"] for s in item.get("sources", [])), "score": item.get("score"),
           "ids": sorted(item.get("identifiers", [])), "tags": sorted(item.get("tags", [])), "summary": item.get("summary", "")}
    return hashlib.sha256(json.dumps(key, sort_keys=True).encode("utf-8")).hexdigest()[:16]


def case_id(lead_id: str) -> str:
    return "RDX-" + lead_id.removeprefix("RDR-")


def kind_guess(item: dict, feed_kinds: set[str]) -> str:
    ids = item.get("identifiers", [])
    cat = item.get("feed_category", "")
    host = (urllib.parse.urlsplit(item.get("url", "")).hostname or "").lower()
    title_id = re.match(r"^(?:CISA KEV: )?(CVE-\d{4}-\d+|GHSA-[0-9a-z-]+|MAL-\d{4}-\d+)\b", item.get("title", ""), re.I)
    if cat == "vulnerability" or (title_id and any(i.startswith(("CVE-", "GHSA-", "MAL-")) for i in ids)):
        return "vulnerability"
    if "github-search-repos" in feed_kinds or (host == "github.com" and cat == "tooling"):
        return "repository"
    if cat in PAPER_CATEGORIES or host in {"arxiv.org", "openreview.net"}:
        return "paper"
    if cat.startswith("regulation"):
        return "regulation"
    if "incident" in item.get("tags", []) or cat == "incident":
        return "incident"
    if cat in SECONDARY_CATEGORIES or cat == "community":
        return "news"
    return "research"


def collect(radar_state: dict, ctx: Any, previous: dict[str, dict], *, now_iso: str, min_score: int = 45, limit: int = 40,
            quota: dict[str, int] | None = None) -> list[dict]:
    """Cases for this run. `previous` maps case_id to the case kept from the last run."""
    feeds = ctx.radar_feeds
    leads = [it for it in radar_state.get("items", []) if int(it.get("score", 0)) >= min_score]
    leads.sort(key=lambda it: (-int(it.get("score", 0)), it.get("first_seen", ""), it["id"]))
    quota = KIND_QUOTA if quota is None else quota
    taken: dict[str, int] = {}
    cases: list[dict] = []
    for it in leads:
        if len(cases) >= limit:
            break
        kinds_of = {feeds.get(s["feed_id"], {}).get("kind", "") for s in it.get("sources", [])}
        k = kind_guess(it, kinds_of)
        if taken.get(k, 0) >= quota.get(k, limit):
            continue
        taken[k] = taken.get(k, 0) + 1
        cid = case_id(it["id"])
        fp = fingerprint(it)
        old = previous.get(cid)
        if old and old.get("fingerprint") == fp:
            cases.append(old)
            continue
        sources, publishers, kinds = [], [], set()
        for s in it.get("sources", []):
            f = feeds.get(s["feed_id"], {})
            pub = f.get("publisher") or (urllib.parse.urlsplit(s.get("url", "")).hostname or s["feed_id"])
            cat = f.get("category", it.get("feed_category", ""))
            kinds.add(f.get("kind", ""))
            sources.append({"feed_id": s["feed_id"], "name": s.get("name", s["feed_id"]), "publisher": pub, "grade": s.get("grade", "D"),
                            "category": cat, "proximity": proximity(cat), "url": s.get("url", it["url"])})
            if pub not in publishers:
                publishers.append(pub)
        links = [u for u in it.get("links", []) if u != it["url"]]
        case = {
            "case_id": cid, "lead_id": it["id"], "fingerprint": fp, "title": it["title"], "url": it["url"],
            "canonical_url": it.get("canonical_url", it["url"]), "published": it.get("published"), "first_seen": it.get("first_seen"),
            "collected_at": now_iso, "radar_score": it.get("score", 0), "source_grade": it.get("source_grade", "D"),
            "feed_category": it.get("feed_category", ""), "kind": kind_guess(it, kinds), "sources": sources, "publishers": publishers,
            "identifiers": it.get("identifiers", []), "tags": it.get("tags", []), "matched_terms": it.get("matched_terms", []),
            "summary": it.get("summary", ""), "cited_links": links[:8],
            "catalog_matches": ctx.catalog_matches([it["url"], *links]),
            "known": ctx.known_for(it.get("canonical_url", it["url"]), it.get("identifiers", [])),
        }
        cases.append(case)
    return cases
