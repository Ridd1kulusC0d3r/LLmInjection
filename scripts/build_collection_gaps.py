#!/usr/bin/env python3
"""Collection gaps register: keep data/collection-gaps.json in step with every gap the repository already states, and
render its block in docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md (stdlib only).

    python3 scripts/build_collection_gaps.py          # register new gaps, refresh computed texts, write the block
    python3 scripts/build_collection_gaps.py --check  # fail if a gap is unregistered, an origin vanished or the block is stale

Origins harvested (scripts/cti_products.py harvest_gaps): diamond gaps, ACH gaps, tool-dossier gaps, and the gaps
scripts/cti_model.py renders (kill-chain phases without description, empty infrastructure vertex, hunts and IOAs
without a detection). A new origin becomes a new CG entry with starting values set by the keyword rules below and
"review": "pendente"; the analyst then edits pir, why, collection fields and priority in the data file, and the
builder keeps those edits. Several origins can share one entry (the same gap found twice); no origin is dropped.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cti_products as P  # noqa: E402

OUT = P.DATA / "collection-gaps.json"

# Starting values for a newly harvested gap. Order matters: the first match wins.
PIR_RULES = [
    (r"brasil|brasileir|latam|américa latina", r"pix|open finance|banc|financ|fintech|pagament|console|\basns?\b|framework|artex|cairn|cyberstrike", "PIR-01"),
    (r"brasil|brasileir|latam|américa latina|paraguai|argentin|cert\.br|ctir", None, "PIR-06"),
    (r"\bcve\b|cve-|ghsa|advisory|vers(ão|ões)|patch|correç|zero-day|\bkev\b|vulnerab", None, "PIR-02"),
    (r"chave|segredo|credencia|token|senha|\bkey\b|oauth", None, "PIR-03"),
    (r"injeç|\bmcp\b|skill|prompt|memória|contra-injeç|agente.*(alvo|vítima)", None, "PIR-05"),
]
TYPE_RULES = [
    (r"não lid|403|\bpdf\b|original|não traz|paywall", "fonte-primária", "Ler o original (advisory, relatório ou PDF) quando acessível e registrar em data/sources.json."),
    (r"telemetria|\blog|tráfego|escapa|det-ai|detecç|regra de partida|ioa sem", "telemetria", "Telemetria do defensor (EDR, proxy, WAF, nuvem) ou de parceiro que rode a regra ou a caçada."),
    (r"expost|console|\basn|honeypot|varredura|shodan|censys|onyphe", "varredura", "Varredura passiva de exposição (rastreador offensive.agency e ONYPHE, Censys)."),
    (r"\bioc|hash|indicador|infraestrutura|kill chain|vértice", "parceiro", "Compartilhamento com CERT ou fornecedor que publicou o caso (IOCs, infraestrutura, TTPs)."),
]
TYPE_DEFAULT = ("feed", "Feeds de coleta do repositório (digest diário e radar), com leitura do original antes de promover.")
FEEDS_BY_TYPE = {"fonte-primária": ["FEED-LLMI-DAILY-DIGEST"], "telemetria": ["FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS"],
                 "varredura": ["FEED-OFFENSIVE-AGENCY-STATS"], "parceiro": ["FEED-AI-ACTOR-TRACKER"], "feed": ["FEED-LLMI-DAILY-DIGEST"]}
ORIGIN_LABEL = {"data/diamond-model.json": "diamante", "data/ach.json": "ACH", "scripts/cti_model.py": "modelo CTI"}


def starting_pir(text: str, context: str = "", hint: str | None = None) -> str:
    if hint:
        return hint
    for t in (text.lower(), context.lower()):
        for pat, also, pir in PIR_RULES:
            if re.search(pat, t) and (also is None or re.search(also, t)):
                return pir
    return "PIR-04"


def starting_type(text: str) -> tuple[str, str]:
    t = text.lower()
    for pat, kind, src in TYPE_RULES:
        if re.search(pat, t):
            return kind, src
    return TYPE_DEFAULT


def why(o: dict, pir: dict) -> str:
    if o["file"].startswith("data/tool-dossiers/"):
        q = f" Pergunta do dossiê: {o['context']}" if o.get("context") else ""
        return f"Limita o dossiê {o.get('name') or o['subject']} e a resposta da {pir['id']} ({pir['question']}).{q}"
    if o["file"] == "data/ach.json":
        return f"Impede separar as hipóteses da {o['subject']} ({o['context']}); afeta a {pir['id']}."
    if o["pointer"].startswith("killchain."):
        return f"Sem essas fases não há como montar detecção e caça para toda a cadeia de {o['context']}; afeta a {pir['id']}."
    if o["pointer"].startswith(("hunt.", "ioa.")):
        return f"Comportamento descrito sem regra que o detecte: a caça depende de consulta manual. Afeta a {pir['id']}."
    return f"Limita os julgamentos do diamante {o['context']}; afeta a {pir['id']}."


def new_entry(o: dict, pirs: dict[str, dict], n: int) -> dict:
    pid = starting_pir(o["text"], o.get("context", ""), o.get("pir_hint"))
    kind, src = starting_type(o["text"])
    refs = [o["subject"]] if o.get("subject") and re.match(r"^(TOOL|CAMPAIGN|ACTOR|INCIDENT|HUNT|ACH|HUB)-", o["subject"]) else []
    return {"id": f"CG-{n:03d}", "pir": pid, "unknown": o["text"], "why": why(o, pirs[pid]), "collection_type": kind,
            "collection_source": src, "feeds": FEEDS_BY_TYPE[kind], "priority": pirs[pid]["priority"], "status": "aberta",
            "review": "pendente", "refs": [r for r in refs if not r.startswith("HUB-")], "origin": [dict(file=o["file"], pointer=o["pointer"], text=o["text"])]}


def sync(doc: dict, harvested: list[dict], pirs: dict[str, dict]) -> tuple[dict, int]:
    have = {P.origin_key(o): (r, o) for r in doc["gaps"] for o in r["origin"]}
    n = max((int(r["id"][3:]) for r in doc["gaps"]), default=0)
    added = 0
    for o in harvested:
        k = P.origin_key(o)
        if k in have:
            r, cur = have[k]
            if o["file"] == "scripts/cti_model.py" and cur["text"] != o["text"]:
                cur["text"] = o["text"]
                if r.get("review") == "pendente":
                    r["unknown"] = o["text"]
            continue
        n += 1
        added += 1
        e = new_entry(o, pirs, n)
        doc["gaps"].append(e)
        have[k] = (e, e["origin"][0])
    return doc, added


def render(doc: dict, pirs: dict[str, dict]) -> str:
    rows = doc["gaps"]
    origins = sum(len(r["origin"]) for r in rows)
    pend = sum(r.get("review") == "pendente" for r in rows)
    by_pir = {p: [r for r in rows if r["pir"] == p] for p in pirs}
    L = [f"{len(rows)} lacunas consolidadas de {origins} origens em {doc['meta']['as_of']}; "
         + ", ".join(f"{p} {len(v)}" for p, v in by_pir.items()) + f". {pend} entradas ainda com valores iniciais da regra de palavras-chave (revisão pendente).", ""]
    for p, rs in by_pir.items():
        if not rs:
            continue
        L += [f"### {p}: {P.cell(pirs[p]['question'])}", "", "| Lacuna | O que não sabemos | Por que importa | Coleta que fecharia | Prioridade | Situação | Origem |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
        for r in rs:
            org = "; ".join(f"{ORIGIN_LABEL.get(o['file'], o['file'].split('/')[-1])} `{o['pointer']}`" for o in r["origin"])
            L.append(f"| **{r['id']}** | {P.cell(r['unknown'])} | {P.cell(r['why'])} | {r['collection_type']}: {P.cell(r['collection_source'])} | "
                     f"{r['priority']} | {r['status']}{' (revisão pendente)' if r.get('review') == 'pendente' else ''} | {P.cell(org)} |")
        L.append("")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    pirs = {p["id"]: p for p in P.load("pirs")["pirs"]}
    harvested = P.harvest_gaps()
    doc = P.load("collection-gaps") or {"meta": {}, "gaps": []}
    if not a.check:
        doc, added = sync(doc, harvested, pirs)
        OUT.write_text(P.dump(doc), encoding="utf-8")
        if added:
            print(f"collection-gaps: {added} new gap(s) registered with review pendente")
    errs = P.validate_cg(doc, list(pirs), P.ref_index(), harvested)
    for e in errs:
        print("ERROR", e)
    if errs:
        return 1
    if not P.write_or_check_block("cg", render(doc, pirs), a.check):
        print("ERROR docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md block cti:cg is stale; run scripts/build_collection_gaps.py")
        return 1
    print(f"collection-gaps: {len(doc['gaps'])} gaps cover {len(harvested)} harvested origins OK" + ("" if a.check else "; data and block written"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
