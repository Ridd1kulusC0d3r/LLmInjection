#!/usr/bin/env python3
"""The eras of the AI threat landscape: a whitepaper (pt-BR) built from data/ai-threat-eras.json and data/incidents.json.

The eras, their defining cases and the defensive moves are curated in data/ai-threat-eras.json. Everything counted
(incidents per era, how the AI role is evidenced, Latin American records) comes from data/incidents.json, so the
paper moves with the data. An incident is placed in an era only when its whole date range falls inside the era's
window; a record dated only "2025" or "2026" spans two eras and is counted apart as not placeable.

Outputs:

  docs/pt-BR/ERAS-AMEACAS-IA.md                     the whitepaper text (generated, do not edit by hand)
  docs/AI-THREAT-ERAS.md                            English summary with the same numbers
  reports/pdf/LLMI-ER-2026-12-eras-ameacas-ia.pdf    print edition, stamped with /LLMISourceSHA256

    python3 scripts/build_ai_eras.py           # write both Markdown files and render the PDF (Chromium via Playwright, pypdf, poppler)
    python3 scripts/build_ai_eras.py --md      # only the Markdown
    python3 scripts/build_ai_eras.py --check   # stdlib only: fail when a file is stale or a content rule fails

Content rules: TLP:CLEAR names only, no model or vendor-model identifiers in the prose, no URL outside the project,
no IPv4 address, every cited id exists in data/, every defining case falls inside its era, the eras are contiguous
and the no-regional-impact wording is used wherever an era has no Latin American record.
"""

from __future__ import annotations

import argparse
import calendar
import json
import subprocess
import sys
import tempfile
from collections import Counter
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_executive_brief as beb  # noqa: E402
import build_panorama as bp  # noqa: E402
import build_print_report as bpr  # noqa: E402
import build_report_exports as bre  # noqa: E402
import cti_products as P  # noqa: E402
import report_structure as rs  # noqa: E402
from common import ROOT  # noqa: E402

EXPORT_FORMAT = "1"
DATA = ROOT / "data/ai-threat-eras.json"
MD_PT = ROOT / "docs/pt-BR/ERAS-AMEACAS-IA.md"
MD_EN = ROOT / "docs/AI-THREAT-ERAS.md"
PDF = ROOT / "reports/pdf/LLMI-ER-2026-12-eras-ameacas-ia.pdf"
CSS = (ROOT / "scripts/print_report.css", ROOT / "scripts/executive_brief.css", ROOT / "scripts/ai_eras.css")
PAGES = (10, 15)
SPLIT_AT = 8  # eras with more defining cases than this get a second page
NO_REGIONAL = P.NO_REGIONAL
BASIS_PT = {
    "runtime-observed": "IA em execução observada",
    "source-stated": "papel da IA descrito pela fonte",
    "label-only": "IA só como rótulo do publicador",
    "not-shown": "fonte não mostra papel da IA",
}
BASIS_ORDER = ("runtime-observed", "source-stated", "label-only", "not-shown")
esc, rich = beb.esc, beb.rich


# --------------------------------------------------------------------------------------------------- facts


def span(d: str) -> tuple[date, date]:
    """First and last day a date string can mean: '2026' is the whole year, '2026-07' the whole month."""
    parts = [int(x) for x in d.split("-")]
    if len(parts) == 1:
        return date(parts[0], 1, 1), date(parts[0], 12, 31)
    if len(parts) == 2:
        return date(parts[0], parts[1], 1), date(parts[0], parts[1], calendar.monthrange(parts[0], parts[1])[1])
    return date(*parts), date(*parts)


def window(e: dict, as_of: date) -> tuple[date, date]:
    return (date.fromisoformat(e["start"]) if e["start"] else date(1, 1, 1), date.fromisoformat(e["end"]) if e["end"] else date(as_of.year, 12, 31))


