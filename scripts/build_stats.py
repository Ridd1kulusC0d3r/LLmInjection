#!/usr/bin/env python3
"""One source of headline counts: data/stats.json, and the per-country actor view data/actors-by-country.json (stdlib only).

Every product that prints a count (README blocks, Explorer overview, monthly reports, Panorama) should read
data/stats.json rather than count on its own, so two products can never disagree on the same number.
`as_of` is the most recent dated fact in the data (a source's `last_verified` or `published`, an actor's
`last_verified`, a campaign's or incident's `reported`), not the build time, so the file is reproducible.

data/actors-by-country.json is the contract for the "actors by country" view:

    {"as_of": "YYYY-MM-DD",
     "countries": [{"country": "CN", "actors": [ids], "actor_count": n, "campaign_count": n, "incident_count": n,
                    "ai_roles": {role: n}}],
     "unattributed": {"actors": [ids], "actor_count": n, "campaign_count": n, "incident_count": n, "ai_roles": {role: n}}}

A country is the actor's `nexus_country` (scripts/tradecraft.py). Campaigns and incidents are counted when a
relationship links them to one of the country's actors, directly or through one of the actor's campaigns.
`ai_roles` counts actors per value of their `ai_role` list.

    python3 scripts/build_stats.py           # write both files
    python3 scripts/build_stats.py --check   # exit 1 if either is stale
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import DATA, load_data, write_json  # noqa: E402
from tradecraft import independent_publishers  # noqa: E402

STATS = DATA / "stats.json"
BY_COUNTRY = DATA / "actors-by-country.json"
COUNTED = ["actors", "campaigns", "incidents", "vulnerabilities", "techniques", "sources", "test-cases", "detections",
           "controls", "frameworks", "models", "relationships", "ecosystem", "tools"]


def as_of(d: dict) -> str:
    dates = [s.get("last_verified") for s in d["sources"]] + [s.get("published") for s in d["sources"]]
    dates += [a.get("last_verified") for a in d["actors"]]
    dates += [r.get("reported") for k in ("campaigns", "incidents") for r in d[k]]
    return max(x for x in dates if isinstance(x, str) and len(x) == 10)


def dist(rows, key) -> dict:
    return dict(sorted(Counter(str(r.get(key)) for r in rows).items()))


def single_publisher(rec: dict, sources: dict) -> bool:
    return independent_publishers(rec, sources) < 2


def stats(d: dict) -> dict:
    src = {s["id"]: s for s in d["sources"]}
    out = {"as_of": as_of(d), "generated_by": "scripts/build_stats.py",
           "counts": {k: len(d[k]) for k in COUNTED}}
    out["confidence"] = {k: dist(d[k], "confidence") for k in ("actors", "campaigns", "incidents", "relationships", "vulnerabilities")}
    out["evidence_status"] = {k: dist(d[k], "evidence_status") for k in ("actors", "campaigns", "incidents", "relationships")}
    out["single_publisher"] = {k: sum(single_publisher(r, src) for r in d[k]) for k in ("actors", "campaigns", "incidents", "relationships")}
    out["ai_role_basis"] = {k: dist(d[k], "ai_role_basis") for k in ("campaigns", "incidents")}
    out["sources"] = {"grade": dist(d["sources"], "grade"), "reliability": dist(d["sources"], "reliability"),
                      "credibility": dist(d["sources"], "credibility")}
    out["detections"] = {"maturity_level": dist(d["detections"], "maturity_level")}
    out["actors"] = {"nexus_type": dist(d["actors"], "nexus_type"),
                     "attribution_confidence": dist(d["actors"], "attribution_confidence"),
                     "countries": len({a["nexus_country"] for a in d["actors"] if a.get("nexus_country")}),
                     "unattributed": sum(1 for a in d["actors"] if not a.get("nexus_country"))}
    return out


def linked(actor_ids: set[str], rels: list[dict], campaigns: set[str], incidents: set[str]) -> tuple[set[str], set[str]]:
    """Campaigns and incidents linked to the actors by a relationship, directly or through one of their campaigns."""
    camps = {r["target"] for r in rels if r["source"] in actor_ids and r["target"] in campaigns}
    camps |= {r["source"] for r in rels if r["target"] in actor_ids and r["source"] in campaigns}
    hubs = actor_ids | camps
    incs = {r["target"] for r in rels if r["source"] in hubs and r["target"] in incidents}
    incs |= {r["source"] for r in rels if r["target"] in hubs and r["source"] in incidents}
    return camps, incs


def bucket(actors: list[dict], rels: list[dict], campaigns: set[str], incidents: set[str]) -> dict:
    ids = sorted(a["id"] for a in actors)
    camps, incs = linked(set(ids), rels, campaigns, incidents)
    roles = Counter(role for a in actors for role in a.get("ai_role", []))
    return {"actors": ids, "actor_count": len(ids), "campaign_count": len(camps), "incident_count": len(incs),
            "ai_roles": dict(sorted(roles.items()))}


def by_country(d: dict) -> dict:
    campaigns = {c["id"] for c in d["campaigns"]}
    incidents = {i["id"] for i in d["incidents"]}
    groups: dict[str, list[dict]] = {}
    for a in d["actors"]:
        groups.setdefault(a.get("nexus_country") or "", []).append(a)
    countries = [{"country": c, **bucket(groups[c], d["relationships"], campaigns, incidents)} for c in groups if c]
    countries.sort(key=lambda x: (-x["actor_count"], x["country"]))
    return {"as_of": as_of(d), "generated_by": "scripts/build_stats.py", "countries": countries,
            "unattributed": bucket(groups.get("", []), d["relationships"], campaigns, incidents)}


def load_all() -> dict:
    return {k: load_data(k) for k in COUNTED}


def render(value) -> str:
    return json.dumps(value, indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    d = load_all()
    outputs = {STATS: stats(d), BY_COUNTRY: by_country(d)}
    stale = [p.name for p, v in outputs.items() if not p.exists() or p.read_text(encoding="utf-8") != render(v)]
    if args.check:
        if stale:
            print(f"{', '.join(stale)} stale: run python3 scripts/build_stats.py")
            return 1
        print(f"stats OK: as_of {outputs[STATS]['as_of']}, {len(outputs[BY_COUNTRY]['countries'])} countries")
        return 0
    for p, v in outputs.items():
        write_json(p, v)
    print(f"wrote {STATS.name} and {BY_COUNTRY.name} (as_of {outputs[STATS]['as_of']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
