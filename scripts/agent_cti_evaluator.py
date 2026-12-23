#!/usr/bin/env python3
"""Agent 2, the CTI evaluator: decides whether a collected case goes on to the explainer.

The evaluator only sees what the feeds said (title, summary, links, dates), never the full primary source. So it does
not judge whether the story is true. It judges whether the lead is fit to be explained and published as a
contextualised lead, and it records why, check by check. Its rules come from the project's own tradecraft
(docs/SOURCE-GRADING.md, docs/TRADECRAFT.md) and from the dossiers sent on 2026-12-23:

  E1  Relevance: an attack, abuse or defense topic about AI, not only the acronym.
  E2  Source proximity: primary before aggregator; a discovery feed (Hacker News, new repos) alone is not evidence.
  E3  Corroboration counted by publisher, not by feed (two arXiv feeds are one publisher).
  E4  Evidence class: survey or perception metric, benchmark or lab evaluation, proprietary score, claim,
      registered vulnerability, proof of concept, observed activity. "Reported" is not "confirmed" (QA C-01).
  E5  Dates: event or publication date kept apart from ingestion date (QA C-02); future dates are refused.
  E6  Identity: names the catalog marks ambiguous (RAG-Shield, AgentXploit...) need owner/repo; catalog addresses
      marked not-found are refused.
  E7  Lure risk: new "jailbreak", PoC or exploit repositories are read in a sandbox, never run.
  E8  Already known: a registered source or record is enrichment, not a new lead; a candidate already rejected in
      the research queue stays rejected.
  E9  Caveats carried by catalog entries (proprietary score is not CVSS, unverified wire, lab rate is not prevalence).
  E10 Source grade.
  E11 Fit in the taxonomy: at least one LLMI-T technique must match, or an analyst decides whether it is new.

Verdicts: `approved` (goes to the explainer), `hold` (an analyst reads it first; the reasons say why) and `rejected`.
Approval never promotes anything into data/: the case stays a lead, with automatic confidence capped at moderate.
"""

from __future__ import annotations

import datetime as dt
import re

SURVEY_RE = re.compile(r"\b(survey|respondents|poll(?:ed)?|of organi[sz]ations|of (?:security )?leaders|of cisos|pesquisa com|entrevistados)\b", re.I)
BENCH_RE = re.compile(r"\b(benchmark|we evaluate|we propose|attack success rate|asr\b|red[- ]teaming (?:study|evaluation)|in (?:a )?controlled (?:test|environment)|"
                      r"sandboxed evaluation|evaluation suite)", re.I)
SCORE_RE = re.compile(r"\b(risk score|security score|trust score|score of \d+)\b", re.I)
CLAIM_RE = re.compile(r"\b(claims?|claimed|allegedly|alleged|reportedly|purportedly|says it|according to (?:a |the )?(?:threat actor|seller|post)|hacker forum)\b", re.I)
POC_RE = re.compile(r"\b(proof[- ]of[- ]concept|poc\b|exploit (?:code|released)|demonstrat(?:e|ed|es) (?:an? )?(?:attack|exploit))", re.I)
OBSERVED_RE = re.compile(r"\b(in the wild|actively exploited|observed|campaign|threat actor|malware|infostealer|ransomware|breach(?:ed)?|compromised)\b", re.I)
THREAT_RE = re.compile(r"\b(attack|attacker|vulnerab|exploit|injection|malware|malicious|abuse|threat|jailbreak|poison|leak|exfiltrat|phishing|fraud|scam|deepfake|"
                       r"breach|compromis|backdoor|hijack|bypass|target|worm|steal|credential|illicit|misuse|unauthori[sz]ed|unrequested|cve-|ghsa-|"
                       r"security|golpe|ataque|fraude)", re.I)
RELEASE_RE = re.compile(r"^[\w.-]+/[\w.-]+:\s*v?\d")
LURE_RE = re.compile(r"\b(jailbreak|jailbroken|uncensored|crack(?:ed)?|exploit|poc|bypass|unlocked|free (?:api|gpt))\b", re.I)

