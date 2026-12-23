#!/usr/bin/env python3
"""Agent 3, the explainer: writes a contextualised explanation, with a graph, for each case the evaluator approved.

Nothing reaches the explainer without the evaluator's `approved` verdict. For each case it:

  1. relates the lead to LLMInjection techniques (LLMI-T001…T028) from its radar tags and the terms in its title and
     summary, and says which terms matched. The relation is always "related (automatic)", never "exact";
  2. pulls the context the repository already has for those techniques from data/: the ATLAS and OWASP mappings, the
     detections that cover them (with maturity), the incidents and campaigns that demonstrate them, the controls that
     mitigate them, and any record that shares an identifier (CVE, GHSA) with the lead;
  3. suggests catalog entries to test or defend against it (data/feed-catalog.json), skipping anything not verified;
  4. writes the explanation in Portuguese: what the feed says, how the evaluator read it, where it fits, what the
     repository already covers, what is missing, and the analyst's next step;
  5. builds a graph (nodes and labelled edges) that the pipeline renders as Mermaid in the repository and as SVG on
     the site.

It is deterministic and stdlib-only: the same case and the same data/ give the same explanation. It never adds to
data/ beyond data/radar-pipeline.json.
"""

from __future__ import annotations

import html
import re

# radar tag -> techniques it usually points to
TAG_TECHNIQUES = {
    "prompt-injection": ["LLMI-T002", "LLMI-T001"],
    "jailbreak": ["LLMI-T003"],
    "agents-mcp": ["LLMI-T008", "LLMI-T021", "LLMI-T026"],
    "ai-supply-chain": ["LLMI-T011", "LLMI-T012"],
    "data-poisoning": ["LLMI-T006", "LLMI-T007"],
    "model-extraction-privacy": ["LLMI-T005", "LLMI-T004", "LLMI-T019"],
    "threat-actor-misuse": ["LLMI-T014", "LLMI-T015", "LLMI-T028"],
    "deepfake-fraud": ["LLMI-T014"],
    "ai-vulnerability": ["LLMI-T024"],
}

# technique -> terms that make the relation specific (lowercase substrings; "re:" marks a regular expression; words of
# up to four letters match whole words only). MCP server flaws go to T008, as the analysts mapped them in data/.
TECH_TERMS = {
    "LLMI-T001": ["re:(?<!in)direct prompt injection", "system prompt override", "ignore previous instructions"],
    "LLMI-T002": ["indirect prompt injection", "prompt injection", "indirect injection", "hidden instructions", "injected content", "poisoned web page", "comment-and-control"],
    "LLMI-T003": ["jailbreak", "guardrail bypass", "safety bypass", "refusal"],
    "LLMI-T004": ["data leak", "leak", "exfiltrat", "sensitive information", "secrets", "pii"],
    "LLMI-T005": ["model extraction", "model theft", "weights stolen", "steal the model"],
    "LLMI-T006": ["data poisoning", "training data", "backdoor", "poisoned model"],
    "LLMI-T007": ["rag", "retrieval", "knowledge base", "vector database", "embedding"],
    "LLMI-T008": ["tool call", "tool misuse", "tool use", "function calling", "excessive agency", "agent executes", "mcp server", "mcp"],
    "LLMI-T009": ["memory poisoning", "persistent memory", "context poisoning", "long-term memory"],
    "LLMI-T010": ["model hub", "hugging face", "pickle", "safetensors", "model file"],
    "LLMI-T011": ["supply chain", "malicious package", "pypi", "npm", "typosquat", "dependency"],
    "LLMI-T012": ["slopsquat", "hallucinated package", "coding agent install"],
    "LLMI-T013": ["llm-generated command", "runtime generation", "malware queries", "prompts an llm at runtime", "promptlock", "lamehug"],
    "LLMI-T014": ["phishing", "social engineering", "deepfake", "voice clone", "reconnaissance", "scam", "fraud"],
    "LLMI-T015": ["agentic attack", "autonomous attack", "orchestrat", "offensive agent", "artex", "pentest agent", "ai-orchestrated"],
    "LLMI-T016": ["api key", "gateway", "litellm", "credential", "token theft", "llmjacking"],
    "LLMI-T017": ["security scanner", "ai reviewer", "code review agent", "evade detection", "scanner"],
    "LLMI-T018": ["coding assistant", "coding agent", "copilot", "cursor", "claude code", "gemini cli", "codex", "ide", "workspace"],
    "LLMI-T019": ["distillation", "distill"],
    "LLMI-T020": ["markdown image", "rendering", "output handling", "xss", "html injection"],
    "LLMI-T021": ["tool poisoning", "rug pull", "tool description", "malicious skill", "agent skill", "skill", "plugin", "extension"],
    "LLMI-T022": ["denial of wallet", "cost", "resource consumption", "token flood"],
    "LLMI-T023": ["recommendation poisoning", "crafted link", "share link", "assistant link"],
    "LLMI-T024": ["exposed", "misconfigur", "unauthenticated", "without authentication", "open instance", "ollama", "internet-facing"],
    "LLMI-T025": ["image", "audio", "multimodal", "steganograph", "qr code"],
    "LLMI-T026": ["multi-agent", "inter-agent", "agent-to-agent", "a2a", "delegation", "sub-agent"],
    "LLMI-T027": ["shadow ai", "unsanctioned", "unapproved ai", "outside the safety case"],
    "LLMI-T028": ["develop malware", "tool development", "write exploits", "vibe-coded malware", "ai-generated malware", "ai-written"],
}

