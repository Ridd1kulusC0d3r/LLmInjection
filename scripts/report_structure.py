#!/usr/bin/env python3
"""Reading order for intelligence reports: masthead, BLUF, key judgments, analysis, appendices.

The analyst Markdown is rendered flat by build_report_pages.render(); this module takes that HTML and sorts it by
weight, using only generic structure, never the text of a particular report:

- BLUF: a ``<div class="bluf">`` block, a section titled "BLUF" / "Bottom line", or the first paragraph of the
  executive summary ("Sumário executivo", "Resumo executivo", "Executive summary", "Resumen ejecutivo");
- key judgments: the table under a heading "Julgamentos-chave" / "Key judgments" / "Juicios clave" (h2 or h3), turned
  into cards with the ICD 203 probability band and the confidence level, ranked by probability then confidence;
- "what to do now": bold-led paragraphs right after the key-judgment table ("**Prioridades imediatas:** ...");
- version notes: ``<div class="injected">`` boxes (provenance and changelog), collapsed;
- appendices: sections titled "Apêndice", "Anexo", "Appendix", "Annex", plus source and reference lists and glossaries,
  collapsed by default; long tables (more than LONG_TABLE rows) inside the analysis are collapsed too.

Both the standalone web page (relatorios/<slug>.html) and the Explorer's Reports page use the result, so the two
read the same way. Stdlib only.
"""

from __future__ import annotations

import html
import re

LONG_TABLE = 20

BLUF_HEAD = re.compile(r"^(bluf\b|bottom line|conclus[aã]o principal)", re.I)
SUMMARY_HEAD = re.compile(r"^(\d+\.\s*)?(sum[aá]rio executivo|resumo executivo|resumen ejecutivo|executive summary|resumo)\b", re.I)
KJ_HEAD = re.compile(r"^(\d+\.\s*)?(julgamentos?[- ]chave|key judg?ments?|juicios? clave|principais julgamentos)\b", re.I)
APPX_HEAD = re.compile(r"^(\d+\.\s*)?(ap[êe]ndice|anexo|appendix|annex|fontes e refer[êe]ncias|refer[êe]ncias|references|sources and references"
                       r"|fontes|sources|gloss[áa]rio|glossary)\b", re.I)

# ICD 203 expressions of likelihood, in order; longer phrases first inside each band so "muito provável" never reads
# as "provável" and "improvável" never reads as "provável".
ICD = [
    ("almost-no-chance", (1, 5), ("quase sem chance", "almost no chance", "remote", "remota", "remoto")),
    ("very-unlikely", (5, 20), ("muito improvável", "very unlikely", "highly improbable", "muy improbable")),
    ("unlikely", (20, 45), ("improvável", "unlikely", "improbable", "improbable")),
    ("even-chance", (45, 55), ("chance equilibrada", "chances iguais", "roughly even chance", "even chance", "possível", "posible")),
    ("likely", (55, 80), ("provável", "likely", "probable", "probable")),
    ("very-likely", (80, 95), ("muito provável", "very likely", "highly probable", "muy probable")),
    ("almost-certain", (95, 99), ("quase certo", "almost certain", "almost certainly", "nearly certain", "casi seguro")),
]
CONF = {"alta": "high", "high": "high", "elevada": "high", "moderada": "moderate", "moderate": "moderate", "média": "moderate",
        "media": "moderate", "medium": "moderate", "baixa": "low", "low": "low", "baja": "low"}
CONF_RANK = {"high": 3, "moderate": 2, "low": 1}

COLS = {
    "id": re.compile(r"^(#|id|n[ºo°.]?)$", re.I),
    "judgment": re.compile(r"^(julgamento|judg?ment|juicio|avalia[çc][ãa]o|assessment)", re.I),
    "probability": re.compile(r"^(probabilidade|probability|likelihood|probabilidad|chance)", re.I),
    "confidence": re.compile(r"^(confian[çc]a|confidence|confianza)", re.I),
    "basis": re.compile(r"^(base|basis|fundamento|evid[êe]ncia|evidence|fontes?|sources?)", re.I),
}


def text(h: str) -> str:
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))).strip()


def probability(raw: str) -> dict | None:
    low = text(raw).lower()
    best = None
    for idx, (key, band, words) in enumerate(ICD):
        for w in words:
            pos = low.find(w)
            if pos < 0:
                continue
            # "provável" inside "improvável" or "muito provável" is not a match for the shorter phrase
            if best is None or len(w) > len(best[2]):
                best = (idx, key, w, band)
    if not best:
        return None
    idx, key, _, band = best
    return {"index": idx, "key": key, "band": list(band), "label": text(raw)}


def confidence(raw: str) -> str:
    low = text(raw).lower()
    for w, k in CONF.items():
        if re.search(rf"\b{re.escape(w)}\b", low):
            return k
    return ""


