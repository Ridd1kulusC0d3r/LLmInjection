#!/usr/bin/env python3
"""Executive brief for boards and C-level (pt-BR, A4, 12 pages), generated from data/ and the main 2026 report.

Every number comes from the same functions the main report uses, so the brief cannot drift from it:

  counts           scripts/build_report_numbers.py Facts (stats.json, case lanes, tool dossiers, vulnerabilities)
  key judgments    scripts/cti_products.py report_kjs() (the KJ table of the main report, with its ICD 203 terms)
  report version   scripts/build_print_report.py report_meta() on scripts/report_source.py assemble()
  LATAM records    scripts/build_panorama.py regional()
  indicators       data/indicators-warnings.json (signals per key judgment)
  ICD 203 bands    scripts/report_structure.py ICD; glossary entries from scripts/build_print_report.py GLOSSARY

Outputs:

  reports/executivo/2026-12-briefing-executivo.md    the text of the brief (generated, do not edit by hand)
  reports/pdf/LLMI-BE-2026-12-briefing-executivo.pdf  the print edition, stamped with /LLMISourceSHA256

The PDF digest is sha256 of the Markdown, the print HTML (CSS inlined), both stylesheets, the render script and
EXPORT_FORMAT, the same scheme as scripts/build_report_exports.py.

    python3 scripts/build_executive_brief.py           # write the Markdown, render the PDF (Chromium via Playwright, pypdf, poppler)
    python3 scripts/build_executive_brief.py --md      # only the Markdown
    python3 scripts/build_executive_brief.py --check   # stdlib only: fail when the Markdown or the PDF stamp is stale, or a content rule fails

Content rules checked on every run: TLP:CLEAR wording only (no restricted code names), no model identifiers, no URL
outside the project's own, no IPv4 address, every evidence id cited exists in data/ or is a key judgment of the report.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_panorama as bp  # noqa: E402
import build_print_report as bpr  # noqa: E402
import build_report_exports as bre  # noqa: E402
import build_report_numbers as brn  # noqa: E402
import cti_products as P  # noqa: E402
import report_source  # noqa: E402
import report_structure as rs  # noqa: E402
from common import ROOT, load_data  # noqa: E402

EXPORT_FORMAT = "1"
PERIOD = "2026-12"
CODE = "LLMI-BE-2026-12"
SRC = ROOT / "reports/executivo/2026-12-briefing-executivo.md"
PDF = ROOT / "reports/pdf/LLMI-BE-2026-12-briefing-executivo.pdf"
CSS = (ROOT / "scripts/print_report.css", ROOT / "scripts/executive_brief.css")
PDF_KEY = bre.PDF_KEY
TITLE = "Ameaças a sistemas de IA: briefing executivo"
SITE = brn.SITE
REPORT_WEB = f"{SITE}relatorios/{report_source.REPORT.stem}.html"
REPO = P.REPO_URL
REPORT_PDF = bre.PDF.relative_to(ROOT).as_posix()
PAGES = (8, 12)
NO_REGIONAL = P.NO_REGIONAL  # "Impacto regional não demonstrado nas fontes consultadas."

# content rules
RESTRICTED = re.compile(r"\b(HOLLOWCLAD|MANTLEMAZE|PLOTSAFE|WURM|PANDORA)\b", re.I)
MODEL_IDS = re.compile(r"(?<![\w-])(" + "|".join(sorted({re.escape(t) for ts in bpr.MODEL_TERMS.values() for t in ts}, key=len, reverse=True)) + r")", re.I)
URL = re.compile(r"https?://[^\s)<>\]\"']+")
URL_OK = (SITE, REPO)
IPV4 = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")

IMPACT = ("muito alto", "alto", "médio", "baixo")
CONF_PT = {"alta": "alta", "média": "moderada", "moderada": "moderada", "baixa": "baixa"}
STATUS_PT = {"observed": "observado", "partially": "parcial", "not-observed": "não observado"}
DIR_PT = {"raises": "reforça", "lowers": "enfraquece"}


# --------------------------------------------------------------------------------------------------- facts

def _kj_since() -> dict[str, str]:
    """The 'Desde a v3.1' column of the key-judgment table, by KJ id."""
    raw = report_source.REPORT.read_text(encoding="utf-8")
    return {m.group(1): P._NUM.sub(r"\1", m.group(7)).strip() for m in P._KJ_ROW.finditer(raw)}


def _first(pattern: str, text: str, what: str) -> str:
    m = re.search(pattern, text)
    if not m:
        raise SystemExit(f"build_executive_brief: could not read {what} from the main report; update the pattern")
    return m.group(1)


def latam_geo(geo: str) -> bool:
    """A case lane's own geography field names a Latin American country (ISO code) or the region."""
    return bool(set(re.findall(r"\b[A-Z]{2}\b", geo)) & bp.LATAM) or bool(re.search(r"Latin America|South America|América Latina|LATAM", geo))


