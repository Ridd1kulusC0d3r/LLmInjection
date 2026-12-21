#!/usr/bin/env python3
"""Validate a STIX 2.1 bundle: the stix2 library when it is installed, a structural validator always (stdlib only).

CI does not install stix2, so the structural checks are the contract; the library is a second opinion that runs
when present (`pip install stix2`). Structural checks:

  * the bundle and every object have a `type--UUID` id whose prefix is the type, and ids are unique;
  * spec_version 2.1, RFC 3339 timestamps with milliseconds and modified >= created;
  * the properties the spec requires for each core type (indicator, relationship, incident, report, note ...);
  * STIX patterns are well formed and refanged (no "[.]"), valid_until is after valid_from;
  * property names are lowercase snake case, custom objects start with x- and declare a new-sdo extension;
  * every *_ref and *_refs points at an object in the bundle (or a built-in TLP marking).

    python3 scripts/stix_validate.py exports/stix/llminjection-agentic-cti.json
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:  # optional second opinion
    import stix2  # type: ignore

    ENGINE = "structural + stix2 " + getattr(stix2, "__version__", "")
except ImportError:  # CI
    stix2 = None
    ENGINE = "structural (stix2 not installed)"

ID = re.compile(r"^([a-z][a-z0-9-]+)--[0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$")
TS = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d{1,6})?Z$")
PROP = re.compile(r"^[a-z0-9_]{3,250}$")
REL_TYPE = re.compile(r"^[a-z0-9-]+$")
PATTERN = re.compile(r"^\[[a-z0-9-]+:[A-Za-z0-9_.'\-]+ = '[^']+'\]$")
TLP_BUILTIN = {
    "marking-definition--613f2e26-407d-48c7-9eca-b8e91df99dc9",  # TLP:WHITE / CLEAR
    "marking-definition--34098fce-860f-48ae-8e50-ebd3cc5e41da",  # GREEN
    "marking-definition--f88d31f6-486f-44da-b317-01333bde0b82",  # AMBER
    "marking-definition--5e57c739-391a-4eb3-b6be-7d15ca92d5ed",  # RED
}
REQUIRED = {
    "indicator": ["pattern", "pattern_type", "valid_from"],
    "relationship": ["relationship_type", "source_ref", "target_ref"],
    "incident": ["name"], "campaign": ["name"], "threat-actor": ["name"], "intrusion-set": ["name"], "tool": ["name"],
    "vulnerability": ["name"], "attack-pattern": ["name"], "course-of-action": ["name"], "malware": ["name", "is_family"],
    "identity": ["name"], "note": ["content", "object_refs"], "report": ["name", "published", "object_refs"],
    "extension-definition": ["name", "schema", "version", "extension_types", "created_by_ref"],
}
COMMON = {"type", "spec_version", "id", "created", "modified", "created_by_ref", "revoked", "labels", "confidence", "lang",
          "external_references", "object_marking_refs", "granular_markings", "extensions"}


def structural(bundle: dict) -> list[str]:
    err: list[str] = []
    if bundle.get("type") != "bundle" or not ID.match(bundle.get("id", "")) or not bundle["id"].startswith("bundle--"):
        return ["bundle: type must be bundle with a bundle--UUID id"]
    objs = bundle.get("objects") or []
    ids = [o.get("id", "") for o in objs]
    known = set(ids) | TLP_BUILTIN
    dup = {i for i in ids if ids.count(i) > 1} if len(ids) != len(set(ids)) else set()
    err += [f"{i}: duplicate id" for i in sorted(dup)]
    ext_ids = {o["id"] for o in objs if o.get("type") == "extension-definition"}
    for o in objs:
        oid, t = o.get("id", "?"), o.get("type", "")
        m = ID.match(oid)
        if not m or m.group(1) != t:
            err.append(f"{oid}: id must be '{t}--<uuid>'")
        if o.get("spec_version") != "2.1":
            err.append(f"{oid}: spec_version must be 2.1")
        for k in ("created", "modified"):
            if not TS.match(str(o.get(k, ""))):
                err.append(f"{oid}: {k} is not a STIX timestamp")
        if str(o.get("modified", "")) < str(o.get("created", "")):
            err.append(f"{oid}: modified before created")
        for k in REQUIRED.get(t, []):
            if o.get(k) in (None, "", []):
                err.append(f"{oid}: missing required {k}")
        for k in o:
            if k not in COMMON and not PROP.match(k):
                err.append(f"{oid}: property name {k!r} is not lowercase snake case")
        if t.startswith("x-"):
            exts = o.get("extensions") or {}
            if not any(e in ext_ids and v.get("extension_type") == "new-sdo" for e, v in exts.items()):
                err.append(f"{oid}: custom object without a new-sdo extension-definition")
        for k, v in o.items():
            refs = v if k.endswith("_refs") and isinstance(v, list) else [v] if k.endswith("_ref") else []
            for r in refs:
                if r not in known:
                    err.append(f"{oid}: {k} -> {r} not in bundle")
        if t == "relationship" and not REL_TYPE.match(str(o.get("relationship_type", ""))):
            err.append(f"{oid}: relationship_type must be lowercase with hyphens")
        if t == "indicator":
            if o.get("pattern_type") == "stix":
                p = str(o.get("pattern", ""))
                if not PATTERN.match(p):
                    err.append(f"{oid}: malformed STIX pattern {p!r}")
                if "[.]" in p or "hxxp" in p:
                    err.append(f"{oid}: pattern is defanged")
            if o.get("valid_until") and str(o["valid_until"]) <= str(o.get("valid_from", "")):
                err.append(f"{oid}: valid_until must be after valid_from")
            if "confidence" in o and not (isinstance(o["confidence"], int) and 0 <= o["confidence"] <= 100):
                err.append(f"{oid}: confidence must be an integer 0-100")
    return err


def library(bundle: dict) -> list[str]:
    if stix2 is None:
        return []
    try:
        stix2.parse(json.dumps(bundle), allow_custom=True, version="2.1")
    except Exception as e:  # noqa: BLE001 (report whatever the library rejects)
        return [f"stix2: {type(e).__name__}: {str(e)[:300]}"]
    return []


def validate(bundle: dict) -> list[str]:
    return structural(bundle) + library(bundle)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    errs = validate(json.loads(Path(argv[1]).read_text(encoding="utf-8")))
    for e in errs[:50]:
        print("ERROR", e)
    print(f"{argv[1]}: {len(errs)} errors ({ENGINE})")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
