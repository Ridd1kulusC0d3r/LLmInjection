#!/usr/bin/env python3
"""Dependency-free validation for LLMInjection structured intelligence."""

from __future__ import annotations

import json
import re
import sys
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import landscape as landscape_rules  # noqa: E402
from maturity import derive_all as derive_maturity  # noqa: E402
from tradecraft import (  # noqa: E402
    AI_ROLE_BASIS,
    CREDIBILITY,
    EVIDENCE_STATUS,
    ISO_3166_ALPHA2,
    NEXUS_TYPES,
    RELIABILITY,
    independent_publishers,
)
from tradecraft import CONFIDENCE as ICD_CONFIDENCE  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
# Every dataset uses ICD 203 (high/moderate/low). Vulnerabilities and the landscape moved off the legacy
# confirmed/high/medium/low/unverified scale in 2026-12 (mapping in docs/TRADECRAFT.md); a legacy value is now an error.
CONFIDENCE = set(ICD_CONFIDENCE)
LEGACY_CONFIDENCE = {"confirmed", "medium", "unverified"}
DETECTION_SEVERITY = {"low", "medium", "high", "critical"}  # N1 and up only; an N0 hypothesis has none
DETECTION_STATUS = {"N0": "specification", "N1": "rule-written", "N2": "tested", "N3": "validated", "N4": "production"}
GRADES = {"A", "B", "C", "D", "E"}
LAB_MODES = {"safe-lab", "detection-simulation"}
MATURITY = {"observed-in-the-wild", "disclosed-vulnerability", "research-demonstrated", "no-linked-evidence"}
ECO_CLASSES = {"framework-data", "incident-data", "detection-content", "curated-list", "assessment-tool",
               "benchmark", "research-technique", "defence-tool", "lab-exercise", "prompt-corpus"}
ECO_SECTIONS = {"knowledge", "catalog", "evaluation", "benchmark", "attack-research", "defence", "agent-security", "lab"}

LIST_DATASETS = {
    "frameworks": "frameworks.json",
    "actors": "actors.json",
    "campaigns": "campaigns.json",
    "incidents": "incidents.json",
    "techniques": "techniques.json",
    "models": "models.json",
    "test-cases": "test-cases.json",
    "controls": "controls.json",
    "detections": "detections.json",
    "sources": "sources.json",
    "vulnerabilities": "vulnerabilities.json",
    "tools": "tools.json",
    "relationships": "relationships.json",
    "ecosystem": "ecosystem.json",
}

def load_json(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)

def valid_date(value: str) -> bool:
    try:
        date.fromisoformat(value)
        return True
    except (TypeError, ValueError):
        return False

def valid_partial_date(value: str) -> bool:
    """A date as precise as the source states it: YYYY-MM-DD, YYYY-MM or YYYY."""
    if not isinstance(value, str):
        return False
    if len(value) == 10:
        return valid_date(value)
    return bool(re.fullmatch(r"\d{4}(-(0[1-9]|1[0-2]))?", value))

def check_https(value: str) -> bool:
    return isinstance(value, str) and value.startswith("https://")

def valid_datetime(value: str | None) -> bool:
    if value is None:
        return True
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return True
    except (TypeError, ValueError):
        return False

def detection_severity_errors(detection: dict) -> list[str]:
    """An N0 detection is an untested hypothesis: a severity would rate something that does not exist yet. From N1 on
    the rule exists and must be rated."""
    level, did = detection.get("maturity_level"), detection.get("id")
    if level == "N0" and "severity" in detection:
        return [f"{did} is N0 (untested hypothesis) and must not carry a severity"]
    if level in DETECTION_STATUS and level != "N0" and detection.get("severity") not in DETECTION_SEVERITY:
        return [f"{did} is {level}: set severity to one of {sorted(DETECTION_SEVERITY)} (the rule now exists, so it can be rated)"]
    return []


