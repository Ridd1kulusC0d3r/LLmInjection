#!/usr/bin/env python3
"""Integrations: how to consume LLMInjection elsewhere and where to pivot each indicator.

Reads data/intel-integrations.json (tool catalog and consuming platforms) and the IOC files in detections/iocs/,
and returns, for every indicator, its pivot links to third-party lookup services (VirusTotal, FOFA, Censys, urlscan,
abuse.ch ...). Values are defanged for display and refanged only inside a pivot link; the indicator itself is never
fetched. Used by build_site.py (integrations.json for the Explorer) and build_static_pages.py (static page).

    python scripts/build_integrations.py --json out.json      # write the Explorer payload
    python scripts/build_integrations.py --check              # validate the catalog
"""

from __future__ import annotations

import argparse
import base64
import json
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cti_model  # noqa: E402
import ioc_lifecycle  # noqa: E402
from common import ROOT, load_data  # noqa: E402

TYPES = ("sha256", "sha1", "md5", "ipv4", "ipv6", "domain", "url")
MODES = {"pivot", "feed", "manual"}
STATUS = {"verified-in-docs", "known-pattern"}
TYPE_ORDER = {"sha256": 0, "sha1": 1, "md5": 2, "domain": 3, "url": 4, "ipv4": 5, "ipv6": 6}


def refang(v: str) -> str:
    return v.replace("[.]", ".").replace("hxxp", "http").replace("[:]", ":")


def pivot_url(spec, value: str) -> str:
    """spec is a URL template with {v}, or {"url": ".. {q64} ..", "query": ".. {v} .."} for base64-encoded queries.
    site/integrations.js mirrors this function. A wildcard domain (*.example.com) pivots on its base domain."""
    value = value[2:] if value.startswith("*.") else value
    if isinstance(spec, dict):
        q = spec["query"].replace("{v}", value)
        return spec["url"].replace("{q64}", urllib.parse.quote(base64.b64encode(q.encode()).decode(), safe=""))
    return spec.replace("{v}", urllib.parse.quote(value, safe=":/"))


def check(cat: dict) -> list[str]:
    errs, seen = [], set()
    for t in cat["tools"]:
        tid = t.get("id", "?")
        if tid in seen:
            errs.append(f"{tid}: duplicate id")
        seen.add(tid)
        for k in ("name", "category", "url", "access", "auth", "mode", "pivots", "link_status", "use_en", "use_pt"):
            if k not in t:
                errs.append(f"{tid}: missing {k}")
        if not set(t.get("mode", [])) <= MODES:
            errs.append(f"{tid}: bad mode {t.get('mode')}")
        if t.get("link_status") not in STATUS:
            errs.append(f"{tid}: bad link_status {t.get('link_status')}")
        if not str(t.get("url", "")).startswith("https://"):
            errs.append(f"{tid}: url must be https")
        for ty, spec in t.get("pivots", {}).items():
            if ty not in TYPES:
                errs.append(f"{tid}: unknown indicator type {ty}")
            tpl = spec["url"] if isinstance(spec, dict) else spec
            if not tpl.startswith("https://") or ("{v}" not in tpl and "{q64}" not in tpl):
                errs.append(f"{tid}: bad template for {ty}")
            if isinstance(spec, dict) and "{v}" not in spec.get("query", ""):
                errs.append(f"{tid}: base64 query for {ty} needs {{v}}")
        if "pivot" in t.get("mode", []) and not t.get("pivots"):
            errs.append(f"{tid}: pivot mode without pivots")
    for p in cat["platforms"]:
        for k in ("id", "name", "how_en", "how_pt", "artifacts"):
            if k not in p:
                errs.append(f"platform {p.get('id', '?')}: missing {k}")
    return errs


def build(with_links: bool = False) -> dict:
    cat = load_data("intel-integrations")
    IX = cti_model.Intel()
    as_of = ioc_lifecycle.repo_as_of()
    life = {(r["file"], r["indicator"], r["source_id"]): r for r in ioc_lifecycle.load_all(as_of)}
    tools = cat["tools"]
    iocs = []
    for r in IX.iocs:
        value = refang(r["indicator"])
        if r["type"] not in TYPES:
            continue
        lc = life[(r["file"], r["indicator"], r["source_id"])]
        row = {"indicator": r["indicator"], "type": r["type"], "context": r["context"], "source_id": r["source_id"],
               "family": cti_model.ioc_family(IX, r), "status": lc["status"],
               "first_seen": lc["first_seen"] or None, "last_seen": lc["last_seen"] or None,
               "valid_until": lc["valid_until"] or None, "to_block": lc["status"] == "active"}
        if with_links:
            row["links"] = [{"tool": t["id"], "name": t["name"], "url": pivot_url(t["pivots"][r["type"]], value)}
                            for t in tools if r["type"] in t.get("pivots", {})]
        iocs.append(row)
    iocs.sort(key=lambda x: (TYPE_ORDER.get(x["type"], 9), x["family"], x["indicator"]))
    counts: dict[str, int] = {}
    lifecycle: dict[str, int] = {}
    for x in iocs:
        counts[x["type"]] = counts.get(x["type"], 0) + 1
        lifecycle[x["status"]] = lifecycle.get(x["status"], 0) + 1
    feed = json.loads((ROOT / "exports/misp-feed/manifest.json").read_text(encoding="utf-8"))
    return {"meta": {**cat["meta"], "ioc_as_of": as_of.isoformat(), "counts": counts,
                     "lifecycle": dict(sorted(lifecycle.items())), "lifecycle_rules": "docs/IOC-LIFECYCLE.md",
                     "misp_events": [{"uuid": u, "info": e["info"], "date": e["date"]} for u, e in feed.items()]},
            "tools": tools, "platforms": [{**p, "how_en": p["how_en"].replace("{site}", cat["meta"]["site"]),
                                           "how_pt": p["how_pt"].replace("{site}", cat["meta"]["site"])} for p in cat["platforms"]],
            "iocs": iocs}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json", type=Path)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    errs = check(load_data("intel-integrations"))
    for e in errs:
        print("integrations:", e)
    if errs:
        return 1
    data = build()
    if re.search(r"\d+\.\d+\.\d+\.\d+", json.dumps([x["indicator"] for x in data["iocs"]])):
        print("integrations: an indicator is not defanged for display")
        return 1
    if a.json:
        a.json.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    print(f"integrations OK: {len(data['tools'])} tools, {len(data['platforms'])} platforms, {len(data['iocs'])} indicators "
          f"({', '.join(f'{k} {v}' for k, v in sorted(data['meta']['counts'].items()))})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