# radar tag -> catalog entries worth trying (only verified or corrected entries are shown)
TAG_CATALOG = {
    "prompt-injection": ["FCAT-GARAK", "FCAT-PYRIT", "FCAT-PROMPTFOO", "FCAT-AGENTDOJO", "FCAT-CAMEL"],
    "jailbreak": ["FCAT-HARMBENCH", "FCAT-JAILBREAKBENCH", "FCAT-GARAK"],
    "agents-mcp": ["FCAT-SNYK-AGENT-SCAN", "FCAT-CISCO-MCP-SCANNER", "FCAT-NVIDIA-SKILLSPECTOR", "FCAT-AGENT-THREAT-RULES", "FCAT-AUGUSTUS"],
    "ai-supply-chain": ["FCAT-NVIDIA-SKILLSPECTOR", "FCAT-OX-RADAR", "FCAT-SNYK-AGENT-SCAN"],
    "data-poisoning": ["FCAT-SAFERAG", "FCAT-POISONEDRAG", "FCAT-RAG-SHIELD-NIRBHAYAGGA-PYPI-0-1-0-ALPHA"],
    "defense-detection": ["FCAT-NEMO-GUARDRAILS", "FCAT-PIPELOCK", "FCAT-AGENT-THREAT-RULES"],
    "threat-actor-misuse": ["FCAT-AI-THREAT-WATCH", "FCAT-AI-RISK-EXPLORER", "FCAT-THREATDEFENCE-AGENTIC-ATTACK-DETECTIONS"],
    "incident": ["FCAT-AI-THREAT-WATCH", "FCAT-AI-INCIDENT-DATABASE"],
    "deepfake-fraud": ["FCAT-AI-THREAT-WATCH"],
}

REL_PT = {"reports": "publica", "cites": "cita", "related": "relacionada (automática)", "maps": "mapeia para", "detects": "detecta",
          "demonstrates": "demonstra", "mitigated-by": "mitigada por", "same-id": "mesmo identificador", "tests": "testa", "known": "já registrado"}


