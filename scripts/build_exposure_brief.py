#!/usr/bin/env python3
"""Analytic layer for the Exposure tab: threat tiers, trends, key judgments and defender actions.

The Exposure tab used to be a flat count of offensive AI agent consoles answering on the Internet. This module joins
the passive tracker snapshot with what the repository already knows about each tool, so the page can read like an
intelligence product (BLUF, ranked tiers, trend, "what to do"). Everything is derived from data/, nothing is typed:

- data/exposure/offensive-agency.json and offensive-agency-history.csv: counts per agent, daily history;
- data/tools.json: tier and malicious_use_evidence per tool;
- data/tool-dossiers/<slug>.json: ICD 203 judgments (ranked like the Reports page) and the detections each hunting
  hypothesis names;
- data/relationships.json: campaigns and incidents that use the tool (uses-tool);
- data/hunts.json and data/detections.json: hunt packages (matched to the agent's tool by the hunt's `tools`, or by its
  Diamond for a pack without that field) and rules, only IDs that exist;
- data/sources.json: Admiralty grade of the tracker source.

The output carries numbers and IDs only; the page composes the sentences from i18n templates. No IP address, domain or
query string is written here (the fingerprint queries stay in exposure.json, as before).

    python scripts/build_exposure_brief.py --check          # build in memory and validate (make check)
    python scripts/build_exposure_brief.py --json out.json  # write the file the site loads lazily
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from report_structure import CONF_RANK, confidence, probability  # noqa: E402

TAIL_MAX = 10          # agents below this many active IPs and without confirmed abuse go to the collapsed long tail
TOP_DETECTIONS = 3     # defender actions built from the detections most cited by exposed agents' dossiers


def _load(rel: str):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def _history() -> dict[str, dict[str, dict[str, int]]]:
    by: dict[str, dict[str, dict[str, int]]] = defaultdict(dict)
    with (ROOT / "data" / "exposure" / "offensive-agency-history.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            by[r["day"]][r["agent"]] = {k: int(r[k]) for k in ("active", "confirmed", "new", "all_time")}
    return dict(sorted(by.items()))


def _day_on_or_before(days: list[str], target: date) -> str | None:
    ok = [d for d in days if date.fromisoformat(d) <= target]
    return ok[-1] if ok else None


def _delta(hist: dict, ref: str, back: int, field: str = "active", agents: list[str] | None = None) -> dict | None:
    """Change of the per-agent sum between ref and the last day on or before ref-back, on agents present both days."""
    days = list(hist)
    base = _day_on_or_before(days, date.fromisoformat(ref) - timedelta(days=back))
    if base is None:
        base = days[0] if days and days[0] < ref else None
    if base is not None and agents:  # an agent added to the tracker later starts from its first day inside the window
        base = next((d for d in days if base <= d < ref and all(a in hist[d] for a in agents)), None)
    if base is None or ref not in hist:
        return None
    keys = [a for a in (agents or hist[ref]) if a in hist[ref] and a in hist[base]]
    if not keys:
        return None
    now, then = sum(hist[ref][a][field] for a in keys), sum(hist[base][a][field] for a in keys)
    return {"from": base, "days": (date.fromisoformat(ref) - date.fromisoformat(base)).days, "then": then, "now": now,
            "pct": round(100 * (now - then) / then, 1) if then else None, "agents": len(keys)}


def _top_judgment(dossier: dict) -> dict | None:
    cards = []
    for n, j in enumerate(dossier.get("judgments") or []):
        p = probability(j.get("probability", ""))
        cards.append({"text": j.get("statement", ""), "probability": {k: p[k] for k in ("key", "band", "label", "index")} if p else None,
                      "confidence": confidence(j.get("confidence", "")) or None, "order": n})
    if not cards:
        return None
    cards.sort(key=lambda c: (-(c["probability"]["index"] if c["probability"] else -1), -CONF_RANK.get(c["confidence"], 0), c["order"]))
    top = cards[0]
    if top["probability"]:
        top["probability"].pop("index")
    return {"text": top["text"], "lang": "pt", "probability": top["probability"], "confidence": top["confidence"], "of": len(cards)}


def build() -> dict:
    snap = _load("data/exposure/offensive-agency.json")
    hist = _history()
    tools = {t["id"]: t for t in _load("data/tools.json")}
    det_names = {d["id"]: d["name"] for d in _load("data/detections.json")}
    hunts = _load("data/hunts.json")["hunts"]
    rels = _load("data/relationships.json")
    src = next((s for s in _load("data/sources.json") if s["id"] == snap["meta"]["source_id"]), None)
    ref = snap["meta"]["ref_day"]
    if ref not in hist:  # the snapshot and the history are written together; fall back to the last history day
        ref = list(hist)[-1]

    cases: dict[str, dict[str, set]] = defaultdict(lambda: {"campaigns": set(), "incidents": set()})
    for e in rels:
        if e.get("relationship") == "uses-tool":
            kind = "campaigns" if e["source"].startswith("CAMPAIGN-") else "incidents" if e["source"].startswith("INCIDENT-") else None
            if kind:
                cases[e["target"]][kind].add(e["source"])

    active_total = snap["totals"]["active_ips"] or 1
    pair_total = sum(a["active"] for a in snap["agents"]) or 1
    agents, det_cover = {}, defaultdict(lambda: {"agents": set(), "ips": 0})
    for a in snap["agents"]:
        slug, tool = a["slug"], tools.get(a.get("tool_id") or "", {})
        dpath = ROOT / "data" / "tool-dossiers" / f"{slug}.json"
        dossier = json.loads(dpath.read_text(encoding="utf-8")) if dpath.exists() else {}
        dm = (dossier.get("meta") or {}).get("diamond_id")
        dets = sorted({d for h in dossier.get("hunting") or [] for d in h.get("existing_detections") or [] if d in det_names})
        tid = a.get("tool_id")
        # direct link first (hunt `tools`); a pack without one still reaches the tool through its Diamond
        hs = [{"id": h["id"], "title": h["title"], "pir": h.get("pir"), "status": h.get("status")} for h in hunts
              if (tid in h["tools"] if "tools" in h else bool(dm and dm in h.get("diamonds", []))) and tid]
        for d in dets:
            if a["active"]:
                det_cover[d]["agents"].add(slug)
                det_cover[d]["ips"] += a["active"]
        c = cases.get(a.get("tool_id") or "", {"campaigns": set(), "incidents": set()})
        agents[slug] = {
            "name": a["name"], "tool_id": a.get("tool_id"), "tier": tool.get("tier"), "evidence": tool.get("malicious_use_evidence"),
            "active": a["active"], "confirmed": a["confirmed"], "new": a["new"], "all_time": a["all_time"],
            "share": round(100 * a["active"] / active_total, 1),
            "d7": _delta(hist, ref, 7, agents=[slug]), "d28": _delta(hist, ref, 28, agents=[slug]), "d30": _delta(hist, ref, 30, agents=[slug]),
            "s28": [hist[d].get(slug, {}).get("active") for d in list(hist)[-28:]],
            "campaigns": len(c["campaigns"]), "incidents": len(c["incidents"]),
            "kj": _top_judgment(dossier), "detections": dets, "hunts": hs, "dossier": dpath.exists(),
        }

    def group(s: str) -> str:
        x = agents[s]
        if x["evidence"] == "confirmed":
            return "confirmed"
        return "documented" if x["active"] >= TAIL_MAX else "tail"
    groups = {k: [] for k in ("confirmed", "documented", "tail")}
    for s in sorted(agents, key=lambda s: (-agents[s]["active"], agents[s]["name"].lower())):
        groups[group(s)].append(s)

    days = list(hist)
    first_panel = sorted(hist[days[0]])
    lead = groups["confirmed"][0] if groups["confirmed"] else max(agents, key=lambda s: agents[s]["active"])
    trend = {"days": days, "total": [sum(v["active"] for v in hist[d].values()) for d in days],
             "panel": [sum(hist[d][a]["active"] for a in first_panel if a in hist[d]) for d in days],
             "lead": [hist[d].get(lead, {}).get("active") for d in days], "tracked": [len(hist[d]) for d in days],
             "panel_agents": len(first_panel), "lead_slug": lead}

    conf_pairs = sum(agents[s]["active"] for s in groups["confirmed"])
    lat = snap["latam"]
    top_det = sorted(det_cover.items(), key=lambda kv: (-kv[1]["ips"], -len(kv[1]["agents"]), kv[0]))[:TOP_DETECTIONS]
    actions = [{"kind": "detect", "id": d, "name": det_names[d], "agents": len(v["agents"]), "ips": v["ips"],
                "hunts": [h["id"] for h in hunts if d in h.get("detections", [])]} for d, v in top_det]
    if snap["totals"].get("ips_with_c2"):
        actions.append({"kind": "c2", "ips": snap["totals"]["ips_with_c2"], "top": snap["c2_same_ip"][:3]})
    if snap["totals"].get("cdn_front_ips_in_hosts"):
        actions.append({"kind": "cdn", "ips": snap["totals"]["cdn_front_ips_in_hosts"]})

    return {
        "meta": {"ref_day": ref, "active_since": snap["meta"]["active_since"], "tail_max": TAIL_MAX,
                 "source": {k: src.get(k) for k in ("id", "publisher", "grade", "reliability", "credibility", "last_verified")} if src else None,
                 "history": {"first": days[0], "last": days[-1], "points": len(days), "tracked_first": len(hist[days[0]]), "tracked_last": len(hist[days[-1]])}},
        "kpi": {"active": _delta(hist, ref, 7), "new": _delta(hist, ref, 7, "new")},
        "bluf": {"lead": lead, "lead_name": agents[lead]["name"], "lead_share": agents[lead]["share"], "lead_d7": agents[lead]["d7"],
                 "agents": len(agents), "agents_active": sum(1 for x in agents.values() if x["active"]),
                 "confirmed_agents": len(groups["confirmed"]), "confirmed_pairs": conf_pairs, "pairs": pair_total,
                 "confirmed_pct": round(100 * conf_pairs / pair_total, 1), "c2": snap["totals"].get("ips_with_c2", 0),
                 "latam": lat.get("total", 0), "br": dict(lat.get("countries", [])).get("BR", 0),
                 "d7": _delta(hist, ref, 7), "panel": _delta(hist, ref, 400, agents=first_panel)},
        "groups": [{"key": k, "agents": v} for k, v in groups.items()],
        "agents": agents, "trend": trend, "actions": actions,
    }


def check(b: dict) -> list[str]:
    errs = []
    snap = _load("data/exposure/offensive-agency.json")
    slugs = [a["slug"] for a in snap["agents"]]
    grouped = [s for g in b["groups"] for s in g["agents"]]
    if sorted(grouped) != sorted(slugs) or len(grouped) != len(set(grouped)):
        errs.append("groups must partition the tracker's agents exactly once")
    dets = {d["id"] for d in _load("data/detections.json")}
    hunts = {h["id"] for h in _load("data/hunts.json")["hunts"]}
    for s, a in b["agents"].items():
        errs += [f"{s}: unknown detection {d}" for d in a["detections"] if d not in dets]
        errs += [f"{s}: unknown hunt {h['id']}" for h in a["hunts"] if h["id"] not in hunts]
        if a["kj"] and a["kj"]["probability"] and a["kj"]["probability"]["key"] not in {
                "almost-no-chance", "very-unlikely", "unlikely", "even-chance", "likely", "very-likely", "almost-certain"}:
            errs.append(f"{s}: bad ICD key")
    for x in b["actions"]:
        if x["kind"] == "detect":
            errs += [f"action: unknown detection {x['id']}"] if x["id"] not in dets else []
            errs += [f"action: unknown hunt {h}" for h in x["hunts"] if h not in hunts]
    t = b["trend"]
    if not (len(t["days"]) == len(t["total"]) == len(t["panel"]) == len(t["lead"]) == len(t["tracked"])):
        errs.append("trend series lengths differ")
    if b["meta"]["source"] is None:
        errs.append("tracker source missing from sources.json")
    # nothing indicator-like may leak into this file: it carries counts and IDs only
    blob = json.dumps(b, ensure_ascii=False)
    import re  # noqa: PLC0415
    if re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", blob):
        errs.append("an IPv4-looking string is in the brief")
    if any(k in blob for k in ("favicon.data", "cert.fingerprint", "app.device")):
        errs.append("a fingerprint query is in the brief")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--json", type=Path)
    a = ap.parse_args()
    b = build()
    errs = check(b)
    for e in errs:
        print("exposure-brief:", e, file=sys.stderr)
    if errs:
        return 1
    if a.json:
        a.json.write_text(json.dumps(b, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    if a.check:
        print(f"exposure brief ok: {len(b['agents'])} agents, groups "
              + ", ".join(f"{g['key']}={len(g['agents'])}" for g in b["groups"]) + f", {len(b['actions'])} actions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
