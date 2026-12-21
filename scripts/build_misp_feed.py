#!/usr/bin/env python3
"""Build a MISP feed (the directory format MISP reads under Sync Actions > Feeds).

  exports/misp-feed/manifest.json       one entry per event: Orgc, Tag, info, date, analysis, threat_level_id, timestamp
  exports/misp-feed/hashes.csv          md5(attribute value),event uuid: lets MISP correlate without loading every event
  exports/misp-feed/<event-uuid>.json   one MISP event per file

Events:
  * IOCs of the offensive agentic frameworks (the attributes of exports/misp/llminjection-agentic-cti.json);
    to_ids is true only for active indicators (scripts/ioc_lifecycle.py): an expired one stays in the event, tagged
    llminjection:lifecycle="expired", so it is hunted but not blocked.
  * Vulnerabilities in AI software, exploited by AI agents or discovered by AI (data/vulnerabilities.json),
    one `vulnerability` attribute per CVE/GHSA/MAL identifier.

The site publishes the directory at <site>/misp-feed/, so a MISP instance can add it as a feed of format
"MISP Feed". Everything is TLP:CLEAR. UUIDs and timestamps come from the data, so re-running gives the same files.
--check exits 1 if the committed feed is stale.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import uuid
from datetime import UTC, date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import export_stix  # noqa: E402
import ioc_lifecycle  # noqa: E402
from common import ROOT, load_data  # noqa: E402

OUT = ROOT / "exports/misp-feed"
NS = export_stix.NS
ORGC = {"name": "LLMInjection", "uuid": str(uuid.uuid5(NS, "misp-org:llminjection"))}
REPO = "https://github.com/Ridd1kulusC0d3r/LLmInjection"
TAGS = [{"name": "tlp:clear", "colour": "#ffffff", "local": False}]
AI_TAG = {"ai-software": "ai-software", "exploited-by-ai-agent": "exploited-by-ai-agent", "ai-discovered": "ai-discovered",
          "targets-ai-agents": "targets-ai-agents"}


def epoch(d: date | str) -> str:
    d = date.fromisoformat(d) if isinstance(d, str) else d
    return str(int(datetime(d.year, d.month, d.day, tzinfo=UTC).timestamp()))


def attr(event_key: str, a: dict, when: date | str) -> dict:
    out = {"uuid": a.get("uuid") or str(uuid.uuid5(NS, f"misp-attr:{event_key}:{a['type']}:{a['value']}")),
           "type": a["type"], "category": a["category"], "value": a["value"], "to_ids": bool(a.get("to_ids")),
           "comment": a.get("comment", ""), "disable_correlation": False, "timestamp": epoch(when)}
    for k in ("first_seen", "last_seen"):
        if a.get(k):
            out[k] = a[k]
    if a.get("Tag"):
        out["Tag"] = [{"name": t["name"], "local": False} for t in a["Tag"]]
    return out


def event(key: str, info: str, day: date, attrs: list[dict], extra_tags: list[str], threat: str) -> dict:
    ts = max([int(a["timestamp"]) for a in attrs] + [int(epoch(day))])
    return {"Event": {"uuid": str(uuid.uuid5(NS, "misp-feed-event:" + key)), "info": info, "date": day.isoformat(),
                      "analysis": "2", "threat_level_id": threat, "published": True, "timestamp": str(ts),
                      "publish_timestamp": str(ts), "Orgc": ORGC,
                      "Tag": TAGS + [{"name": t, "local": False} for t in extra_tags], "Attribute": attrs}}


def ioc_event() -> dict:
    as_of = ioc_lifecycle.repo_as_of()
    _, misp = export_stix.build(as_of)
    attrs = [attr("ioc", a, as_of) for a in misp["Event"]["Attribute"]]
    return event("agentic-frameworks-iocs", "LLMInjection: IOCs of offensive agentic AI frameworks (ARTEX, Cairn, CyberStrikeAI) "
                 "and their campaigns — retro-hunt, TLP:CLEAR", as_of, attrs,
                 ["llminjection:dataset=\"detections/iocs\"", "type:OSINT"], "2")


def vuln_event() -> dict:
    vulns = load_data("vulnerabilities")
    attrs, days = [], []
    for v in sorted(vulns, key=lambda x: (x.get("published", ""), x["id"])):
        days.append(v["published"])
        note = f"{v['name']} | {v.get('package', '')} ({v.get('ecosystem', '')}) | severity {v.get('severity', '')} | " \
               f"{v.get('ai_relation', '')} | {v['id']} | {REPO}/blob/main/data/vulnerabilities.json"
        for ident in v["identifiers"]:
            attrs.append(attr("vuln", {"type": "vulnerability", "category": "External analysis", "value": ident,
                                       "to_ids": False, "comment": note,
                                       "Tag": [{"name": f"llminjection:ai-relation=\"{AI_TAG.get(v.get('ai_relation'), 'other')}\""}]},
                              v["published"]))
    return event("ai-vulnerabilities", "LLMInjection: vulnerabilities in AI software, exploited by AI agents or discovered by AI",
                 date.fromisoformat(max(days)), attrs, ["llminjection:dataset=\"data/vulnerabilities.json\"", "type:OSINT"], "3")


def build() -> dict[str, str]:
    events = [ioc_event(), vuln_event()]
    files: dict[str, str] = {}
    manifest, hashes = {}, []
    for ev in events:
        e = ev["Event"]
        files[e["uuid"] + ".json"] = json.dumps(ev, indent=1, ensure_ascii=False) + "\n"
        manifest[e["uuid"]] = {"Orgc": e["Orgc"], "Tag": e["Tag"], "info": e["info"], "date": e["date"],
                               "analysis": int(e["analysis"]), "threat_level_id": int(e["threat_level_id"]),
                               "timestamp": int(e["timestamp"])}
        hashes += [f"{hashlib.md5(a['value'].encode()).hexdigest()},{e['uuid']}" for a in e["Attribute"]]  # noqa: S324 (MISP format)
    files["manifest.json"] = json.dumps(manifest, indent=1, ensure_ascii=False) + "\n"
    files["hashes.csv"] = "\n".join(hashes) + "\n"
    return files


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()
    files = build()
    if args.check:
        have = {p.name for p in args.out.glob("*")} if args.out.exists() else set()
        stale = [n for n, t in files.items() if not (args.out / n).exists() or (args.out / n).read_text(encoding="utf-8") != t]
        stale += sorted(have - set(files))
        for n in stale:
            print(f"stale: {args.out.relative_to(ROOT) if args.out.is_relative_to(ROOT) else args.out}/{n} (run python3 scripts/build_misp_feed.py)")
        return 1 if stale else 0
    args.out.mkdir(parents=True, exist_ok=True)
    for p in args.out.glob("*"):
        if p.name not in files:
            p.unlink()
    for n, t in files.items():
        (args.out / n).write_text(t, encoding="utf-8")
    n_attr = sum(len(json.loads(t)["Event"]["Attribute"]) for n, t in files.items() if n.endswith(".json") and n != "manifest.json")
    print(f"wrote {len(files) - 2} events, {n_attr} attributes to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