def techniques_for(case: dict, ctx) -> list[dict]:
    """Up to three techniques. Terms in the title or summary rank first; a radar tag alone adds at most one technique,
    and only when no term matched, so a generic tag ("agents-mcp") does not spray three techniques over every MCP CVE."""
    text = " ".join([case.get("title", ""), case.get("summary", "")]).lower()
    tag_hits: dict[str, list[str]] = {}
    for tag in case.get("tags", []):
        for tid in TAG_TECHNIQUES.get(tag, []):
            tag_hits.setdefault(tid, []).append(tag)
    term_hits: dict[str, list[str]] = {}
    for tid, terms in TECH_TERMS.items():
        for t in terms:
            if t.startswith("re:"):
                found = re.search(t[3:], text)
                t = t[3:].split(")", 1)[-1]
            elif re.fullmatch(r"[a-z0-9]{1,4}", t):
                found = re.search(rf"\b{re.escape(t)}\b", text)
            else:
                found = t in text
            if found:
                term_hits.setdefault(tid, []).append(t)
    ranked = sorted((tid for tid in term_hits if tid in ctx.techniques),
                    key=lambda tid: (-(3 * len(term_hits[tid]) + len(tag_hits.get(tid, []))), tid))[:3]
    if not ranked:
        first = next((tid for tag in case.get("tags", []) for tid in TAG_TECHNIQUES.get(tag, []) if tid in ctx.techniques), None)
        ranked = [first] if first else []
    out = []
    for tid in ranked:
        t = ctx.techniques[tid]
        why = []
        if term_hits.get(tid):
            why.append("termos: " + ", ".join(sorted(set(term_hits[tid]))))
        if tag_hits.get(tid):
            why.append("tags do radar: " + ", ".join(sorted(set(tag_hits[tid]))))
        if not term_hits.get(tid):
            why.append("só pela tag: relação fraca")
        out.append({"id": tid, "name": t["name"], "relation": "related (automatic)", "why": "; ".join(why),
                    "frameworks": [{"framework": m["framework"], "id": m["id"], "name": m.get("name", ""), "url": m.get("url", "")}
                                   for m in t.get("external_mappings", []) if m.get("relation") == "exact"][:3]})
    return out


