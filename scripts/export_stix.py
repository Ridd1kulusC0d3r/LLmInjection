#!/usr/bin/env python3
"""Export the whole dataset as ONE STIX 2.1 bundle, plus a MISP event with the same IOCs.

  exports/stix/llminjection-agentic-cti.json   the single STIX 2.1 bundle. It holds:
      * every graph record (scripts/build_graph.py): threat-actor, campaign, incident (core SDO, not a custom
        object), tool, vulnerability, attack-pattern (LLMI techniques), course-of-action and the x-llminjection-*
        objects for models, frameworks, test cases, detections and sources, with every relationship;
      * the CTI layer: one `indicator` per IOC in detections/iocs/ (valid_from = first_seen, valid_until from the
        IOC lifecycle, scripts/ioc_lifecycle.py), Sigma rules as indicators (pattern_type "sigma"), MITRE ATT&CK
        attack patterns from the kill chains, Diamond notes and a report that lists everything.
      dist/llminjection-stix.json (site and API) is the same bundle, written by scripts/build_graph.py.
  exports/misp/llminjection-agentic-cti.json   MISP event (JSON) with the same IOCs; to_ids is true only for
                                              active IOCs, so an expired one is hunted but not blocked

Indicators are defanged everywhere a person reads them (name, description, CSV, site). They are refanged only
inside STIX patterns and MISP values, because a defanged pattern is not valid STIX and cannot be matched.
IDs are deterministic (uuid5 in the graph namespace), so re-running produces the same bundle. They come from natural
keys, never from list positions: the graph's auto "sourced-by" edges are numbered in order (AUTO-SRC-0001...), so
stable_edges() re-keys them by source and target before export. Timestamps come from the records themselves (first and
last seen, Sigma date/modified, the dates of the sources a Diamond cites, the later end of a relationship), not from
the repository as_of, so a new record changes only the objects that reference it (and the dataset report).

    python3 scripts/export_stix.py            # write both files
    python3 scripts/export_stix.py --check    # exit 1 if stale or if the bundle fails validation
"""

from __future__ import annotations

import argparse
import json
import sys
import uuid
from datetime import UTC, date, datetime, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_graph  # noqa: E402
import cti_model  # noqa: E402
import ioc_lifecycle  # noqa: E402
import stix_validate  # noqa: E402
from common import ROOT  # noqa: E402

STIX_OUT = ROOT / "exports/stix/llminjection-agentic-cti.json"
MISP_OUT = ROOT / "exports/misp/llminjection-agentic-cti.json"
NS = uuid.UUID("6f1c3c9e-2b1e-4c55-9a43-4c4c4d494e4a")  # MISP UUIDs (kept stable for feed subscribers)
GNS = build_graph.NAMESPACE  # STIX ids: the graph namespace, so graph records and the CTI layer share one id space
TLP = build_graph.TLP_CLEAR
IDENTITY = build_graph.IDENTITY
REL_CONF = {"A": 85, "B": 70, "C": 50, "D": 30, "E": 15, "F": 10}
PATTERN = {"ipv4": "ipv4-addr:value", "ipv6": "ipv6-addr:value", "domain": "domain-name:value", "url": "url:value",
           "sha256": "file:hashes.'SHA-256'", "sha1": "file:hashes.'SHA-1'", "md5": "file:hashes.MD5"}
MISP_TYPE = {"ipv4": "ip-dst", "ipv6": "ip-dst", "domain": "domain", "url": "url", "sha256": "sha256", "sha1": "sha1", "md5": "md5"}


def sid(kind: str, key: str) -> str:
    return f"{kind}--{uuid.uuid5(GNS, kind + ':' + key)}"


def gid(record_id: str, kind: str) -> str:
    """STIX id the graph gives a record (build_graph.stix_type_for decides the type)."""
    return build_graph.stix_id(build_graph.stix_type_for({"type": kind}), record_id)


def ts(d: date) -> str:
    return datetime.combine(d, time(0, 0), tzinfo=UTC).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def stable_edges(g: dict) -> dict:
    """A copy of the graph whose auto sourced-by edges are keyed by (record, source), not by their position."""
    edges = [{**e, "id": f"AUTO-SRC:{e['source']}>{e['target']}"} if e["id"].startswith("AUTO-SRC-") else e
             for e in g["edges"]]
    return {**g, "edges": edges}


def sigma_dates(text: str) -> tuple[str, str]:
    """(created, modified) from a Sigma rule's date: and modified: fields."""
    found = {}
    for line in text.splitlines():
        k, _, v = line.partition(":")
        if k in ("date", "modified") and v.strip():
            found[k] = build_graph.stix_ts(v.strip().replace("/", "-"))
    created = found.get("date") or build_graph.EPOCH
    return created, max(created, found.get("modified") or created)