def facts() -> dict:
    spec = json.loads(DATA.read_text(encoding="utf-8"))
    inc = json.loads((ROOT / "data/incidents.json").read_text(encoding="utf-8"))
    by_id = {i["id"]: i for i in inc}
    as_of = date.fromisoformat(spec["meta"]["as_of"])
    eras = spec["eras"]
    wins = [window(e, as_of) for e in eras]
    placed: dict[str, list[dict]] = {e["id"]: [] for e in eras}
    unplaced: list[dict] = []
    for i in inc:
        a, b = span(i["date"])
        home = [e["id"] for e, (s, t) in zip(eras, wins, strict=True) if s <= a and b <= t]
        (placed[home[0]] if home else unplaced).append(i)
    per = {}
    for e, (s, t) in zip(eras, wins, strict=True):
        rows = placed[e["id"]]
        basis = Counter(i["ai_role_basis"] for i in rows)
        latam = [i for i in rows if set(i.get("regions", [])) & bp.LATAM]
        cases = []
        for c in e["cases"]:
            i = by_id.get(c["id"])
            cases.append(
                {**c, "date": i["date"] if i else "?", "exists": i is not None, "inside": bool(i) and span(i["date"])[0] <= t and span(i["date"])[1] >= s}
            )
        per[e["id"]] = {
            "n": len(rows),
            "basis": basis,
            "shown": basis["runtime-observed"] + basis["source-stated"],
            "runtime": basis["runtime-observed"],
            "latam": latam,
            "cases": cases,
            "window": (s, t),
        }
    total = Counter(i["ai_role_basis"] for i in inc)
    return {
        "spec": spec,
        "as_of": as_of,
        "per": per,
        "unplaced": unplaced,
        "n": len(inc),
        "total": total,
        "year_only": sum(1 for i in inc if len(i["date"]) == 4),
    }


def pct(a: int, b: int) -> str:
    return f"{round(100 * a / b)}%" if b else "0%"


# --------------------------------------------------------------------------------------------------- markdown


def ids_txt(ids: list[str]) -> str:
    return f" ({', '.join(f'`{x}`' for x in ids)})" if ids else ""


def latam_line(p: dict) -> str:
    if not p["latam"]:
        return NO_REGIONAL
    names = "; ".join(f"`{i['id']}` ({', '.join(sorted(set(i['regions']) & bp.LATAM))})" for i in p["latam"])
    return f"{len(p['latam'])} registro(s) com país latino-americano: {names}."