def explain(case: dict, evaluation: dict, ctx) -> dict:
    if evaluation.get("verdict") != "approved":
        raise ValueError(f"{case['case_id']}: explainer only runs on approved cases")
    techs = techniques_for(case, ctx)
    tids = [t["id"] for t in techs]
    detections = ctx.related(tids, "detects", "DET", limit=6)
    records = ctx.related(tids, ("demonstrates", "uses"), ("INCIDENT", "CAMPAIGN"), limit=4)
    controls = ctx.related(tids, "mitigated-by", "CTRL", limit=4)
    same_id = ctx.records_by_identifier(case.get("identifiers", []))
    tools = []
    chosen_tags = [tag for t in tids for tag, ts in TAG_TECHNIQUES.items() if t in ts and tag in case.get("tags", [])]
    for tag in dict.fromkeys(chosen_tags + case.get("tags", [])):
        for cid in TAG_CATALOG.get(tag, []):
            e = ctx.catalog.get(cid)
            if e and e["status"] in {"verified", "corrected"} and cid not in [x["id"] for x in tools]:
                tools.append({"id": cid, "name": e["name"], "url": e["url"], "category": e["category"]})
    tools = tools[:5]
    det_by_tech = {tid: [d for d in detections if tid in d["links"]] for tid in tids}
    gaps = [tid for tid in tids if not any(ctx.detection_level(d["id"]) >= 2 for d in det_by_tech[tid])]

    # ---------------------------------------------------------------- narrative (pt-BR)
    adm = evaluation["admiralty"]
    pubs = case.get("publishers", [])
    sections = []
    sections.append({"title": "O que a fonte diz", "body": [
        f"Resumo do feed, no idioma original: “{case.get('summary') or case['title']}”",
        f"Publicado em {str(case.get('published', ''))[:10]} por {', '.join(pubs)}; coletado pelo radar em {str(case.get('first_seen', ''))[:10]}.",
    ]})
    warn = [f"{c['label']}: {c['detail']}" for c in evaluation["checks"] if c["result"] in {"warn", "info"}]
    sections.append({"title": "Como o avaliador leu", "body": [
        f"Aprovado para explicação. Admiralty {adm['code']} ({adm['basis']}); status de evidência “{evaluation['evidence_status']}”; "
        f"confiança automática {evaluation['confidence']} (nunca alta sem leitura humana).",
        *warn[:5],
    ]})
    if techs:
        fit = [f"{t['id']} {t['name']} ({t['why']})" + (": " + ", ".join(f"{m['framework']} {m['id']}" for m in t["frameworks"]) if t["frameworks"] else "")
               for t in techs]
    else:
        fit = ["Nenhuma técnica do catálogo casou com segurança. Pode ser um tema novo: avaliar candidata em data/technique-candidates.json."]
    sections.append({"title": "Onde se encaixa na taxonomia", "body": fit})
    ctxlines = []
    if same_id:
        ctxlines.append("Registros com o mesmo identificador: " + ", ".join(f"{r['id']} ({r['name']})" for r in same_id))
    if case.get("known", {}).get("sources"):
        ctxlines.append("A URL já é fonte registrada: " + ", ".join(case["known"]["sources"]))
    if records:
        ctxlines.append("Casos do repositório com as mesmas técnicas: " + "; ".join(f"{r['id']} ({r['name']})" for r in records))
    if detections:
        ctxlines.append("Detecções que cobrem essas técnicas: " + "; ".join(f"{d['id']} {d['name']} ({ctx.detection_maturity(d['id'])})" for d in detections))
    if controls:
        ctxlines.append("Controles que mitigam: " + "; ".join(f"{c['id']} {c['name']}" for c in controls))
    sections.append({"title": "O que o repositório já tem", "body": ctxlines or ["Nada ligado a essas técnicas em data/."]})
    if tools:
        sections.append({"title": "Para testar ou defender", "body": [f"{t['name']} ({t['url']})" for t in tools]})
    limits = ["Ninguém abriu a fonte primária nesta etapa: o texto acima repete o feed, não confirma o fato.",
              "A relação com técnicas é automática, por termos e tags; um analista decide se é exata."]
    if len(pubs) < 2:
        limits.append("Fonte única: procure um segundo publicador independente antes de citar como fato.")
    if gaps:
        limits.append("Lacuna de detecção N2+ para " + ", ".join(gaps) + ".")
    sections.append({"title": "Lacunas e limites", "body": limits})
    steps = ["Abrir a fonte primária e conferir data, escopo, versão e a afirmação exata (docs/LIVING-INTELLIGENCE.md, checklist de promoção)."]
    if any(i.startswith(("CVE-", "GHSA-")) for i in case.get("identifiers", [])) and not same_id:
        steps.append("Avaliar um registro em data/vulnerabilities.json para " + ", ".join(i for i in case["identifiers"] if i.startswith(("CVE-", "GHSA-"))) + ".")
    if same_id or case.get("known", {}).get("sources"):
        steps.append("Enriquecer o registro existente em vez de criar outro.")
    if gaps:
        steps.append("Propor detecção para " + ", ".join(gaps) + " com ID provisório DET-AI-PROV-AAAAMMDD-NN.")
    steps.append("Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.")
    sections.append({"title": "Próximo passo do analista", "body": steps})

    # ---------------------------------------------------------------- graph
    nodes: list[dict] = []
    edges: list[dict] = []

    def node(nid: str, label: str, group: str, url: str = "") -> str:
        if nid not in [n["id"] for n in nodes]:
            nodes.append({"id": nid, "label": label[:60], "group": group, **({"url": url} if url else {})})
        return nid

    lead = node(case["case_id"], case["title"], "lead", case["url"])
    for s in case.get("sources", []):
        pid = node("PUB:" + s["publisher"], f"{s['publisher']} ({s['grade']})", "source", s.get("url", ""))
        if not any(e["from"] == pid and e["to"] == lead for e in edges):
            edges.append({"from": pid, "to": lead, "rel": "reports"})
    for i in case.get("identifiers", [])[:4]:
        edges.append({"from": lead, "to": node("ID:" + i, i, "identifier"), "rel": "cites"})
    for t in techs:
        tid = node(t["id"], f"{t['id']} {t['name']}", "technique")
        edges.append({"from": lead, "to": tid, "rel": "related"})
        for m in t["frameworks"][:2]:
            edges.append({"from": tid, "to": node("FW:" + m["id"], f"{m['framework'].split(' 20')[0]} {m['id']}", "framework", m.get("url", "")), "rel": "maps"})
    for d in detections:
        did = node(d["id"], f"{d['id']} {d['name']}", "detection")
        for tid in d["links"]:
            edges.append({"from": did, "to": tid, "rel": "detects"})
    for r in records:
        rid = node(r["id"], f"{r['id']} {r['name']}", "record")
        for tid in r["links"]:
            edges.append({"from": rid, "to": tid, "rel": "demonstrates"})
    for c in controls:
        cid = node(c["id"], f"{c['id']} {c['name']}", "control")
        for tid in c["links"]:
            edges.append({"from": tid, "to": cid, "rel": "mitigated-by"})
    for r in same_id:
        edges.append({"from": lead, "to": node(r["id"], f"{r['id']} {r['name']}", "record"), "rel": "same-id"})
    for t in tools[:3]:
        edges.append({"from": node(t["id"], t["name"], "tool", t["url"]), "to": lead, "rel": "tests"})

    return {"techniques": techs, "detections": [d["id"] for d in detections], "records": [r["id"] for r in records],
            "controls": [c["id"] for c in controls], "same_identifier": [r["id"] for r in same_id], "tools": tools,
            "detection_gaps": gaps, "sections": sections, "graph": {"nodes": nodes, "edges": edges}}