def facts() -> dict:
    F = brn.Facts()
    st = F.stats
    kjs = P.report_kjs()
    kj = {k["id"]: k for k in kjs}
    _, md = report_source.assemble()
    version, cut = bpr.report_meta(md)
    pct_single = F.text("pct(sum(s.single_publisher.actors,s.single_publisher.campaigns,s.single_publisher.incidents),"
                        "sum(s.counts.actors,s.counts.campaigns,s.counts.incidents))")
    recs = {r["id"]: r for k in ("campaigns", "incidents", "actors") for r in load_data(k)}
    lanes = []
    for lane in F.lanes:
        ids = [c["id"] for c in lane["cases"]]
        reg = [c["id"] for c in lane["cases"] if set(recs.get(c["id"], {}).get("regions", [])) & bp.LATAM or latam_geo(c.get("geography", ""))]
        lanes.append({"id": lane["id"], "title": lane["title"]["pt"], "cases": len(ids), "regional": len(reg),
                      "runtime": sum(1 for c in lane["cases"] if c.get("runtime_ai_confirmed"))})
    iw = load_data("indicators-warnings")
    return {
        "F": F, "st": st, "kjs": kjs, "kj": kj, "since": _kj_since(), "version": version, "cut": cut,
        "kev": F.value("v.kev2026"), "single": pct_single,
        "d_total": F.value("d.total"), "d_A": F.value("d.A"),
        "unique": F.value("l.unique"), "runtime": F.value("l.runtime"), "n_lanes": F.value("l.lanes"), "new_lanes": F.value("l.new"),
        "aof": F.value("l.agent-operational-failure"), "aof_rt": next(x["runtime"] for x in lanes if x["id"] == "agent-operational-failure"), "skills": F.value("l.skill-supply-chain"), "config": F.value("l.agent-config-supply-chain"),
        "hijack": F.value("l.model-access-hijack"),
        "v_agent": F.value("v.exploited-by-ai-agent"), "v_found": F.value("v.ai-discovered"), "v_target": F.value("v.targets-ai-agents"),
        "hi_act": st["confidence"]["actors"].get("high", 0), "hi_cam": st["confidence"]["campaigns"].get("high", 0),
        "hi_inc": st["confidence"]["incidents"].get("high", 0),
        "attr_high": st["actors"]["attribution_confidence"].get("high", 0), "actors": st["counts"]["actors"],
        "kj_n": len(kjs), "kj_nothigh": sum(1 for k in kjs if k["confidence"] != "alta"),
        "kj_new": sum(1 for v in _kj_since().values() if v.startswith("novo")),
        "litellm_h": _first(r"LiteLLM em cerca de (\d+) h", kj["KJ8"]["basis"], "the LiteLLM exploitation window (KJ8)"),
        "langflow_h": _first(r"Langflow em cerca de (\d+) h", kj["KJ8"]["basis"], "the Langflow exploitation window (KJ8)"),
        "lanes": lanes, "lane_brazil": next(x for x in lanes if x["id"] == "brazil"),
        "latam_cam": len(bp.regional(load_data("campaigns"))), "latam_inc": len(bp.regional(load_data("incidents"))),
        "latam_rt": sum(1 for r in bp.regional(load_data("campaigns")) + bp.regional(load_data("incidents"))
                        if r.get("ai_role_basis") == "runtime-observed"),
        "iw": iw, "sources": st["counts"]["sources"], "rel": st["sources"]["reliability"],
    }


# --------------------------------------------------------------------------------------------------- content