def markdown_pt(f: dict) -> str:
    s, m = f["spec"], f["spec"]["meta"]
    L = [
        f"# {m['title']}",
        "",
        f"**{m['subtitle']}**",
        "",
        f"`{m['id']}` · TLP:{m['tlp']} · base de {m['as_of']} · gerado por `scripts/build_ai_eras.py` a partir de "
        "`data/ai-threat-eras.json` e `data/incidents.json`. Não edite à mão.",
        "",
        f"> {m['inspiration']}",
        "",
        "## Em três frases",
        "",
    ]
    L += [f"{n}. {t}" for n, t in enumerate(m["thesis"], 1)]
    L += [
        "",
        "## As cinco eras",
        "",
        "| Era | Período | Duração | Crença que parou de funcionar | Incidentes na era | Papel da IA mostrado pela fonte |",
        "|---|---|---|---|---:|---:|",
    ]
    for e in s["eras"]:
        p = f["per"][e["id"]]
        L.append(f'| {e["n"]}. {e["name"]}: {e["headline"]} | {e["period"]} | {e["duration"]} | "{e["belief"]}" | {p["n"]} | {p["shown"]} |')
    L += [
        "",
        f"Um incidente entra numa era só quando o intervalo inteiro da sua data cabe nela. {len(f['unplaced'])} dos {f['n']} "
        "incidentes têm só o ano na fonte e atravessam duas eras; ficam fora da contagem por era.",
        "",
        "## Os três papéis da IA",
        "",
    ]
    L += [f"- **{r['label']}.** {r['text']}" for r in m["roles"]]
    for e in s["eras"]:
        p = f["per"][e["id"]]
        L += [
            "",
            f"## Era {e['n']} · {e['name']}: {e['headline']}",
            "",
            f'**{e["period"]}, {e["duration"]}.** A crença que parou de funcionar: "{e["belief"]}"',
            "",
            f"**Quem consegue atacar.** {e['who']}",
            "",
            e["shift"],
            "",
        ]
        if e.get("why_it_held"):
            L += [f"**Por que a crença se sustentava.** {e['why_it_held']}", ""]
        if e.get("why_it_broke"):
            L += [f"**Por que deixou de valer.** {e['why_it_broke']}", ""]
        L += ["| Papel | Nesta era |", "|---|---|"]
        L += [f"| {r['label']} | {e['roles'][r['key']]} |" for r in m["roles"]]
        L += ["", "Casos definidores:", "", "| Data | Caso | Registro |", "|---|---|---|"]
        L += [f"| {c['date']} | {c['label']} | `{c['id']}` |" for c in p["cases"]]
        if e["refs"]:
            L += ["", f"Referências: {', '.join(f'`{x}`' for x in e['refs'])}."]
        b = p["basis"]
        L += [
            "",
            f"Evidência na era: {p['n']} incidente(s) datado(s) dentro da janela; " + ", ".join(f"{b[k]} com {BASIS_PT[k]}" for k in BASIS_ORDER) + ".",
            "",
            f"América Latina: {latam_line(p)}",
            "",
            "O que fazer:",
            "",
        ]
        L += [f"- {d['text']}{ids_txt(d['ids'])}" for d in e["defend"]]
    t = f["total"]
    L += [
        "",
        "## O que a evidência mostra e o que não mostra",
        "",
        f"- Em {f['n']} incidentes, o papel da IA é só rótulo do publicador em {t['label-only']} ({pct(t['label-only'], f['n'])}); "
        f"a fonte descreve o papel em {t['source-stated']} e a IA em execução foi observada em {t['runtime-observed']} ({pct(t['runtime-observed'], f['n'])}).",
        f"- {f['year_only']} incidentes têm só o ano na fonte. Os limites entre eras são juízo analítico com confiança baixa; a ordem das eras, não.",
        "- A compressão das janelas também reflete mais equipes procurando e publicando em 2026, e este repositório passou a coletar em 2026. "
        "Parte do aumento é visibilidade, não só atividade.",
        "",
        "| Julgamento | Probabilidade (ICD 203) | Confiança | Base |",
        "|---|---|---|---|",
    ]
    for j in s["judgments"]:
        band = rs.probability(j["probability"])["band"]
        L.append(f"| **{j['id']}** {j['text']} | {j['probability']} ({band[0]}-{band[1]}%) | {j['confidence']} | {j['basis']} |")
    d = s["dragos_review"]
    L += ["", "## Leitura crítica do whitepaper da Dragos", ""]
    L += [f"- {r['what']}: {r['how']}" + (f" (`{r['id']}`)." if r.get("id") else ".") for r in d["read"]]
    L += [""] + [f"- **{x['kind']}.** {x['text']}" for x in d["points"]]
    L += ["", "## Escolha um caminho", "", "Não é preciso vencer o atacante em IA. É preciso fazer o trabalho adiado, na velocidade da era atual:", ""]
    L += [f"{n}. {x['text']}{ids_txt(x['ids'])}" for n, x in enumerate(s["path"], 1)]
    L += [
        "",
        "## Método",
        "",
        "- Só registros deste repositório; cada caso citado é um incidente em `data/incidents.json` com as fontes originais e nota Admiralty.",
        "- Probabilidade na escala ICD 203; confiança alta, moderada ou baixa mede a base do julgamento, não a probabilidade.",
        "- TLP:CLEAR. Sem payload, sem indicador ativo e sem nome de pessoa física.",
        f"- Edição impressa: `{PDF.relative_to(ROOT).as_posix()}`. Resumo em inglês: `{MD_EN.relative_to(ROOT).as_posix()}`.",
        "",
    ]
    return "\n".join(L)