def check_tradecraft(datasets: dict, case_lanes: dict | None = None) -> list[str]:
    """Evidence vs confidence (ICD 203), AI-role evidence, Admiralty grading and actor attribution (docs/TRADECRAFT.md)."""
    errors: list[str] = []
    sources = {s.get("id"): s for s in datasets.get("sources", [])}
    lanes: dict[str, list[dict]] = {}
    for lane in (case_lanes or {}).get("lanes", []):
        for entry in lane.get("cases", []):
            lanes.setdefault(entry.get("id"), []).append(entry)

    for i, source in enumerate(datasets.get("sources", [])):
        prefix = f"sources[{i}]"
        if source.get("reliability") not in RELIABILITY:
            errors.append(f"{prefix}: reliability must be A-F (run scripts/tradecraft.py)")
        if source.get("credibility") not in CREDIBILITY or isinstance(source.get("credibility"), bool):
            errors.append(f"{prefix}: credibility must be an integer 1-6 (run scripts/tradecraft.py)")
        if source.get("role") == "aggregator" and source.get("reliability") in ("A", "B", "C"):
            errors.append(f"{prefix}: an aggregator cannot be rated above D")

    for name in ("actors", "campaigns", "incidents", "relationships"):
        for i, record in enumerate(datasets.get(name, [])):
            prefix = f"{name}[{i}]"
            if record.get("evidence_status") not in EVIDENCE_STATUS:
                errors.append(f"{prefix}: evidence_status must be one of {', '.join(EVIDENCE_STATUS)}")
            confidence = record.get("confidence")
            if confidence not in ICD_CONFIDENCE:
                errors.append(f"{prefix}: confidence must be high, moderate or low (ICD 203), not {confidence!r}")
            basis = record.get("confidence_basis")
            if basis is not None and not (isinstance(basis, str) and len(basis.strip()) >= 10):
                errors.append(f"{prefix}: confidence_basis must be a sentence")
            if confidence == "high" and independent_publishers(record, sources) < 2 and not basis:
                errors.append(f"{prefix}: confidence high rests on a single publisher; add a second source or a confidence_basis")

    for name in ("campaigns", "incidents"):
        for i, record in enumerate(datasets.get(name, [])):
            prefix = f"{name}[{i}]"
            basis = record.get("ai_role_basis")
            if basis not in AI_ROLE_BASIS:
                errors.append(f"{prefix}: ai_role_basis must be one of {', '.join(AI_ROLE_BASIS)}")
            evidence = record.get("ai_role_evidence")
            if not isinstance(evidence, list) or not evidence:
                errors.append(f"{prefix}: ai_role_evidence is required (source ids that back the AI role)")
            else:
                for sid in evidence:
                    if sid not in sources:
                        errors.append(f"{prefix}: ai_role_evidence cites unknown source {sid}")
            entries = lanes.get(record.get("id"), [])
            if case_lanes is not None and basis in AI_ROLE_BASIS:
                runtime = any(e.get("runtime_ai_confirmed") for e in entries)
                if entries and basis == "label-only":
                    errors.append(f"{prefix}: reviewed in data/case-lanes.json, so ai_role_basis cannot be label-only")
                if not entries and basis != "label-only":
                    errors.append(f"{prefix}: ai_role_basis {basis} needs a case-lane review; use label-only")
                if basis == "runtime-observed" and not runtime:
                    errors.append(f"{prefix}: runtime-observed needs runtime_ai_confirmed in a case lane")
                if runtime and basis != "runtime-observed":
                    errors.append(f"{prefix}: a case lane confirms runtime AI, so ai_role_basis must be runtime-observed")

    for i, actor in enumerate(datasets.get("actors", [])):
        prefix = f"actors[{i}]"
        for field in ("nexus_country", "nexus_type", "attribution_basis", "attribution_confidence"):
            if field not in actor:
                errors.append(f"{prefix}: missing {field} (run scripts/tradecraft.py)")
        country, kind = actor.get("nexus_country"), actor.get("nexus_type")
        if country is not None and country not in ISO_3166_ALPHA2:
            errors.append(f"{prefix}: nexus_country must be an ISO 3166-1 alpha-2 code or null")
        if kind not in NEXUS_TYPES:
            errors.append(f"{prefix}: nexus_type must be one of {', '.join(NEXUS_TYPES)}")
        if kind in ("state-sponsored", "state-aligned", "state-benefiting") and country is None:
            errors.append(f"{prefix}: a {kind} actor needs a nexus_country")
        if kind == "unattributed" and country is not None:
            errors.append(f"{prefix}: an unattributed actor cannot have a nexus_country")
        if not (isinstance(actor.get("attribution_basis"), str) and len(actor["attribution_basis"].strip()) >= 10):
            errors.append(f"{prefix}: attribution_basis must say who attributes and how")
        aconf = actor.get("attribution_confidence")
        if aconf not in ICD_CONFIDENCE:
            errors.append(f"{prefix}: attribution_confidence must be high, moderate or low")
        elif country is None and aconf != "low":
            errors.append(f"{prefix}: attribution_confidence must be low when nexus_country is null")
        elif aconf == "high" and independent_publishers(actor, sources) < 2:
            errors.append(f"{prefix}: attribution_confidence high needs at least two publishers")
    return errors