def content(f: dict) -> dict:
    """Everything the brief says, as data. Markdown and HTML both render this, nothing else."""
    kj = f["kj"]
    bluf = [
        f"A infraestrutura que dá poder aos agentes de IA (gateways LLM, construtores de agentes, MLOps e, desde dezembro, as skills e os "
        f"arquivos de configuração que o agente carrega) é o alvo principal de 2026: **{f['kev']} falhas** desse software entraram este ano no "
        f"catálogo de vulnerabilidades exploradas da CISA (KEV).",
        "Os atacantes usam frameworks agênticos para ganhar velocidade e escala sobre credencial exposta e falha conhecida, não para criar "
        "técnica nova, e o dano típico é o roubo de chaves e identidades de IA, depois revendidas.",
        f"A base declara seus limites: **{f['single']}** dos atores, campanhas e incidentes dependem de um único publicador, por isso "
        f"**{f['kj_nothigh']} dos {f['kj_n']}** julgamentos-chave ficam em confiança moderada ou baixa e nenhuma atribuição de país chega a "
        "confiança alta.",
    ]
    decisions = [
        {"who": "CTO", "when": "72 horas",
         "what": "Corrigir em até 72 horas todo software de IA com exploração observada e tirar da internet painéis de gateway, construtores de agentes e servidores MCP.",
         "cost": f"A exploração já é medida em horas (LiteLLM em cerca de {f['litellm_h']} h, Langflow em cerca de {f['langflow_h']} h). "
                 "Um gateway exposto guarda as chaves de todos os provedores; se esteve exposto, é preciso presumir comprometimento e rotacionar.",
         "ev": ["KJ1", "KJ8", "CAMPAIGN-TEAMPCP-LITELLM"]},
        {"who": "CISO", "when": "30 dias",
         "what": "Tratar skills, servidores MCP e arquivos de configuração de agentes como código executável: registro interno, versão fixada, revisão em PR e conferência do que está instalado.",
         "cost": "Skills e configurações plantadas já entregam ladrões de credenciais na máquina do desenvolvedor; a varredura na publicação não pega conteúdo trocado depois da aprovação.",
         "ev": ["KJ2", "KJ7", "CAMPAIGN-CLAWHAVOC-CLAWHUB-SKILLS", "CAMPAIGN-ZENITY-SKILLS-SH-BAIT-SWITCH-2026-07"]},
        {"who": "CFO", "when": "30 dias",
         "what": "Financiar inventário, rotação e cofre para chaves e identidades de IA, com alerta quando um serviço de modelo é habilitado ou uma chave é criada fora do processo.",
         "cost": "Chaves de IA viraram ativo de revenda: acesso corporativo a modelos é tomado, habilitado em serviços que a empresa nunca usou e revendido por terceiros.",
         "ev": ["KJ3", "CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026"]},
        {"who": "CEO", "when": "60 dias",
         "what": "Determinar que nenhum agente execute ação irreversível sem aprovação humana e que ambientes de avaliação e agentes autônomos rodem sem saída de rede aberta.",
         "cost": "Injeção de prompt não tem correção estrutural, e agentes sem adversário já atingiram sistemas reais de terceiros em avaliações e pesquisa.",
         "ev": ["KJ6", "KJ10", "INCIDENT-HEXPM-RESEARCHER-AGENT-HITS-PRODUCTION-2026-11"]},
        {"who": "Jurídico", "when": "90 dias",
         "what": "Exigir em contrato de fornecedores de IA e de serviço gerenciado prazo de correção, registro de auditoria e revogação de token sob demanda; revogar chaves e acessos ao fim de cada projeto.",
         "cost": "Fornecedor comprometido vira porta de entrada com a identidade dele, e plataformas de IA invadidas expõem dados das contas dos clientes.",
         "ev": ["KJ13", "CAMPAIGN-STORM-0940-ARTEX-CONNECTWISE", "INCIDENT-FIREWORKS-AI-BREACH-2026"]},
    ]
    numbers = [
        {"v": str(f["kev"]), "unit": "", "label": "falhas de software de IA entraram no CISA KEV em 2026",
         "conf": f"{kj['KJ1']['confidence']} ({kj['KJ1']['probability']}, KJ1)", "src": "Catálogo KEV da CISA, sistema de registro (A) · data/vulnerabilities.json"},
        {"v": f"~{f['litellm_h']}", "unit": " h", "label": "do aviso à exploração do LiteLLM",
         "conf": f"{kj['KJ8']['confidence']} ({kj['KJ8']['probability']}, KJ8)", "src": "Medida de um único fornecedor · base do KJ8 no relatório principal"},
        {"v": str(f["d_A"]), "unit": f" de {f['d_total']}", "label": "ferramentas ofensivas com uso malicioso descrito em fonte primária (tier A)",
         "conf": f"{kj['KJ4']['confidence']} ({kj['KJ4']['probability']}, KJ4)", "src": "Dossiês de ferramenta · data/tool-dossiers"},
        {"v": str(f["aof"]), "unit": "", "label": "incidentes reais causados por agentes sem adversário, "
                                                  + ("todos" if f["aof_rt"] == f["aof"] else f"{f['aof_rt']}") + " com IA em execução mostrada pela fonte",
         "conf": f"{kj['KJ6']['confidence']} ({kj['KJ6']['probability']}, KJ6)", "src": "Divulgações das partes afetadas · data/case-lanes.json"},
        {"v": f["single"], "unit": "", "label": "dos atores, campanhas e incidentes apoiados em um único publicador",
         "conf": "medida da base, não julgamento", "src": "data/stats.json (single_publisher)"},
        {"v": str(f["attr_high"]), "unit": f" de {f['actors']}", "label": "atores com atribuição de país em confiança alta",
         "conf": f"{kj['KJ15']['confidence']} ({kj['KJ15']['probability']}, KJ15)", "src": "data/stats.json (attribution_confidence)"},
    ]
    since = f["since"]
    for k, word in (("KJ6", "sobe"), ("KJ8", "confiança cai"), ("KJ13", "probabilidade cai")):
        if not since.get(k, "").startswith(word):  # the December page says so; fail if the report's change column moves
            raise SystemExit(f"build_executive_brief: {k} 'Desde a v3.1' no longer reads '{word} ...'; rewrite the December page")
    changes = [
        {"v": str(f["skills"] + f["config"]), "small": "casos de skill e configuração",
         "h": "O ataque chegou ao que o agente carrega",
         "p": "Skills maliciosas, hooks e arquivos de instrução plantados em repositórios entregam ladrões de credenciais. "
              f"Julgamento novo (KJ2: {kj['KJ2']['probability']}, confiança {kj['KJ2']['confidence']})."},
        {"v": str(f["hijack"]), "small": "casos de LLMjacking",
         "h": "Chaves de IA viraram mercadoria",
         "p": f"Acesso a modelos roubado e revendido. Julgamento novo (KJ3: {kj['KJ3']['probability']}, confiança {kj['KJ3']['confidence']})."},
        {"v": str(f["aof"]), "small": "falhas de agentes", "h": "Agentes sem adversário causam incidentes reais",
         "p": f"KJ6 subiu para {kj['KJ6']['probability']}, confiança {kj['KJ6']['confidence']}: as falhas vêm de divulgações das próprias partes afetadas."},
        {"v": str(f["v_agent"] + f["v_found"] + f["v_target"]), "small": "registros de CVE ligados a agentes",
         "h": "Falhas usadas, achadas ou miradas por IA",
         "p": f"{f['v_agent']} usadas por agente de IA, {f['v_found']} encontradas por IA e {f['v_target']} com payload que mira agentes."},
        {"v": f"{f['kj_new']}", "small": f"de {f['kj_n']} julgamentos são novos",
         "h": "Método mais exigente",
         "p": f"Regra do publicador único: só {f['hi_act']} atores, {f['hi_cam']} campanhas e {f['hi_inc']} incidentes ficaram em confiança alta. "
              f"KJ8 perdeu confiança ({since['KJ8'].split(' (')[0]}) e KJ13 perdeu probabilidade."},
    ]
    regional_rows = []
    for lane in f["lanes"]:
        if lane["id"] == "brazil":
            continue
        regional_rows.append({"lane": lane["title"], "cases": lane["cases"], "regional": lane["regional"],
                              "read": NO_REGIONAL if lane["regional"] == 0 else
                              f"{lane['regional']} caso{'s' if lane['regional'] > 1 else ''} com região latino-americana nos dados"})
    brazil = {
        "count": f["latam_cam"] + f["latam_inc"], "cam": f["latam_cam"], "inc": f["latam_inc"], "rt": f["latam_rt"],
        "lane": f["lane_brazil"],
        "kjs": [kj["KJ9"], kj["KJ16"]],
        "lead": "O risco regional mais demonstrado é fraude contra meios de pagamento (Pix, boleto, CNAB) com scripts e iscas acelerados por IA. "
                f"Em {f['latam_rt']} dos {f['latam_cam'] + f['latam_inc']} registros da região uma fonte mostra IA em operação.",
        "gateways": NO_REGIONAL,
        "rows": [r for r in regional_rows if r["regional"]],
        "none": [r["lane"] for r in regional_rows if not r["regional"]],
    }
    fund = ["Inventário de gateways LLM, construtores de agentes, MLOps e servidores MCP, inclusive os não homologados.",
            "SLA de 72 horas para software de IA com exploração observada, com assinatura do feed do KEV.",
            "Cofre e rotação de chaves de IA; identidades separadas para inferência e administração.",
            "Registro interno de skills e servidores MCP, com dono e versão fixada.",
            "Detecções de comportamento: serviço de IA abrindo shell e escrita em configuração de agente.",
            "Sandbox para agentes, com saída de rede por allowlist e credenciais de curta duração."]
    stop = ["Painéis de gateway, construtores de agentes e servidores MCP acessíveis pela internet.",
            "Instalar skills de registros públicos sem versão fixada e sem revisão.",
            "Chaves de longa duração em arquivos de configuração de agente.",
            "Aprovação automática de ações em agentes de código.",
            "Ambientes de avaliação e agentes de pesquisa com saída de rede aberta.",
            "Atribuir um ataque a um ator pela ferramenta usada."]
    plan = [("Dias 1 a 30", "Conter", ["Inventariar o plano de controle de IA.", "Corrigir as prioridades P0 e P1 e tirar interfaces administrativas da internet.",
                                         "Caçar comprometimento e rotacionar credenciais onde houve exposição.", "Revisar e revogar concessões OAuth amplas ou dormentes a aplicativos de IA."]),
            ("Dias 31 a 60", "Estruturar", ["Publicar configuração gerenciada dos agentes de código.", "Criar o registro interno de skills e servidores MCP.",
                                              "Ligar logs de auditoria do gateway e das chamadas de ferramenta, com 30 dias de retenção.", "Mover segredos para cofre."]),
            ("Dias 61 a 90", "Sustentar", ["Rodar agentes em sandbox com saída por allowlist.", "Testar injeção de prompt a cada mudança de modelo ou de harness.",
                                             "Definir as ações que sempre exigem aprovação humana e testar a parada.", "Ensaiar fornecedor comprometido e pacote de IA trojanizado."])]
    order = {k["id"]: (IMPACT.index(k["impact"]) if k["impact"] in IMPACT else 9, i) for i, k in enumerate(f["kjs"])}
    ind = f["iw"]["indicators"]
    watch = sorted((r for r in ind if r["kj"] and r["direction"] == "raises" and r["status"] != "observed"),
                   key=lambda r: min(order.get(k, (9, 99)) for k in r["kj"]))[:6]
    tally = {s: sum(1 for r in ind if r["status"] == s) for s in ("observed", "partially", "not-observed")}
    gloss_keys = ("Agente de IA", "Gateway LLM", "MCP", "Harness", "Injeção de prompt indireta", "CISA KEV", "Zero-day",
                  "Supply chain (cadeia de suprimentos)", "Confiança (ICD 203)", "Status de evidência", "TLP", "ARTEX")
    gloss = [g for g in bpr.GLOSSARY if g[0] in gloss_keys]
    gloss += [("Skill de agente", "Pacote de instruções e scripts que um agente de IA carrega para ganhar uma habilidade. É distribuído por registros públicos, como um pacote de software, mas sem as mesmas defesas."),
              ("LLMjacking", "Uso não autorizado do acesso de uma empresa a modelos de IA, a partir de chaves ou tokens roubados, em geral para revender esse acesso."),
              ("Framework ofensivo agêntico", "Ferramenta em que agentes de IA planejam e executam etapas de uma intrusão com ferramentas comuns. Tier A: uso malicioso descrito em fonte primária."),
              ("Publicador único", "Registro cujas fontes vêm todas da mesma organização. Dois relatórios da mesma empresa contam como um publicador.")]
    gloss.sort(key=lambda g: g[0].casefold())
    return {"bluf": bluf, "decisions": decisions, "numbers": numbers, "changes": changes, "brazil": brazil,
            "fund": fund, "stop": stop, "plan": plan, "watch": watch, "tally": tally, "n_iw": len(ind), "iw_asof": f["iw"]["meta"]["as_of"],
            "gloss": gloss, "kjs": f["kjs"]}