def markdown_en(f: dict) -> str:
    s, m = f["spec"], f["spec"]["meta"]
    L = [
        f"# {m['title_en']}",
        "",
        f"`{m['id']}` · TLP:{m['tlp']} · data as of {m['as_of']} · generated by `scripts/build_ai_eras.py`; do not edit by hand.",
        "",
        f"The full whitepaper is in Portuguese: [`{MD_PT.relative_to(ROOT).as_posix()}`](pt-BR/{MD_PT.name}), print edition "
        f"`{PDF.relative_to(ROOT).as_posix()}`. It applies the eras framing of Dragos's December 2026 OT whitepaper to AI threats, "
        "with this repository's incidents as evidence.",
        "",
        "| Era | Window | Incidents dated inside | AI role shown by the source | AI at runtime observed | Defining cases |",
        "|---|---|---:|---:|---:|---|",
    ]
    for e in s["eras"]:
        p = f["per"][e["id"]]
        a, b = p["window"]
        win = f"{'…' if not e['start'] else a.isoformat()} to {'today' if not e['end'] else b.isoformat()}"
        L.append(f"| {e['n']}. {e['name_en']} | {win} | {p['n']} | {p['shown']} | {p['runtime']} | {', '.join(f'`{c["id"]}`' for c in p['cases'])} |")
    t = f["total"]
    L += [
        "",
        f"{len(f['unplaced'])} of {f['n']} incidents carry only a year that spans two eras and are not placed. "
        f"Across all incidents the AI role is a publisher label only in {t['label-only']} ({pct(t['label-only'], f['n'])}) and observed at runtime in "
        f"{t['runtime-observed']} ({pct(t['runtime-observed'], f['n'])}).",
        "",
        "Key judgments (ICD 203 probability, confidence):",
        "",
    ]
    L += [f"- **{j['id']}** ({j['probability']}, {j['confidence']}): see the Portuguese text." for j in s["judgments"]]
    L.append("")
    return "\n".join(L)


# --------------------------------------------------------------------------------------------------- print


def page(n: int, total: int, body: str) -> str:
    foot = f'<footer class="pf"><span>LLMInjection · As eras das ameaças de IA · 2026-12</span><span><b>TLP:CLEAR</b> · {n}/{total}</span></footer>'
    return f'<section class="pg"><div class="in">{body}</div>{foot}</section>'