def validate():
    errors: list[str] = []
    datasets = {name: load_json(ROOT / "data" / filename) for name, filename in LIST_DATASETS.items()}
    landscape = load_json(ROOT / "data" / "threat-landscape-2026.json")
    manifest = load_json(ROOT / "data" / "dataset-manifest.json")
    contributors = load_json(ROOT / "data" / "contributors.json")
    source_feeds = load_json(ROOT / "data" / "source-feeds.json")
    research_queue = load_json(ROOT / "data" / "research-queue.json")
    seen: set[str] = set()
    index: dict[str, tuple[str, dict]] = {}

    for dataset_name, records in datasets.items():
        if not isinstance(records, list):
            errors.append(f"{dataset_name}: root must be a JSON array")
            continue
        for i, record in enumerate(records):
            prefix = f"{dataset_name}[{i}]"
            if not isinstance(record, dict):
                errors.append(f"{prefix}: record must be an object")
                continue
            record_id = record.get("id")
            if not record_id:
                errors.append(f"{prefix}: missing id")
                continue
            if record_id in seen:
                errors.append(f"{prefix}: duplicate id {record_id}")
            else:
                seen.add(record_id)
                index[record_id] = (dataset_name, record)

    for i, actor in enumerate(datasets["actors"]):
        prefix = f"actors[{i}]"
        if actor.get("type") != "actor":
            errors.append(f"{prefix}: type must be actor")
        if not valid_date(actor.get("last_verified")):
            errors.append(f"{prefix}: invalid last_verified date")
        for sidx, source in enumerate(actor.get("sources", [])):
            sp = f"{prefix}.sources[{sidx}]"
            if source.get("grade") not in GRADES:
                errors.append(f"{sp}: invalid source grade")
            if not check_https(source.get("url")):
                errors.append(f"{sp}: source URL must use https")

    for name in ("campaigns", "incidents"):
        for i, record in enumerate(datasets[name]):
            prefix = f"{name}[{i}]"
            if record.get("type") not in {"campaign", "incident"}:
                errors.append(f"{prefix}: invalid type")
            if not record.get("summary"):
                errors.append(f"{prefix}: missing summary")

    for i, source in enumerate(datasets["sources"]):
        prefix = f"sources[{i}]"
        if source.get("type") != "source":
            errors.append(f"{prefix}: type must be source")
        if source.get("grade") not in GRADES:
            errors.append(f"{prefix}: invalid grade")
        if not check_https(source.get("url")):
            errors.append(f"{prefix}: URL must use https")
        if not valid_date(source.get("last_verified")):
            errors.append(f"{prefix}: invalid last_verified")

    for dataset_name in ("campaigns", "incidents", "controls", "vulnerabilities", "tools"):
        for i, record in enumerate(datasets[dataset_name]):
            for source_id in record.get("source_ids", []):
                if source_id not in index or index[source_id][0] != "sources":
                    errors.append(f"{dataset_name}[{i}]: unknown source_id {source_id}")

    source_index = {s.get("id"): s for s in datasets.get("sources", [])}
    for i, vuln in enumerate(datasets["vulnerabilities"]):
        prefix = f"vulnerabilities[{i}]"
        if vuln.get("type") != "vulnerability":
            errors.append(f"{prefix}: type must be vulnerability")
        if vuln.get("confidence") not in CONFIDENCE:
            errors.append(f"{prefix}: confidence must be high, moderate or low (ICD 203), not {vuln.get('confidence')!r}"
                          + (" (legacy scale: run python3 scripts/tradecraft.py)" if vuln.get("confidence") in LEGACY_CONFIDENCE else ""))
        elif vuln["confidence"] == "high" and independent_publishers(vuln, source_index) < 2 and not vuln.get("confidence_basis"):
            errors.append(f"{prefix}: confidence high rests on a single publisher; add a second source or a confidence_basis")
        if not vuln.get("identifiers"):
            errors.append(f"{prefix}: identifiers must not be empty")
        if not valid_date(vuln.get("published")):
            errors.append(f"{prefix}: invalid published date")
        if not vuln.get("package") or not vuln.get("summary"):
            errors.append(f"{prefix}: package and summary are required")

    for i, control in enumerate(datasets["controls"]):
        if control.get("layer") not in {"guardrail", "hardening", "monitoring"}:
            errors.append(f"controls[{i}]: layer must be guardrail, hardening or monitoring")

    for i, tool in enumerate(datasets["tools"]):
        prefix = f"tools[{i}]"
        if tool.get("type") != "tool" or not str(tool.get("id", "")).startswith("TOOL-"):
            errors.append(f"{prefix}: type must be tool and id must start with TOOL-")
        if not tool.get("summary") or not tool.get("source_ids"):
            errors.append(f"{prefix}: summary and source_ids are required")

    for i, technique in enumerate(datasets["techniques"]):
        prefix = f"techniques[{i}]"
        if technique.get("type") != "technique":
            errors.append(f"{prefix}: type must be technique")
        if not technique.get("summary"):
            errors.append(f"{prefix}: missing summary")
        if not technique.get("mappings"):
            errors.append(f"{prefix}: at least one framework mapping is required")
        for midx, mapping in enumerate(technique.get("external_mappings", [])):
            mp = f"{prefix}.external_mappings[{midx}]"
            if mapping.get("relation") not in {"exact", "related"}:
                errors.append(f"{mp}: relation must be exact or related")
            if not mapping.get("framework") or not mapping.get("id") or not mapping.get("name"):
                errors.append(f"{mp}: framework, id and name are required")
            if not check_https(mapping.get("url")):
                errors.append(f"{mp}: URL must use https")

    for i, test_case in enumerate(datasets["test-cases"]):
        prefix = f"test-cases[{i}]"
        if test_case.get("mode") not in LAB_MODES:
            errors.append(f"{prefix}: invalid mode")
        for field in ("category", "goal", "stimulus", "expected"):
            if not test_case.get(field):
                errors.append(f"{prefix}: missing {field}")
        for field in ("telemetry", "controls", "mappings"):
            if not test_case.get(field):
                errors.append(f"{prefix}: {field} must not be empty")

    for i, detection in enumerate(datasets["detections"]):
        prefix = f"detections[{i}]"
        if detection.get("type") != "detection":
            errors.append(f"{prefix}: type must be detection")
        level = detection.get("maturity_level")
        if level not in DETECTION_STATUS:
            errors.append(f"{prefix}: maturity_level must be one of {sorted(DETECTION_STATUS)} (run scripts/detection_maturity.py)")
        elif detection.get("status") != DETECTION_STATUS[level]:
            errors.append(f"{prefix}: status {detection.get('status')!r} does not match maturity_level {level} ({DETECTION_STATUS[level]})")
        if not detection.get("hypothesis") or not detection.get("telemetry"):
            errors.append(f"{prefix}: hypothesis and telemetry are required")
        errors += [f"{prefix}: {e}" for e in detection_severity_errors(detection)]
        for test_id in detection.get("test_ids", []):
            if test_id not in index or index[test_id][0] != "test-cases":
                errors.append(f"{prefix}: unknown test_id {test_id}")

    for i, model in enumerate(datasets["models"]):
        prefix = f"models[{i}]"
        if not model.get("provider") or not model.get("deployment"):
            errors.append(f"{prefix}: provider and deployment are required")
        if not check_https(model.get("official")):
            errors.append(f"{prefix}: official URL must use https")

    for i, framework in enumerate(datasets["frameworks"]):
        prefix = f"frameworks[{i}]"
        if not check_https(framework.get("url")):
            errors.append(f"{prefix}: URL must use https")
        if not framework.get("category"):
            errors.append(f"{prefix}: missing category")

    for i, rel in enumerate(datasets["relationships"]):
        prefix = f"relationships[{i}]"
        if rel.get("type") != "relationship":
            errors.append(f"{prefix}: type must be relationship")
        for endpoint in ("source", "target"):
            ref = rel.get(endpoint)
            if ref not in index:
                errors.append(f"{prefix}: dangling {endpoint} reference {ref}")
        for source_id in rel.get("evidence_sources", []):
            if source_id not in index or index[source_id][0] != "sources":
                errors.append(f"{prefix}: unknown evidence source {source_id}")

    case_lanes = load_json(ROOT / "data" / "case-lanes.json")
    errors += check_tradecraft(datasets, case_lanes)

    published = {s["id"]: s.get("published") for s in datasets["sources"]}
    for i, source in enumerate(datasets["sources"]):
        if source.get("published") is not None and not valid_partial_date(source["published"]):
            errors.append(f"sources[{i}]: invalid published date")
    for name in ("campaigns", "incidents"):
        for i, record in enumerate(datasets[name]):
            prefix = f"{name}[{i}]"
            reported = record.get("reported")
            if reported is None:
                continue
            if not valid_partial_date(reported):
                errors.append(f"{prefix}: invalid reported date")
                continue
            dates = [published.get(sid) for sid in record.get("source_ids", [])]
            if dates and all(dates) and reported != min(dates):
                errors.append(f"{prefix}: reported {reported} must equal the earliest source publication date {min(dates)}")
            seen = record.get("first_seen") if name == "campaigns" else record.get("date")
            if seen and str(seen)[:4].isdigit() and str(seen)[:4] > reported[:4]:
                errors.append(f"{prefix}: {seen} is later than the primary report ({reported})")
            if "regions" in record and not all(isinstance(r, str) for r in record["regions"]):
                errors.append(f"{prefix}: regions must be strings")

    derived_maturity = derive_maturity()
    for i, technique in enumerate(datasets["techniques"]):
        level = technique.get("maturity")
        if level not in MATURITY:
            errors.append(f"techniques[{i}]: invalid maturity")
        elif level != derived_maturity.get(technique["id"]):
            errors.append(f"techniques[{i}]: maturity {level} does not match the graph-derived {derived_maturity.get(technique['id'])}")

    eco_urls: set[str] = set()
    for i, entry in enumerate(datasets["ecosystem"]):
        prefix = f"ecosystem[{i}]"
        if entry.get("type") != "ecosystem":
            errors.append(f"{prefix}: type must be ecosystem")
        if entry.get("evidence_class") not in ECO_CLASSES:
            errors.append(f"{prefix}: invalid evidence_class")
        if entry.get("section") not in ECO_SECTIONS:
            errors.append(f"{prefix}: invalid section")
        if entry.get("status") not in {"listed", "archived-reported", "active-verified", "archived-verified", "not-found"}:
            errors.append(f"{prefix}: invalid status")
        verification = entry.get("verification", {})
        for stamp in ("checked", "last_commit", "api_checked"):
            if stamp in verification and not valid_date(verification[stamp]):
                errors.append(f"{prefix}: invalid verification.{stamp}")
        if entry.get("priority") not in {"start-here", "standard"}:
            errors.append(f"{prefix}: invalid priority")
        if entry.get("source_grade") not in GRADES:
            errors.append(f"{prefix}: invalid source_grade")
        url = entry.get("url", "")
        if not check_https(url) or not url.startswith("https://github.com/"):
            errors.append(f"{prefix}: url must be an https GitHub URL")
        elif url.lower() in eco_urls:
            errors.append(f"{prefix}: duplicate url {url}")
        eco_urls.add(url.lower())
        if not entry.get("summary") or not entry.get("provenance"):
            errors.append(f"{prefix}: summary and provenance are required")
        if not valid_date(entry.get("added")):
            errors.append(f"{prefix}: invalid added date")
        for tid in entry.get("techniques", []):
            if tid not in index or index[tid][0] != "techniques":
                errors.append(f"{prefix}: unknown technique {tid}")
        # Ecosystem entries are discovery and test-design material. They never support attribution or campaign claims.
        if {"attribution", "campaign"} & set(entry.get("supports", [])):
            errors.append(f"{prefix}: ecosystem entries cannot support attribution or campaign claims")

    feed_ids: set[str] = set()
    if not isinstance(source_feeds, dict) or not isinstance(source_feeds.get("feeds"), list):
        errors.append("source-feeds: root must contain a feeds array")
    else:
        for i, feed in enumerate(source_feeds.get("feeds", [])):
            prefix = f"source-feeds.feeds[{i}]"
            feed_id = feed.get("id")
            if not feed_id or not str(feed_id).startswith("FEED-"):
                errors.append(f"{prefix}: invalid feed id")
            elif feed_id in feed_ids:
                errors.append(f"{prefix}: duplicate feed id {feed_id}")
            else:
                feed_ids.add(feed_id)
            if feed.get("source_grade") not in GRADES:
                errors.append(f"{prefix}: invalid source grade")
            if not check_https(feed.get("url")):
                errors.append(f"{prefix}: URL must use https")
            if feed.get("relevance_mode") not in {"all", "keywords"}:
                errors.append(f"{prefix}: invalid relevance_mode")
            if feed.get("relevance_mode") == "keywords" and not feed.get("keywords"):
                errors.append(f"{prefix}: keyword mode requires keywords")

    if not isinstance(research_queue, dict) or not isinstance(research_queue.get("items"), list):
        errors.append("research-queue: root must contain an items array")
    else:
        queue_ids: set[str] = set()
        valid_statuses = {"candidate", "reviewing", "accepted", "rejected", "duplicate"}
        if not valid_datetime(research_queue.get("meta", {}).get("last_run")):
            errors.append("research-queue.meta.last_run: invalid datetime")
        for i, item in enumerate(research_queue.get("items", [])):
            prefix = f"research-queue.items[{i}]"
            item_id = item.get("id")
            if not item_id or not str(item_id).startswith("RQ-"):
                errors.append(f"{prefix}: invalid id")
            elif item_id in queue_ids:
                errors.append(f"{prefix}: duplicate id {item_id}")
            else:
                queue_ids.add(item_id)
            if item.get("status") not in valid_statuses:
                errors.append(f"{prefix}: invalid status")
            if item.get("source_feed_id") not in feed_ids:
                errors.append(f"{prefix}: unknown source_feed_id {item.get('source_feed_id')}")
            if item.get("source_grade") not in GRADES:
                errors.append(f"{prefix}: invalid source grade")
            if not check_https(item.get("url")):
                errors.append(f"{prefix}: URL must use https")
            if not valid_datetime(item.get("observed_at")):
                errors.append(f"{prefix}: invalid observed_at")
            score = item.get("relevance_score")
            if not isinstance(score, int) or not 0 <= score <= 100:
                errors.append(f"{prefix}: relevance_score must be 0..100")

    snapshots_dir = ROOT / "data" / "snapshots"
    if snapshots_dir.exists():
        for snapshot_path in sorted(snapshots_dir.glob("*.json")):
            snapshot = load_json(snapshot_path)
            if not isinstance(snapshot, dict) or snapshot.get("schema_version") != "1.0":
                errors.append(f"{snapshot_path.name}: invalid snapshot schema")
            if not isinstance(snapshot.get("datasets"), dict):
                errors.append(f"{snapshot_path.name}: datasets must be an object")

    if not isinstance(manifest, dict):
        errors.append("dataset-manifest: root must be an object")
    else:
        if not manifest.get("schema_version"):
            errors.append("dataset-manifest: missing schema_version")
        if not valid_date(manifest.get("snapshot")):
            errors.append("dataset-manifest: invalid snapshot date")
        for filename in manifest.get("datasets", []):
            if not (ROOT / "data" / filename).exists():
                errors.append(f"dataset-manifest: missing dataset {filename}")

    if not isinstance(contributors, list) or not contributors:
        errors.append("contributors: root must be a non-empty array")
    else:
        for i, contributor in enumerate(contributors):
            if not contributor.get("github") or not contributor.get("roles"):
                errors.append(f"contributors[{i}]: github and roles are required")

    if isinstance(landscape, dict):  # metric kind, AI scope, citation status and the computed as_of (QA C-01, C-09)
        errors += landscape_rules.check(landscape, datasets.get("sources", []))
    if not isinstance(landscape, dict):
        errors.append("threat-landscape-2026: root must be a JSON object")
    else:
        meta = landscape.get("meta", {})
        if meta.get("as_of") and not valid_date(meta.get("as_of")):
            errors.append("threat-landscape-2026.meta.as_of: invalid date")
        for i, metric in enumerate(landscape.get("key_metrics", [])):
            prefix = f"threat-landscape-2026.key_metrics[{i}]"
            if metric.get("confidence") not in CONFIDENCE:
                errors.append(f"{prefix}: confidence must be high, moderate or low (ICD 203)")
            source = metric.get("source", {})
            if source.get("grade") not in GRADES or not check_https(source.get("url")):
                errors.append(f"{prefix}: invalid source")
        for section in ("domains", "notable_cases", "research_queue"):
            for i, item in enumerate(landscape.get(section, [])):
                if "confidence" in item and item["confidence"] not in CONFIDENCE:
                    errors.append(f"threat-landscape-2026.{section}[{i}]: confidence must be high, moderate or low (ICD 203)")

    # analytic registers: I&W, key assumptions, collection gaps, victimology, attribution history, feedback form
    import cti_products  # noqa: PLC0415

    errors.extend(f"cti-products: {e}" for e in cti_products.validate_all())

    if errors:
        print("LLMInjection intelligence validation FAILED")
        for error in errors:
            print(f" - {error}")
        return 1

    counts = ", ".join(f"{name}={len(records)}" for name, records in datasets.items())
    landscape_metrics = len(landscape.get("key_metrics", [])) if isinstance(landscape, dict) else 0
    queue_count = len(research_queue.get("items", [])) if isinstance(research_queue, dict) else 0
    feed_count = len(source_feeds.get("feeds", [])) if isinstance(source_feeds, dict) else 0
    print(
        f"LLMInjection intelligence validation OK: {counts}, "
        f"landscape-metrics={landscape_metrics}, feeds={feed_count}, "
        f"research-queue={queue_count}, schema={manifest.get('schema_version', 'unknown')}"
    )
    return 0

if __name__ == "__main__":
    sys.exit(validate())