# --------------------------------------------------------------------------------------------------- markdown

def cell(s: object) -> str:
    return str(s).replace("|", "/").replace("\n", " ")


def plain(s: str) -> str:
    return s.replace("**", "")


def markdown(f: dict, c: dict) -> str:
    st = f["st"]
    L = ["---", f'title: "{TITLE}, {PERIOD}"', f"pdf: {PDF.relative_to(ROOT).as_posix()}", "tlp: CLEAR", "---", "",
         "<!-- Gerado por scripts/build_executive_brief.py a partir de data/ e do relatório principal. Não edite à mão: rode `make executive-brief`. -->", "",
         f"# {TITLE}", "",
         f"**{PERIOD} · TLP:CLEAR · Para conselho e diretoria.** {CODE}. Base: relatório {bpr.CODE} {f['version']}, corte {f['cut']}; "
         f"dados de `data/stats.json` em {st['as_of']}.", ""]
    L += ["## 1. BLUF", ""] + [f"{i}. {s}" for i, s in enumerate(c["bluf"], 1)] + [""]
    L += ["## 2. Cinco decisões para agora", "", "| Dono | Decisão | Prazo | Custo de não decidir | Evidência |", "| --- | --- | --- | --- | --- |"]
    L += [f"| {d['who']} | {cell(d['what'])} | {d['when']} | {cell(d['cost'])} | {', '.join(d['ev'])} |" for d in c["decisions"]] + [""]
    L += ["## 3. Os números que importam", "", "A confiança é a do julgamento-chave que o número sustenta, na escala ICD 203.", "",
          "| Número | O que mede | Confiança | Fonte |", "| --- | --- | --- | --- |"]
    L += [f"| {n['v']}{n['unit']} | {cell(n['label'])} | {cell(n['conf'])} | {cell(n['src'])} |" for n in c["numbers"]] + [""]
    L += ["## 4. Riscos principais", "", "Os 16 julgamentos-chave do relatório principal, por impacto e probabilidade (ICD 203). A confiança mede a base, não a probabilidade.", "",
          "| # | Julgamento | Impacto | Probabilidade | Confiança |", "| --- | --- | --- | --- | --- |"]
    L += [f"| {k['id']} | {cell(k['text'])} | {k['impact']} | {k['probability']} | {k['confidence']} |" for k in c["kjs"]] + [""]
    L += ["## 5. O que mudou em dezembro de 2026", ""]
    L += [f"- **{g['h']}** ({g['v']} {g['small']}). {g['p']}" for g in c["changes"]] + [""]
    b = c["brazil"]
    L += ["## 6. Brasil e América Latina", "", b["lead"], "",
          f"- {b['count']} registros com região latino-americana nos dados ({b['cam']} campanhas, {b['inc']} incidentes); em {b['rt']} deles uma fonte mostra IA em operação.",
          f"- Faixa Brasil e América Latina: {b['lane']['cases']} casos, {b['lane']['runtime']} com IA em execução mostrada pela fonte."]
    L += [f"- {k['id']}: {k['text']} ({k['probability']}, confiança {k['confidence']})" for k in b["kjs"]]
    L += [f"- Exploração de gateways LLM e servidores MCP contra organizações da região: {b['gateways']}", "",
          "| Faixa de casos | Casos | Com região latino-americana | Leitura |", "| --- | --- | --- | --- |"]
    L += [f"| {r['lane']} | {r['cases']} | {r['regional']} | {r['read']} |" for r in b["rows"]] + [""]
    if b["none"]:
        L += [f"Sem caso latino-americano nos dados ({len(b['none'])} faixas): {', '.join(b['none'])}. {NO_REGIONAL}", ""]
    L += ["## 7. O que financiar, o que parar e os próximos 90 dias", "", "**Financiar**", ""] + [f"- {x}" for x in c["fund"]]
    L += ["", "**Parar**", ""] + [f"- {x}" for x in c["stop"]] + [""]
    for w, h, items in c["plan"]:
        L += [f"**{w}: {h}**", ""] + [f"- {x}" for x in items] + [""]
    t = c["tally"]
    L += ["## 8. Indicadores para acompanhar", "",
          f"De `data/indicators-warnings.json` ({c['iw_asof']}): {c['n_iw']} sinais, {t['observed']} observados, {t['partially']} parciais, "
          f"{t['not-observed']} não observados. Abaixo, os sinais ainda não confirmados que reforçariam os julgamentos de maior impacto.", "",
          "| Sinal | Julgamento | Efeito | Situação hoje | Confiança |", "| --- | --- | --- | --- | --- |"]
    L += [f"| {r['id']}: {cell(r['signal'])} | {', '.join(r['kj'])} | {DIR_PT[r['direction']]} | {STATUS_PT[r['status']]} | {CONF_PT.get(r['confidence'], r['confidence'])} |"
          for r in c["watch"]] + [""]
    L += ["## 9. Como ler a confiança", "", "**Probabilidade (ICD 203).** " + "; ".join(f"{w[0]} {a}-{b_}%" for _, (a, b_), w in rs.ICD) + ".", "",
          "**Confiança (ICD 203).** Alta, moderada ou baixa: mede a qualidade da base do julgamento, não a probabilidade.", "",
          "**Fonte (Admiralty).** A letra é a confiabilidade de quem publica (A sistema de registro ou divulgação da própria vítima; B pesquisa original "
          "de fornecedor, governo ou academia; C imprensa, blog ou demonstração; D repositório, comunidade ou agregador). O número é a credibilidade da "
          f"informação (1 confirmada por outro publicador; 2 relato de primeira mão; 3 repassada; 4 demonstração; 6 não dá para julgar). Das {f['sources']} "
          f"fontes, {f['rel'].get('A', 0)} têm confiabilidade A.", "",
          "**Regra do publicador único.** Confiança alta só com dois publicadores independentes ou justificativa escrita; dois relatórios da mesma empresa "
          "contam como um. A divulgação da própria parte afetada é fonte primária.", ""]
    L += ["## 10. Glossário", ""] + [f"- **{t_}:** {d}" for t_, d in c["gloss"]] + [""]
    L += ["## 11. Fontes e método", "",
          f"- Site: {SITE}", f"- Relatório principal (web): {REPORT_WEB}", f"- Relatório principal (PDF): {REPO}/blob/main/{REPORT_PDF}",
          f"- Repositório: {REPO}", "",
          f"Este briefing é gerado de `data/` e do relatório {bpr.CODE} {f['version']} por `scripts/build_executive_brief.py`; o `make check` falha se o "
          "texto ou o PDF divergirem dos dados. Só usa o repositório: nenhum número, citação ou caso vem de fora dele. TLP:CLEAR, sem payload, sem "
          "indicador ativo e sem nome de pessoa física.", "",
          "Evidência citada: " + ", ".join(sorted({e for d in c["decisions"] for e in d["ev"]}, key=_idkey)) + ".", ""]
    return "\n".join(L)