def _blocks(h: str) -> list[str]:
    """Split HTML into top-level blocks: each top-level element with its children (div depth counted)."""
    out, i, n = [], 0, len(h)
    tag_re = re.compile(r"<(/?)([a-zA-Z][\w-]*)\b[^>]*?(/?)>")
    while i < n:
        while i < n and h[i].isspace():
            i += 1
        if i >= n:
            break
        m = tag_re.match(h, i)
        if not m or m.group(1):
            j = h.find("<", i + 1)
            j = n if j < 0 else j
            out.append(h[i:j])
            i = j
            continue
        name = m.group(2).lower()
        if name in ("br", "hr", "img", "input") or m.group(3):
            out.append(m.group(0))
            i = m.end()
            continue
        depth, j = 0, i
        for t in tag_re.finditer(h, i):
            if t.group(2).lower() != name or t.group(3):
                continue
            depth += -1 if t.group(1) else 1
            if depth == 0:
                j = t.end()
                break
        else:
            j = n
        out.append(h[i:j])
        i = j
    return [b for b in out if b.strip()]


def _heading(block: str) -> tuple[int, str, str] | None:
    m = re.match(r"<h([2-4])(?:\s+id=\"([^\"]*)\")?[^>]*>(.*)</h\1>\s*$", block, re.S)
    return (int(m.group(1)), m.group(2) or "", m.group(3)) if m else None


def _rows(table_block: str) -> list[dict[str, str]]:
    """Rows of the first table in a block as {column-role: cell html}, the role taken from the header text."""
    head = [text(c) for c in re.findall(r"<th[^>]*>(.*?)</th>", table_block, re.S)]
    roles = []
    for h in head:
        roles.append(next((k for k, rx in COLS.items() if rx.search(h)), ""))
    rows = []
    for tr in re.findall(r"<tr>(.*?)</tr>", table_block.split("</thead>", 1)[-1], re.S):
        cells = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
        row = {}
        for k, c in enumerate(cells):
            role = roles[k] if k < len(roles) else ""
            if role and role not in row:
                row[role] = c.strip()
        if row.get("judgment"):
            rows.append(row)
    return rows


def judgments(table_block: str) -> list[dict]:
    """Key-judgment cards from a table, ranked by ICD 203 probability, then confidence, then the analyst's order."""
    cards = []
    for n, r in enumerate(_rows(table_block)):
        p = probability(r.get("probability", "")) if r.get("probability") else None
        c = confidence(r.get("confidence", ""))
        cards.append({"id": text(r.get("id", "")) or f"J{n + 1}", "order": n, "text": r["judgment"], "basis": r.get("basis", ""),
                      "probability": p, "confidence": c, "confidence_label": text(r.get("confidence", ""))})
    cards.sort(key=lambda x: (-(x["probability"]["index"] if x["probability"] else -1), -CONF_RANK.get(x["confidence"], 0), x["order"]))
    for k, x in enumerate(cards, 1):
        x["rank"] = k
    return cards


def _is_table(block: str) -> bool:
    return "<table" in block[:400]


def _row_count(block: str) -> int:
    return block.split("</thead>", 1)[-1].count("<tr>")


