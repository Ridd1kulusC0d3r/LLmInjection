#!/usr/bin/env python3
"""Keep the generated blocks of README.md and docs/ECOSYSTEM.md in sync with the datasets (stdlib only).

Blocks sit between <!-- gen:NAME:start --> and <!-- gen:NAME:end --> markers.

    python scripts/readme_stats.py          # rewrite all blocks
    python scripts/readme_stats.py --check  # exit 1 if any block is stale
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import ROOT, load_data  # noqa: E402

README = ROOT / "README.md"
FILES = [README, *(ROOT / f"README.{name}.md" for name in ("pt-BR", "es", "zh-CN", "ru")), ROOT / "docs" / "ECOSYSTEM.md", ROOT / "docs" / "TRANSLATIONS.md", ROOT / "docs" / "ACTORS-USING-AI.md", ROOT / "docs" / "KNOWLEDGE-STRATEGY.md"]

GROUPS = [
    [("Actors", "actors"), ("Campaigns", "campaigns"), ("Incidents", "incidents"),
     ("Vulnerabilities", "vulnerabilities"), ("Techniques", "techniques"), ("Sources", "sources")],
    [("Test cases", "test-cases"), ("Detections", "detections"), ("Controls", "controls"),
     ("Frameworks", "frameworks"), ("Model families", "models"), ("Relationships", "relationships"),
     ("Ecosystem repos", "ecosystem")],
]


load = load_data


def count(key: str) -> int:
    """Headline counts come from data/stats.json (scripts/build_stats.py), the single source every product reads."""
    counts = load("stats").get("counts", {})
    return counts[key] if key in counts else len(load(key))


def cell(value, limit: int = 0) -> str:
    if isinstance(value, list):
        value = ", ".join(str(v) for v in value)
    text = re.sub(r"\s+", " ", str(value if value is not None else "")).strip().replace("|", "\\|")
    if limit and len(text) > limit:
        text = text[: limit].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return text


def table(headers: list[str], rows: list[list[str]], align_center: bool = False) -> str:
    rule = "|" + (":---:|" if align_center else "---|") * len(headers)
    lines = ["| " + " | ".join(headers) + " |", rule]
    lines += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(lines)


def stats() -> str:
    out = []
    for group in GROUPS:
        out.append(table([label for label, _ in group], [[f"**{count(key)}**" for _, key in group]], True))
    return "\n\n".join(out)


STAT_LABELS = {
    "pt": {"actors": "Atores", "campaigns": "Campanhas", "incidents": "Incidentes", "vulnerabilities": "Vulnerabilidades", "techniques": "Técnicas", "sources": "Fontes",
           "test-cases": "Casos de teste", "detections": "Detecções", "controls": "Controles", "frameworks": "Frameworks", "models": "Famílias de modelos",
           "relationships": "Relações", "ecosystem": "Projetos do ecossistema"},
    "es": {"actors": "Actores", "campaigns": "Campañas", "incidents": "Incidentes", "vulnerabilities": "Vulnerabilidades", "techniques": "Técnicas", "sources": "Fuentes",
           "test-cases": "Casos de prueba", "detections": "Detecciones", "controls": "Controles", "frameworks": "Marcos", "models": "Familias de modelos",
           "relationships": "Relaciones", "ecosystem": "Proyectos del ecosistema"},
    "zh": {"actors": "攻击者", "campaigns": "攻击活动", "incidents": "事件", "vulnerabilities": "漏洞", "techniques": "技术", "sources": "来源",
           "test-cases": "测试用例", "detections": "检测", "controls": "控制措施", "frameworks": "框架", "models": "模型系列",
           "relationships": "关联关系", "ecosystem": "生态系统项目"},
    "ru": {"actors": "Субъекты", "campaigns": "Кампании", "incidents": "Инциденты", "vulnerabilities": "Уязвимости", "techniques": "Техники", "sources": "Источники",
           "test-cases": "Тестовые случаи", "detections": "Обнаружения", "controls": "Меры защиты", "frameworks": "Фреймворки", "models": "Семейства моделей",
           "relationships": "Связи", "ecosystem": "Проекты экосистемы"},
}


def stats_lang(lang: str):
    labels = STAT_LABELS[lang]

    def render() -> str:
        return "\n\n".join(table([labels[key] for _, key in group], [[f"**{count(key)}**" for _, key in group]], True) for group in GROUPS)

    return render


def glossary() -> str:
    """Core terms, read from the Explorer dictionaries so docs and interface cannot disagree."""
    import json

    dicts = {c: json.loads((ROOT / "site" / "i18n" / f"{c}.json").read_text(encoding="utf-8")) for c in ("en", "pt", "es", "zh", "ru")}
    keys = ["type.actor", "type.campaign", "type.incident", "type.vulnerability", "type.technique", "type.test-case", "type.detection", "type.control",
            "type.framework", "type.source", "th.evidence", "th.conf", "th.maturity", "tab.coverage", "tab.timeline", "tab.ecosystem", "tab.graph",
            "conf.confirmed", "conf.high", "conf.medium", "conf.low", "conf.unverified",
            "mat.observed-in-the-wild", "mat.disclosed-vulnerability", "mat.research-demonstrated", "mat.no-linked-evidence"]
    return table(["English", "Português", "Español", "简体中文", "Русский"], [[cell(dicts[c][k]) for c in ("en", "pt", "es", "zh", "ru")] for k in keys])


MATURITY_MEANING = {
    "observed-in-the-wild": "Linked to a campaign, or to an incident whose status is observed",
    "disclosed-vulnerability": "Linked to a vulnerability record (CVE, GHSA or malicious package)",
    "research-demonstrated": "Linked to a research or lab incident, or mapped by a research or benchmark project",
    "no-linked-evidence": "Nothing in this repository links to it yet. Not a claim that it is theoretical",
}


def maturity() -> str:
    techniques = load("techniques")
    rows = []
    for level, meaning in MATURITY_MEANING.items():
        ids = [t["id"][-4:] for t in techniques if t.get("maturity") == level]
        rows.append([f"`{level}`", meaning, str(len(ids)), cell(ids)])
    return table(["Maturity", "Derived from", "Techniques", "IDs"], rows)


def actors() -> str:
    return table(["Actor", "Nexus", "AI role", "Activity", "Confidence"],
                 [[f"**{cell(a['name'])}**", cell(a["nexus"]), cell(a["ai_role"]), cell(a["summary"], 130), cell(a["confidence"])] for a in load("actors")])


def campaigns() -> str:
    return table(["Campaign", "First seen", "Reported", "Regions", "Confidence", "Summary"],
                 [[f"**{cell(c['name'])}**", cell(c["first_seen"]), cell(c.get("reported", "")), cell(c.get("regions", [])), cell(c["confidence"]), cell(c["summary"], 140)] for c in load("campaigns")])


def incidents() -> str:
    return table(["Incident", "Kind", "Status", "Confidence"],
                 [[f"**{cell(i['name'])}**", cell(i.get("kind")), cell(i.get("status")), cell(i["confidence"])] for i in load("incidents")])


def vulnerabilities() -> str:
    return table(["Record", "Identifiers", "Kind", "Severity", "Published"],
                 [[cell(v["name"], 70), "<br>".join(f"`{cell(i)}`" for i in v["identifiers"]), cell(v["kind"]), cell(v["severity"]), cell(v["published"])] for v in load("vulnerabilities")])


def techniques() -> str:
    return table(["ID", "Technique", "Category", "Maturity", "Mapped to"],
                 [[f"`{t['id']}`", f"**{cell(t['name'])}**", cell(t["category"]), cell(t.get("maturity", "")), cell(t["mappings"])] for t in load("techniques")])


def test_cases() -> str:
    return table(["ID", "Test case", "Category", "What the secure system must prove"],
                 [[f"`{t['id']}`", f"**{cell(t['name'])}**", cell(t["category"]), cell(t["goal"], 120)] for t in load("test-cases")])


def detections() -> str:
    return table(["ID", "Detection", "Category", "Severity", "Status"],
                 [[f"`{d['id']}`", f"**{cell(d['name'])}**", cell(d["category"]), cell(d.get("severity") or "—"), cell(d["status"])] for d in load("detections")])


def controls() -> str:
    return table(["ID", "Control", "Category"],
                 [[f"`{c['id']}`", f"**{cell(c['name'])}**", cell(c["category"])] for c in load("controls")])


def frameworks() -> str:
    return table(["Framework", "Category", "Used for"],
                 [[f"[{cell(f['name'])}]({f['url']})", cell(f["category"]), cell(f["use"], 90)] for f in load("frameworks")])


def models() -> str:
    return table(["Family", "Provider", "Deployment", "Security focus"],
                 [[f"**{cell(m['name'])}**", cell(m["provider"]), cell(m["deployment"]), cell(m["security_focus"], 80)] for m in load("models")])


def source_grades() -> str:
    grades = {"A": "Primary or authoritative", "B": "Strong secondary", "C": "Reputable press", "D": "Community", "E": "Unsupported"}
    sources = load("sources")
    legacy = table(["Grade", "Class", "Sources"],
                   [[f"**{g}**", label, str(sum(1 for s in sources if s["grade"] == g))] for g, label in grades.items()], False)
    stats = load("stats")["sources"]
    rel = {"A": "System of record or first-party disclosure", "B": "Established primary research or government", "C": "Secondary or commercial-interest",
           "D": "Self-published, community or aggregator", "E": "Unreliable", "F": "Cannot be judged"}
    cred = {"1": "Confirmed by another publisher wherever cited", "2": "Probably true (first-hand)", "3": "Possibly true (relayed)", "4": "Doubtful",
            "5": "Improbable", "6": "Cannot be judged"}
    admiralty = table(["Reliability", "Class", "Sources"], [[f"**{k}**", v, str(stats["reliability"].get(k, 0))] for k, v in rel.items()], False)
    admiralty += "\n\n" + table(["Credibility", "Meaning", "Sources"], [[f"**{k}**", v, str(stats["credibility"].get(k, 0))] for k, v in cred.items()], False)
    return ("Legacy single-letter grade (kept for compatibility):\n\n" + legacy + "\n\nAdmiralty ratings derived by rule "
            "([docs/TRADECRAFT.md](docs/TRADECRAFT.md)):\n\n" + admiralty)


EVIDENCE_CLASSES = {
    "framework-data": ("Taxonomies and knowledge bases", "Technique definitions and framework mappings", "Observed activity"),
    "incident-data": ("Incident databases", "Incident references, citing the primary report", "Actor attribution or cyber campaigns (scope is broader than cybersecurity)"),
    "detection-content": ("Community detection rules", "Detection ideas and telemetry requirements", "Proof of in-the-wild behavior"),
    "curated-list": ("Curated lists", "Discovering sources and tools", "Any claim on their own"),
    "assessment-tool": ("Scanners and red-team tools", "Test design and control evaluation", "Effectiveness against current models"),
    "benchmark": ("Benchmarks and environments", "Reproducible tests and coverage measurement", "Real-world prevalence"),
    "research-technique": ("Attack research code", "Techniques demonstrated in research", "Use in the wild"),
    "defence-tool": ("Defences and guardrails", "Control design and comparison", "Proven protection"),
    "lab-exercise": ("Training labs", "Analyst training and onboarding", "Threat intelligence"),
    "prompt-corpus": ("Prompt corpora and datasets", "Test inspiration and measurement", "Threat intelligence or attribution"),
}
SECTIONS = {
    "knowledge": "Knowledge bases, taxonomies and incident data", "catalog": "Catalogs and awesome lists",
    "evaluation": "Evaluation tools, scanners and red teaming", "benchmark": "Benchmarks, datasets and environments",
    "attack-research": "Attack technique research", "defence": "Defences, detection and controls",
    "agent-security": "Agent, skill and MCP security", "lab": "Labs, training and example collections",
}


def eco_rows(entries: list[dict]) -> list[list[str]]:
    rows = []
    for e in entries:
        flags = []
        if e["priority"] == "start-here":
            flags.append("**start here**")
        if e["status"] == "archived-reported":
            flags.append("archived (as reported)")
        note = cell(e["summary"]) + (" · " + ", ".join(flags) if flags else "")
        ver = e.get("verification", {})
        state = f"{ver.get('last_commit', 'n/a')} · {cell(ver.get('license', 'n/a'))}" if ver.get("reachable") else "not reachable"
        rows.append([f"[{cell(e['owner'])}/{cell(e['name'])}]({e['url']})", f"`{e['evidence_class']}`",
                     cell([f"`{t}`" for t in e["techniques"]]) or "none", state, note])
    return rows


ECO_HEAD = ["Repository", "Evidence class", "Techniques", "Last commit · License", "Scope"]


def eco_classes() -> str:
    entries = load("ecosystem")
    return table(["Evidence class", "What it is", "Can support", "Cannot support", "Entries"],
                 [[f"`{k}`", v[0], v[1], v[2], str(sum(1 for e in entries if e["evidence_class"] == k))] for k, v in EVIDENCE_CLASSES.items()])


def eco_start() -> str:
    return table(ECO_HEAD, eco_rows([e for e in load("ecosystem") if e["priority"] == "start-here"]))


def eco_section(name: str):
    return lambda: table(ECO_HEAD, eco_rows([e for e in load("ecosystem") if e["section"] == name]))



LANDSCAPE_HEADLINES = ["METRIC-WEF-AI-DRIVER", "METRIC-GTIG-6H-HARVEST", "METRIC-GTIG-DISTILL", "METRIC-IBM-SUPPLYCHAIN"]


def first_sentence(text: str, limit: int = 240) -> str:
    sentence = re.split(r"(?<=[.!?])\s", re.sub(r"\s+", " ", text).strip(), maxsplit=1)[0]
    return sentence if len(sentence) <= limit else sentence[: limit - 1].rstrip() + "…"


def headline_value(metric: dict) -> str:
    """The number as the source states it: a bound keeps its sign, so "less than 6 hours" never reads as "6 hours"."""
    value, unit = metric["value"], metric["unit"]
    text = f"{value / 1_000_000:g}M" if value >= 1_000_000 else f"{value:g}"
    if "percent" in unit:
        text += "%"
    elif "times" in unit:
        text += "×"
    elif "hour" in unit:
        text += " h"
    prefix = "&lt; " if "less than" in unit else ("≈ " if "nearly" in unit else "")
    return f"{prefix}{text}{'+' if 'exceed' in unit else ''}"


def landscape_headlines() -> str:
    """Four headline numbers from the landscape dataset, each with its time window, publisher and source grade."""
    metrics = {m["id"]: m for m in load("threat-landscape-2026")["key_metrics"]}
    out = ["| | What it measures | Kind | Window | Source |", "|---|---|---|---|---|"]
    for m in (metrics[i] for i in LANDSCAPE_HEADLINES if i in metrics):
        source = m["source"]
        kind = m.get("metric_kind", "") + (", context: not AI-specific" if m.get("ai_specific") is False else "")
        out.append(f"| **{headline_value(m)}** | {cell(m['name'])} | {cell(kind)} | {cell(m['timeframe'])} | [{cell(source['publisher'])}]({source['url']}), grade {source['grade']} |")
    out += ["", "A figure here is a verified citation: the source states it as written. A survey measures opinion, not attacks."]
    return "\n".join(out)


def landscape_domains() -> str:
    """One row per landscape domain: direction, name and the first sentence of what the evidence says."""
    data = load("threat-landscape-2026")
    out = ["| Direction | Where it is moving | What the evidence says |", "|---|---|---|"]
    for d in data["domains"]:
        out.append(f"| {d['trend']} | **{cell(d['name'])}** | {cell(first_sentence(d['summary']))} |")
    return "\n".join(out)


def landscape_evidence() -> str:
    """One paragraph on how much of the landscape is observed, demonstrated or only specified, from the datasets."""
    import coverage_model  # imported here: it reads the rule files, which only this block needs

    techniques = load("techniques")
    by = {level: sum(1 for t in techniques if t.get("maturity") == level) for level in MATURITY_LEVELS}
    summary = coverage_model.build()["summary"]
    return (
        f"Of the **{len(techniques)} techniques** tracked, **{by['observed-in-the-wild']}** have activity observed in the wild, "
        f"**{by['disclosed-vulnerability']}** are tied to a disclosed vulnerability, **{by['research-demonstrated']}** are demonstrated in research "
        f"and **{by['no-linked-evidence']}** have no linked evidence yet (a gap in this repository, not a claim that they are theoretical). "
        f"On the defensive side, **{summary['detections_with_rule_file']} of {summary['detections_total']}** detections exist as rule files; the rest are specifications."
    )


def skills_crosswalk() -> str:
    """The AI-security skills of the third-party catalogue and the LLMInjection techniques each one is mapped to (links only)."""
    data = json.loads((ROOT / "references" / "crosswalks" / "anthropic-cybersecurity-skills.json").read_text(encoding="utf-8"))
    out = ["| Skill (third party, link only) | Role | Our techniques | What it is for |", "|---|---|---|---|"]
    for s in sorted(data["skills"], key=lambda s: (s["llminjection_techniques"][:1], s["name"])):
        techs = ", ".join(f"[{t}](playbooks/{t}.md)" for t in s["llminjection_techniques"])
        out.append(f"| [`{s['name']}`]({s['url']}) | {s['role']} | {techs} | {cell(s['note'])} |")
    src = data["source"]
    out.append("")
    out.append(f"Catalogue snapshot: `{src['repo']}` at commit `{src['commit'][:10]}` ({src['date']}), {src['skills_total']} skills, {src['license']}.")
    return "\n".join(out)


def actor_tracker_gap() -> str:
    """What a community tracker of threat-actor use of AI lists that LLMInjection does not hold yet (names and counts only)."""
    data = json.loads((ROOT / "references" / "crosswalks" / "ai-actor-tracker.json").read_text(encoding="utf-8"))
    s, src = data["summary"], data["source"]
    new = [a for a in data["actors"] if a["table"] == "main" and not a["llminjection_actor"]]
    out = [
        f"The tracker lists **{s['entries_main']}** actors or clusters that use AI in cyber operations (plus {s['entries_deepfake']} deepfake-fraud entries). "
        f"LLMInjection holds **{s['already_held']}** of them. **{s['new_main_2025_or_later']}** reported in 2025 or later are in the research queue as `actor-candidate`, "
        f"and **{s['report_urls_not_held']}** report URLs we do not cite ({s['report_urls_not_held_primary']} from vendors or governments) as `source-candidate`. "
        f"Its {s['attack_ids']} ATT&CK IDs were checked against {data['attack_release']}: {s.get('attack_ids_retired', 0)} are retired there, {s.get('attack_ids_unknown', 0)} unknown.",
        "", "Top candidates by score (recency, number of references, vendor or government reporting). None is verified yet.", "",
        "| Candidate | Reported | References | Vendor or government |", "|---|---|---|---|",
    ]
    for a in new[:15]:
        out.append(f"| {cell(a['name'])} | {cell(a['reported'])} | {len(a['references'])} | {'yes' if a['has_primary_reference'] else 'no'} |")
    out += ["", f"Snapshot of `{src['repo']}` at `{src['commit'][:10]}` ({src['date']}); licence: {src['license']}. Regenerate with `scripts/ai_actor_tracker_check.py`."]
    return "\n".join(out)


MATURITY_LEVELS = ["observed-in-the-wild", "disclosed-vulnerability", "research-demonstrated", "no-linked-evidence"]

BLOCKS = {
    "stats": stats, "landscape-headlines": landscape_headlines, "landscape-domains": landscape_domains, "landscape-evidence": landscape_evidence, "actor-tracker-gap": actor_tracker_gap, "skills-crosswalk": skills_crosswalk, "maturity": maturity, "glossary": glossary,
    **{f"stats-{lang}": stats_lang(lang) for lang in STAT_LABELS}, "actors": actors, "campaigns": campaigns, "incidents": incidents,
    "vulnerabilities": vulnerabilities, "techniques": techniques, "test-cases": test_cases,
    "detections": detections, "controls": controls, "frameworks": frameworks, "models": models,
    "source-grades": source_grades, "eco-classes": eco_classes, "eco-start": eco_start,
    **{f"eco-{name}": eco_section(name) for name in SECTIONS},
}


def updated(text: str) -> str:
    for name, render in BLOCKS.items():
        start, end = f"<!-- gen:{name}:start -->", f"<!-- gen:{name}:end -->"
        if start not in text or end not in text:
            continue
        a, b = text.index(start) + len(start), text.index(end)
        # blank lines around the block: kramdown (GitHub Pages) glues a table that directly follows an HTML comment to the comment
        text = text[:a] + "\n\n" + render() + "\n\n" + text[b:]
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    stale = []
    for path in FILES:
        current = path.read_text(encoding="utf-8")
        new = updated(current)
        if new != current:
            stale.append(path.name)
            if not args.check:
                path.write_text(new, encoding="utf-8")
    if args.check and stale:
        print(f"generated blocks are stale in {', '.join(stale)}; run python scripts/readme_stats.py", file=sys.stderr)
        return 1
    if not args.check:
        print("generated blocks updated" + (f": {', '.join(stale)}" if stale else " (nothing to change)"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