def html_doc(f: dict) -> str:
    s, m = f["spec"], f["spec"]["meta"]
    css = "\n".join(p.read_text(encoding="utf-8") for p in CSS)
    cover = (
        '<div class="cv-grid"></div><header class="cv-top"><span>LLMINJECTION · WHITEPAPER</span><span class="tlp">TLP:CLEAR</span></header>'
        f'<div class="cv-title"><div class="cv-kicker">Inteligência de ameaças a sistemas de IA · {esc(m["as_of"][:7])}</div>'
        f"<h1>{esc(m['title'])}</h1><p>{esc(m['subtitle'])}</p></div>"
        f'<div class="cv-aud"><span class="lbl">Público</span>Defensores, gestores de risco e diretoria<br><span class="cv-tlp">TLP:CLEAR</span></div>'
        f"{bpr.art('rastreador', 'cv-monster')}"
        f'<footer class="cv-foot"><div><b>{esc(m["id"])}</b> · base {esc(m["as_of"])}</div><div>{f["n"]} incidentes em data/</div>'
        "<div>Gerado dos dados do repositório LLMInjection</div></footer>"
    )
    P_: list[str] = []

    strip = '<div class="strip">'
    weights = (30, 22, 17, 15, 16)
    for e, w in zip(s["eras"], weights, strict=True):
        strip += (
            f'<div class="e{" now" if not e["end"] else ""}" style="flex:{w}"><div><span class="k">Era {e["n"]}</span>'
            f"<h3>{esc(e['name'])}</h3></div><p>{esc(e['period'])}<br>{esc(e['duration'])}</p></div>"
        )
    strip += "</div>"
    intro = beb.head("01 · Tese", "Cinco eras, cada uma mais curta", m["inspiration"])
    intro += '<ol class="thesis">' + "".join(f"<li>{rich(t)}</li>" for t in m["thesis"]) + "</ol>" + strip
    intro += '<div class="roles">' + "".join(f"<div><b>{esc(r['label'])}</b>{esc(r['text'])}</div>" for r in m["roles"]) + "</div>"
    P_.append(intro)

    tab = beb.head("02 · Panorama", "As eras em números", "Contagem dos incidentes de data/incidents.json cuja data cabe inteira na janela de cada era.")
    tab += (
        '<table class="t"><thead><tr><th>Era</th><th>Período</th><th>Crença que parou de funcionar</th><th>Incid.</th>'
        "<th>Papel mostrado</th><th>Em execução</th></tr></thead><tbody>"
    )
    for e in s["eras"]:
        p = f["per"][e["id"]]
        tab += (
            f"<tr><td><b>{e['n']}. {esc(e['name'])}</b><br>{esc(e['headline'])}</td><td>{esc(e['period'])}<br><i>{esc(e['duration'])}</i></td>"
            f'<td>“{esc(e["belief"])}”</td><td class="n">{p["n"]}</td><td class="n">{p["shown"]}</td><td class="n">{p["runtime"]}</td></tr>'
        )
    tab += "</tbody></table>"
    t = f["total"]
    tab += (
        f'<div class="tally" style="margin-top:6mm"><div><b>{f["n"]}</b><span>incidentes na base</span></div>'
        f"<div><b>{len(f['unplaced'])}</b><span>só com o ano, atravessam duas eras e ficam fora da contagem</span></div>"
        f"<div><b>{pct(t['label-only'], f['n'])}</b><span>com a IA só como rótulo do publicador</span></div>"
        f"<div><b>{pct(t['runtime-observed'], f['n'])}</b><span>com IA em execução observada</span></div></div>"
    )
    tab += (
        '<div class="callout"><b>Como ler</b>“Papel mostrado” soma os incidentes em que a fonte descreve o que a IA fez ou em que a IA em '
        "execução foi observada. O restante traz a IA só como rótulo de quem publicou. Uma era com muitos incidentes e pouco papel mostrado "
        "é uma era de muito relato e pouca prova.</div>"
    )
    P_.append(tab)

    for e in s["eras"]:
        p = f["per"][e["id"]]
        b = beb.head(f"Era {e['n']} · {e['period']} · {e['duration']}", f"{e['name']}: {e['headline']}")
        b += (
            f'<div class="belief"><span>A crença que parou de funcionar</span><q>{esc(e["belief"])}</q>'
            f"<p>{esc(e.get('why_it_broke') or e.get('why_it_held'))}</p></div>"
        )
        b += f'<p class="who"><b>Quem consegue atacar.</b> {esc(e["who"])}</p><p class="shift">{esc(e["shift"])}</p>'
        b += '<div class="rl3">' + "".join(f"<div><b>{esc(r['label'])}</b>{esc(e['roles'][r['key']])}</div>" for r in m["roles"]) + "</div>"
        cases = (
            '<table class="t cases"><thead><tr><th>Data</th><th>Caso definidor</th><th>Registro</th></tr></thead><tbody>'
            + "".join(f'<tr><td class="d">{esc(c["date"])}</td><td>{esc(c["label"])}</td><td class="id">{esc(c["id"])}</td></tr>' for c in p["cases"])
            + "</tbody></table>"
        )
        ev = (
            f'<div class="ev3"><div><b>{p["n"]}</b><span>incidentes datados na era</span></div>'
            f"<div><b>{p['shown']}</b><span>com o papel da IA mostrado pela fonte</span></div>"
            f"<div><b>{len(p['latam'])}</b><span>na América Latina{'' if p['latam'] else '. ' + esc(NO_REGIONAL)}</span></div></div>"
        )
        do = (
            '<p class="sub" style="margin-top:4mm">O que fazer</p><ul class="do">'
            + "".join(f"<li>{esc(d['text'])}{f'<i>{esc(", ".join(d["ids"]))}</i>' if d['ids'] else ''}</li>" for d in e["defend"])
            + "</ul>"
        )
        if len(p["cases"]) <= SPLIT_AT:
            P_.append(b + f'<div class="erow"><div>{cases}</div>{ev}</div>' + do)
        else:  # a long era gets a second page for its cases and defences
            P_.append(b + ev.replace('class="ev3"', 'class="ev3 row"'))
            P_.append(beb.head(f"Era {e['n']} · casos e defesa", f"{e['name']}: o que mostra e o que fazer") + cases + do)

    ev = beb.head(
        "08 · Evidência",
        "O que a evidência mostra e o que não mostra",
        "O que aconteceu e quanto confiamos são perguntas diferentes. Cada julgamento traz as duas.",
    )
    ev += '<table class="t"><thead><tr><th>Julgamento</th><th>Probabilidade</th><th>Confiança</th><th>Base</th></tr></thead><tbody>'
    for j in s["judgments"]:
        band = rs.probability(j["probability"])["band"]
        ev += (
            f"<tr><td><b>{esc(j['id'])}</b> {esc(j['text'])}</td><td>{esc(j['probability'])}<br><i>{band[0]}-{band[1]}%</i></td>"
            f"<td>{esc(j['confidence'])}</td><td>{esc(j['basis'])}</td></tr>"
        )
    ev += "</tbody></table>"
    ev += (
        '<table class="t" style="margin-top:6mm"><thead><tr><th>Como a fonte mostra o papel da IA</th><th>Incidentes</th><th>Parcela</th></tr></thead><tbody>'
        + "".join(f'<tr><td>{esc(BASIS_PT[k])}</td><td class="n">{t[k]}</td><td class="n">{pct(t[k], f["n"])}</td></tr>' for k in BASIS_ORDER)
        + "</tbody></table>"
    )
    ev += (
        '<div class="callout"><b>Limites</b>Os limites entre eras são juízo analítico com confiança baixa; a ordem das eras não. '
        "A compressão das janelas também reflete mais equipes procurando e publicando em 2026, e este repositório passou a coletar em 2026. "
        f"{f['year_only']} incidentes têm só o ano na fonte.</div>"
    )
    P_.append(ev)

    reg = beb.head("09 · Região", "Brasil e América Latina por era", "Incidentes datados na era com pelo menos um país latino-americano.")
    reg += '<table class="t"><thead><tr><th>Era</th><th>Registros</th><th>Leitura</th></tr></thead><tbody>'
    for e in s["eras"]:
        p = f["per"][e["id"]]
        txt = "; ".join(f"{i['id']} ({', '.join(sorted(set(i['regions']) & bp.LATAM))})" for i in p["latam"]) if p["latam"] else NO_REGIONAL
        reg += (
            f'<tr><td><b>{e["n"]}. {esc(e["name"])}</b></td><td class="n">{len(p["latam"])}</td>'
            f'<td class="{"" if p["latam"] else "no"}" style="overflow-wrap:anywhere">{esc(txt)}</td></tr>'
        )
    reg += "</tbody></table>"
    un_latam = [i for i in f["unplaced"] if set(i.get("regions", [])) & bp.LATAM]
    reg += (
        f'<p class="src"><b>Sem era:</b> {len(un_latam)} incidente(s) latino-americano(s) só com o ano na fonte. '
        "<b>Fonte:</b> data/incidents.json, campo regions; lista de países em scripts/build_panorama.py.</p>"
    )
    P_.append(reg)

    d = s["dragos_review"]
    dr = beb.head(
        "10 · Leitura crítica",
        "O que conferimos no whitepaper da Dragos",
        "Usamos a ideia das eras. Antes, conferimos as afirmações sobre IA nos originais da própria Dragos.",
    )
    dr += (
        '<ul class="meth">'
        + "".join(f"<li><b>{esc(r['what'])}</b>: {esc(r['how'])}{f' ({esc(r["id"])})' if r.get('id') else ''}.</li>" for r in d["read"])
        + "</ul>"
    )
    dr += (
        '<div class="pts">'
        + "".join(f'<div class="pt {esc(x["kind"])}"><b>{esc(x["kind"])}</b><div>{esc(x["text"])}</div></div>' for x in d["points"])
        + "</div>"
    )
    P_.append(dr)

    pa = beb.head(
        "11 · Caminho", "Escolha um caminho e comece", "Não é preciso vencer o atacante em IA. É preciso fazer o trabalho adiado, na velocidade da era atual."
    )
    pa += '<ol class="path">' + "".join(f"<li>{esc(x['text'])}<i>{esc(', '.join(x['ids']))}</i></li>" for x in s["path"]) + "</ol>"
    pa += (
        '<ul class="meth"><li>Gerado de data/ai-threat-eras.json e data/incidents.json por scripts/build_ai_eras.py. O make check falha se o texto '
        "ou este PDF divergirem dos dados.</li><li>Cada caso citado é um incidente de data/incidents.json com as fontes originais e nota Admiralty; "
        "cada controle e detecção está em data/controls.json e data/detections.json.</li>"
        "<li>TLP:CLEAR. Sem payload, sem indicador ativo e sem nome de pessoa física.</li></ul>"
    )
    pa += f'<p class="src"><b>Texto completo:</b> {esc(MD_PT.relative_to(ROOT).as_posix())} · <b>Repositório:</b> {esc(P.REPO_URL)}</p>'
    P_.append(pa)

    total = len(P_) + 1
    body = f'<section class="pg cover">{cover}</section>' + "".join(page(i + 2, total, b_) for i, b_ in enumerate(P_))
    return (
        f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{esc(m["title"])}</title><style>{css}</style></head>'
        f'<body class="brief">{body}</body></html>'
    )