def source_dates(IX, ids) -> str:
    """Latest published/last_verified date among the given sources (a Diamond note's timestamp)."""
    out = [build_graph.stix_ts(IX.sources[s].get(k)) for s in ids if s in IX.sources for k in ("published", "last_verified")]
    return max((d for d in out if d), default=build_graph.EPOCH)


def cited_sources(node) -> set[str]:
    out: set[str] = set()
    if isinstance(node, dict):
        for k, v in node.items():
            if k in ("source", "source_id") and isinstance(v, str):
                out.add(v)
            elif k in ("sources", "source_ids", "ioc_sources") and isinstance(v, list):
                out.update(x for x in v if isinstance(x, str))
            else:
                out |= cited_sources(v)
    elif isinstance(node, list):
        for v in node:
            out |= cited_sources(v)
    return out


def refang(v: str) -> str:
    return v.replace("[.]", ".").replace("hxxp", "http").replace("[:]", ":")


def cti_layer(as_of: date, have: dict[str, dict]) -> tuple[list[dict], list[dict]]:
    """Indicators, ATT&CK patterns, Diamond notes and the report, referencing graph objects by their graph ids."""
    IX = cti_model.Intel()
    epoch = build_graph.EPOCH
    base = {"spec_version": "2.1", "created_by_ref": IDENTITY, "object_marking_refs": [TLP]}

    def stamp(created: str, modified: str | None = None) -> dict:
        return {"created": created, "modified": max(created, modified or created)}
    objs: list[dict] = []
    rel_keys = {(o["source_ref"], o["relationship_type"], o["target_ref"]) for o in have.values() if o["type"] == "relationship"}

    def add(o: dict) -> str:
        if o["id"] not in have:
            have[o["id"]] = o
            objs.append(o)
        return o["id"]

    def rel(src: str, kind: str, dst: str) -> None:
        if (src, kind, dst) in rel_keys:
            return
        rel_keys.add((src, kind, dst))
        when = max(have[src]["created"], have[dst]["created"]) if src in have and dst in have else epoch
        add({**base, **stamp(when), "type": "relationship", "id": sid("relationship", f"{src}|{kind}|{dst}"),
             "relationship_type": kind, "source_ref": src, "target_ref": dst})

    def ext(ids: list[str]) -> list[dict]:
        return [{"source_name": IX.sources[s]["publisher"] if s in IX.sources else s, "external_id": s,
                 **({"url": IX.sources[s]["url"]} if IX.sources.get(s, {}).get("url") else {})} for s in ids]

    def attack(tid: str) -> str:
        return add({**base, **stamp(epoch), "type": "attack-pattern", "id": sid("attack-pattern", "mitre:" + tid), "name": tid,
                    "external_references": [{"source_name": "mitre-attack", "external_id": tid,
                                             "url": "https://attack.mitre.org/techniques/" + tid.replace(".", "/") + "/"}]})

    subj: dict[str, str] = {}
    for d in IX.diamonds:
        s = d["subject"]
        subj[s] = gid(s, "tool" if d["kind"] == "tool" else "campaign")
        for a in d["adversary"].get("refs", []):
            aid = gid(a, "actor")
            if d["kind"] == "campaign":
                rel(subj[s], "attributed-to", aid)
            else:
                rel(aid, "uses", subj[s])
        for t in d["capability"].get("tools", []):
            if d["kind"] == "campaign" and t in IX.tools:
                rel(subj[s], "uses", gid(t, "tool"))
        for step in cti_model.killchain(IX, d):
            for tid in step.get("attack", []):
                rel(subj[s], "uses", attack(tid))
        when = source_dates(IX, cited_sources(d))
        add({**base, **stamp(when), "type": "note", "id": sid("note", d["id"]), "abstract": f"Diamond {d['id']}",
             "content": d["bluf"] + "\n\n" + "\n".join(f"- {j['text']} ({j['likelihood']}, confiança {j['confidence']})" for j in d["judgments"]),
             "object_refs": [subj[s]]})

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
    for row in ioc_lifecycle.load_all():
        path = PATTERN.get(row["type"])
        if not path:
            continue
        value = refang(row["indicator"])
        first = date.fromisoformat(row["first_seen"]) if row["first_seen"] else as_of
        src = IX.sources.get(row["source_id"], {})
        last = date.fromisoformat(row["last_seen"]) if row["last_seen"] else first
        ind = {**base, **stamp(ts(first), ts(max(first, last))), "type": "indicator", "id": sid("indicator", row["type"] + ":" + value),
               "name": row["indicator"], "description": row["context"], "indicator_types": ["malicious-activity"],
               "pattern": f"[{path} = '{value}']", "pattern_type": "stix", "pattern_version": "2.1", "valid_from": ts(first),
               "confidence": REL_CONF.get(src.get("reliability", "F"), 10),
               "labels": [f"lifecycle:{row['status']}", "use:retro-hunt", f"dates:{row['dates_basis']}"],
               "external_references": ext([row["source_id"]])}
        if row["valid_until"]:
            ind["valid_until"] = ts(date.fromisoformat(row["valid_until"]))
        iid = add(ind)
        for t in targets(row):
            rel(iid, "indicates", t)
        active = row["status"] == "active"
        attr = {"uuid": str(uuid.uuid5(NS, "misp:" + value)), "type": MISP_TYPE[row["type"]],
                "category": "Network activity" if row["type"] in ("ipv4", "ipv6", "domain", "url") else "Payload delivery",
                "value": value, "to_ids": active,
                "comment": f"{row['context']} | {row['source_id']}" + ("" if active else f" | expired {row['valid_until']}: retro-hunt only"),
                "Tag": [{"name": f"llminjection:lifecycle=\"{row['status']}\""}]}
        if row["first_seen"]:
            attr["first_seen"] = ts(date.fromisoformat(row["first_seen"]))
        if row["last_seen"]:
            attr["last_seen"] = ts(date.fromisoformat(row["last_seen"]))
        misp_attrs.append(attr)

    dm_det: dict[str, list[str]] = {}
    for d in IX.diamonds:
        for det in d["detections"]:
            dm_det.setdefault(det, []).append(subj[d["subject"]])
    for p in sorted((ROOT / "detections/sigma").glob("det-ai-*.yml")):
        det_id = "DET-AI-" + p.name[7:10]
        text = p.read_text(encoding="utf-8")
        created, modified = sigma_dates(text)
        iid = add({**base, **stamp(created, modified), "type": "indicator", "id": sid("indicator", "sigma:" + p.name),
                   "name": f"{det_id} {IX.detections.get(det_id, {}).get('name', '')}".strip(),
                   "indicator_types": ["malicious-activity"], "pattern": text, "pattern_type": "sigma",
                   "valid_from": created, "external_references": [{"source_name": "llminjection", "external_id": det_id}]})
        if det_id in IX.detections:
            rel(iid, "based-on", gid(det_id, "detection"))
        for t in dm_det.get(det_id, []):
            rel(iid, "indicates", t)
    return objs, misp_attrs