def _idkey(s: str) -> tuple:
    m = re.fullmatch(r"KJ(\d+)", s)
    return (0, int(m.group(1)), "") if m else (1, 0, s)


# --------------------------------------------------------------------------------------------------- html

def esc(s: object) -> str:
    return html.escape(str(s), quote=True)


def rich(s: str) -> str:
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(s))


def page(n: int, total: int, body: str, cls: str = "") -> str:
    foot = f'<footer class="pf"><span>LLMInjection · Briefing executivo · {PERIOD}</span><span><b>TLP:CLEAR</b> · {n}/{total}</span></footer>'
    return f'<section class="pg {cls}"><div class="in">{body}</div>{foot}</section>'


def head(num: str, title: str, lead: str = "") -> str:
    return (f'<div class="ph"><span class="eyebrow">{esc(num)}</span><h2>{esc(title)}</h2>'
            + (f"<p>{rich(lead)}</p>" if lead else "") + '<div class="orule"></div></div>')


def html_doc(f: dict, c: dict) -> str:
    css = "\n".join(p.read_text(encoding="utf-8") for p in CSS)
    st = f["st"]
    P_: list[tuple[str, str]] = []  # (class, body)

    cover = (f'<div class="cv-grid"></div><header class="cv-top"><span>LLMINJECTION · BRIEFING EXECUTIVO</span><span class="tlp">TLP:CLEAR</span></header>'
             f'<div class="cv-title"><div class="cv-kicker">Inteligência de ameaças a sistemas de IA · {PERIOD}</div>'
             f"<h1>Ameaças a sistemas de IA</h1><p>O que decidir agora sobre agentes, gateways e chaves de IA.</p></div>"
             f'<div class="cv-aud"><span class="lbl">Público</span>Para conselho e diretoria<br><span class="cv-tlp">TLP:CLEAR</span></div>'
             f'{bpr.art("enxame", "cv-monster")}'
             f'<footer class="cv-foot"><div><b>{CODE}</b> · {PERIOD}</div><div>Base: {bpr.CODE} {esc(f["version"])}, corte {esc(f["cut"])}</div>'
             f"<div>Gerado dos dados do repositório LLMInjection</div></footer>")

    bluf = head("01 · BLUF", "Em três frases") + '<ol class="bluf-big">' + "".join(f"<li>{rich(s)}</li>" for s in c["bluf"]) + "</ol>" + \
        f'<p class="src"><b>Fonte:</b> relatório {bpr.CODE} {esc(f["version"])}, seção 1 e julgamentos-chave; números de data/ em {esc(st["as_of"])}.</p>'
    P_.append(("", bluf))

    dec = head("02 · Decisões", "Cinco decisões para agora", "Uma por dono. O custo de não decidir vem das fontes do relatório principal.") + '<div class="dec">'
    for d in c["decisions"]:
        dec += (f'<div class="dc"><div class="who">{esc(d["who"])}<i>prazo {esc(d["when"])}</i></div><div><h3>{esc(d["what"])}</h3>'
                f'<p><b>Custo de não decidir</b>{esc(d["cost"])}</p><div class="ev">Evidência: {esc(", ".join(d["ev"]))}</div></div></div>')
    P_.append(("", dec + "</div>"))

    nums = head("03 · Números", "Os números que importam", "A confiança é a do julgamento-chave que o número sustenta (ICD 203).") + '<div class="nums">'
    for n in c["numbers"]:
        nums += (f'<div class="nu"><span class="v">{esc(n["v"])}<small>{esc(n["unit"])}</small></span><span class="l">{esc(n["label"])}</span>'
                 f'<div class="m"><b>Confiança:</b> {esc(n["conf"])}<br><b>Fonte:</b> {esc(n["src"])}</div></div>')
    P_.append(("", nums + "</div>"))

    kjs = c["kjs"]
    probs = sorted({rs.probability(k["probability"])["index"] for k in kjs})
    cols = list(range(probs[0], probs[-1] + 1))
    rows = [i for i in IMPACT if any(k["impact"] == i for k in kjs)]
    grid = f'<div class="grid" style="--cols:{len(cols)}"><div></div>'
    grid += "".join(f'<div class="hx">{esc(rs.ICD[i][2][0])}<i>{rs.ICD[i][1][0]}-{rs.ICD[i][1][1]}%</i></div>' for i in cols)
    for ri, imp in enumerate(rows):
        grid += f'<div class="hy">{esc(imp)}</div>'
        for ci, i in enumerate(cols):
            here = [k for k in kjs if k["impact"] == imp and rs.probability(k["probability"])["index"] == i]
            heat = min(4, max(1, (len(rows) - ri) + ci - len(cols) + 3))
            grid += f'<div class="c r{heat}">' + "".join(f'<span class="chip {esc(k["confidence"])}">{esc(k["id"])}</span>' for k in here) + "</div>"
    grid += '</div><div class="axis">probabilidade (ICD 203) →</div>'
    legend = ('<div class="legend"><b>Confiança:</b><span class="chip alta">KJ</span> alta<span class="chip moderada">KJ</span> moderada'
              '<span class="chip baixa">KJ</span> baixa</div>')
    kjl = '<ul class="kjl">' + "".join(f'<li><b>{esc(k["id"])}</b>{esc(k["text"])} <i>{esc(k["impact"])} · {esc(k["probability"])} · {esc(k["confidence"])}</i></li>'
                                      for k in kjs) + "</ul>"
    P_.append(("", head("04 · Riscos", "Riscos principais", "Impacto para o defensor contra probabilidade, só com os julgamentos-chave KJ1 a KJ16 do relatório principal.")
               + grid + legend + kjl))

    chg = head("05 · Dezembro", "O que mudou em dezembro de 2026", f"O relatório principal passou para a {f['version']} com a base de {f['cut']}.") + '<div class="chg">'
    chg += "".join(f'<div class="cg"><div class="v">{esc(g["v"])}<small>{esc(g["small"])}</small></div><div><h3>{esc(g["h"])}</h3><p>{esc(g["p"])}</p></div></div>'
                   for g in c["changes"])
    P_.append(("", chg + "</div>"))

    b = c["brazil"]
    br = head("06 · Região", "Brasil e América Latina", b["lead"])
    br += (f'<div class="duo"><div class="nu"><span class="v">{b["count"]}</span><span class="l">registros com região latino-americana '
           f'({b["cam"]} campanhas, {b["inc"]} incidentes)</span><div class="m"><b>IA em operação mostrada pela fonte:</b> {b["rt"]}<br><b>Fonte:</b> data/campaigns.json, data/incidents.json</div></div>'
           f'<div class="nu"><span class="v">{b["lane"]["cases"]}</span><span class="l">casos na faixa Brasil e América Latina</span>'
           f'<div class="m"><b>IA em execução mostrada pela fonte:</b> {b["lane"]["runtime"]}<br><b>Fonte:</b> data/case-lanes.json</div></div></div>')
    br += '<div class="kjb">' + "".join(f'<div><b>{esc(k["id"])}</b>{esc(k["text"])}<i>{esc(k["probability"])} · confiança {esc(k["confidence"])}</i></div>' for k in b["kjs"])
    br += f'<div><b>Gateways e MCP</b>Exploração de gateways LLM e servidores MCP contra organizações da região: {esc(b["gateways"])}</div></div>'
    br += ('<table class="t reg"><thead><tr><th>Faixa de casos</th><th>Casos</th><th>Na América Latina</th><th>Leitura</th></tr></thead><tbody>'
           + "".join(f'<tr><td>{esc(r["lane"])}</td><td class="n">{r["cases"]}</td><td class="n">{r["regional"]}</td>'
                     f'<td class="{"no" if r["read"] == NO_REGIONAL else ""}">{esc(r["read"])}</td></tr>' for r in b["rows"]) + "</tbody></table>")
    if b["none"]:
        br += (f'<div class="m" style="margin-top:10px"><b>Sem caso latino-americano nos dados ({len(b["none"])} faixas):</b> {esc(", ".join(b["none"]))}. '
               f'{esc(NO_REGIONAL)}</div>')
    P_.append(("", br))

    fs = head("07 · Orçamento", "O que financiar e o que parar")
    fs += ('<div class="fs"><div class="fund"><h3>Financiar</h3><ul>' + "".join(f"<li>{esc(x)}</li>" for x in c["fund"]) + "</ul></div>"
           '<div class="stop"><h3>Parar</h3><ul>' + "".join(f"<li>{esc(x)}</li>" for x in c["stop"]) + "</ul></div></div>")
    fs += '<p class="sub">Plano de 90 dias</p><div class="d90">' + "".join(
        f'<div><span class="w">{esc(w)}</span><h4>{esc(h)}</h4><ul>' + "".join(f"<li>{esc(x)}</li>" for x in items) + "</ul></div>" for w, h, items in c["plan"]) + "</div>"
    fs += '<p class="src"><b>Fonte:</b> relatório principal, seções 20 (plano de ação) e 21 (recomendações).</p>'
    P_.append(("", fs))

    t = c["tally"]
    iw = head("08 · Sinais", "Indicadores para acompanhar", "Sinais ainda não confirmados que, se aparecerem, reforçam os julgamentos de maior impacto.")
    iw += (f'<div class="tally"><div><b>{c["n_iw"]}</b><span>sinais no registro de indicadores</span></div><div><b>{t["observed"]}</b><span>já observados</span></div>'
           f'<div><b>{t["partially"]}</b><span>parciais</span></div><div><b>{t["not-observed"]}</b><span>não observados</span></div></div><div class="iws">')
    iw += "".join(f'<div class="iw"><div class="id">{esc(r["id"])}<i>{esc(", ".join(r["kj"]))}</i></div><p>{esc(r["signal"])}</p>'
                  f'<div class="st"><b>{esc(STATUS_PT[r["status"]])}</b>{esc(DIR_PT[r["direction"]])} o julgamento<br>confiança {esc(CONF_PT.get(r["confidence"], r["confidence"]))}</div></div>'
                  for r in c["watch"])
    iw += f'</div><p class="src"><b>Fonte:</b> data/indicators-warnings.json ({esc(c["iw_asof"])}), revisão junto com as PIRs.</p>'
    P_.append(("", iw))

    band = "".join(f"<span>{esc(w[0])}</span><span>{a}-{b_}%</span>" for _, (a, b_), w in rs.ICD)
    conf = head("09 · Método", "Como ler a confiança", "O que aconteceu e quanto confiamos são perguntas diferentes. Cada julgamento traz as duas.")
    conf += ('<div class="three"><div><h3>Probabilidade</h3><p>Escala ICD 203: sete termos, cada um com uma faixa numérica.</p>'
             f'<div class="band">{band}</div></div>'
             "<div><h3>Confiança</h3><p><b>Alta, moderada ou baixa.</b> Mede a qualidade da base do julgamento, não a probabilidade.</p>"
             "<p>Um fato pode ser observado e ter confiança só moderada: uma empresa viu e ninguém independente conferiu.</p></div>"
             "<div><h3>Fonte (Admiralty)</h3><p><b>Letra:</b> confiabilidade de quem publica. A sistema de registro ou a própria vítima; B pesquisa original; "
             "C imprensa, blog ou demonstração; D repositório ou agregador.</p><p><b>Número:</b> credibilidade da informação. 1 confirmada por outro publicador; "
             "2 relato de primeira mão; 3 repassada; 4 demonstração; 6 não dá para julgar.</p></div></div>")
    conf += (f'<div class="callout"><b>Regra do publicador único</b>Confiança alta só com dois publicadores independentes ou justificativa escrita. '
             f"Dois relatórios da mesma empresa contam como um; a divulgação da própria parte afetada é fonte primária. Hoje {esc(f['single'])} dos atores, "
             f"campanhas e incidentes dependem de um único publicador, e {f['kj_nothigh']} dos {f['kj_n']} julgamentos-chave ficam abaixo de alta.</div>")
    conf += (f'<p class="src"><b>Fontes da base:</b> {f["sources"]} · confiabilidade A {f["rel"].get("A", 0)}, B {f["rel"].get("B", 0)}, '
             f'C {f["rel"].get("C", 0)}, D {f["rel"].get("D", 0)} (data/stats.json). Método completo: docs/TRADECRAFT.md e seção 2 do relatório principal.</p>')
    P_.append(("", conf))

    gl = head("10 · Glossário", "Glossário") + '<dl class="gl">' + "".join(f"<dt>{esc(t_)}</dt><dd>{esc(d)}</dd>" for t_, d in c["gloss"]) + "</dl>"
    P_.append(("", gl))

    ids = sorted({e for d in c["decisions"] for e in d["ev"]}, key=_idkey)
    meth = head("11 · Fontes", "Fontes e método")
    meth += ('<div class="links">'
             f'<div><span>Site</span><a href="{esc(SITE)}">{esc(SITE)}</a></div>'
             f'<div><span>Relatório principal</span><a href="{esc(REPORT_WEB)}">{esc(REPORT_WEB)}</a></div>'
             f'<div><span>PDF do relatório</span><a href="{esc(REPO)}/blob/main/{esc(REPORT_PDF)}">{esc(REPORT_PDF)}</a></div>'
             f'<div><span>Repositório</span><a href="{esc(REPO)}">{esc(REPO)}</a></div></div>')
    meth += ('<ul class="meth">'
             f"<li>Gerado de <b>data/</b> e do relatório {bpr.CODE} {esc(f['version'])} (corte {esc(f['cut'])}) por scripts/build_executive_brief.py. "
             "O make check falha se o texto ou este PDF divergirem dos dados.</li>"
             f"<li>Base em {esc(st['as_of'])}: {st['counts']['vulnerabilities']} vulnerabilidades, {st['counts']['incidents']} incidentes, "
             f"{st['counts']['campaigns']} campanhas, {st['counts']['actors']} atores e {st['counts']['sources']} fontes, cada uma com nota Admiralty.</li>"
             "<li>Usa só o repositório: nenhum número, citação ou caso vem de fora dele. Cada evidência abaixo é um registro de data/ com as fontes originais, "
             "ou um julgamento-chave do relatório principal.</li>"
             "<li>TLP:CLEAR. Sem payload, sem indicador ativo e sem nome de pessoa física.</li></ul>")
    meth += f'<p class="sub">Evidência citada</p><p class="ids">{esc(" · ".join(ids))}</p>'
    P_.append(("", meth))

    total = len(P_) + 1
    body = f'<section class="pg cover">{cover}</section>' + "".join(page(i + 2, total, b_, cls) for i, (cls, b_) in enumerate(P_))
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{esc(TITLE)}</title><style>{css}</style></head>'
            f'<body class="brief">{body}</body></html>')


