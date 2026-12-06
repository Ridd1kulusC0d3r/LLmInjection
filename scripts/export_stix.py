#!/usr/bin/env python3
"""Export the CTI layer as a STIX 2.1 bundle and a MISP event.

  exports/stix/llminjection-agentic-cti.json   STIX 2.1 bundle: identity, TLP marking, intrusion sets,
                                              campaigns, tools, attack patterns, IOC indicators with
                                              valid_until from the IOC lifecycle, Sigma rules as
                                              indicators (pattern_type "sigma"), diamond notes and a report
  exports/misp/llminjection-agentic-cti.json   MISP event (JSON) with the same IOCs; to_ids is false once
                                              an indicator has expired, so it is hunted but not blocked

Indicators are defanged everywhere a person reads them. They are refanged only inside STIX
patterns and MISP values, because a defanged pattern is not valid STIX and cannot be matched.
IDs are deterministic (uuid5), so re-running produces the same bundle. --check exits 1 if stale.
"""

from __future__ import annotations

import argparse
import json
import sys
import uuid
from datetime import UTC, date, datetime, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cti_model  # noqa: E402
from common import ROOT, load_data  # noqa: E402

STIX_OUT = ROOT / "exports/stix/llminjection-agentic-cti.json"
MISP_OUT = ROOT / "exports/misp/llminjection-agentic-cti.json"
NS = uuid.UUID("6f1c3c9e-2b1e-4c55-9a43-4c4c4d494e4a")
TLP_WHITE = "marking-definition--613f2e26-407d-48c7-9eca-b8e91df99dc9"  # STIX 2.1 built-in TLP:WHITE (= TLP:CLEAR)
GRADE_CONF = {"A": 85, "B": 70, "C": 50, "D": 30}
PATTERN = {"ipv4": "ipv4-addr:value", "ipv6": "ipv6-addr:value", "domain": "domain-name:value", "url": "url:value",
           "sha256": "file:hashes.'SHA-256'", "sha1": "file:hashes.'SHA-1'", "md5": "file:hashes.MD5"}
MISP_TYPE = {"ipv4": "ip-dst", "ipv6": "ip-dst", "domain": "domain", "url": "url", "sha256": "sha256", "sha1": "sha1", "md5": "md5"}


def sid(kind: str, key: str) -> str:
    return f"{kind}--{uuid.uuid5(NS, kind + ':' + key)}"


def ts(d: date) -> str:
    return datetime.combine(d, time(0, 0), tzinfo=UTC).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def refang(v: str) -> str:
    return v.replace("[.]", ".").replace("hxxp", "http").replace("[:]", ":")


