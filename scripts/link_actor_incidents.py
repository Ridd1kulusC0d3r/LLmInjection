#!/usr/bin/env python3
"""Actor -> incident links that the data already implies (stdlib only).

An actor gets `ACTOR-y conducts INCIDENT-x` only when both hold (the same relationship as actor to campaign;
the STIX export turns it into `attributed-to`):

  1. Named: the incident's name or summary names the actor by its name or an alias (whole word, at least four
     characters, case-sensitive), and
  2. Covered: the actor's own record covers the same activity: the actor's sources (matched by URL) or the sources of
     a campaign the actor conducts include one of the incident's sources, or the actor's summary or one of its
     campaigns names a distinctive word of the incident's name (a capitalised token of five or more characters that
     is not a generic word such as MITRE, ATLAS or Agent).

A name match alone is not enough: an incident that says the link is "by technique only" or "a name match only" fails
test 2 because the actor's own sources say nothing about it. Links get evidence_status `assessed` (an inference by
rule) and confidence `moderate`; evidence_sources are the incident's sources plus the actor sources that cover it.
New ids start at REL-1100 (REL-915 to REL-1099 are reserved for the 2026-12-21 digest branch).

    python3 scripts/link_actor_incidents.py           # list what the rule finds
    python3 scripts/link_actor_incidents.py --apply   # add the missing links to data/relationships.json
    python3 scripts/link_actor_incidents.py --check   # exit 1 if a link the rule finds is missing
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, load_data  # noqa: E402

REL_TYPE = "conducts"
FIRST_ID = 1100
GENERIC = {"MITRE", "ATLAS", "Agent", "Agents", "Framework", "Campaign", "Operation", "Malware", "Incident", "Report"}


def _url(u: str) -> str:
    return (u or "").rstrip("/").lower()


def find(actors: list[dict], incidents: list[dict], campaigns: list[dict], rels: list[dict], sources: list[dict]) -> list[dict]:
    by_url: dict[str, set[str]] = {}
    for s in sources:
        by_url.setdefault(_url(s["url"]), set()).add(s["id"])
    camp = {c["id"]: c for c in campaigns}
    conducts: dict[str, set[str]] = {}
    for r in rels:
        if r["relationship"] == REL_TYPE and r["target"] in camp:
            conducts.setdefault(r["source"], set()).add(r["target"])
    out = []
    for a in actors:
        names = [n for n in [a["name"], *a.get("aliases", [])] if len(n) >= 4]
        own = set().union(*[by_url.get(_url(s.get("url")), set()) for s in a.get("sources", [])]) if a.get("sources") else set()
        camp_src = set().union(*[set(camp[c].get("source_ids", [])) for c in conducts.get(a["id"], set())]) if conducts.get(a["id"]) else set()
        text = a.get("summary", "") + " " + " ".join(camp[c]["name"] + " " + camp[c].get("summary", "") for c in conducts.get(a["id"], set()))
        for i in incidents:
            body = i["name"] + " " + i.get("summary", "")
            if not any(re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", body) for n in names):
                continue
            shared = set(i.get("source_ids", [])) & (own | camp_src)
            tokens = [t for t in re.findall(r"\b[A-Z][A-Za-z0-9-]{4,}\b", i["name"]) if t not in GENERIC]
            words = [t for t in tokens if re.search(r"(?<![\w-])" + re.escape(t) + r"(?![\w-])", text)]
            if not shared and not words:
                continue
            ev = sorted(set(i.get("source_ids", [])) | (shared or own))
            out.append({"source": a["id"], "target": i["id"], "evidence_sources": ev,
                        "why": f"names {a['name']}; covered by " + (f"shared source {sorted(shared)}" if shared else f"actor record naming {words}")})
    return out


def missing(found: list[dict], rels: list[dict]) -> list[dict]:
    have = {(r["source"], r["relationship"], r["target"]) for r in rels}
    return [f for f in found if (f["source"], REL_TYPE, f["target"]) not in have]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--apply", action="store_true")
    g.add_argument("--check", action="store_true")
    a = ap.parse_args()
    rels = load_data("relationships")
    found = find(load_data("actors"), load_data("incidents"), load_data("campaigns"), rels, load_data("sources"))
    todo = missing(found, rels)
    for f in found:
        print(f"{f['source']} {REL_TYPE} {f['target']}: {f['why']}" + ("  [missing]" if f in todo else ""))
    if a.check:
        return 1 if todo else 0
    if a.apply and todo:
        n = max([FIRST_ID - 1] + [int(r["id"][4:]) for r in rels if r["id"][4:].isdigit() and int(r["id"][4:]) >= FIRST_ID])
        for f in todo:
            n += 1
            rels.append({"id": f"REL-{n}", "type": "relationship", "source": f["source"], "relationship": REL_TYPE,
                         "target": f["target"], "evidence_status": "assessed", "confidence": "moderate",
                         "evidence_sources": f["evidence_sources"]})
        (DATA / "relationships.json").write_text(json.dumps(rels, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"added {len(todo)} links")
    print(f"actor-incident rule: {len(found)} links, {len(todo)} missing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