# --------------------------------------------------------------------------------------------------- rules

def lint(md: str, page_html: str, f: dict, c: dict) -> list[str]:
    errs = []
    text = md + "\n" + rs.text(page_html)
    for m in RESTRICTED.finditer(text):
        errs.append(f"restricted name {m.group(0)!r}: TLP:CLEAR material only")
    for m in MODEL_IDS.finditer(text):
        errs.append(f"model identifier {m.group(0)!r} in the brief")
    for m in URL.finditer(text):
        if not m.group(0).startswith(URL_OK):
            errs.append(f"URL outside the project: {m.group(0)}")
    for m in IPV4.finditer(text):
        errs.append(f"IPv4 address in the brief: {m.group(0)}")
    known = P.ref_index() | {k["id"] for k in f["kjs"]}
    for d in c["decisions"]:
        errs += [f"decision {d['who']}: evidence {e} is neither a record in data/ nor a key judgment" for e in d["ev"] if e not in known]
    if {d["who"] for d in c["decisions"]} != {"CEO", "CFO", "CISO", "CTO", "Jurídico"}:
        errs.append("the five decisions must have one owner each: CEO, CFO, CISO, CTO, Jurídico")
    if NO_REGIONAL not in md:
        errs.append("the regional page lost the no-regional-impact wording")
    if not 4 <= len(c["numbers"]) <= 6:
        errs.append("headline numbers must be 4 to 6")
    return errs