# --------------------------------------------------------------------------------------------------- rules


def lint(md: str, doc: str, f: dict) -> list[str]:
    errs = []
    text = md + "\n" + rs.text(doc)
    for m in beb.RESTRICTED.finditer(text):
        errs.append(f"restricted name {m.group(0)!r}: TLP:CLEAR material only")
    for m in beb.MODEL_IDS.finditer(text):
        errs.append(f"model or vendor-model name {m.group(0)!r} in the prose")
    for m in beb.URL.finditer(text):
        if not m.group(0).startswith(beb.URL_OK):
            errs.append(f"URL outside the project: {m.group(0)}")
    for m in beb.IPV4.finditer(text):
        errs.append(f"IPv4 address: {m.group(0)}")
    s = f["spec"]
    known = P.ref_index() | {
        r["id"] for name in ("controls", "frameworks", "detections", "sources") for r in json.loads((ROOT / f"data/{name}.json").read_text(encoding="utf-8"))
    }
    cited = [x for e in s["eras"] for x in e["refs"] + [i for d in e["defend"] for i in d["ids"]]]
    cited += [i for x in s["path"] for i in x["ids"]] + [r["id"] for r in s["dragos_review"]["read"] if r.get("id")]
    errs += [f"cited id {x} is not a record in data/" for x in cited if x not in known]
    for e in s["eras"]:
        for c in f["per"][e["id"]]["cases"]:
            if not c["exists"]:
                errs.append(f"{e['id']}: case {c['id']} is not in data/incidents.json")
            elif not c["inside"]:
                errs.append(f"{e['id']}: case {c['id']} dated {c['date']} falls outside the era")
    eras = s["eras"]
    if eras[0]["start"] is not None or eras[-1]["end"] is not None:
        errs.append("the first era must be open at the start and the last one open at the end")
    for a, b in zip(eras, eras[1:], strict=False):
        if date.fromisoformat(b["start"]) != date.fromordinal(date.fromisoformat(a["end"]).toordinal() + 1):
            errs.append(f"{a['id']} and {b['id']} are not contiguous")
    for j in s["judgments"]:
        if not rs.probability(j["probability"]):
            errs.append(f"{j['id']}: probability {j['probability']!r} is not an ICD 203 term")
        if j["confidence"] not in ("alta", "moderada", "baixa"):
            errs.append(f"{j['id']}: confidence must be alta, moderada or baixa")
    if any(not f["per"][e["id"]]["latam"] for e in eras) and NO_REGIONAL not in md:
        errs.append("an era has no Latin American record but the no-regional-impact wording is missing")
    return errs


