#!/usr/bin/env python3
"""Write plain HTML copies of the Explorer's script-rendered views, readable without JavaScript.

The Explorer draws the offensive-frameworks hub, the exposure tracker, vulnerabilities, sources and news in the
browser, so crawlers, link previews and language models that do not run scripts see an empty page. This writes the
same data as static pages under <out>/static/, with every source ID resolved to its link, plus sitemap.xml and
robots.txt at the root. Stdlib only.

    python scripts/build_static_pages.py --out _site          # normally called by build_site.py
"""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://ridd1kulusc0d3r.github.io/LLmInjection/"
REPO = "https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/"

CSS = """
:root{--bg:#fbfaf7;--fg:#1d1d1b;--mut:#5d5b55;--line:#dedad0;--acc:#8a3b12;--chip:#f0ece2}
@media (prefers-color-scheme:dark){:root{--bg:#141413;--fg:#ecebe6;--mut:#a9a69c;--line:#33322e;--acc:#e0915f;--chip:#24231f}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.55 system-ui,-apple-system,Segoe UI,sans-serif}
main{max-width:1100px;margin:0 auto;padding:24px 16px 64px}a{color:var(--acc)}h1{font-size:1.6rem;margin:.2em 0 .4em}
h2{font-size:1.25rem;margin:2em 0 .4em;padding-top:.6em;border-top:1px solid var(--line)}h3{font-size:1rem;margin:1.4em 0 .3em}
nav.top{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:.9rem;margin-bottom:18px}.mut{color:var(--mut)}
.note{border-left:3px solid var(--acc);padding:6px 12px;background:var(--chip);margin:12px 0}
.wrap{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:.88rem;margin:6px 0 10px}
th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}th{font-weight:600}
code{font:.85em ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--chip);padding:1px 4px;border-radius:3px;word-break:break-all}
ol li,ul li{margin:.25em 0}
"""


def esc(s: object) -> str:
    return html.escape(str(s), quote=True)