# ---------------------------------------------------------------------------- renderers

def _mm_id(nid: str) -> str:
    return "n" + re.sub(r"[^A-Za-z0-9]", "_", nid)


def _mm_label(s: str) -> str:
    return re.sub(r"[\"`<>{}|]", "'", s).replace("[", "(").replace("]", ")").replace("\n", " ")


def mermaid(graph: dict) -> str:
    shape = {"lead": ('(["', '"])'), "source": ('["', '"]'), "technique": ('{{"', '"}}'), "detection": ('[["', '"]]'),
             "framework": ('["', '"]'), "record": ('("', '")'), "control": ('[("', '")]'), "identifier": ('>"', '"]'), "tool": ('["', '"]')}
    lines = ["graph LR"]
    for n in graph["nodes"]:
        a, b = shape.get(n["group"], ('["', '"]'))
        lines.append(f"  {_mm_id(n['id'])}{a}{_mm_label(n['label'])}{b}")
    for e in graph["edges"]:
        lines.append(f"  {_mm_id(e['from'])} -->|{REL_PT.get(e['rel'], e['rel'])}| {_mm_id(e['to'])}")
    classes = {"lead": "fill:#fde8d7,stroke:#8a3b12", "technique": "fill:#e8eefc,stroke:#3550a0", "detection": "fill:#e4f4e8,stroke:#2f7a45",
               "record": "fill:#f6e9f5,stroke:#7a2f72", "control": "fill:#eef6f6,stroke:#2f6f7a", "source": "fill:#f3f1ea,stroke:#6b675c",
               "framework": "fill:#fff8dc,stroke:#8a7412", "identifier": "fill:#ffecec,stroke:#a02d2d", "tool": "fill:#ececec,stroke:#555"}
    for g, style in classes.items():
        members = [_mm_id(n["id"]) for n in graph["nodes"] if n["group"] == g]
        if members:
            lines.append(f"  classDef {g} {style}")
            lines.append(f"  class {','.join(members)} {g}")
    return "\n".join(lines)