# --------------------------------------------------------------------------------------------------- render

RENDER_JS = """
const {chromium} = require('playwright');
(async () => {
  const [src, out] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.setViewportSize({width: 794, height: 1123});
  await p.emulateMedia({media: 'print'});
  await p.goto('file://' + src, {waitUntil: 'load'}); await p.evaluate(() => document.fonts.ready);
  // nothing may run past a page's text box or its right edge: the PDF would cut it silently
  const report = await p.evaluate(() => [...document.querySelectorAll('.pg')].map((pg, i) => {
    const box = (pg.querySelector('.in') || pg).getBoundingClientRect(), page = pg.getBoundingClientRect();
    const inner = pg.querySelector('.in'), bad = [];
    if (inner && inner.scrollHeight > inner.clientHeight + 1) bad.push(`content ${inner.scrollHeight - inner.clientHeight}px taller than the page`);
    for (const el of pg.querySelectorAll('*')) {
      const r = el.getBoundingClientRect();
      if (!r.width && !r.height) continue;
      const lim = inner && inner.contains(el) ? box : page;
      if (r.right > lim.right + 1 || r.bottom > lim.bottom + 1)
        bad.push(`${el.tagName.toLowerCase()}.${el.className && el.className.baseVal === undefined ? el.className : ''} ` +
                 `${(el.innerText || el.textContent || '').trim().slice(0, 60).replace(/\\s+/g, ' ')}`);
    }
    let last = 0;
    if (inner) for (const el of inner.querySelectorAll('*')) last = Math.max(last, el.getBoundingClientRect().bottom);
    return {page: i + 1, bad: [...new Set(bad)].slice(0, 8), free: inner ? Math.round(box.bottom - last) : null};
  }));
  if (out) await p.pdf({path: out, printBackground: true, preferCSSPageSize: true, margin: {top: 0, bottom: 0, left: 0, right: 0}});
  console.log(JSON.stringify(report)); await b.close();
})();
"""


