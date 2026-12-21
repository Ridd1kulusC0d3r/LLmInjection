#!/usr/bin/env python3
"""Product lines from the data: 24-hour flash alert, weekly brief and quarterly key judgments (stdlib only).

Each product opens with the same header (product id, TLP:CLEAR, cut-off date, consumer, decision it supports and
the PIRs it answers), a BLUF and the ICD 203 legend. Estimative language is never invented here: the judgments
shown are the ones already published in the repository (data/predictions.json, tool dossiers, the Diamond Model
and ACH conclusions), each with its ICD 203 term, numeric band and confidence, and its origin. Everything else is
counted from the datasets and cited by source id.

    python scripts/build_product_lines.py flash VULN-VITE-CVE-2026-140097 --date 2026-12-21
    python scripts/build_product_lines.py weekly --end 2026-12-20
    python scripts/build_product_lines.py quarterly --quarter 2026-Q4
    python scripts/build_product_lines.py examples         # regenerate the three example editions
    python scripts/build_product_lines.py --check           # render all three in memory and check their structure

Outputs: reports/flash/AAAA-MM-DD-<slug>.md, reports/weekly/AAAA-Www.md, reports/quarterly/AAAA-Qn.md.
Templates: reports/templates/alerta-rapido.md, resumo-semanal.md and julgamentos-trimestrais.md.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

REPORTS = ROOT / "reports"
SITE = "https://ridd1kulusc0d3r.github.io/LLmInjection/"
ICD_BANDS = {"quase sem chance": "01-05%", "muito improvável": "05-20%", "improvável": "20-45%",
             "chance equilibrada": "45-55%", "provável": "55-80%", "muito provável": "80-95%", "quase certo": "95-99%"}
CONF_PT = {"high": "alta", "moderate": "moderada", "low": "baixa", "confirmed": "alta", "medium": "moderada",
           "alta": "alta", "moderada": "moderada", "média": "moderada", "baixa": "baixa"}
EVIDENCE_PT = {"observed": "observado", "assessed": "avaliado", "reported": "relatado", "demonstrated": "demonstrado"}
LATAM = {"AR", "BO", "BR", "CL", "CO", "CR", "CU", "DO", "EC", "GT", "HN", "MX", "NI", "PA", "PE", "PY", "SV", "UY",
         "VE", "LATAM", "SOUTH-AMERICA"}
NO_LATAM = "Impacto regional não demonstrado nas fontes consultadas."
ICD_LEGEND = ("Probabilidade em termos do ICD 203 (quase sem chance 01-05%, muito improvável 05-20%, improvável 20-45%, "
              "chance equilibrada 45-55%, provável 55-80%, muito provável 80-95%, quase certo 95-99%). Confiança "
              "(baixa, moderada, alta) mede a qualidade da base, não a probabilidade. Fonte no formato Admiralty: "
              "letra = confiabilidade da fonte, número = credibilidade da informação.")
REQUIRED = {
    "flash": ["TLP:CLEAR", 'class="bluf"', "Consumidor", "Decisão apoiada", "PIR", "ICD 203", "## 1. O que aconteceu",
              "## Fontes"],
    "weekly": ["TLP:CLEAR", 'class="bluf"', "Consumidor", "Decisão apoiada", "PIR", "ICD 203", "## Por PIR",
               "## Previsões que vencem", "## Fontes"],
    "quarterly": ["TLP:CLEAR", 'class="bluf"', "Consumidor", "Decisão apoiada", "PIR", "ICD 203",
                  "## Julgamentos-chave", "## Calibração", "## Fontes"],
}
EXAMPLES = (("flash", "VULN-VITE-CVE-2026-140097", "2026-12-21"), ("weekly", "2026-12-20"), ("quarterly", "2026-Q4"))


class Data:
    def __init__(self, root: Path = ROOT):
        self.root = root

        def load(name: str):
            raw = json.loads((root / "data" / f"{name}.json").read_text(encoding="utf-8"))
            return raw.get(name, raw) if isinstance(raw, dict) and name in raw else raw

        self.load = load
        for name in ("actors", "campaigns", "incidents", "vulnerabilities", "tools", "sources", "relationships",
                     "detections", "controls", "techniques"):
            setattr(self, name, load(name))
        self.pirs = load("pirs")
        self.predictions = load("predictions")
        self.calibration = load("calibration")
        self.quality = load("quality")
        self.diamonds = load("diamond-model").get("diamonds", [])
        self.ach = load("ach").get("analyses", [])
        self.src = {s["id"]: s for s in self.sources}
        self.by_id = {r["id"]: r for name in ("actors", "campaigns", "incidents", "vulnerabilities", "tools",
                                               "detections", "controls", "techniques") for r in getattr(self, name)}

    def related(self, rid: str, rel: str | None = None, reverse: bool = False) -> list[str]:
        if reverse:
            return [r["source"] for r in self.relationships if r["target"] == rid and rel in (None, r["relationship"])]
        return [r["target"] for r in self.relationships if r["source"] == rid and rel in (None, r["relationship"])]

    def techniques_of(self, rid: str) -> list[str]:
        return sorted({t for t in self.related(rid) if t.startswith("LLMI-T")})

    def detections_for(self, rid: str) -> list[str]:
        dets = set(self.related(rid, "detects", reverse=True))
        for t in self.techniques_of(rid):
            dets |= set(self.related(t, "detects", reverse=True))
        for tool in self.related(rid, "uses-tool"):
            dets |= set(self.related(tool, "detects", reverse=True))
        text = self.by_id.get(rid, {}).get("summary", "")
        dets |= set(re.findall(r"DET-AI-\d{3}", text))
        return sorted(d for d in dets if d in self.by_id)

    def controls_for(self, rid: str) -> list[str]:
        ctrls = set(self.related(rid, "mitigated-by"))
        for t in self.techniques_of(rid):
            ctrls |= set(self.related(t, "mitigated-by"))
        return sorted(c for c in ctrls if c in self.by_id)


def cell(s) -> str:
    return str(s if s is not None else "").replace("|", "/").replace("\n", " ").strip()


def icd(term: str) -> str:
    return f"{term} ({ICD_BANDS[term]})" if term in ICD_BANDS else term


def conf(value) -> str:
    return CONF_PT.get(str(value), str(value or "não declarada"))


def sources_of(rec: dict) -> list[str]:
    return list(rec.get("source_ids") or [])


def source_table(d: Data, ids) -> list[str]:
    ids = list(dict.fromkeys(i for i in ids if i in d.src))
    if not ids:
        return ["Sem fonte registrada."]
    rows = ["| ID | Publicador | Grau | Data | Endereço |", "|---|---|---|---|---|"]
    for i in ids:
        s = d.src[i]
        grade = f"{s.get('reliability', s.get('grade', '?'))}{s.get('credibility', '')}"
        rows.append(f"| `{i}` | {cell(s.get('publisher'))} | {grade} | {s.get('published') or s.get('last_verified', '')} "
                    f"| {s.get('url', '')} |")
    return rows


def header(kind_title: str, pid: str, cut: str, consumer: str, decision: str, pirs: list[str], d: Data) -> list[str]:
    pir_txt = "; ".join(f"**{p['id']}** {p['question']}" for p in d.pirs if p["id"] in pirs) or "nenhuma"
    return [f'---\ntitle: "{kind_title}"\n---\n',
            f'<p class="rpt-head"><span>{pid}</span><span class="tlp">TLP:CLEAR</span><span>Corte {cut}</span></p>\n',
            f"**Consumidor:** {consumer}  ",
            f"**Decisão apoiada:** {decision}  ",
            f"**PIR atendidas:** {pir_txt}\n",
            f"> {ICD_LEGEND}\n"]


def published_judgments(d: Data, ids: set[str]) -> list[dict]:
    """Judgments already published about these records: predictions, tool dossiers and Diamond Model."""
    out = []
    for p in d.predictions:
        if p.get("subject") in ids:
            out.append({"text": p["statement"], "term": p["probability"]["term"], "confidence": p.get("confidence"),
                        "origin": f"`{p['id']}` ({p['origin']['file']}), vence {p['resolve_by']}"})
    for tid in sorted(i for i in ids if i.startswith("TOOL-")):
        slug = d.by_id.get(tid, {}).get("dossier_slug")
        path = d.root / "data" / "tool-dossiers" / f"{slug}.json"
        if slug and path.is_file():
            for k, j in enumerate(json.loads(path.read_text(encoding="utf-8")).get("judgments", [])):
                if any(o["text"] == j["statement"] for o in out):
                    continue
                out.append({"text": j["statement"], "term": j["probability"], "confidence": j.get("confidence"),
                            "origin": f"dossiê `{slug}` (judgments[{k}])"})
    for dm in d.diamonds:
        if dm.get("subject") in ids:
            for k, j in enumerate(dm.get("judgments", [])):
                out.append({"text": j["text"], "term": j["likelihood"], "confidence": j.get("confidence"),
                            "origin": f"`{dm['id']}` (judgments[{k}])"})
    return out


def judgment_table(js: list[dict]) -> list[str]:
    if not js:
        return ["Nenhum julgamento estimativo publicado sobre estes registros; o produto relata fatos e evidência."]
    rows = ["| Julgamento | Probabilidade | Confiança | Origem |", "|---|---|---|---|"]
    rows += [f"| {cell(j['text'])} | {icd(j['term'])} | {conf(j['confidence'])} | {j['origin']} |" for j in js]
    return rows


def latam_line(d: Data, recs: list[dict]) -> str:
    hits = [r for r in recs if set(r.get("regions") or []) & LATAM]
    if not hits:
        return NO_LATAM
    return "Registros com região latino-americana: " + ", ".join(f"`{r['id']}` ({', '.join(r['regions'])})" for r in hits) + "."


# ---------------------------------------------------------------- flash alert (24 h)

def flash(d: Data, rid: str, date: str) -> tuple[Path, str]:
    rec = d.by_id.get(rid)
    if not rec or rec.get("type") not in {"vulnerability", "incident", "campaign"}:
        raise SystemExit(f"flash: {rid} is not a vulnerability, incident or campaign")
    kind = rec["type"]
    kev = rec.get("kev_added")
    if kind == "vulnerability":
        state = f"exploração confirmada (CISA KEV em {kev})" if kev else "divulgada; exploração não confirmada"
        pirs = ["PIR-02", "PIR-03"] if rec.get("ai_relation") == "targets-ai-agents" else ["PIR-02"]
        consumer = "SOC, gestão de vulnerabilidades e times que mantêm ferramentas de desenvolvimento e agentes de IA"
        decision = "Corrigir ou isolar hoje, e se é preciso caçar sinais de comprometimento e rotacionar credenciais"
    else:
        state = f"{EVIDENCE_PT.get(rec.get('evidence_status'), rec.get('evidence_status'))}, confiança {conf(rec.get('confidence'))}"
        pirs = ["PIR-04", "PIR-05"]
        consumer = "SOC e resposta a incidentes"
        decision = "Se é preciso caçar a atividade descrita e acionar resposta hoje"
    if set(rec.get("regions") or []) & LATAM:
        pirs.append("PIR-06")
    dets, ctrls = d.detections_for(rid), d.controls_for(rid)
    tools = d.related(rid, "uses-tool")
    seq = date.replace("-", "")
    slug = re.sub(r"[^a-z0-9]+", "-", rid.lower()).strip("-")
    pid = f"LLMI-AL-{seq}-01"
    ids = ", ".join(f"`{i}`" for i in rec.get("identifiers", [])) or f"`{rid}`"
    act = []
    if kind == "vulnerability":
        fix = ", ".join(rec.get("patched") or []) or "sem versão corrigida publicada"
        act.append(f"1. **Corrigir ou isolar** `{rec.get('package')}`: versões corrigidas {fix}. Sem correção possível, "
                   "tirar o serviço da rede ou restringir o acesso a quem precisa.")
        if rec.get("ai_relation") == "targets-ai-agents":
            act.append("2. **Rotacionar** as credenciais de agentes de IA e de nuvem guardadas nas máquinas expostas, "
                       "porque é isso que a carga útil descrita na fonte procura.")
        else:
            act.append("2. **Rotacionar** as credenciais que o produto guarda, se houver sinal de acesso.")
    else:
        act.append("1. **Conferir exposição** às técnicas e ferramentas listadas abaixo.")
        act.append("2. **Rotacionar** credenciais citadas na fonte, se houver sinal de acesso.")
    act.append("3. **Procurar** com as detecções da seção 4, olhando para trás desde a data de divulgação"
               f" ({rec.get('published') or rec.get('reported') or rec.get('date') or 'ver fonte'}).")
    first_source = d.src.get((sources_of(rec) or [""])[0], {})
    bluf = (f"**{cell(rec['name'])}.** Estado: {state}. "
            f"Base: {len(sources_of(rec))} fonte(s), a primeira de {cell(first_source.get('publisher')) or 'fonte não registrada'}. "
            f"Quem mantém `{rec.get('package', 'o sistema afetado')}` deve agir nas próximas 24 horas (seção 3).")
    L = header(f"Alerta: {rec.get('package') or rec['name'][:60]} · {date}", pid, date, consumer, decision, pirs, d)
    L += [f'<div class="bluf" markdown="1">\n{bluf}\n</div>\n',
          "## 1. O que aconteceu\n", "| Campo | Valor |", "|---|---|",
          f"| Registro | `{rid}` |", f"| Identificadores | {ids} |",
          f"| Produto e versões afetadas | {cell(rec.get('package', '–'))}: {cell(', '.join(rec.get('affected') or ['–']))} |",
          f"| Gravidade declarada | {cell(rec.get('severity', '–'))} |", f"| Estado | {state} |",
          f"| Confiança no registro | {conf(rec.get('confidence'))} |", "",
          cell(rec.get("summary")), "",
          "## 2. Você está exposto?\n",
          f"Compare a versão instalada de `{rec.get('package', '–')}` com a faixa afetada acima. "
          "Use só comandos de leitura (inventário de pacotes, `npm ls`, `pip show` ou o painel do produto).\n",
          "## 3. Faça agora\n", *act, "",
          "## 4. Detecção e controles\n"]
    if dets:
        L += ["| Detecção | Nome | Estado | Telemetria |", "|---|---|---|---|"]
        L += [f"| `{x}` | {cell(d.by_id[x]['name'])} | {d.by_id[x].get('status', '')} | "
              f"{', '.join(d.by_id[x].get('telemetry', []))} |" for x in dets]
    else:
        L.append("Sem detecção do repositório ligada a este registro.")
    if ctrls:
        L += ["", "Controles: " + ", ".join(f"`{c}` {cell(d.by_id[c]['name'])}" for c in ctrls) + "."]
    if tools:
        L += ["", "Ferramentas ligadas: " + ", ".join(f"`{t}`" for t in tools) + "."]
    L += ["", "## 5. Julgamentos\n", *judgment_table(published_judgments(d, {rid, *tools})), "",
          "## 6. Indicadores\n",
          "Indicadores só entram com proveniência, tier e validade (`detections/iocs/`, docs/IOC-LIFECYCLE.md). "
          "Nenhum indicador deste caso está no repositório.\n",
          "## 7. Brasil e América Latina\n", latam_line(d, [rec]), "",
          "## Fontes\n", *source_table(d, sources_of(rec)), "",
          "## Retroalimentação\n",
          f"Registro de origem: `{rid}`. Entra no resumo semanal seguinte. Correções: abrir issue citando `{pid}`.", ""]
    return REPORTS / "flash" / f"{date}-{slug}.md", "\n".join(L)


# ---------------------------------------------------------------- weekly brief

def _date_of(rec: dict) -> str:
    for k in ("reported", "kev_added", "published", "date", "first_seen"):
        v = str(rec.get(k) or "")
        if len(v) == 10:
            return v
    return ""


def _in(rec_date: str, start: str, end: str) -> bool:
    return bool(rec_date) and start <= rec_date <= end


def pir_matches(d: Data, pir: dict, recs: list[dict]) -> list[dict]:
    techs = set(pir.get("techniques") or [])
    out = []
    for r in recs:
        regional = bool(set(r.get("regions") or []) & LATAM)
        if pir["id"] in ("PIR-01", "PIR-06") and not regional:
            continue
        if pir["id"] == "PIR-02" and not r.get("kev_added"):
            continue  # the PIR asks what is being exploited: KEV entries only
        if pir["id"] == "PIR-04" and not d.related(r["id"], "conducts", reverse=True) \
                and not d.related(r["id"], "attributed-to"):
            continue
        if pir["id"] == "PIR-06" or pir["id"] == "PIR-02" or not techs or set(d.techniques_of(r["id"])) & techs:
            out.append(r)
    return out


def weekly(d: Data, end: str) -> tuple[Path, str]:
    e = dt.date.fromisoformat(end)
    start = (e - dt.timedelta(days=6)).isoformat()
    iso = e.isocalendar()
    tag = f"{iso[0]}-W{iso[1]:02d}"
    recs = [r for name in ("incidents", "campaigns", "vulnerabilities") for r in getattr(d, name)
            if _in(_date_of(r), start, end)]
    recs.sort(key=lambda r: (_date_of(r), r["id"]))
    kev = [r for r in recs if r.get("kev_added") and _in(r["kev_added"], start, end)]
    by_type = Counter(r["type"] for r in recs)
    pir_rows = {p["id"]: pir_matches(d, p, recs) for p in d.pirs}
    touched = [p for p in d.pirs if pir_rows[p["id"]]]
    horizon = (e + dt.timedelta(days=45)).isoformat()
    due = [p for p in d.predictions if p["status"] == "open" and p["resolve_by"] <= horizon]
    single = [r for r in recs if len(sources_of(r)) <= 1]
    pid = f"LLMI-WB-{tag}"
    bluf = (f"Entre {start} e {end} entraram {len(recs)} registros datados na janela "
            f"(incidentes: {by_type.get('incident', 0)}; campanhas: {by_type.get('campaign', 0)}; "
            f"vulnerabilidades: {by_type.get('vulnerability', 0)}, das quais {len(kev)} no CISA KEV). "
            f"{len(touched)} de {len(d.pirs)} PIR receberam evidência nova. "
            f"{len(single)} dos {len(recs)} registros têm uma fonte só; leia o estado da evidência antes de agir.")
    L = header(f"Resumo semanal · {tag}", pid, end, "Liderança de segurança, SOC e gestão de risco",
               "Onde pôr esforço de correção e caça na próxima semana, e que PIR precisam de mais coleta",
               [p["id"] for p in touched], d)
    L += [f'<div class="bluf" markdown="1">\n{bluf}\n</div>\n', "## Números da semana\n", "| Medida | Valor |", "|---|---|",
          f"| Registros datados na janela | {len(recs)} |", f"| Entradas novas no CISA KEV | {len(kev)} |",
          f"| Vulnerabilidades divulgadas sem exploração confirmada | {by_type.get('vulnerability', 0) - len(kev)} |",
          f"| Registros com uma fonte só | {len(single)} |",
          f"| Registros com região latino-americana | {sum(bool(set(r.get('regions') or []) & LATAM) for r in recs)} |", "",
          "## Por PIR\n"]
    for p in d.pirs:
        rows = pir_rows[p["id"]]
        L.append(f"### {p['id']} · {p['question']}\n")
        if not rows:
            L.append("Sem evidência nova nas fontes consultadas nesta janela.\n")
            continue
        L += ["| Data | Registro | Evidência | Confiança | Fontes |", "|---|---|---|---|---|"]
        for r in rows:
            ev = EVIDENCE_PT.get(r.get("evidence_status")) or (f"KEV {r['kev_added']}" if r.get("kev_added") else "divulgada")
            L.append(f"| {_date_of(r)} | `{r['id']}` {cell(r['name'])} | {ev} | {conf(r.get('confidence'))} | "
                     f"{', '.join(f'`{s}`' for s in sources_of(r))} |")
        L.append("")
    if kev:
        L += ["## Corrigir primeiro\n", "| KEV desde | Registro | Pacote | Corrigida em |", "|---|---|---|---|"]
        L += [f"| {r['kev_added']} | `{r['id']}` | {cell(r.get('package'))} | {cell(', '.join(r.get('patched') or []))} |"
              for r in sorted(kev, key=lambda r: r["kev_added"])]
        L.append("")
    L += ["## Previsões que vencem\n",
          f"Previsões abertas do registro (data/predictions.json) com prazo até {horizon}:\n"]
    if due:
        L += ["| Previsão | Probabilidade | Confiança | Vence |", "|---|---|---|---|"]
        L += [f"| `{p['id']}` {cell(p['statement'])} | {icd(p['probability']['term'])} | {conf(p.get('confidence'))} "
              f"| {p['resolve_by']} |" for p in sorted(due, key=lambda p: (p["resolve_by"], p["id"]))]
    else:
        L.append("Nenhuma.")
    L += ["", "## Brasil e América Latina\n", latam_line(d, recs), "",
          "## Fontes\n", *source_table(d, [s for r in recs for s in sources_of(r)]), "",
          "## Retroalimentação\n",
          f"Gerado por `scripts/build_product_lines.py weekly --end {end}`. As tendências de sinal da semana ficam em "
          f"`reports/trends/` (`build_weekly.py`). Correções: abrir issue citando `{pid}`.", ""]
    return REPORTS / "weekly" / f"{tag}.md", "\n".join(L)


# ---------------------------------------------------------------- quarterly key judgments

def quarter_bounds(q: str) -> tuple[str, str]:
    m = re.fullmatch(r"(\d{4})-Q([1-4])", q)
    if not m:
        raise SystemExit("quarter must look like 2026-Q4")
    y, n = int(m.group(1)), int(m.group(2))
    start = dt.date(y, 3 * n - 2, 1)
    end = dt.date(y + (n == 4), 1 if n == 4 else 3 * n + 1, 1) - dt.timedelta(days=1)
    return start.isoformat(), end.isoformat()


def quarterly(d: Data, q: str) -> tuple[Path, str]:
    start, end = quarter_bounds(q)
    cut = min(end, str(d.quality["meta"]["as_of"]))
    recs = [r for name in ("incidents", "campaigns", "vulnerabilities") for r in getattr(d, name)
            if _in(_date_of(r), start, end)]
    by_type = Counter(r["type"] for r in recs)
    tool_use = Counter(t for r in recs for t in d.related(r["id"], "uses-tool"))
    open_preds = sorted((p for p in d.predictions if p["status"] == "open"), key=lambda p: (p["resolve_by"], p["id"]))
    cal = d.calibration
    qs = d.quality["summary"]
    pid = f"LLMI-QKJ-{q}"
    top_tools = ", ".join(f"`{t}` ({n})" for t, n in tool_use.most_common(5)) or "nenhuma"
    bluf = (f"No {q} (até {cut}) entraram {len(recs)} registros datados (incidentes: {by_type.get('incident', 0)}; "
            f"campanhas: {by_type.get('campaign', 0)}; vulnerabilidades: {by_type.get('vulnerability', 0)}). "
            f"As ferramentas mais ligadas a esses casos são {top_tools}. "
            f"O repositório tem {len(open_preds)} previsões abertas e {cal['brier_resolved']} resolvidas; "
            "a calibração ainda não pode ser medida." if not cal["brier_resolved"] else
            f"No {q} (até {cut}) entraram {len(recs)} registros datados. Brier {cal['brier']} em {cal['brier_resolved']} previsões resolvidas.")
    L = header(f"Julgamentos-chave do trimestre · {q}", pid, cut, "Diretoria de segurança, risco e conselho",
               "Prioridades de investimento em detecção, controle e coleta para o trimestre seguinte",
               [p["id"] for p in d.pirs], d)
    L += [f'<div class="bluf" markdown="1">\n{bluf}\n</div>\n', "## Julgamentos-chave\n",
          "Conclusões das análises de hipóteses concorrentes (data/ach.json):\n",
          "| Análise | Conclusão | Probabilidade | Confiança |", "|---|---|---|---|"]
    for a in d.ach:
        c = a.get("conclusion") or {}
        L.append(f"| `{a['id']}` {cell(a.get('question') or a.get('title') or '')} | {cell(c.get('text'))} | "
                 f"{icd(c.get('likelihood', ''))} | {conf(c.get('confidence'))} |")
    L += ["", "Previsões abertas (data/predictions.json), pela data de vencimento:\n",
          "| Previsão | Probabilidade | Confiança | Vence | Origem |", "|---|---|---|---|---|"]
    L += [f"| `{p['id']}` {cell(p['statement'])} | {icd(p['probability']['term'])} | {conf(p.get('confidence'))} | "
          f"{p['resolve_by']} | {p['origin']['file']} |" for p in open_preds]
    L += ["", "## O trimestre em números\n", "| Medida | Valor |", "|---|---|",
          f"| Incidentes datados no trimestre | {by_type.get('incident', 0)} |",
          f"| Campanhas datadas no trimestre | {by_type.get('campaign', 0)} |",
          f"| Vulnerabilidades publicadas ou no KEV no trimestre | {by_type.get('vulnerability', 0)} |",
          f"| Registros com região latino-americana | {sum(bool(set(r.get('regions') or []) & LATAM) for r in recs)} |", "",
          "## Calibração\n",
          f"Previsões: {cal['counts']['total']} ({cal['counts']['open']} abertas, {cal['counts']['resolved-true']} "
          f"confirmadas, {cal['counts']['resolved-false']} não confirmadas, {cal['counts']['void']} anuladas). "
          f"Brier: {cal['brier'] if cal['brier'] is not None else 'sem previsões resolvidas'}. "
          "Detalhe por termo do ICD 203 em data/calibration.json.\n",
          "## Qualidade da base\n",
          f"{round(qs['single_source_share'] * 100)}% dos {qs['records']} registros têm uma fonte só e "
          f"{round(qs['single_publisher_share'] * 100)}% um publicador só; os cinco maiores publicadores somam "
          f"{round(qs['top5_publisher_share'] * 100)}% das citações. {qs['iocs_past_valid_until']} indicadores "
          "passaram da validade. Detalhe em data/quality.json.\n",
          "## Por PIR\n", "| PIR | Pergunta | Registros no trimestre |", "|---|---|---|"]
    L += [f"| {p['id']} | {cell(p['question'])} | {len(pir_matches(d, p, recs))} |" for p in d.pirs]
    L += ["", "## Brasil e América Latina\n", latam_line(d, recs), "",
          "## Fontes\n",
          *source_table(d, [s for p in open_preds for s in p.get("sources", [])]), "",
          "## Retroalimentação\n",
          f"Gerado por `scripts/build_product_lines.py quarterly --quarter {q}`. Cada previsão é conferida no "
          "vencimento e marcada em data/predictions.json; a próxima edição traz o placar. "
          f"Correções: abrir issue citando `{pid}`.", ""]
    return REPORTS / "quarterly" / f"{q}.md", "\n".join(L)


def check_text(kind: str, text: str) -> list[str]:
    err = [f"{kind}: missing {m!r}" for m in REQUIRED[kind] if m not in text]
    for bad in ("A PREENCHER", "A VERIFICAR", 'class="injected"', "None |", "| None"):
        if bad in text:
            err.append(f"{kind}: contains {bad!r}")
    return err


def render(d: Data, spec: tuple) -> tuple[Path, str]:
    kind = spec[0]
    if kind == "flash":
        return flash(d, spec[1], spec[2])
    if kind == "weekly":
        return weekly(d, spec[1])
    return quarterly(d, spec[1])


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("product", nargs="?", choices=["flash", "weekly", "quarterly", "examples"])
    ap.add_argument("record", nargs="?", help="flash: VULN-, INCIDENT- or CAMPAIGN- id")
    ap.add_argument("--date", default=None, help="flash: edition date (default: data/stats.json as_of)")
    ap.add_argument("--end", default=None, help="weekly: last day of the window")
    ap.add_argument("--quarter", default=None, help="quarterly: e.g. 2026-Q4")
    ap.add_argument("--check", action="store_true", help="render the examples in memory and check their structure")
    a = ap.parse_args(argv)
    d = Data()
    as_of = str(d.quality["meta"]["as_of"])
    if a.check:
        err = []
        for spec in EXAMPLES:
            path, text = render(d, spec)
            err += check_text(spec[0], text)
            if path.is_file():
                err += [f"{path.relative_to(ROOT)}: {e}" for e in check_text(spec[0], path.read_text(encoding="utf-8"))]
        if err:
            print("product lines:\n  " + "\n  ".join(err), file=sys.stderr)
            return 1
        print("product lines OK (flash, weekly, quarterly)")
        return 0
    if a.product == "examples":
        specs = EXAMPLES
    elif a.product == "flash":
        if not a.record:
            ap.error("flash needs a record id")
        specs = (("flash", a.record, a.date or as_of),)
    elif a.product == "weekly":
        specs = (("weekly", a.end or (dt.date.fromisoformat(as_of) - dt.timedelta(days=1)).isoformat()),)
    elif a.product == "quarterly":
        if not a.quarter:
            t = dt.date.fromisoformat(as_of)
            a.quarter = f"{t.year}-Q{(t.month - 1) // 3 + 1}"
        specs = (("quarterly", a.quarter),)
    else:
        ap.error("choose a product or --check")
    for spec in specs:
        path, text = render(d, spec)
        err = check_text(spec[0], text)
        if err:
            print("\n".join(err), file=sys.stderr)
            return 1
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