COLUMNS = [("Fontes", {"source", "tool"}), ("Pista", {"lead", "identifier"}), ("Técnicas", {"technique"}),
           ("Contexto no repositório", {"detection", "record", "control", "framework"})]
COLORS = {"lead": ("#fde8d7", "#8a3b12"), "technique": ("#e8eefc", "#3550a0"), "detection": ("#e4f4e8", "#2f7a45"), "record": ("#f6e9f5", "#7a2f72"),
          "control": ("#eef6f6", "#2f6f7a"), "source": ("#f3f1ea", "#6b675c"), "framework": ("#fff8dc", "#8a7412"),
          "identifier": ("#ffecec", "#a02d2d"), "tool": ("#ececec", "#555555")}


def svg(graph: dict, width: int = 1040) -> str:
    """Four-column layered drawing: sources, lead, techniques, repository context. Labels are escaped."""
    colw, boxw, boxh, gap, top = width // 4, width // 4 - 24, 34, 10, 34
    pos: dict[str, tuple[int, int]] = {}
    cols: list[list[dict]] = [[n for n in graph["nodes"] if n["group"] in groups] for _, groups in COLUMNS]
    height = top + max(1, max(len(c) for c in cols)) * (boxh + gap) + 20
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" role="img" '
             f'aria-label="Grafo da pista: fontes, técnicas e contexto" style="font:12px system-ui,sans-serif">']
    for ci, (title, _) in enumerate(COLUMNS):
        parts.append(f'<text x="{ci * colw + 12}" y="18" font-weight="600" fill="#5d5b55">{html.escape(title)}</text>')
        for ri, n in enumerate(cols[ci]):
            pos[n["id"]] = (ci * colw + 12, top + ri * (boxh + gap))
    for e in graph["edges"]:
        if e["from"] not in pos or e["to"] not in pos:
            continue
        (x1, y1), (x2, y2) = pos[e["from"]], pos[e["to"]]
        if x1 > x2:
            (x1, y1), (x2, y2) = (x2, y2), (x1, y1)
        sx, sy, tx, ty = x1 + boxw, y1 + boxh // 2, x2, y2 + boxh // 2
        if sx > tx:  # same column
            sx, tx = x1 + boxw, x2 + boxw
            parts.append(f'<path d="M{sx},{sy} C{sx + 30},{sy} {tx + 30},{ty} {tx},{ty}" fill="none" stroke="#b9b4a7" stroke-width="1.2"/>')
            continue
        mx = (sx + tx) // 2
        parts.append(f'<path d="M{sx},{sy} C{mx},{sy} {mx},{ty} {tx},{ty}" fill="none" stroke="#b9b4a7" stroke-width="1.2">'
                     f'<title>{html.escape(REL_PT.get(e["rel"], e["rel"]))}</title></path>')
    for n in graph["nodes"]:
        if n["id"] not in pos:
            continue
        x, y = pos[n["id"]]
        fill, stroke = COLORS.get(n["group"], ("#fff", "#999"))
        label = n["label"] if len(n["label"]) <= 38 else n["label"][:37] + "…"
        box = (f'<rect x="{x}" y="{y}" width="{boxw}" height="{boxh}" rx="6" fill="{fill}" stroke="{stroke}"/>'
               f'<text x="{x + 8}" y="{y + 21}" fill="#1d1d1b">{html.escape(label)}</text><title>{html.escape(n["label"])}</title>')
        if n.get("url", "").startswith(("https://", "http://")):
            box = f'<a href="{html.escape(n["url"], quote=True)}">{box}</a>'
        parts.append(f"<g>{box}</g>")
    parts.append("</svg>")
    return "".join(parts)