def build() -> tuple[str, str, str, str, dict]:
    f = facts()
    pt, en, doc = markdown_pt(f), markdown_en(f), html_doc(f)
    digest = beb._h("ai-eras", EXPORT_FORMAT, pt, doc, *(p.read_bytes() for p in CSS), beb.RENDER_JS)
    return pt, en, doc, digest, f


def render(doc: str, digest: str, title: str) -> None:
    with tempfile.TemporaryDirectory() as t:
        src, js, raw = Path(t) / "eras.html", Path(t) / "render.js", Path(t) / "raw.pdf"
        src.write_text(doc, encoding="utf-8")
        js.write_text(beb.RENDER_JS, encoding="utf-8")
        out = subprocess.run(["node", str(js), str(src), str(raw)], capture_output=True, text=True, check=True, cwd=ROOT / "scripts").stdout
        report = json.loads(out.strip().splitlines()[-1])
        print("free space at the foot of each page (px): " + ", ".join(f"{r['page']}:{r['free']}" for r in report if r["free"] is not None))
        bad = [f"page {r['page']}: {b}" for r in report for b in r["bad"]]
        if bad:
            raise SystemExit("content would be cut at the page edge:\n  " + "\n  ".join(bad))
        n, designed = bre.pdf_pages(raw), doc.count('<section class="pg')
        if n != designed or not PAGES[0] <= n <= PAGES[1]:
            raise SystemExit(f"the PDF has {n} pages for {designed} designed pages (allowed {PAGES[0]}-{PAGES[1]})")
        from pypdf import PdfReader, PdfWriter  # noqa: PLC0415 - local render only

        w = PdfWriter(clone_from=PdfReader(raw))
        w.add_metadata(
            {
                "/Title": title,
                "/Author": "LLMInjection",
                "/Subject": "LLMI-ER-2026-12 · TLP:CLEAR",
                "/Keywords": f"llmi-source-sha256:{digest}",
                "/Creator": "scripts/build_ai_eras.py",
                f"/{bre.PDF_KEY}": digest,
            }
        )
        PDF.parent.mkdir(parents=True, exist_ok=True)
        with PDF.open("wb") as fh:
            w.write(fh)
    if bre.pdf_stamp(PDF) != digest:
        raise SystemExit(f"stamp not readable back from {PDF}")
    print(f"wrote {PDF.relative_to(ROOT)} ({PDF.stat().st_size // 1024} KiB, {bre.pdf_pages(PDF)} pages, source {digest[:12]})")