def load(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


class Pages:
    def __init__(self) -> None:
        self.sources = {s["id"]: s for s in load("sources.json")}

    def src(self, sid: str) -> str:
        s = self.sources.get(sid)
        if not s or not s.get("url"):
            return f"<code>{esc(sid)}</code>"
        grade = f" ({esc(s['grade'])})" if s.get("grade") else ""
        return f'<a href="{esc(s["url"])}" title="{esc(s.get("name", ""))}"><code>{esc(sid)}</code></a>{grade}'

    def srcs(self, ids) -> str:
        return ", ".join(self.src(i) for i in ids) or "–"


def page(title: str, body: str, path: str, desc: str) -> str:
    nav = " ".join(f'<a href="{h}">{esc(t)}</a>' for h, t in [
        ("index.html", "Índice"), ("hub.html", "Ferramentas ofensivas"), ("exposure.html", "Exposição"), ("dossiers.html", "Dossiês"),
        ("vulnerabilities.html", "Vulnerabilidades"), ("news.html", "Novidades"), ("sources.html", "Fontes"), ("radar.html", "Radar de fontes"),
        ("radar-explained.html", "Radar explicado"), ("feed-catalog.html", "Catálogo de fontes"),
        ("analysis.html", "PIRs, ACH, Diamond"), ("actors-by-country.html", "Atores por país"), ("method.html", "Método e confiança"),
        ("release-notes.html", "Notas de versão"), ("e/index.html", "Páginas por entidade"), ("en/index.html", "English"), ("../", "Explorer interativo")])
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · LLMInjection</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}static/{path}"><meta property="og:type" content="website"><meta property="og:site_name" content="LLMInjection">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{SITE}static/{path}">
<meta property="og:image" content="{SITE}assets/brand/icon-512.png"><meta property="og:locale" content="pt_BR"><meta name="twitter:card" content="summary">
<style>{CSS}</style></head>
<body><main><nav class="top">{nav}</nav>
<p class="mut">Versão estática, gerada a partir de <a href="{REPO}data/">data/</a> em cada build. Não precisa de JavaScript.
Cada ID de fonte leva ao aviso ou relatório original; a nota entre parênteses é o grau da fonte (A a D).</p>
{body}</main></body></html>
"""


def table(head: list[str], rows: list[list[str]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


def hub(p: Pages) -> str:
    sys.path.insert(0, str(ROOT / "scripts"))
    from build_intel_hub import PHASE_PT, payload  # noqa: PLC0415
    data = payload()
    m = data["meta"]
    out = [f"<h1>{esc(m['title_pt'])}</h1>", f"<p class='mut'>Corte {esc(m['as_of'])}.</p>", f"<p class='note'>{esc(m['caveat_pt'])}</p>",
           "<ul>" + "".join(f'<li><a href="#{esc(f["id"].lower())}">{esc(f["name"])}</a> <span class="mut">({esc(f["id"])})</span></li>'
                            for f in data["families"]) + "</ul>"]
    for f in data["families"]:
        out += [f'<h2 id="{esc(f["id"].lower())}">{esc(f["name"])}</h2>', f"<p class='mut'><code>{esc(f['id'])}</code></p>",
                f"<p>{esc(f['summary']['pt'])}</p>", f"<p class='mut' lang='en'>{esc(f['summary']['en'])}</p>"]
        if f.get("tool_ids"):
            out.append("<p>Ferramentas no grafo: " + ", ".join(f"<code>{esc(t)}</code>" for t in f["tool_ids"]) + "</p>")
        out.append("<h3>IOCs</h3>")
        if f["iocs"]:
            out.append(table(["Indicador", "Tipo", "Contexto", "Janela", "Fonte"],
                             [[f"<code>{esc(r['indicator'])}</code>", esc(r["type"]), esc(r["context"]), esc(r["activity_window"]), p.src(r["source_id"])]
                              for r in f["iocs"]]))
            out.append("<p class='mut'>Endereços e domínios defanged. Use para retro-hunt dentro da janela, nunca como bloqueio automático.</p>")
        else:
            out.append("<p class='mut'>Nenhum IOC de rede publicado pelas fontes registradas.</p>")
        if f.get("artefacts"):
            out += ["<h3>Artefatos</h3>", table(["Artefato", "Tipo", "Fonte"],
                                                 [[f"<code>{esc(a['value'])}</code>", esc(a["kind"]), p.srcs(a["source_ids"])] for a in f["artefacts"]])]
        out += ["<h3>IOAs (comportamento)</h3>", table(["Comportamento", "Telemetria", "Detecção", "Fonte"],
                [[esc(i["pt"]), esc(i.get("telemetry", "")), esc(", ".join(i.get("detections", [])) or "–"), p.srcs(i["source_ids"])] for i in f["ioas"]])]
        out.append("<h3>Caminho de ataque</h3><ol>")
        for s in f["attack_path"]:
            att = ", ".join(f'<a href="https://attack.mitre.org/techniques/{esc(t.replace(".", "/"))}/">{esc(t)}</a>' for t in s.get("attack", []))
            out.append(f"<li><b>{esc(PHASE_PT[s['phase']])}</b>{' (' + att + ')' if att else ''}: {esc(s['pt'])} — {p.srcs(s['source_ids'])}</li>")
        out.append("</ol>")
        if f["signals"]:
            rows = []
            for s in f["signals"]:
                refs = ", ".join(f"<code>{esc(r)}</code>" if r.startswith("DET-") else f'<a href="{REPO}{esc(r)}">{esc(Path(r).name)}</a>'
                                 for r in s.get("refs", [])) or "–"
                rows.append([esc(s["pt"]), esc(s["kind"]), refs, p.srcs(s["source_ids"])])
            out += ["<h3>Sinais (regras, caças, alertas)</h3>", table(["Sinal", "Tipo", "Onde", "Fonte"], rows)]
        if f["records"]:
            out += ["<h3>Campanhas e incidentes no grafo</h3><ul>"]
            out += [f"<li><code>{esc(r['id'])}</code> ({esc(r['date'] or 's/d')}, {esc(r['confidence'])}): {esc(r['name'])}</li>" for r in f["records"]]
            out.append("</ul>")
    return "\n".join(out)


def exposure(p: Pages) -> str:
    e = json.loads((ROOT / "data" / "exposure" / "offensive-agency.json").read_text(encoding="utf-8"))
    m, t = e["meta"], e["totals"]
    out = ["<h1>Exposição de ferramentas ofensivas agênticas</h1>",
           f"<p>Fonte: {p.src(m['source_id'])}, dados de {esc(m['data_by'])}. Dia de referência {esc(m['ref_day'])}; coletado em {esc(m['fetched_at'])}.</p>",
           f"<p class='mut' lang='en'>{esc(m['method'])}</p>", f"<p class='note' lang='en'>{esc(m['caveat'])}</p>",
           table(["IPs ativos", "IPs (histórico)", "Novos", "Com mais de um agente", "Com C2 no mesmo IP", "Domínios", "Agentes"],
                 [[esc(t["active_ips"]), esc(t["all_time_ips"]), esc(t["new_ips"]), esc(t["multi_agent_ips"]), esc(t["ips_with_c2"]),
                   esc(t["domains"]), esc(t["agents"])]]),
           "<h2>Por agente</h2>",
           table(["Agente", "Ativos", "Confirmados", "Prováveis", "Novos", "Histórico", "Porta principal", "Países (top 5)", "Registro"],
                 [[f'<a href="{esc(a["tracker_url"])}">{esc(a["name"])}</a>', esc(a["active"]), esc(a["confirmed"]), esc(a["probable"]), esc(a["new"]),
                   esc(a["all_time"]), esc(a.get("main_port", "")), esc(", ".join(f"{c} {n}" for c, n in a.get("countries", [])[:5])),
                   (f"<code>{esc(a['tool_id'])}</code>" if a.get("tool_id") else "–")
                   + (f' · <a href="dossier-{esc(a["slug"])}.html">dossiê</a>' if (ROOT / "data" / "tool-dossiers" / f"{a['slug']}.json").exists() else "")]
                  for a in e["agents"]]),
           "<h2>Por país</h2>", table(["País", "IPs ativos"], [[esc(c), esc(n)] for c, n in e["countries"]]),
           "<h2>América Latina</h2>", f"<p>Total: {esc(e['latam']['total'])}</p>",
           table(["País", "IPs", "Agentes"], [[esc(c), esc(n), esc(", ".join(f"{k} {v}" for k, v in e["latam"]["by_agent"].get(c, {}).items()))]
                                              for c, n in e["latam"]["countries"]]),
           "<h2>Provedores</h2>", table(["Provedor", "IPs"], [[esc(h), esc(n)] for h, n in e["hosters"]]),
           "<h2>C2 no mesmo IP</h2>", table(["C2", "IPs"], [[esc(c), esc(n)] for c, n in e["c2_same_ip"]]),
           "<h2>Pares de agentes no mesmo IP</h2>", table(["Par", "IPs"], [[esc(c), esc(n)] for c, n in e["agent_pairs"]]),
           "<h2>Clusters de build</h2>", table(["Cluster", "Hosts", "Registro"],
                                               [[f'<a href="{esc(c["tracker_url"])}">{esc(c["slug"])}</a>', esc(c["hosts"]), f"<code>{esc(c.get('tool_id', ''))}</code>"]
                                                for c in e["clusters"]])]
    return "\n".join(out)


def vulnerabilities(p: Pages) -> str:
    v = sorted(load("vulnerabilities.json"), key=lambda x: (x.get("published", ""), x["id"]), reverse=True)
    rows = [[esc(x.get("published", "")), f"{esc(x['name'])}<br><span class='mut'>{esc(x['summary'])}</span>",
             "<br>".join(f"<code>{esc(i)}</code>" for i in x["identifiers"]), esc(x.get("package", "")), esc(x.get("severity", "")),
             esc(x.get("ai_relation", "")), p.srcs(x.get("source_ids", []))] for x in v]
    return "\n".join([f"<h1>Vulnerabilidades ligadas a IA ({len(v)})</h1>",
                      "<p class='mut'>Relação: <code>ai-software</code> = falha em software de IA; <code>exploited-by-ai-agent</code> = explorada por agente; "
                      "<code>ai-discovered</code> = encontrada por IA; <code>targets-ai-agents</code> = falha geral explorada por humanos cujo payload mira agentes de IA ou suas credenciais.</p>",
                      table(["Publicado", "Vulnerabilidade", "IDs", "Pacote", "Severidade", "Relação", "Fontes"], rows)])


def news(p: Pages) -> str:
    items = sorted(load("news.json")["items"], key=lambda x: (x["date"], x["id"]), reverse=True)
    out = [f"<h1>Novidades ({len(items)})</h1>"]
    for n in items:
        out += [f'<h2 id="{esc(n["id"].lower())}">{esc(n["title"]["pt"])}</h2>',
                f"<p class='mut'><code>{esc(n['id'])}</code> · evento {esc(n.get('event_date', ''))} · {esc(n['status'])}</p>",
                f"<p>{esc(n['summary']['pt'])}</p>", f"<p>Fontes: {p.srcs(n.get('sources', []))}</p>"]
        if n.get("regional_note"):
            out.append(f"<p class='mut'>{esc(n['regional_note'] if isinstance(n['regional_note'], str) else n['regional_note'].get('pt', ''))}</p>")
        if n.get("updates"):
            out.append("<ul>" + "".join(f"<li>{esc(u['date'])}: {esc(u['note']['pt'])} — {p.srcs(u.get('sources', []))}</li>" for u in n["updates"]) + "</ul>")
    return "\n".join(out)


def sources(p: Pages) -> str:
    rows = [[f'<code id="{esc(s["id"].lower())}">{esc(s["id"])}</code>', f'<a href="{esc(s["url"])}">{esc(s.get("name", ""))}</a>' if s.get("url") else esc(s.get("name", "")),
             esc(s.get("publisher", "")), esc(s.get("grade", "")), esc(s.get("published") or s.get("last_verified", ""))]
            for s in sorted(p.sources.values(), key=lambda s: s["id"])]
    return "\n".join([f"<h1>Registro de fontes ({len(rows)})</h1>", table(["ID", "Título", "Publicador", "Grau", "Data"], rows)])


def cases(p: Pages) -> str:
    sys.path.insert(0, str(ROOT / "scripts"))
    from build_case_coverage import build as build_cases  # noqa: PLC0415
    data = build_cases()
    st = {"direct": "detecção direta", "technique": "só pela técnica", "gap": "lacuna"}
    i18n = json.loads((ROOT / "site/i18n/pt.json").read_text(encoding="utf-8"))

    def evline(x: dict) -> str:  # papel da IA · IA em execução · visto em campanha · confiança (geografia e nota abaixo)
        e = x.get("evidence") or {}
        if not e:
            return ""
        parts = [i18n.get(f"cov.cases.role.{e['ai_role']}", e["ai_role"]),
                 i18n[f"cov.cases.runtime.{'yes' if e['runtime_ai_confirmed'] else 'no'}"],
                 i18n[f"cov.cases.observed.{'yes' if e['observed_in_campaign'] else 'no'}"],
                 i18n["cov.cases.conf"].replace("{c}", e["confidence"])]
        extra = " · ".join(v for v in (e.get("geography"), e.get("note")) if v)
        return (f"<br><span class='mut'>{esc(' · '.join(parts))}</span>" + (f"<br><small class='mut'>{esc(extra)}</small>" if extra else ""))

    out = [f"<h1>{esc(data['meta']['title']['pt'])}</h1>", f"<p class='note'>{esc(data['meta']['caveat']['pt'])}</p>"]
    if data["meta"].get("evidence"):
        out.append(f"<p class='note'>{esc(data['meta']['evidence']['pt'])}</p>")
    for lane in data["lanes"]:
        c = lane["counts"]
        out += [f'<h2 id="{esc(lane["id"])}">{esc(lane["title"]["pt"])}</h2>', f"<p>{esc(lane['desc']['pt'])}</p>",
                f"<p class='mut'>{c['direct']} com detecção direta · {c['technique']} só pela técnica · {c['gap']} lacuna</p>",
                table(["Caso", "Data", "Região", "Técnicas", "Detecção direta", "Pela técnica", "Situação"],
                      [[f"{esc(x['name'])}<br><code>{esc(x['id'])}</code>{evline(x)}", esc(x["date"] or "–"), esc(", ".join(x["regions"]) or "–"),
                        esc(", ".join(t["id"] for t in x["techniques"]) or "–"),
                        esc(", ".join(d["id"] + (" (regra)" if d["rule"] else "") for d in x["direct"]) or "–"),
                        esc(f"{x['via_technique']} ({x['via_technique_rules']} com regra)"), esc(st[x["status"]])] for x in lane["cases"]])]
    return "\n".join(out)


def integrations(p: Pages) -> str:
    sys.path.insert(0, str(ROOT / "scripts"))
    from build_integrations import build as build_int  # noqa: PLC0415
    d = build_int(with_links=True)
    feed = d["meta"]["site"] + "misp-feed/"
    out = ["<h1>Integrações: MISP, OpenCTI, SIEM e pivôs de IOC</h1>",
           f"<p class='note'>Feed MISP (TLP:CLEAR): <code>{esc(feed)}</code>. No MISP: Sync Actions › List Feeds › Add Feed, "
           "formato \"MISP Feed\", origem \"Network\".</p>", "<h2>Plataformas</h2>",
           table(["Plataforma", "Como", "Arquivos"], [[esc(x["name"]), esc(x["how_pt"]), ", ".join(f"<code>{esc(a)}</code>" for a in x["artifacts"])]
                                                      for x in d["platforms"]]),
           "<h2>Pivô dos indicadores</h2>", f"<p class='note'>{esc(d['meta']['rule_pt'])}</p>",
           table(["Indicador", "Tipo · família", "Contexto", "Fonte", "Consultar em"],
                 [[f"<code>{esc(r['indicator'])}</code>", esc(f"{r['type']} · {r['family']}"), esc(r["context"]), p.src(r["source_id"]),
                   " · ".join(f'<a href="{esc(x["url"])}" rel="noopener noreferrer nofollow">{esc(x["name"])}</a>' for x in r["links"]) or "–"]
                  for r in d["iocs"]]),
           "<h2>Catálogo de ferramentas</h2>",
           table(["Ferramenta", "Categoria", "Indicadores", "Acesso", "Link", "Uso"],
                 [[f'<a href="{esc(x["url"])}">{esc(x["name"])}</a>', esc(x["category"]), esc(", ".join(x["pivots"]) or x.get("query_syntax", "–")),
                   esc(f"{x['access']} · {x['auth']}"), esc(x["link_status"]), esc(x["use_pt"])] for x in d["tools"]])]
    return "\n".join(out)


def radar(p: Pages) -> str:
    from source_radar import empty_state, html_body  # noqa: PLC0415

    path = ROOT / "data" / "radar.json"
    return html_body(json.loads(path.read_text(encoding="utf-8")) if path.exists() else empty_state(), esc)


def radar_explained(p: Pages) -> str:
    import radar_pipeline  # noqa: PLC0415

    path = ROOT / "data" / "radar-pipeline.json"
    return radar_pipeline.html_body(json.loads(path.read_text(encoding="utf-8")) if path.exists() else radar_pipeline.empty_state(), esc)


def feed_catalog(p: Pages) -> str:
    import radar_pipeline  # noqa: PLC0415

    return radar_pipeline.catalog_html(load("feed-catalog.json"), esc)


def _explorer():
    sys.path.insert(0, str(ROOT / "scripts"))
    import build_explorer_data  # noqa: PLC0415

    return build_explorer_data


def analysis(p: Pages) -> str:
    """PIRs, ACH and Diamond Model in one page (the SPA splits them into three tabs)."""
    a = _explorer().analysis()
    out = ["<h1>PIRs, ACH e Modelo Diamond</h1>", f'<p class="mut">Corte {esc(a["as_of"])}. Fonte: '
           f'<a href="{REPO}data/pirs.json">pirs.json</a>, <a href="{REPO}data/ach.json">ach.json</a>, '
           f'<a href="{REPO}data/diamond-model.json">diamond-model.json</a>. Escalas explicadas em <a href="method.html">Método e confiança</a>.</p>',
           '<h2 id="pirs">Requisitos prioritários de inteligência</h2>']
    for r in a["pirs"]:
        out.append(f'<h3 id="{esc(r["id"])}">{esc(r["id"])} · {esc(r["question"])}</h3>'
                   f'<p><b>Consumidor:</b> {esc(r["consumer"])} · <b>prioridade:</b> {esc(r["priority"])}</p>'
                   f'<p><b>Situação:</b> {esc(r.get("status_pt", ""))}</p>'
                   "<ul>" + "".join(f"<li>{esc(e)}</li>" for e in r.get("eeis", [])) + "</ul>"
                   f'<p class="mut">Diamantes: {esc(", ".join(d["id"] for d in r["diamonds"]) or "–")} · caçadas: '
                   f'{esc(", ".join(h["id"] for h in r["hunts"]) or "–")}</p>')
    out.append('<h2 id="ach">Hipóteses concorrentes (ACH)</h2><p class="mut">CC muito consistente, C consistente, N neutra, I inconsistente, '
               "II muito inconsistente. Peso pelo grau da fonte: A 1,0; B 0,8; C 0,5; D 0,3. Sobrevive a hipótese com menos inconsistência "
               "ponderada (mais perto de zero).</p>")
    for x in a["ach"]:
        hs = [h["id"] for h in x["hypotheses"]]
        out.append(f'<h3 id="{esc(x["id"])}">{esc(x["id"])} · {esc(x["question"])}</h3><ul>'
                   + "".join(f'<li><b>{esc(h["id"])}</b> {esc(h["text"])}</li>' for h in x["hypotheses"]) + "</ul>")
        rows = [[esc(e["id"]) + " " + esc(e["text"]), p.src(e["source"]), esc(e["diagnosticity"]),
                 *[esc(e["ratings"].get(h, "")) for h in hs]] for e in x["evidence"]]
        rows.append(["<b>Inconsistência ponderada</b>", "", "", *[f"<b>{x['scores'][h]:g}</b>" for h in hs]])
        out.append(table(["Evidência", "Fonte", "Diagnosticidade", *hs], rows))
        c = x["conclusion"]
        out.append(f'<p><b>Conclusão:</b> {esc(c["preferred"])}, {esc(c.get("likelihood", ""))} (confiança {esc(c.get("confidence", ""))}). '
                   f'{esc(c.get("text", ""))}</p><p class="mut">Menos inconsistente(s) pela matriz: {esc(", ".join(x["survivors"]))}.</p>')
    out.append('<h2 id="diamond">Modelo Diamond</h2>')
    for d in a["diamonds"]:
        link = f' · <a href="dossier-{esc(d["dossier"])}.html">dossiê</a>' if d.get("dossier") else ""
        out.append(f'<h3 id="{esc(d["id"])}">{esc(d["title"])} <span class="mut">({esc(d["kind"])}){link}</span></h3><p>{esc(d["bluf"])}</p>')
        rows = []
        for k, lbl in (("adversary", "Adversário"), ("capability", "Capacidade"), ("infrastructure", "Infraestrutura"), ("victim", "Vítima")):
            v = d[k]
            ev = "; ".join(f'{esc(e["admiralty"])} {esc(e["claim"])} ({p.src(e["id"])})' for e in v["evidence"]) or "–"
            rows.append([f"<b>{lbl}</b>", esc(v["text"]), ev])
        out.append(table(["Vértice", "Leitura", "Evidência (código Admiralty)"], rows))
    out.append("<h2>Um diamante por dossiê de ferramenta</h2>")
    out.append(table(["Ferramenta", "Adversário", "Capacidade", "Infraestrutura", "Vítima"],
                     [[f'<a href="dossier-{esc(t["slug"])}.html">{esc(t["name"])}</a>', *[esc(t.get(k, "")) for k in
                       ("adversary", "capability", "infrastructure", "victim")]] for t in a["tool_diamonds"]]))
    return "\n".join(out)


def method(p: Pages) -> str:
    """Method and confidence: the same text as the SPA page, from the pt-BR dictionary."""
    d = json.loads((ROOT / "site" / "i18n" / "pt.json").read_text(encoding="utf-8"))
    sys.path.insert(0, str(ROOT / "scripts"))
    out = [f"<h1>{esc(d['method.title'])}</h1>", f"<p>{esc(d['method.sub'])}</p>"]
    secs: dict[str, list[str]] = {}
    for k in d:
        parts = k.split(".")
        if len(parts) == 4 and parts[0] == "method" and parts[3] == "k":
            secs.setdefault(parts[1], []).append(parts[2])
    for s in [x for x in ("sep", "evid", "conf", "icd", "aib", "adm", "grade", "attr", "det", "tlp") if x in secs]:
        out.append(f'<h2 id="m-{s}">{esc(d[f"method.{s}.h"])}</h2><p>{esc(d[f"method.{s}.p"])}</p>')
        out.append(table(["Termo", "Significado"], [[f"<b>{esc(d[f'method.{s}.{i}.k'])}</b>", esc(d[f"method.{s}.{i}.v"])] for i in secs[s]]))
    out.append(f'<p class="mut">Regras completas: <a href="{REPO}docs/TRADECRAFT.md">TRADECRAFT.md</a>, <a href="{REPO}docs/METHODOLOGY.md">METHODOLOGY.md</a>, '
               f'<a href="{REPO}docs/SOURCE-GRADING.md">SOURCE-GRADING.md</a>. Mudanças de método: <a href="release-notes.html">Notas de versão</a>.</p>')
    return "\n".join(out)


def countries(p: Pages) -> str:
    """Actors by country: vendor-attributed origin and victim geography, kept apart."""
    c = _explorer().actors_by_country()
    nr = esc(c["no_regional_pt"])
    conf = {"low": "baixa", "moderate": "moderada", "high": "alta", "not-stated": "não informada"}
    out = ["<h1>Atores por país</h1>", f'<p class="note"><b>Leia antes.</b> {esc(c["caveat_pt"])}</p>',
           f'<p class="mut">Corte {esc(c["as_of"])} · modo: {esc(c["mode"])}. Escalas em <a href="method.html#m-attr">Método e confiança</a>.</p>',
           "<h2>Origem do ator (nexo atribuído pelas fontes)</h2>"]
    rows_ = [*c["countries"], {**c["unattributed"], "country": None}]
    show_inc = any(g.get("incident_count") for g in rows_)
    if not show_inc:
        out.append('<p class="mut">Contagens de incidentes omitidas: nenhum ator está ligado a um incidente por relação ainda.</p>')
    rows = []
    for g in rows_:
        acts = [c["actors"][i] for i in g.get("actors", []) if i in c["actors"]]
        detail = "<ul>" + "".join(
            f'<li><b>{esc(a["name"])}</b> <code>{esc(a["id"])}</code> · {esc(a["nexus_type"] or "não classificado")}<br>'
            f'<span class="mut">Base: {esc(a["attribution_basis"] or a["nexus_text"] or "–")} · confiança da atribuição: '
            f'{esc(conf.get(a["attribution_confidence"] or "not-stated", a["attribution_confidence"]))}</span></li>' for a in acts) + "</ul>"
        name = f'{esc(g.get("name_pt") or g["country"])} <code>{esc(g["country"])}</code>' if g["country"] else "Sem país atribuído"
        cs = " · ".join(f"{conf.get(k, k)} {n}" for k, n in (g.get("attribution_confidence") or {}).items()) or "–"
        where = esc(", ".join(g.get("victim_regions") or [])) or nr
        rows.append([f"<b>{name}</b><details><summary>{len(acts)} atores</summary>{detail}</details>", str(g.get("actor_count", 0)),
                     str(g.get("campaign_count", 0)), *([str(g.get("incident_count", 0))] if show_inc else []), cs, where])
    out.append(table(["País", "Atores", "Campanhas", *(["Incidentes"] if show_inc else []), "Confiança da atribuição", "Regiões das vítimas"], rows))
    v = c["victims"]
    out.append(f'<h2>Geografia das vítimas</h2><p class="mut">Pelo campo de regiões de campanhas e incidentes. {v["without_geography"]} registros '
               "não têm geografia e não entram na conta.</p>")
    out.append(table(["País", "Campanhas", "Incidentes", "Registros"],
                     [[f'{esc(x["name_pt"])} <code>{esc(x["country"])}</code>', str(x["campaign_count"]), str(x["incident_count"]),
                       esc(", ".join([*x["campaigns"], *x["incidents"]]))] for x in v["countries"]]))
    out.append("<h2>Regiões amplas</h2>" + table(["Região", "Campanhas", "Incidentes"],
                                                 [[esc(r["region"]), str(r["campaign_count"]), str(r["incident_count"])] for r in v["regions"]]))
    out.append("<h2>Foco na América Latina</h2>" + table(["País", "Casos"], [[esc(x["name_pt"]), str(x["cases"]) if x["cases"] else nr] for x in v["latam"]]))
    return "\n".join(out)


def release_notes(p: Pages) -> str:
    """Methodology release notes in pt-BR, bodies rendered from Markdown at build time."""
    sys.path.insert(0, str(ROOT / "scripts"))
    from release_notes_view import view  # noqa: PLC0415

    kind = {"logic": "lógica", "structure": "estrutura", "assessment": "avaliação"}
    v = view()
    out = ["<h1>Notas de versão metodológicas</h1>", f'<p class="note">{esc(v["scope"]["pt"])}</p>',
           f'<p class="mut">Como ler as escalas: <a href="method.html">Método e confiança</a>. Ingestão de casos: '
           f'<a href="{REPO}docs/INTELLIGENCE-CHANGELOG.md">changelog de inteligência</a>.</p>']
    for n in v["notes"]:
        docs = ", ".join(f'<a href="{esc(d["url"])}">{esc(d["path"])}</a>' for d in n["docs"])
        out.append(f'<h2 id="{esc(n["id"])}">{esc(n["title"]["pt"])}</h2><p class="mut">{esc(n["date"])} · <code>{esc(n["id"])}</code> · '
                   f'{esc(", ".join(kind.get(k, k) for k in n["kinds"]))}</p><p><b>{esc(n["summary"]["pt"])}</b></p>'
                   f'<details><summary>Ler a nota completa</summary>{n["body_html"]["pt"]}</details>' + (f'<p class="mut">Documentos: {docs}</p>' if docs else ""))
    return "\n".join(out)


PAGES = [("hub.html", "Ferramentas ofensivas: IOCs, TTPs e IOAs", hub, "Famílias de ferramentas ofensivas agênticas com IOCs, IOAs, caminho de ataque e sinais."),
         ("exposure.html", "Exposição", exposure, "Instâncias expostas de agentes ofensivos por agente, país e provedor."),
         ("cases.html", "Malware com IA, Brasil e fraude", cases, "Cobertura defensiva por caso: malware que usa IA, operações contra o Brasil e fraude com IA."),
         ("integrations.html", "Integrações e pivôs", integrations, "Feed MISP, STIX e links de consulta (VirusTotal, FOFA, Censys, urlscan...) para cada IOC."),
         ("vulnerabilities.html", "Vulnerabilidades", vulnerabilities, "CVEs e advisories ligados a IA, com fontes."),
         ("news.html", "Novidades", news, "Novidades correlacionadas com fontes."),
         ("sources.html", "Fontes", sources, "Registro de fontes com grau e link original."),
         ("analysis.html", "PIRs, ACH e Modelo Diamond", analysis, "Requisitos prioritários de inteligência, hipóteses concorrentes e diamantes, com fontes."),
         ("actors-by-country.html", "Atores por país", countries, "Nexo de país atribuído pelas fontes citadas e geografia das vítimas, mantidos separados."),
         ("release-notes.html", "Notas de versão", release_notes, "Mudanças na lógica, na estrutura dos dados ou na forma de avaliar, com data e explicação."),
         ("method.html", "Método e confiança", method, "Como ler status de evidência, confiança ICD 203, código Admiralty e papel da IA."),
         ("radar.html", "Radar de fontes", radar, "Pistas recentes de blogs, notícias, artigos, CVEs e repositórios sobre ameaças a IA, e fontes ainda não registradas."),
         ("radar-explained.html", "Radar explicado", radar_explained,
          "Pistas do radar aprovadas pelo avaliador de CTI e explicadas com técnicas, detecções, casos relacionados e grafo."),
         ("feed-catalog.html", "Catálogo de fontes de consulta", feed_catalog,
          "Fontes, ferramentas, benchmarks e bases de incidentes de segurança de IA, cada uma com a data e o método de conferência.")]


def build(out: Path) -> list[str]:
    p = Pages()
    d = out / "static"
    d.mkdir(parents=True, exist_ok=True)
    for name, title, fn, desc in PAGES:
        (d / name).write_text(page(title, fn(p), name, desc), encoding="utf-8")
    idx = "<h1>LLMInjection sem JavaScript</h1><ul>" + "".join(
        f'<li><a href="{n}">{esc(t)}</a> <span class="mut">— {esc(desc)}</span></li>' for n, t, _, desc in PAGES) + "</ul>"
    rel = load("related-projects.json")["projects"]
    idx += "<h2>Outros projetos</h2><ul>" + "".join(
        f'<li><a href="{esc(r["site"] or r["repo"])}">{esc(r["name"])}</a> <span class="mut">— {esc(r["desc_pt"])}</span>'
        + (f' (<a href="{esc(r["repo"])}">GitHub</a>)' if r["site"] and r["repo"] else "") + "</li>" for r in rel) + "</ul>"
    idx += '<p><a href="dossiers.html">Dossiês por ferramenta</a> <span class="mut">— um dossiê de inteligência por ferramenta ofensiva agêntica.</span></p>'
    (d / "index.html").write_text(page("Índice estático", idx, "index.html", "Versões estáticas das abas do Explorer."), encoding="utf-8")
    urls = [SITE, SITE + "static/index.html", *(SITE + "static/" + n for n, *_ in PAGES), SITE + "static/dossiers.html",
            *(SITE + f"static/dossier-{x.stem}.html" for x in sorted((ROOT / "data" / "tool-dossiers").glob("*.json")))]
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                     + "".join(f"  <url><loc>{esc(u)}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    return urls


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    print(f"static pages: {len(build(a.out)) - 1} written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
