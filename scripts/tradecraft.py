#!/usr/bin/env python3
"""Tradecraft fields: evidence status vs analytic confidence, AI-role evidence, two-dimension Admiralty grading and
actor attribution, all derived by documented rules from data already in the repository (stdlib only).

Rules are written out in docs/TRADECRAFT.md. Nothing here reads the web or adds facts: every value is computed from
fields the records already carry (legacy confidence, incident status and kind, source role and grade, case-lane
evidence fields, actor nexus and summary text).

What the script does:

* records (actors, campaigns, incidents, relationships) that still carry the legacy single `confidence`
  (confirmed/high/medium/low/unverified) and no `evidence_status` are split into `evidence_status` and an ICD 203
  `confidence` (high/moderate/low). A record whose sources come from one publisher cannot stay `high` unless it has a
  `confidence_basis`; the only basis written by rule is a first-party disclosure by the affected party.
  Records already split are left as the analyst wrote them;
* campaigns and incidents get `ai_role_basis` and `ai_role_evidence` (the source ids that back the AI role);
  the basis is recomputed from data/case-lanes.json on every run, the evidence list is only filled when missing;
* actors get `nexus_country`, `nexus_type`, `attribution_basis` and `attribution_confidence` when missing;
* every source gets `reliability` (A-F) and `credibility` (1-6), always recomputed from the rules (`grade` is kept);
* case-lane entries mirror the confidence of the record they point at;
* vulnerabilities and the 2026 landscape (data/threat-landscape-2026.json) move from the legacy scale to ICD 203 with
  the same LEGACY_CONFIDENCE mapping. A vulnerability resting on one publisher stays `high` only when one of its sources
  is the vendor's or maintainer's own advisory (rule-written `confidence_basis`); landscape items cite one publisher
  for that publisher's own figure, so they take the mapping alone. Neither gets `evidence_status`.

    python3 scripts/tradecraft.py           # apply the rules and write data/*.json
    python3 scripts/tradecraft.py --check   # exit 1 if applying the rules would change anything
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import DATA, write_json  # noqa: E402

EVIDENCE_STATUS = ("observed", "demonstrated", "reported", "claimed", "assessed", "disputed")
CONFIDENCE = ("high", "moderate", "low")  # ICD 203
LEGACY_CONFIDENCE = {"confirmed": "high", "high": "high", "medium": "moderate", "low": "low", "unverified": "low"}
AI_ROLE_BASIS = ("runtime-observed", "source-stated", "not-shown", "label-only")
NEXUS_TYPES = ("state-sponsored", "state-aligned", "state-benefiting", "criminal", "hacktivist", "unattributed", "other")
RELIABILITY = ("A", "B", "C", "D", "E", "F")
CREDIBILITY = (1, 2, 3, 4, 5, 6)

# ---------------------------------------------------------------- Admiralty (source reliability A-F)
# A  system of record or first-party disclosure: the source is the authority for what it publishes
# B  established primary research, government and academic reporting (usually reliable)
# C  secondary, commercial-interest or measurement-only reporting (fairly reliable)
# D  self-published, community or aggregator material (not usually reliable)
# F  role not classified: reliability cannot be judged
RELIABILITY_BY_ROLE = {
    **dict.fromkeys(("canonical-framework", "canonical-framework-release", "canonical-taxonomy", "taxonomy-reference",
                     "vulnerability-database", "vulnerability-catalog", "vulnerability-scoring", "package-registry",
                     "container-registry", "source-code", "maintainer-fix", "security-advisory", "incident-disclosure",
                     "victim-incident-report", "runtime-control-standard", "secure-ai-framework", "control-framework",
                     "cti-interchange-standard", "supply-chain-provenance-standard", "testing-standard",
                     "secure-development-guidance", "artifact-signing", "supply-chain-transparency"), "A"),
    **dict.fromkeys(("threat-report", "threat-research", "vulnerability-research", "research-report", "research-paper",
                     "research-paper-code", "research-benchmark", "government-advisory", "government-statement",
                     "incident-report", "vendor-investigation", "defensive-research", "supply-chain-report",
                     "security-evaluation", "protocol-security", "malicious-package-feed", "actor-profile",
                     "threat-landscape", "detection-content", "detection-guidance", "agentic-threat-modeling",
                     "code-analysis"), "B"),
    **dict.fromkeys(("journalism", "news", "secondary-analysis", "vendor-blog", "vendor-research", "vendor-demo",
                     "vendor-documentation", "vendor-open-source-tooling", "defensive-tooling", "exposure-tracker",
                     "research-note"), "C"),
    **dict.fromkeys(("aggregator", "project-repository", "community-detection-rules", "community-taxonomy",
                     "community-scanner", "curated-defence-catalog", "threat-modeling-library"), "D"),
}

# ---------------------------------------------------------------- Admiralty (information credibility 1-6)
# 1  confirmed by other sources: every record that cites it also cites another publisher (computed, see below)
# 2  probably true: first-hand reporting by the party that observed, disclosed or published it
# 3  possibly true: relayed, secondary or measurement-only reporting
# 4  doubtful: vendor demonstrations and marketing material
# 6  cannot be judged: compilations of third-party claims, unclassified roles
CREDIBILITY_BY_ROLE = {
    **{role: 2 for role, letter in RELIABILITY_BY_ROLE.items() if letter in ("A", "B")},
    **{role: 3 for role, letter in RELIABILITY_BY_ROLE.items() if letter in ("C", "D")},
    "vendor-demo": 4,
    "aggregator": 6,
}

# Roles whose reporting is only relayed: a record resting on them alone is "reported", not "observed".
SECONDARY_ROLES = {"journalism", "news", "secondary-analysis", "aggregator", "canonical-framework-release"}
# A single source from one of these roles is the affected party's own disclosure: the one rule-written confidence_basis.
FIRST_PARTY_ROLES = {"incident-disclosure", "victim-incident-report", "maintainer-fix"}
# For a vulnerability the affected party is the vendor or maintainer, whose own advisory is first-party.
ADVISORY_ROLES = FIRST_PARTY_ROLES | {"security-advisory"}
# Sections of the landscape whose items carry a confidence.
LANDSCAPE_SECTIONS = ("key_metrics", "domains", "notable_cases", "research_queue")
# Relationship types that are the repository's own analytic mappings, not reported events.
MAPPING_RELATIONSHIPS = {"detects", "mitigated-by", "validates", "supported-by", "derived-from"}

ISO_3166_ALPHA2 = set("""
AD AE AF AG AI AL AM AO AQ AR AS AT AU AW AX AZ BA BB BD BE BF BG BH BI BJ BL BM BN BO BQ BR BS BT BV BW BY BZ CA CC
CD CF CG CH CI CK CL CM CN CO CR CU CV CW CX CY CZ DE DJ DK DM DO DZ EC EE EG EH ER ES ET FI FJ FK FM FO FR GA GB GD
GE GF GG GH GI GL GM GN GP GQ GR GS GT GU GW GY HK HM HN HR HT HU ID IE IL IM IN IO IQ IR IS IT JE JM JO JP KE KG KH
KI KM KN KP KR KW KY KZ LA LB LC LI LK LR LS LT LU LV LY MA MC MD ME MF MG MH MK ML MM MN MO MP MQ MR MS MT MU MV MW
MX MY MZ NA NC NE NF NG NI NL NO NP NR NU NZ OM PA PE PF PG PH PK PL PM PN PR PS PT PW PY QA RE RO RS RU RW SA SB SC
SD SE SG SH SI SJ SK SL SM SN SO SR SS ST SV SX SY SZ TC TD TF TG TH TJ TK TL TM TN TO TR TT TV TW TZ UA UG UM US UY
UZ VA VC VE VG VI VN VU WF WS YE YT ZA ZM ZW""".split())

# Leading country names in the free-text `nexus` field. Extend when a new nexus appears; unknown text stays null.
COUNTRY_NAMES = {"north korea": "KP", "south korea": "KR", "china": "CN", "russia": "RU", "iran": "IR", "mali": "ML",
                 "cambodia": "KH", "belarus": "BY", "pakistan": "PK", "india": "IN", "vietnam": "VN", "turkey": "TR",
                 "israel": "IL", "united states": "US", "brazil": "BR", "nigeria": "NG", "yemen": "YE"}
UNATTRIBUTED = re.compile(r"^(unattributed|not stated|unknown)", re.I)
CRIMINAL = re.compile(r"financially motivated|cybercrim|\bfraud|ransomware|extortion|initial access broker", re.I)
HACKTIVIST = re.compile(r"hacktivis", re.I)
LOCATION_ONLY = re.compile(r"not a state entity|-speaking operators|app studio|opportunistic|freelance", re.I)
STATE_SPONSORED = re.compile(r"state-sponsored|state-backed|prc-backed|state-supported|nation-state|cyber police|paramilitary", re.I)
HEDGED = re.compile(r"\blikely\b|\bsuspected\b|\bpossibly\b|\bmay\b", re.I)
GOVERNMENT = re.compile(r"\b(CISA|NSA|FBI|CERT|NCSC|government)\b")

LEGACY_ONLY = {"confirmed", "medium", "unverified"}


def publisher_key(name: str) -> str:
    """Publisher strings are compared word-sorted, so 'Trend Micro (TrendAI Research)' equals 'TrendAI Research (Trend Micro)'."""
    return " ".join(sorted(re.findall(r"[a-z0-9]+", (name or "").lower())))


def worse(a: str, b: str) -> str:
    return max(a, b)  # A < B < ... < F


def admiralty(source: dict, corroborated: bool | None) -> tuple[str, int]:
    role = source.get("role", "")
    rel = RELIABILITY_BY_ROLE.get(role, "F")
    if rel != "F":
        rel = worse(rel, source.get("grade", "F"))  # an analyst's lower legacy grade is never raised
    cred = CREDIBILITY_BY_ROLE.get(role, 6)
    if corroborated and cred <= 4:
        cred = 1
    return rel, cred


class Context:
    """Lookups shared by the rules."""

    def __init__(self, d: dict) -> None:
        self.sources = {s["id"]: s for s in d["sources"]}
        self.by_url = {s["url"].rstrip("/"): s for s in d["sources"]}
        self.lanes: dict[str, list[dict]] = {}
        for lane in d["case-lanes"]["lanes"]:
            for entry in lane["cases"]:
                self.lanes.setdefault(entry["id"], []).append(entry)

    def record_sources(self, rec: dict) -> list[dict]:
        """Registry entries behind a record: source_ids, evidence_sources, or actor inline sources matched by URL."""
        if "evidence_sources" in rec:
            ids = rec["evidence_sources"]
        elif "source_ids" in rec:
            ids = rec["source_ids"]
        else:
            return [self.by_url.get(s.get("url", "").rstrip("/"), {"publisher": s.get("publisher", ""), "role": ""})
                    for s in rec.get("sources", [])]
        return [self.sources[i] for i in ids if i in self.sources]

    def publishers(self, rec: dict) -> set[str]:
        if rec.get("type") == "actor":
            return {publisher_key(s.get("publisher", "")) for s in rec.get("sources", [])}
        return {publisher_key(s.get("publisher", "")) for s in self.record_sources(rec)}


def independent_publishers(rec: dict, sources: dict[str, dict]) -> int:
    """Distinct publishers behind a record (used by the validator)."""
    if rec.get("type") == "actor":
        return len({publisher_key(s.get("publisher", "")) for s in rec.get("sources", [])})
    ids = rec.get("evidence_sources", rec.get("source_ids", []))
    return len({publisher_key(sources[i].get("publisher", "")) for i in ids if i in sources})


def is_legacy(rec: dict) -> bool:
    return "evidence_status" not in rec or rec.get("confidence") in LEGACY_ONLY


def evidence_status(rec: dict, kind: str, ctx: Context, demonstrated: set[str]) -> str:
    legacy = rec.get("confidence")
    srcs = ctx.record_sources(rec)
    secondary_only = bool(srcs) and all(s.get("role") in SECONDARY_ROLES for s in srcs)
    if kind == "incidents":
        if rec.get("status") in ("research", "not-confirmed-in-the-wild") or rec.get("kind") == "atlas-exercise":
            return "demonstrated"
        if rec.get("status") == "reported":
            return "reported"
    if kind == "relationships":
        if rec["relationship"] in MAPPING_RELATIONSHIPS:
            return "assessed"
        if rec["source"] in demonstrated:
            return "demonstrated"
    if secondary_only:
        return "reported"
    return "observed" if legacy == "confirmed" else "assessed"


def split_confidence(rec: dict, kind: str, ctx: Context, demonstrated: set[str]) -> dict:
    """Return the new fields for a legacy record: evidence_status, confidence, and confidence_basis when one applies."""
    status = evidence_status(rec, kind, ctx, demonstrated)
    conf = LEGACY_CONFIDENCE.get(rec.get("confidence"), "low")
    out = {"evidence_status": status, "confidence": conf}
    if status in ("reported", "claimed", "disputed") and conf == "high":
        conf = out["confidence"] = "moderate"
    if conf == "high" and len(ctx.publishers(rec)) < 2 and not rec.get("confidence_basis"):
        srcs = ctx.record_sources(rec)
        first = [s for s in srcs if s.get("role") in FIRST_PARTY_ROLES]
        if kind in ("campaigns", "incidents") and first:
            s = first[0]
            out["confidence_basis"] = (f"Single publisher, but {s['id']} is a first-party disclosure by the affected party "
                                       f"(role {s['role']}).")
        else:
            out["confidence"] = "moderate"
    return out


def vulnerability_confidence(rec: dict, ctx: Context) -> dict:
    """ICD 203 confidence for a vulnerability (idempotent: an ICD value maps to itself)."""
    conf = rec.get("confidence") if rec.get("confidence") in CONFIDENCE else LEGACY_CONFIDENCE.get(rec.get("confidence"), "low")
    out = {"confidence": conf}
    if conf == "high" and len(ctx.publishers(rec)) < 2 and not rec.get("confidence_basis"):
        first = [s for s in ctx.record_sources(rec) if s.get("role") in ADVISORY_ROLES]
        if first:
            s = first[0]
            out["confidence_basis"] = (f"Single publisher, but {s['id']} is the vendor's or maintainer's own advisory "
                                       f"(role {s['role']}).")
        else:
            out["confidence"] = "moderate"
    return out


def with_fields(rec: dict, anchor: str, fields: dict) -> dict:
    """Put `fields` at the position of key `anchor` (after it, or in its place when it is one of them); keeps key order."""
    out: dict = {}
    placed = False
    for k, v in rec.items():
        if k in fields and k != anchor:
            continue
        if k == anchor:
            if k not in fields:
                out[k] = v
            out.update(fields)
            placed = True
        else:
            out[k] = v
    if not placed:
        out.update(fields)
    return out


def ai_role_basis(rec_id: str, ctx: Context) -> str:
    entries = ctx.lanes.get(rec_id, [])
    if not entries:
        return "label-only"
    if any(e.get("runtime_ai_confirmed") for e in entries):
        return "runtime-observed"
    if all(e.get("ai_role") == "none-confirmed" for e in entries):
        return "not-shown"
    return "source-stated"


def actor_attribution(actor: dict, ctx: Context) -> dict:
    nexus = actor.get("nexus") or ""
    text = nexus + " " + actor.get("summary", "")
    lead = re.split(r"[(,;]", nexus, maxsplit=1)[0].strip().lower()
    country = None
    if not UNATTRIBUTED.match(lead):
        for name, code in sorted(COUNTRY_NAMES.items(), key=lambda kv: -len(kv[0])):
            if lead.startswith(name):
                country = code
                break
    if country:
        if CRIMINAL.search(nexus):
            kind = "criminal"
        elif HACKTIVIST.search(nexus):
            kind = "hacktivist"
        elif LOCATION_ONLY.search(nexus):
            kind = "other"
        elif STATE_SPONSORED.search(text):
            kind = "state-sponsored"
        else:
            kind = "state-aligned"
    elif HACKTIVIST.search(nexus) and CRIMINAL.search(nexus):
        kind = "other"
    elif HACKTIVIST.search(nexus):
        kind = "hacktivist"
    elif CRIMINAL.search(nexus) or CRIMINAL.search(actor.get("summary", "")):
        kind = "criminal"
    else:
        kind = "unattributed"

    pubs = []
    for s in actor.get("sources", []):
        if s.get("publisher") and s["publisher"] not in pubs:
            pubs.append(s["publisher"])
    who = "; ".join(pubs) or "source"
    origin = "government" if any(GOVERNMENT.search(p) for p in pubs) else "vendor"
    if country is None:
        basis = f"No country nexus stated by {who}"
        if kind != "unattributed":
            basis += f"; {kind} per the reporting"
        conf = "low"
    elif kind == "other":
        basis = f"{origin.capitalize()} reporting ({who}): location or language only, no state sponsorship stated"
        conf = "low"
    else:
        basis = f"{origin.capitalize()} attribution ({who}): country nexus as stated in the report"
        conf = "low" if HEDGED.search(nexus) else "moderate"
        if "high confidence" in nexus.lower() and len(ctx.publishers(actor)) >= 2:
            conf = "high"
    return {"nexus_country": country, "nexus_type": kind, "attribution_basis": basis + ".", "attribution_confidence": conf}


def corroboration(d: dict, ctx: Context) -> dict[str, bool]:
    """Source id -> True when it is cited and every citing record also cites another publisher."""
    state: dict[str, bool] = {}
    records = [*d["campaigns"], *d["incidents"], *d["relationships"]]
    for actor in d["actors"]:
        ids = [ctx.by_url[s["url"].rstrip("/")]["id"] for s in actor.get("sources", []) if s.get("url", "").rstrip("/") in ctx.by_url]
        records.append({"type": "actor", "source_ids": ids, "sources": actor.get("sources", [])})
    for rec in records:
        ids = rec.get("evidence_sources", rec.get("source_ids", []))
        multi = len(ctx.publishers(rec)) >= 2
        for i in ids:
            state[i] = state.get(i, True) and multi
    return state


def apply(d: dict) -> dict:
    """Apply every rule to a dict of datasets (sources, actors, campaigns, incidents, relationships, case-lanes and,
    when present, vulnerabilities and threat-landscape-2026)."""
    d = copy.deepcopy(d)
    ctx = Context(d)
    corr = corroboration(d, ctx)
    sources = []
    for s in d["sources"]:
        rel, cred = admiralty(s, corr.get(s["id"]))
        sources.append(with_fields(s, "grade", {"reliability": rel, "credibility": cred}))
    d["sources"] = sources
    ctx = Context(d)

    for kind in ("campaigns", "incidents"):
        out = []
        for rec in d[kind]:
            if is_legacy(rec):
                rec = with_fields(rec, "confidence", split_confidence(rec, kind, ctx, set()))
            fields = {"ai_role_basis": ai_role_basis(rec["id"], ctx),
                      "ai_role_evidence": rec.get("ai_role_evidence") or list(rec.get("source_ids", []))}
            rec = with_fields(rec, "source_ids", fields)
            out.append(rec)
        d[kind] = out
    demonstrated = {r["id"] for r in d["incidents"] if r.get("evidence_status") == "demonstrated"}

    actors = []
    for a in d["actors"]:
        if is_legacy(a):
            a = with_fields(a, "confidence", split_confidence(a, "actors", ctx, demonstrated))
        if "nexus_country" not in a:
            a = with_fields(a, "nexus", actor_attribution(a, ctx))
        actors.append(a)
    d["actors"] = actors

    d["relationships"] = [with_fields(r, "confidence", split_confidence(r, "relationships", ctx, demonstrated))
                          if is_legacy(r) else r for r in d["relationships"]]

    conf = {r["id"]: r["confidence"] for k in ("campaigns", "incidents") for r in d[k]}
    for lane in d["case-lanes"]["lanes"]:
        for entry in lane["cases"]:
            if entry["id"] in conf:
                entry["confidence"] = conf[entry["id"]]

    if "vulnerabilities" in d:
        d["vulnerabilities"] = [with_fields(v, "confidence", vulnerability_confidence(v, ctx)) for v in d["vulnerabilities"]]
    for section in LANDSCAPE_SECTIONS:
        for item in d.get("threat-landscape-2026", {}).get(section, []):
            if item.get("confidence") in LEGACY_CONFIDENCE:
                item["confidence"] = LEGACY_CONFIDENCE[item["confidence"]]
    return d


NAMES = {"sources": "sources.json", "actors": "actors.json", "campaigns": "campaigns.json", "incidents": "incidents.json",
         "relationships": "relationships.json", "case-lanes": "case-lanes.json", "vulnerabilities": "vulnerabilities.json",
         "threat-landscape-2026": "threat-landscape-2026.json"}


def load_all() -> dict:
    return {k: json.loads((DATA / f).read_text(encoding="utf-8")) for k, f in NAMES.items()}


def dumps(value) -> str:
    return json.dumps(value, indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="exit 1 if applying the rules would change data/")
    args = ap.parse_args()
    before = load_all()
    after = apply(before)
    changed = [k for k in NAMES if dumps(after[k]) != (DATA / NAMES[k]).read_text(encoding="utf-8")]
    if args.check:
        if changed:
            print(f"tradecraft fields are stale in {', '.join(NAMES[k] for k in changed)}: run python3 scripts/tradecraft.py")
            return 1
        print("tradecraft fields OK")
        return 0
    for k in changed:
        write_json(DATA / NAMES[k], after[k])
    print("tradecraft: " + (f"updated {', '.join(NAMES[k] for k in changed)}" if changed else "nothing to change"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