def check() -> int:
    pt, en, doc, digest, f = build()
    errs = lint(pt, doc, f)
    for path, want in ((MD_PT, pt), (MD_EN, en)):
        if not path.exists() or path.read_text(encoding="utf-8") != want:
            errs.append(f"{path.relative_to(ROOT)} is stale")
    got = bre.pdf_stamp(PDF)
    if got != digest:
        errs.append(f"{PDF.relative_to(ROOT)} is stale or unstamped (source {digest[:12]})")
    for e in errs:
        print(f"ERROR {e}")
    if errs:
        print("run `make eras` (needs Chromium via Playwright, pypdf and poppler) and commit the Markdown and the PDF")
        return 1
    print(f"AI eras whitepaper: current (source {digest[:12]})")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--check", action="store_true", help="fail when a file is stale or a content rule fails (stdlib only)")
    g.add_argument("--md", action="store_true", help="write only the Markdown")
    g.add_argument("--html", type=Path, help="write the print HTML to this path (for inspection)")
    a = ap.parse_args()
    if a.check:
        return check()
    pt, en, doc, digest, f = build()
    errs = lint(pt, doc, f)
    for e in errs:
        print(f"ERROR {e}")
    if errs:
        return 1
    if a.html:
        a.html.write_text(doc, encoding="utf-8")
        print(f"wrote {a.html}")
        return 0
    for path, text in ((MD_PT, pt), (MD_EN, en)):
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")
    if a.md:
        return 0
    render(doc, digest, f["spec"]["meta"]["title"])
    txt = bre.norm(subprocess.run(["pdftotext", str(PDF), "-"], capture_output=True, text=True, check=True).stdout)
    miss = [w for w in [e["headline"] for e in f["spec"]["eras"]] + ["TLP:CLEAR"] if bre.norm(w) not in txt]
    for w in miss:
        print(f"ERROR PDF lacks {w!r}")
    return 1 if miss else 0


if __name__ == "__main__":
    sys.exit(main())