GRADE_LETTERS = "ABCDE"


def _check(cid: str, label: str, result: str, detail: str) -> dict:
    return {"id": cid, "label": label, "result": result, "detail": detail}


def evidence_class(case: dict) -> tuple[str, str]:
    text = " ".join([case.get("title", ""), case.get("summary", "")])
    ids = case.get("identifiers", [])
    if SURVEY_RE.search(text):
        return "survey", "métrica de percepção (pesquisa de opinião), não telemetria"
    if case.get("kind") == "vulnerability" and any(i.startswith(("CVE-", "GHSA-", "MAL-")) for i in ids):
        return "registered-vulnerability", "vulnerabilidade com identificador público"
    if SCORE_RE.search(text):
        return "proprietary-score", "score proprietário: não é CVSS, probabilidade nem confiança"
    if case.get("kind") == "paper" or BENCH_RE.search(text):
        return "benchmark-or-lab", "resultado de pesquisa ou avaliação controlada: vale para o experimento descrito"
    if CLAIM_RE.search(text):
        return "claim", "alegação relatada, sem confirmação da vítima, fornecedor ou autoridade"
    if POC_RE.search(text):
        return "proof-of-concept", "demonstração ou PoC, não atividade observada"
    if OBSERVED_RE.search(text):
        return "reported-activity", "atividade relatada pela fonte; confirmação não verificada aqui"
    return "research-or-commentary", "pesquisa, análise ou comentário"


def admiralty(case: dict, ev_class: str) -> dict:
    """Admiralty code from the feed metadata, following docs/SOURCE-GRADING.md: an aggregator or discovery feed is never
    above D; credibility 1 needs two independent publishers, 2 first-hand, 3 relayed, 4 vendor demonstration, 6 unknown."""
    best = min((s.get("grade", "D") for s in case.get("sources", [])), key=lambda g: GRADE_LETTERS.find(g) if g in GRADE_LETTERS else 9, default="D")
    prox = {s.get("proximity") for s in case.get("sources", [])}
    reliability = best
    if prox <= {"aggregator", "discovery"}:
        reliability = "D" if best in "ABC" else best
    if len(case.get("publishers", [])) >= 2:
        credibility = 1
    elif ev_class in {"proof-of-concept", "benchmark-or-lab", "proprietary-score"}:
        credibility = 4
    elif "primary" in prox:
        credibility = 2
    elif prox & {"secondary", "aggregator"}:
        credibility = 3
    else:
        credibility = 6
    return {"reliability": reliability, "credibility": credibility, "code": f"{reliability}{credibility}",
            "basis": "derivado do metadado dos feeds, não da leitura da fonte primária"}