def build_bundle(g: dict | None = None, as_of: date | None = None) -> dict:
    as_of = as_of or ioc_lifecycle.repo_as_of()
    base_bundle = build_graph.stix_bundle(stable_edges(g or build_graph.graph()))
    have = {o["id"]: o for o in base_bundle["objects"]}
    objects = list(base_bundle["objects"])
    extra, _ = cti_layer(as_of, have)
    objects += extra
    now = ts(as_of)
    refs = [o["id"] for o in objects if o["type"] not in ("identity", "extension-definition", "marking-definition")]
    objects.append({"type": "report", "spec_version": "2.1", "id": sid("report", "llminjection-dataset"), "created": build_graph.EPOCH,
                    "modified": now, "created_by_ref": IDENTITY, "object_marking_refs": [TLP],
                    "name": f"LLMInjection AI-threat dataset, {as_of.isoformat()}",
                    "description": "Every LLMInjection record, relationship and indicator. TLP:CLEAR. Indicators are for "
                                   "retro-hunting; an indicator past valid_until is expired and must not be blocked.",
                    "report_types": ["threat-report", "campaign", "indicator", "threat-actor", "tool", "vulnerability"],
                    "published": now, "object_refs": refs})
    return {"type": "bundle", "id": f"bundle--{uuid.uuid5(GNS, 'bundle:llminjection')}", "objects": objects}


def build(as_of: date | None = None) -> tuple[dict, dict]:
    as_of = as_of or ioc_lifecycle.repo_as_of()
    bundle = build_bundle(as_of=as_of)
    _, misp_attrs = cti_layer(as_of, {})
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
    bundle, misp = build()
    errs = stix_validate.validate(bundle)
    for e in errs[:30]:
        print("STIX:", e)
    if errs:
        return 1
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
    print("stix objects:", ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())), f"| misp attributes: {len(misp['Event']['Attribute'])}"
          f" | validator: {stix_validate.ENGINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