def structure(content: str) -> dict:
    """Sort rendered report HTML into the reading order. Returns html fragments and the key-judgment cards."""
    blocks = _blocks(content)
    pre: list[str] = []
    sections: list[dict] = []
    for b in blocks:
        hd = _heading(b)
        if hd and hd[0] == 2:
            sections.append({"id": hd[1], "title_html": hd[2], "title": re.sub(r"^\d+[.\s]\s*", "", text(hd[2])), "head": b, "body": []})
        elif sections:
            sections[-1]["body"].append(b)
        else:
            pre.append(b)

    history = [b for b in pre if b.startswith('<div class="injected"')]
    bluf_parts = [b for b in pre if b.startswith('<div class="bluf"')]
    lead_other = [b for b in pre if b not in history and b not in bluf_parts]
    bluf = "".join(re.sub(r'^<div class="bluf">|</div>$', "", b.strip()) for b in bluf_parts)
    kj: list[dict] = []
    kj_note = ""
    actions: list[str] = []
    analysis: list[dict] = []
    appendices: list[dict] = []

    for s in sections:
        body = s["body"]
        title = s["title"]
        if BLUF_HEAD.search(title) and not bluf:
            bluf = "".join(body)
            continue
        if KJ_HEAD.search(title) and not kj:
            tbl = next((b for b in body if _is_table(b)), "")
            kj = judgments(tbl) if tbl else []
            if kj:
                ti = body.index(tbl)
                kj_note = "".join(b for b in body[:ti] if b.startswith("<p"))
                after = body[ti + 1:]
                acts = [b for b in after if b.startswith("<p><strong>")]
                actions += acts
                rest = [b for b in body[:ti] if not b.startswith("<p")] + [b for b in after if b not in acts]
                if not "".join(rest).strip():
                    continue
                body = rest
        if APPX_HEAD.search(title):
            appendices.append({**s, "body": body})
            continue
        if SUMMARY_HEAD.search(title):
            # the first paragraph of the summary is the bottom line when there is no explicit BLUF
            if not bluf:
                first = next((b for b in body if b.startswith("<p>")), "")
                if first:
                    bluf = first
                    body = [b for b in body if b is not first]
            # key judgments as a subsection of the summary
            if not kj:
                for k, b in enumerate(body):
                    hd = _heading(b)
                    if hd and hd[0] == 3 and KJ_HEAD.search(text(hd[2])):
                        end = next((j for j in range(k + 1, len(body)) if (_heading(body[j]) or (0,))[0] == 3), len(body))
                        sub = body[k + 1:end]
                        tbl = next((x for x in sub if _is_table(x)), "")
                        if not tbl:
                            break
                        cards = judgments(tbl)
                        if not cards:
                            break
                        kj = cards
                        ti = sub.index(tbl)
                        kj_note = "".join(x for x in sub[:ti] if x.startswith("<p"))
                        after = sub[ti + 1:]
                        actions += [x for x in after if x.startswith("<p><strong>")]
                        left = [x for x in sub[:ti] if not x.startswith("<p")] + [x for x in after if not x.startswith("<p><strong>")]
                        body = body[:k] + left + body[end:]
                        break
        analysis.append({**s, "body": body})

    def collapse_long(body: list[str]) -> list[str]:
        out = []
        for b in body:
            n = _row_count(b) if b.startswith('<div class="wtbl"') else 0
            out.append(f'<details class="longtbl"><summary data-rows="{n}">{n}</summary>{b}</details>' if n > LONG_TABLE else b)
        return out

    return {
        "bluf": bluf.strip(),
        "actions": "".join(actions),
        "kj": kj,
        "kj_note": kj_note,
        "history": "".join(history),
        "history_count": sum(len(re.findall(r"<p>\s*(?:<strong>)?v?\d+\.\d+", b)) or 1 for b in history),
        "lead": "".join(lead_other),
        "sections": [{"id": s["id"], "title": s["title"], "head": s["head"], "html": "".join(collapse_long(s["body"]))} for s in analysis],
        "appendices": [{"id": s["id"], "title": s["title"], "head": s["head"], "html": "".join(s["body"]),
                        "rows": sum(_row_count(b) for b in s["body"] if "<table" in b),
                        "items": sum(b.count("<li>") for b in s["body"])} for s in appendices],
    }


def subheads(section_html: str) -> list[tuple[str, str]]:
    """(id, text) of the h3 headings inside a section, for the table of contents."""
    return [(m.group(1), text(m.group(2))) for m in re.finditer(r'<h3 id="([^"]+)"[^>]*>(.*?)</h3>', section_html, re.S)]


# ---------------------------------------------------------------------------------------------- product types

PRODUCTS = ["intel", "alert", "weekly", "trends", "monthly", "quarterly", "dossier", "actor", "threatmodel", "diff", "platform", "intake", "report", "template"]


def product_of(rel: str, kind: str, title: str, fm: dict) -> str:
    """Product type for the Reports landing, from the folder, file name, title and an optional `product:` key."""
    if fm.get("product") in PRODUCTS:
        return fm["product"]
    if kind == "template":
        return "template"
    parts = rel.split("/")
    folder, stem = (parts[-2] if len(parts) > 1 else ""), parts[-1].rsplit(".", 1)[0]
    low = title.lower()
    if folder in ("alerts", "alertas", "flash") or re.match(r"^(alerta|alert|flash)", stem) or low.startswith(("alerta", "flash", "alert:")):
        return "alert"
    if folder in ("quarterly", "trimestral") or re.search(r"\d{4}-q[1-4]", stem.lower()):
        return "quarterly"
    if kind == "intel":
        return "intel"
    if kind == "weekly":
        return "weekly"
    if kind == "trends":
        return "trends"
    if kind == "landscape":
        return "diff" if stem.endswith("-diff") else "monthly"
    if kind == "dossier":
        if stem.startswith(("tcem-", "tm-")) or low.startswith(("modelagem de ameaças", "threat model")):
            return "threatmodel"
        if low.startswith(("perfil de ator", "actor profile")) or stem.startswith("ator-"):
            return "actor"
        return "dossier"
    return kind if kind in PRODUCTS else "report"


def head_meta(md: str) -> dict:
    """Code, version, TLP and cut-off from the report's header strip (<p class="rpt-head">)."""
    m = re.search(r'<p class="rpt-head">(.*?)</p>', md)
    spans = [text(x) for x in re.findall(r"<span[^>]*>(.*?)</span>", m.group(1))] if m else []
    out: dict = {}
    for s in spans:
        if re.match(r"^TLP:", s):
            out["tlp"] = s
        elif d := re.search(r"(?:Corte|Cut-?off|As of)\s*(\d{4}-\d{2}-\d{2})", s, re.I):
            out["asof"] = d.group(1)
        elif v := re.match(r"^(.*?)\s*·\s*v(\d[\w.]*)$", s):
            out["code"], out["version"] = v.group(1), v.group(2)
        elif "code" not in out:
            out["code"] = s
    return out