def evaluate(case: dict, ctx, *, now: dt.datetime) -> dict:
    checks: list[dict] = []
    reasons_hold: list[str] = []
    reasons_reject: list[str] = []
    text = " ".join([case.get("title", ""), case.get("summary", "")])

    # E1 relevance
    strong = [t for t in case.get("matched_terms", []) if t.lower() != "ai"]
    threat = bool(THREAT_RE.search(text)) or bool(case.get("identifiers"))
    if (case.get("tags") or strong) and not threat:
        checks.append(_check("E1", "Relevância para IA", "warn", "tema de IA sem ameaça, ataque ou defesa explícitos no título ou resumo"))
        reasons_hold.append("sem ameaça explícita")
    elif case.get("tags") or strong:
        checks.append(_check("E1", "Relevância para IA", "pass", "tags: " + (", ".join(case.get("tags", [])) or "nenhuma") + "; termos: " + (", ".join(strong[:6]) or "–")))
    else:
        checks.append(_check("E1", "Relevância para IA", "fail", "só a sigla AI, sem tema de ataque, abuso ou defesa"))
        reasons_reject.append("fora do tema")

    # E2 proximity
    prox = [s.get("proximity", "primary") for s in case.get("sources", [])]
    if "primary" in prox:
        checks.append(_check("E2", "Proximidade da fonte", "pass", "há ao menos um publicador primário: " + ", ".join(
            s["publisher"] for s in case["sources"] if s.get("proximity") == "primary")))
    elif "secondary" in prox or "aggregator" in prox:
        primary_links = [u for u in case.get("cited_links", []) if "github.com" not in u][:3]
        detail = "só imprensa ou agregador" + ("; links citados para buscar a fonte primária: " + ", ".join(primary_links) if primary_links else "; nenhum link primário citado")
        checks.append(_check("E2", "Proximidade da fonte", "warn", detail))
        if not primary_links:
            reasons_hold.append("sem fonte primária citada")
    else:
        checks.append(_check("E2", "Proximidade da fonte", "warn", "só fonte de descoberta (Hacker News ou repositório novo): não é evidência"))
        reasons_hold.append("só fonte de descoberta")

    # E3 corroboration by publisher
    pubs = case.get("publishers", [])
    if len(pubs) >= 2:
        checks.append(_check("E3", "Corroboração por publicador", "pass", f"{len(pubs)} publicadores: " + ", ".join(pubs)))
    else:
        feeds = len(case.get("sources", []))
        checks.append(_check("E3", "Corroboração por publicador", "info", "fonte única" + (f" ({feeds} feeds do mesmo publicador)" if feeds > 1 else "")))

    # E4 evidence class
    ev, ev_note = evidence_class(case)
    checks.append(_check("E4", "Tipo de evidência", "warn" if ev in {"survey", "claim", "proprietary-score"} else "info", ev_note))
    if ev == "survey":
        reasons_hold.append("métrica de pesquisa de opinião")

    # E5 dates
    pub, seen = case.get("published") or "", case.get("first_seen") or ""
    try:
        pub_t = dt.datetime.fromisoformat(pub.replace("Z", "+00:00"))
        seen_t = dt.datetime.fromisoformat(seen.replace("Z", "+00:00")) if seen else now
        if pub_t > now + dt.timedelta(days=1):
            checks.append(_check("E5", "Datas", "warn", f"publicação {pub[:10]} no futuro (em artigos costuma ser a data da edição); conferir a data real"))
            reasons_hold.append("data de publicação futura")
        elif (seen_t - pub_t).days > 30:
            checks.append(_check("E5", "Datas", "warn", f"retrospectivo: publicado {pub[:10]}, coletado {seen[:10]}; conte pela data do evento, não da coleta"))
        else:
            checks.append(_check("E5", "Datas", "pass", f"publicado {pub[:10]}, coletado {seen[:10]}"))
    except ValueError:
        checks.append(_check("E5", "Datas", "warn", "data de publicação ilegível"))

    # E6 identity, catalog not-found
    low = text.lower()
    amb = [n for n in ctx.ambiguous_names if n.lower() in low]
    owner_given = bool(re.search(r"\b[\w.-]+/[\w.-]+\b", case.get("title", ""))) or "github.com/" in case.get("url", "")
    if amb and not owner_given:
        checks.append(_check("E6", "Identidade do projeto", "warn", "nome ambíguo sem owner/repo: " + ", ".join(amb)))
        reasons_hold.append("nome de projeto ambíguo")
    bad = [m for m in case.get("catalog_matches", []) if m["status"] == "not-found"]
    if bad:
        checks.append(_check("E6", "Identidade do projeto", "fail", "aponta endereço que o catálogo marcou como inexistente: " + ", ".join(m["id"] for m in bad)))
        reasons_reject.append("endereço inexistente no catálogo")
    elif not amb or owner_given:
        checks.append(_check("E6", "Identidade do projeto", "pass", "sem nome ambíguo" if not amb else "nome ambíguo, mas com owner/repo"))

    # E7 lure risk
    lure = case.get("kind") == "repository" and LURE_RE.search(text)
    lure = lure or any("lure-risk" in m.get("caveats", []) for m in case.get("catalog_matches", []))
    if lure:
        checks.append(_check("E7", "Risco de isca", "warn", "repositório de jailbreak/PoC/exploit: ler em sandbox, nunca executar"))
        reasons_hold.append("possível isca de malware")
    else:
        checks.append(_check("E7", "Risco de isca", "pass", "sem sinal de isca"))

    # E8 already known
    known = case.get("known", {})
    if known.get("rejected_in_queue"):
        checks.append(_check("E8", "Já conhecido", "fail", "rejeitado antes na fila de pesquisa: " + ", ".join(known["rejected_in_queue"])))
        reasons_reject.append("já rejeitado na fila")
    elif known.get("sources") or (known.get("records") and case.get("kind") == "vulnerability"):
        checks.append(_check("E8", "Já conhecido", "warn", "já no repositório: " + ", ".join(known.get("sources", []) + known.get("records", []))
                             + ". Enriquecer o registro existente em vez de publicar outra pista."))
        reasons_hold.append("já registrado: enriquecer " + ", ".join((known.get("records") or known.get("sources"))[:2]))
    elif known.get("records"):
        checks.append(_check("E8", "Já conhecido", "info", "cita identificadores já registrados: " + ", ".join(known["records"][:4]) + " (contexto, não duplicata)"))
    else:
        checks.append(_check("E8", "Já conhecido", "pass", "nada igual em data/"))
    if case.get("kind") == "paper" and RELEASE_RE.match(case.get("title", "")):
        checks.append(_check("E4", "Tipo de evidência", "warn", "versão de software arquivada como publicação (Zenodo/OpenAlex), não artigo"))
        reasons_hold.append("release de software indexado como artigo")

    # E9 catalog caveats
    cav = sorted({c for m in case.get("catalog_matches", []) for c in m.get("caveats", [])} - {"lure-risk"})
    if cav:
        checks.append(_check("E9", "Ressalvas do catálogo", "warn", "; ".join(ctx.caveat_text(c) for c in cav)))
        if "wire-unverified" in cav:
            reasons_hold.append("manchete não verificada pela própria fonte")

    # E10 grade
    grade = case.get("source_grade", "D")
    checks.append(_check("E10", "Grau da fonte", "pass" if grade in "AB" else "warn", f"melhor grau entre as fontes: {grade}"))
    if grade not in "AB" and len(pubs) < 2:
        reasons_hold.append(f"fonte única de grau {grade}")

    # E11 fit in the taxonomy (the explainer needs at least one technique to place the lead)
    from agent_explainer import techniques_for  # noqa: PLC0415

    fit = techniques_for(case, ctx)
    if fit:
        checks.append(_check("E11", "Encaixe na taxonomia", "pass", "técnicas prováveis: " + ", ".join(t["id"] for t in fit)))
    else:
        checks.append(_check("E11", "Encaixe na taxonomia", "warn", "nenhuma técnica LLMI-T casou; pode ser tema novo (data/technique-candidates.json)"))
        reasons_hold.append("sem encaixe na taxonomia")

    adm = admiralty(case, ev)
    if reasons_reject:
        verdict = "rejected"
    elif reasons_hold:
        verdict = "hold"
    else:
        verdict = "approved"
    confidence = "moderate" if verdict == "approved" and len(pubs) >= 2 and grade in "AB" else "low"
    status = {"claim": "claimed", "proof-of-concept": "demonstrated", "benchmark-or-lab": "demonstrated"}.get(ev, "reported")
    return {
        "verdict": verdict, "reasons": reasons_reject or reasons_hold, "checks": checks, "evidence_class": ev,
        "evidence_status": status, "confidence": confidence, "admiralty": adm,
        "citation": "fonte primária não lida: avaliação feita sobre o metadado do feed",
        "evaluated_at": now.replace(microsecond=0).isoformat().replace("+00:00", "Z"),
    }