def build(as_of: date) -> tuple[dict, dict]:
    IX = cti_model.Intel()
    now = ts(as_of)
    ident = sid("identity", "llminjection")
    base = {"spec_version": "2.1", "created": now, "modified": now, "created_by_ref": ident, "object_marking_refs": [TLP_WHITE]}
    objs: list[dict] = [{"type": "identity", "spec_version": "2.1", "id": ident, "created": now, "modified": now,
                         "name": "LLMInjection", "identity_class": "organization"}]
    seen: set[str] = set()

    def add(o: dict) -> str:
        if o["id"] not in seen:
            seen.add(o["id"])
            objs.append(o)
        return o["id"]

    def rel(src: str, kind: str, dst: str) -> None:
        add({**base, "type": "relationship", "id": sid("relationship", f"{src}|{kind}|{dst}"),
             "relationship_type": kind, "source_ref": src, "target_ref": dst})

    def ext(ids: list[str]) -> list[dict]:
        return [{"source_name": IX.sources[s]["publisher"] if s in IX.sources else s, "external_id": s,
                 **({"url": IX.sources[s]["url"]} if IX.sources.get(s, {}).get("url") else {})} for s in ids]

    def attack(tid: str) -> str:
        return add({**base, "type": "attack-pattern", "id": sid("attack-pattern", tid), "name": tid,
                    "external_references": [{"source_name": "mitre-attack", "external_id": tid,
                                             "url": "https://attack.mitre.org/techniques/" + tid.replace(".", "/") + "/"}]})

    subj: dict[str, str] = {}
    for d in IX.diamonds:
        s = d["subject"]
        if d["kind"] == "tool":
            t = IX.tools[s]
            subj[s] = add({**base, "type": "tool", "id": sid("tool", s), "name": t["name"], "description": t["summary"],
                           "tool_types": ["exploitation", "remote-access"], "external_references": ext(t.get("source_ids", []))})
        else:
            c = IX.campaigns[s]
            subj[s] = add({**base, "type": "campaign", "id": sid("campaign", s), "name": c["name"], "description": c["summary"],
                           "external_references": ext(c.get("source_ids", []))})
        for a in d["adversary"].get("refs", []):
            act = IX.actors[a]
            aid = add({**base, "type": "intrusion-set", "id": sid("intrusion-set", a), "name": act["name"],
                       "aliases": act.get("aliases", []), "description": act.get("summary", "")})
            if d["kind"] == "campaign":
                rel(subj[s], "attributed-to", aid)
            else:
                rel(aid, "uses", subj[s])
        for t in d["capability"].get("tools", []):
            if d["kind"] == "campaign" and t in IX.tools:
                tid = add({**base, "type": "tool", "id": sid("tool", t), "name": IX.tools[t]["name"],
                           "description": IX.tools[t]["summary"]})
                rel(subj[s], "uses", tid)
        for step in cti_model.killchain(IX, d):
            for tid in step.get("attack", []):
                rel(subj[s], "uses", attack(tid))
        add({**base, "type": "note", "id": sid("note", d["id"]), "abstract": f"Diamond {d['id']}",
             "content": d["bluf"] + "\n\n" + "\n".join(f"- {j['text']} ({j['likelihood']}, confiança {j['confidence']})" for j in d["judgments"]),
             "object_refs": [subj[s]]})

    # which subject each IOC indicates: diamonds whose infrastructure lists the IOC's source
    def targets(row: dict) -> list[str]:
        out = []
        for d in IX.diamonds:
            infra = d["infrastructure"]
            if row["source_id"] not in infra.get("ioc_sources", []):
                continue
            filt = infra.get("ioc_filter")
            if filt and filt.lower() not in row["context"].lower():
                continue
            if d["kind"] == "tool" and cti_model.ioc_family(IX, row) != IX.hub[d["hub"]]["name"]:
                continue
            out.append(subj[d["subject"]])
        return out

    misp_attrs = []
    for row in IX.iocs:
        lc = cti_model.ioc_lifecycle(row, as_of)
        value = refang(row["indicator"])
        path = PATTERN.get(row["type"])
        if not path:
            continue
        first = lc["last_seen"] or as_of
        ind = {**base, "type": "indicator", "id": sid("indicator", row["type"] + ":" + value),
               "name": row["indicator"], "description": row["context"], "indicator_types": ["malicious-activity"],
               "pattern": f"[{path} = '{value}']", "pattern_type": "stix", "valid_from": ts(first),
               "confidence": GRADE_CONF.get(IX.grade(row["source_id"]), 30), "labels": [f"lifecycle:{lc['status']}", "use:retro-hunt"],
               "external_references": ext([row["source_id"]])}
        if lc["expires"]:
            ind["valid_until"] = ts(lc["expires"])
        iid = add(ind)
        for t in targets(row):
            rel(iid, "indicates", t)
        misp_attrs.append({"uuid": str(uuid.uuid5(NS, "misp:" + value)), "type": MISP_TYPE[row["type"]], "category": "Network activity"
                           if row["type"] in ("ipv4", "ipv6", "domain", "url") else "Payload delivery", "value": value,
                           "to_ids": lc["status"] in ("ativo", "envelhecendo", "persistente"), "comment": f"{row['context']} | {row['source_id']}",
                           **({"last_seen": ts(lc["last_seen"])} if lc["last_seen"] else {}),
                           "Tag": [{"name": f"llminjection:lifecycle=\"{lc['status']}\""}]})

    dm_det: dict[str, list[str]] = {}
    for d in IX.diamonds:
        for det in d["detections"]:
            dm_det.setdefault(det, []).append(subj[d["subject"]])
    for p in sorted((ROOT / "detections/sigma").glob("det-ai-*.yml")):
        det_id = "DET-AI-" + p.name[7:10]
        txt = p.read_text(encoding="utf-8")
        iid = add({**base, "type": "indicator", "id": sid("indicator", "sigma:" + p.name), "name": f"{det_id} {IX.detections.get(det_id, {}).get('name', '')}".strip(),
                   "indicator_types": ["malicious-activity"], "pattern": txt, "pattern_type": "sigma", "valid_from": now,
                   "external_references": [{"source_name": "llminjection", "external_id": det_id}]})
        for t in dm_det.get(det_id, []):
            rel(iid, "indicates", t)

    refs = [o["id"] for o in objs if o["type"] not in ("identity",)]
    add({**base, "type": "report", "id": sid("report", "LLMI-RI-2026-11-20-v3"), "name": "LLMI-RI-2026-11-20 v3.0: ameaças a sistemas de IA",
         "report_types": ["threat-report", "campaign", "tool"], "published": now, "object_refs": refs})
    bundle = {"type": "bundle", "id": sid("bundle", "llminjection-agentic-cti"), "objects": objs}

    misp = {"Event": {"uuid": str(uuid.uuid5(NS, "misp-event:agentic-cti")), "info": "LLMInjection: frameworks agênticos ofensivos (ARTEX, Cairn, CyberStrikeAI) e campanhas",
                      "date": as_of.isoformat(), "threat_level_id": "2", "analysis": "2", "distribution": "3", "published": False,
                      "Tag": [{"name": "tlp:clear"}, {"name": "llminjection:report=\"LLMI-RI-2026-11-20\""}], "Attribute": misp_attrs}}
    return bundle, misp


def dump(v: dict) -> str:
    return json.dumps(v, indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    as_of = date.fromisoformat(load_data("diamond-model")["meta"]["as_of"])
    bundle, misp = build(as_of)
    pairs = [(STIX_OUT, dump(bundle)), (MISP_OUT, dump(misp))]
    if args.check:
        stale = [p for p, t in pairs if not p.exists() or p.read_text(encoding="utf-8") != t]
        for p in stale:
            print(f"stale: {p.relative_to(ROOT)} (run python3 scripts/export_stix.py)")
        return 1 if stale else 0
    for p, t in pairs:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t, encoding="utf-8")
        print(f"wrote {p.relative_to(ROOT)}")
    kinds: dict[str, int] = {}
    for o in bundle["objects"]:
        kinds[o["type"]] = kinds.get(o["type"], 0) + 1
    print("stix objects:", ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())), f"| misp attributes: {len(misp['Event']['Attribute'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