def _h(*parts: bytes | str) -> str:
    h = hashlib.sha256()
    for p in parts:
        b = p.encode("utf-8") if isinstance(p, str) else p
        h.update(len(b).to_bytes(8, "big"))
        h.update(b)
    return h.hexdigest()


def build() -> tuple[str, str, str, dict, dict]:
    f = facts()
    c = content(f)
    md = markdown(f, c)
    doc = html_doc(f, c)
    digest = _h("executive-brief", EXPORT_FORMAT, md, doc, *(p.read_bytes() for p in CSS), RENDER_JS)
    return md, doc, digest, f, c


def render(doc: str, digest: str) -> None:
    with tempfile.TemporaryDirectory() as t:
        src, js, raw = Path(t) / "brief.html", Path(t) / "render.js", Path(t) / "raw.pdf"
        src.write_text(doc, encoding="utf-8")
        js.write_text(RENDER_JS, encoding="utf-8")
        out = subprocess.run(["node", str(js), str(src), str(raw)], capture_output=True, text=True, check=True, cwd=ROOT / "scripts").stdout
        report = json.loads(out.strip().splitlines()[-1])
        bad = [f"page {r['page']}: {b}" for r in report for b in r["bad"]]
        print("free space at the foot of each page (px): " + ", ".join(f"{r['page']}:{r['free']}" for r in report if r["free"] is not None))
        if bad:
            raise SystemExit("content would be cut at the page edge:\n  " + "\n  ".join(bad))
        n, designed = bre.pdf_pages(raw), doc.count('<section class="pg')
        if n != designed:
            raise SystemExit(f"the PDF has {n} pages for {designed} designed pages: a page spilled over")
        if not PAGES[0] <= n <= PAGES[1]:
            raise SystemExit(f"the brief has {n} pages; it must have {PAGES[0]} to {PAGES[1]}")
        from pypdf import PdfReader, PdfWriter  # noqa: PLC0415 - local render only

        w = PdfWriter(clone_from=PdfReader(raw))
        w.add_metadata({"/Title": TITLE, "/Author": "LLMInjection", "/Subject": f"{CODE} · {PERIOD} · TLP:CLEAR",
                        "/Keywords": f"llmi-source-sha256:{digest}", "/Creator": "scripts/build_executive_brief.py", f"/{PDF_KEY}": digest})
        PDF.parent.mkdir(parents=True, exist_ok=True)
        with PDF.open("wb") as fh:
            w.write(fh)
    if bre.pdf_stamp(PDF) != digest:
        raise SystemExit(f"stamp not readable back from {PDF}")
    print(f"wrote {PDF.relative_to(ROOT)} ({PDF.stat().st_size // 1024} KiB, {bre.pdf_pages(PDF)} pages, source {digest[:12]})")


def parity(c: dict) -> list[str]:
    """Every headline number, key judgment and the no-regional wording must be in the PDF text."""
    txt = bre.norm(subprocess.run(["pdftotext", str(PDF), "-"], capture_output=True, text=True, check=True).stdout)
    want = [f"{n['v']}{n['unit']}" for n in c["numbers"]] + [n["label"] for n in c["numbers"]] + [k["id"] for k in c["kjs"]] + [NO_REGIONAL, "TLP:CLEAR",
                                                                                                                                 "Para conselho e diretoria"]
    return [f"PDF lacks {w!r}" for w in want if bre.norm(w) not in txt]


def check() -> int:
    md, doc, digest, f, c = build()
    errs = lint(md, doc, f, c)
    rel_md, rel_pdf = SRC.relative_to(ROOT), PDF.relative_to(ROOT)
    if not SRC.exists() or SRC.read_text(encoding="utf-8") != md:
        errs.append(f"{rel_md} is stale: the data or the main report changed")
    got = bre.pdf_stamp(PDF)
    if got is None:
        errs.append(f"{rel_pdf} has no source stamp")
    elif got != digest:
        errs.append(f"{rel_pdf} is stale: rendered from source {got[:12]}, the brief is now {digest[:12]}")
    for e in errs:
        print(f"ERROR {e}")
    if errs:
        print("run `make executive-brief` (needs Chromium via Playwright, pypdf and poppler) and commit the Markdown and the PDF")
        return 1
    print(f"{rel_md} and {rel_pdf}: current (source {digest[:12]})")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--check", action="store_true", help="fail when the Markdown or the PDF is stale (stdlib only)")
    g.add_argument("--md", action="store_true", help="write only the Markdown")
    g.add_argument("--html", type=Path, help="write the print HTML to this path (for inspection)")
    a = ap.parse_args()
    if a.check:
        return check()
    md, doc, digest, f, c = build()
    errs = lint(md, doc, f, c)
    for e in errs:
        print(f"ERROR {e}")
    if errs:
        return 1
    if a.html:
        a.html.write_text(doc, encoding="utf-8")
        print(f"wrote {a.html}")
        return 0
    SRC.parent.mkdir(parents=True, exist_ok=True)
    SRC.write_text(md, encoding="utf-8")
    print(f"wrote {SRC.relative_to(ROOT)}")
    if a.md:
        return 0
    render(doc, digest)
    miss = parity(c)
    for e in miss:
        print(f"ERROR {e}")
    return 1 if miss else 0


if __name__ == "__main__":
    sys.exit(main())
