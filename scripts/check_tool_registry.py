#!/usr/bin/env python3
"""data/tools.json is the master record of every tool: check it against the dossiers and the exposure tab (stdlib only).

Fails when:
  * a dossier (data/tool-dossiers/<slug>.json) or an exposure agent (data/exposure/offensive-agency.json) has no
    registry record, or its tool_id disagrees with the record that claims it;
  * a registry record points at a dossier or exposure slug that does not exist, or two records claim the same slug;
  * a record breaks the shape in schemas/tool.schema.json (checked in plain Python: CI has no jsonschema);
  * a record cites a source missing from data/sources.json.

    python3 scripts/check_tool_registry.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, load_data  # noqa: E402

KINDS = {"agentic-offensive-framework", "offensive-mcp-harness", "ai-c2-platform", "code-audit-agent", "malware-framework", "other"}
REQUIRED = ["id", "type", "name", "kind", "origin", "summary", "source_ids", "dossier_slug", "exposure_slug"]
ALLOWED = set(REQUIRED) | {"models", "first_seen", "tier", "malicious_use_evidence"}
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*$")
DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")


def shape(t: dict, i: int) -> list[str]:
    p = f"tools[{i}] {t.get('id', '?')}"
    err = [f"{p}: missing {k}" for k in REQUIRED if k not in t]
    err += [f"{p}: unknown field {k}" for k in t if k not in ALLOWED]
    if not str(t.get("id", "")).startswith("TOOL-") or t.get("type") != "tool":
        err.append(f"{p}: id must start with TOOL- and type must be tool")
    if t.get("kind") not in KINDS:
        err.append(f"{p}: kind {t.get('kind')!r}")
    if len(str(t.get("summary", ""))) < 20:
        err.append(f"{p}: summary too short")
    if not t.get("source_ids") or not all(str(s).startswith("SRC-") for s in t["source_ids"]):
        err.append(f"{p}: source_ids must be a non-empty list of SRC- ids")
    for k in ("dossier_slug", "exposure_slug"):
        if t.get(k) is not None and not SLUG.match(str(t[k])):
            err.append(f"{p}: {k} {t[k]!r} is not a slug")
    if "first_seen" in t and not DATE.match(str(t["first_seen"])):
        err.append(f"{p}: first_seen {t['first_seen']!r}")
    if "tier" in t and t["tier"] not in ("A", "B", "C"):
        err.append(f"{p}: tier {t['tier']!r}")
    if "malicious_use_evidence" in t and t["malicious_use_evidence"] not in ("confirmed", "single-source", "not-found"):
        err.append(f"{p}: malicious_use_evidence {t['malicious_use_evidence']!r}")
    return err


def check(tools: list[dict], dossiers: dict[str, dict], agents: dict[str, dict], sources: set[str]) -> list[str]:
    err: list[str] = []
    for i, t in enumerate(tools):
        err += shape(t, i)
    ids = [t.get("id") for t in tools]
    err += [f"duplicate tool id {x}" for x in sorted({x for x in ids if ids.count(x) > 1})]
    for key, have, what in (("dossier_slug", dossiers, "dossier"), ("exposure_slug", agents, "exposure agent")):
        claimed: dict[str, str] = {}
        for t in tools:
            s = t.get(key)
            if s is None:
                continue
            if s in claimed:
                err.append(f"{what} {s} claimed by {claimed[s]} and {t['id']}")
            claimed[s] = t["id"]
            if s not in have:
                err.append(f"{t['id']}: {key} {s} has no {what}")
        for s, rec in have.items():
            if s not in claimed:
                err.append(f"{what} {s} has no registry record in data/tools.json")
            elif rec.get("tool_id") != claimed[s]:
                err.append(f"{what} {s}: tool_id {rec.get('tool_id')!r} but the registry says {claimed[s]}")
    for t in tools:
        err += [f"{t['id']}: source {s} not in data/sources.json" for s in t.get("source_ids", []) if s not in sources]
    return err


def load() -> tuple[list[dict], dict[str, dict], dict[str, dict], set[str]]:
    dossiers = {}
    for p in sorted((DATA / "tool-dossiers").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        dossiers[p.stem] = d["meta"]
    agents = {a["slug"]: a for a in json.loads((DATA / "exposure" / "offensive-agency.json").read_text(encoding="utf-8"))["agents"]}
    return load_data("tools"), dossiers, agents, {s["id"] for s in load_data("sources")}


def main() -> int:
    tools, dossiers, agents, sources = load()
    errs = check(tools, dossiers, agents, sources)
    for e in errs:
        print("ERROR", e)
    linked = sum(1 for t in tools if t.get("dossier_slug"))
    print(f"tool registry: {len(tools)} records, {linked} with a dossier, {len(agents)} exposure agents, {len(errs)} errors")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
