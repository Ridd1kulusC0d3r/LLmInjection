#!/usr/bin/env python3
"""One page per actor, campaign, incident, tool, vulnerability and detection, readable without JavaScript.

Each page puts in one place what the Explorer spreads over a drawer and several tabs: what the record is, its evidence
status and confidence, a dated timeline of related records, its relationships, the sources behind it with their
Admiralty code, and where else it appears (reports that mention it, the tool dossier). Pages are written in
Portuguese under static/e/ and in English under static/en/e/, with Open Graph tags for link previews.

It also writes entity-xref.json, the "also in" index the Explorer's entity view loads on demand.
Nothing here adds facts: every value comes from graph.json, data/tool-dossiers and the report Markdown.

    python scripts/build_entity_pages.py --out _site            # normally called by build_site.py
    python scripts/build_entity_pages.py --out _site --check    # rebuild into a temp dir and verify the pages
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://ridd1kulusc0d3r.github.io/LLmInjection/"
TYPES = ("actor", "campaign", "incident", "tool", "vulnerability", "detection")
SKIP = {"id", "type", "name", "summary", "evidence_status", "ai_role_basis", "reliability", "credibility", "source_ids", "sources",
        "external_mappings", "label", "hypothesis", "verification", "confidence", "ai_role_evidence"}

L = {
    "pt": {"lang": "pt-BR", "type": {"actor": "Ator", "campaign": "Campanha", "incident": "Incidente", "tool": "Ferramenta",
                                    "vulnerability": "Vulnerabilidade", "detection": "Detecção"},
           "conf": "Confiança", "evid": "Status de evidência", "facts": "Dados do registro", "timeline": "Linha do tempo",
           "timeline.sub": "Registros ligados a este, por data.", "rels": "Relações", "sources": "Fontes",
           "sources.sub": "Código Admiralty: confiabilidade da fonte (A–F) e credibilidade da informação (1–6).",
           "also": "Também em", "none": "Nada registrado.", "explorer": "Abrir no Explorer interativo", "graph": "Ver no grafo",
           "index": "Páginas por entidade", "other": "English version", "undated": "sem data", "in": "entrada", "out": "saída",
           "static": "Versão estática gerada a partir de graph.json em cada build. Não adiciona fatos.",
           "c": {"high": "alta", "moderate": "moderada", "low": "baixa", "confirmed": "confirmada", "medium": "média"},
           "dossier": "Dossiê da ferramenta", "report": "Relatório", "exposure": "Exposição na internet"},
    "en": {"lang": "en", "type": {"actor": "Actor", "campaign": "Campaign", "incident": "Incident", "tool": "Tool",
                                 "vulnerability": "Vulnerability", "detection": "Detection"},
           "conf": "Confidence", "evid": "Evidence status", "facts": "Record data", "timeline": "Timeline",
           "timeline.sub": "Records linked to this one, by date.", "rels": "Relationships", "sources": "Sources",
           "sources.sub": "Admiralty code: source reliability (A–F) and information credibility (1–6).",
           "also": "Also in", "none": "Nothing recorded.", "explorer": "Open in the interactive Explorer", "graph": "See it in the graph",
           "index": "All entity pages", "other": "Versão em português", "undated": "undated", "in": "incoming", "out": "outgoing",
           "static": "Static version built from graph.json on every build. It adds no facts.",
           "c": {"high": "high", "moderate": "moderate", "low": "low", "confirmed": "confirmed", "medium": "medium"},
           "dossier": "Tool dossier", "report": "Report", "exposure": "Internet exposure"},
}

CSS = """
:root{--bg:#fbfaf7;--fg:#1d1d1b;--mut:#5d5b55;--line:#dedad0;--acc:#8a3b12;--chip:#f0ece2}
@media (prefers-color-scheme:dark){:root{--bg:#141413;--fg:#ecebe6;--mut:#a9a69c;--line:#33322e;--acc:#e0915f;--chip:#24231f}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.55 system-ui,-apple-system,Segoe UI,sans-serif}
main{max-width:980px;margin:0 auto;padding:24px 16px 64px}a{color:var(--acc)}h1{font-size:1.7rem;margin:.1em 0 .3em;overflow-wrap:anywhere}
h2{font-size:1.15rem;margin:2em 0 .4em;padding-top:.6em;border-top:1px solid var(--line)}nav.top{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:.9rem;margin-bottom:18px}
.mut{color:var(--mut)}.eb{font:600 .75rem ui-monospace,Menlo,monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--acc)}
.badges{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}.b{font-size:.8rem;padding:2px 9px;border:1px solid var(--line);border-radius:99px;background:var(--chip)}
dl{display:grid;grid-template-columns:minmax(120px,max-content) 1fr;gap:4px 16px;margin:0}dt{color:var(--mut)}dd{margin:0;overflow-wrap:anywhere}
ul,ol{padding-left:1.2em}li{margin:.3em 0}code{font:.85em ui-monospace,Menlo,monospace;background:var(--chip);padding:1px 4px;border-radius:3px;overflow-wrap:anywhere}
.tl{list-style:none;padding:0;border-left:2px solid var(--line);margin-left:4px}.tl li{padding-left:14px;position:relative}
.tl li:before{content:"";position:absolute;left:-6px;top:.55em;width:10px;height:10px;border-radius:50%;background:var(--bg);border:2px solid var(--acc)}
.tl time{font:.8rem ui-monospace,Menlo,monospace;color:var(--mut);margin-right:8px}
"""


def esc(s: object) -> str:
    return html.escape(str(s), quote=True)


def slug(node_id: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]", "_", node_id)


def node_date(d: dict) -> str:
    return str(d.get("reported") or d.get("first_seen") or d.get("date") or d.get("published") or "")


def admiralty(d: dict) -> str:
    return f"{d.get('reliability') or ''}{d.get('credibility') or ''}"


def xref(out: Path, graph: dict, index: list[dict]) -> dict[str, list[dict]]:
    """Reports (and tool dossiers) that mention each entity: by ID, by CVE/GHSA identifier, or by an actor/tool name."""
    tokens: dict[str, list[re.Pattern]] = {}
    for n in graph["nodes"]:
        if n["type"] not in TYPES:
            continue
        words = [n["id"], *(n.get("data") or {}).get("identifiers", [])]
        if n["type"] in ("actor", "tool") and len(n["label"]) >= 4:
            words.append(n["label"])
        tokens[n["id"]] = [re.compile(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])") for w in words if w]
    found: dict[str, list[dict]] = {}
    for r in index:
        src = out / r["path"]
        if not src.is_file() or r.get("kind") == "template":
            continue
        text = src.read_text(encoding="utf-8")
        href = r.get("page") or r["path"]
        for nid, pats in tokens.items():
            if any(p.search(text) for p in pats):
                found.setdefault(nid, []).append({"t": r["title"], "h": href, "k": "report", "r": r["path"]})
    tools_file = ROOT / "data" / "tools.json"
    for tool in json.loads(tools_file.read_text(encoding="utf-8")) if tools_file.exists() else []:
        if tool.get("dossier_slug"):
            found.setdefault(tool["id"], []).append({"t": tool["name"], "h": f"static/dossier-{tool['dossier_slug']}.html", "k": "dossier",
                                                     "slug": tool["dossier_slug"]})
        if tool.get("exposure_slug"):
            found.setdefault(tool["id"], []).append({"t": tool["name"], "h": "static/exposure.html", "k": "exposure",
                                                     "slug": tool["exposure_slug"]})
    for f in sorted((ROOT / "data" / "tool-dossiers").glob("*.json")):
        meta = json.loads(f.read_text(encoding="utf-8"))["meta"]
        if meta.get("tool_id") and not any(a["k"] == "dossier" for a in found.get(meta["tool_id"], [])):
            found.setdefault(meta["tool_id"], []).append({"t": meta["name"], "h": f"static/dossier-{f.stem}.html", "k": "dossier",
                                                          "slug": f.stem})
    return found


def model(n: dict, nodes: dict[str, dict], edges: list[dict], also: list[dict]) -> dict:
    d = n.get("data") or {}
    rels, src_ids = [], list(d.get("source_ids") or [])
    for e in edges:
        if n["id"] not in (e["source"], e["target"]):
            continue
        out = e["source"] == n["id"]
        other = nodes.get(e["target"] if out else e["source"])
        if not other:
            continue
        if other["type"] == "source":
            src_ids.append(other["id"])
            continue
        src_ids += e.get("evidence_sources") or []
        rels.append({"rel": e["relationship"], "out": out, "id": other["id"], "label": other["label"], "type": other["type"],
                     "confidence": e.get("confidence") or "", "date": node_date(other.get("data") or {})})
    seen, sources = set(), []
    for sid in src_ids:
        s = nodes.get(sid)
        if s and sid not in seen:
            seen.add(sid)
            sd = s.get("data") or {}
            sources.append({"id": sid, "label": s["label"], "publisher": sd.get("publisher", ""), "url": sd.get("url", ""),
                            "admiralty": admiralty(sd), "grade": sd.get("grade", "")})
    sources.sort(key=lambda s: (s["admiralty"] or "Z9", s["publisher"]))
    timeline = sorted([r for r in rels if r["date"]], key=lambda r: r["date"], reverse=True)
    facts = {k: v for k, v in d.items() if k not in SKIP and v not in (None, "", []) and
             (not isinstance(v, (dict, list)) or (isinstance(v, list) and all(not isinstance(x, (dict, list)) for x in v)))}
    return {"id": n["id"], "type": n["type"], "label": n["label"], "summary": d.get("summary") or d.get("hypothesis") or "",
            "confidence": d.get("confidence", ""), "evidence": d.get("evidence_status", ""), "date": node_date(d), "facts": facts,
            "rels": sorted(rels, key=lambda r: (r["rel"], r["label"])), "timeline": timeline, "sources": sources, "also": also}


def render(m: dict, lang: str) -> str:
    t = L[lang]
    other = "pt" if lang == "en" else "en"
    base = "../../../" if lang == "en" else "../../"
    here = f"static/{'en/' if lang == 'en' else ''}e/{slug(m['id'])}.html"
    there = f"static/{'en/' if other == 'en' else ''}e/{slug(m['id'])}.html"
    tl = t["type"][m["type"]]
    desc = (m["summary"] or f"{tl} {m['label']}")[:280]
    conf = t["c"].get(m["confidence"], m["confidence"])
    badges = "".join(f'<span class="b">{esc(k)}: {esc(v)}</span>' for k, v in
                     ((t["conf"], conf), (t["evid"], m["evidence"]), ("ID", m["id"])) if v)

    def fmt(v: object) -> str:
        return ", ".join(map(str, v)) if isinstance(v, list) else str(v)

    facts = "".join(f"<dt>{esc(k.replace('_', ' '))}</dt><dd>{esc(fmt(v))}</dd>" for k, v in m["facts"].items())

    def link(r: dict) -> str:
        if r["type"] in TYPES:
            return f'<a href="{esc(slug(r["id"]))}.html">{esc(r["label"])}</a>'
        return f'<a href="{base}#node={esc(r["id"])}">{esc(r["label"])}</a>'

    timeline = "".join(f'<li><time datetime="{esc(r["date"])}">{esc(r["date"])}</time>{link(r)} <span class="mut">· {esc(t["type"].get(r["type"], r["type"]))} · '
                       f'{esc(r["rel"])}</span></li>' for r in m["timeline"])
    groups: dict[str, list[dict]] = {}
    for r in m["rels"]:
        groups.setdefault(f'{r["rel"]} ({t["out"] if r["out"] else t["in"]})', []).append(r)
    rels = "".join(f"<h3>{esc(k)} · {len(v)}</h3><ul>" + "".join(
        f"<li>{link(r)} <span class=\"mut\">{esc(t['c'].get(r['confidence'], r['confidence']))}</span></li>" for r in v) + "</ul>"
        for k, v in groups.items())
    srcs = "".join(f'<li>{"<a href=" + chr(34) + esc(s["url"]) + chr(34) + ">" + esc(s["label"]) + "</a>" if s["url"] else esc(s["label"])} '
                   f'<span class="mut">· {esc(s["publisher"])}{" · Admiralty " + esc(s["admiralty"]) if s["admiralty"] else ""}</span></li>'
                   for s in m["sources"])
    also = "".join(f'<li><a href="{base}{esc(a["h"] if a["h"].endswith(".html") else "#tab=reports&report=" + a.get("r", a["h"]))}">{esc(a["t"])}</a> <span class="mut">· {esc(t[a["k"]])}</span></li>' for a in m["also"])
    none = f'<p class="mut">{esc(t["none"])}</p>'
    title = f"{m['label']} · {tl} · LLMInjection"
    return f"""<!doctype html>
<html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{here}"><link rel="alternate" hreflang="{L[other]['lang']}" href="{SITE}{there}">
<meta property="og:type" content="article"><meta property="og:site_name" content="LLMInjection"><meta property="og:title" content="{esc(m['label'])} · {esc(tl)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{SITE}{here}"><meta property="og:image" content="{SITE}assets/brand/icon-512.png">
<meta name="twitter:card" content="summary"><style>{CSS}</style></head>
<body><main><nav class="top"><a href="{base}static/{'en/' if lang == 'en' else 'e/'}index.html">{esc(t['index'])}</a><a href="{base}#tab=entity&amp;entity={esc(m['id'])}">{esc(t['explorer'])}</a>
<a href="{base}#tab=graph&amp;focus={esc(m['id'])}">{esc(t['graph'])}</a><a href="{base}{there}" hreflang="{L[other]['lang']}">{esc(t['other'])}</a></nav>
<div class="eb">{esc(tl)}</div><h1>{esc(m['label'])}</h1><div class="badges">{badges}</div>
{f'<p>{esc(m["summary"])}</p>' if m["summary"] else ''}
<h2>{esc(t['facts'])}</h2>{f'<dl>{facts}</dl>' if facts else none}
<h2>{esc(t['timeline'])}</h2><p class="mut">{esc(t['timeline.sub'])}</p>{f'<ol class="tl">{timeline}</ol>' if timeline else none}
<h2>{esc(t['rels'])}</h2>{rels or none}
<h2>{esc(t['sources'])}</h2><p class="mut">{esc(t['sources.sub'])}</p>{f'<ul>{srcs}</ul>' if srcs else none}
<h2>{esc(t['also'])}</h2>{f'<ul>{also}</ul>' if also else none}
<p class="mut" style="margin-top:3em">{esc(t['static'])} TLP:CLEAR.</p></main></body></html>
"""


INDEX = {"pt": ("Páginas por entidade", "Uma página por ator, campanha, incidente, ferramenta, vulnerabilidade e detecção, sem JavaScript.",
                 "Índice estático", "../index.html", "English", "../en/index.html", "", "Explorer interativo", "../../"),
         "en": ("LLMInjection without JavaScript", "One page per actor, campaign, incident, tool, vulnerability and detection. "
                "The other static pages are in Portuguese.", "Static pages (Portuguese)", "../index.html", "Português", "../e/index.html", "e/",
                "Interactive Explorer", "../../")}
TYPE_PL = {"pt": {"actor": "Atores", "campaign": "Campanhas", "incident": "Incidentes", "tool": "Ferramentas", "vulnerability": "Vulnerabilidades",
                  "detection": "Detecções"},
           "en": {"actor": "Actors", "campaign": "Campaigns", "incident": "Incidents", "tool": "Tools", "vulnerability": "Vulnerabilities",
                  "detection": "Detections"}}


def index_page(graph: dict, lang: str) -> str:
    """The list of entity pages for one language (static/e/index.html, static/en/index.html)."""
    title, sub, idx, idx_href, other, other_href, pre, app, app_href = INDEX[lang]
    here = "static/e/index.html" if lang == "pt" else "static/en/index.html"
    body = []
    for ty in TYPES:
        ns = sorted((n for n in graph["nodes"] if n["type"] == ty), key=lambda n: n["label"].lower())
        if ns:
            body.append(f"<h2>{esc(TYPE_PL[lang][ty])} · {len(ns)}</h2><ul>" + "".join(
                f'<li><a href="{pre}{esc(slug(n["id"]))}.html">{esc(n["label"])}</a> <span class="mut">{esc(n["id"])}</span></li>' for n in ns) + "</ul>")
    return f"""<!doctype html>
<html lang="{L[lang]['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · LLMInjection</title><meta name="description" content="{esc(sub)}"><link rel="canonical" href="{SITE}{here}">
<meta property="og:type" content="website"><meta property="og:site_name" content="LLMInjection"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(sub)}"><meta property="og:url" content="{SITE}{here}"><meta property="og:image" content="{SITE}assets/brand/icon-512.png">
<meta name="twitter:card" content="summary"><style>{CSS}</style></head>
<body><main><nav class="top"><a href="{idx_href}">{esc(idx)}</a><a href="{other_href}">{esc(other)}</a><a href="{app_href}">{esc(app)}</a></nav>
<h1>{esc(title)}</h1><p class="mut">{esc(sub)}</p>{"".join(body)}<p class="mut" style="margin-top:3em">TLP:CLEAR</p></main></body></html>
"""


def build(out: Path, index: list[dict] | None = None) -> list[str]:
    graph = json.loads((out / "graph.json").read_text(encoding="utf-8"))
    if index is None:
        rj = out / "reports.json"
        index = json.loads(rj.read_text(encoding="utf-8"))["reports"] if rj.exists() else []
    nodes = {n["id"]: n for n in graph["nodes"]}
    also = xref(out, graph, index)
    (out / "entity-xref.json").write_text(json.dumps(also, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    urls = []
    for lang, d in (("pt", out / "static" / "e"), ("en", out / "static" / "en" / "e")):
        d.mkdir(parents=True, exist_ok=True)
        for n in graph["nodes"]:
            if n["type"] in TYPES:
                (d / f"{slug(n['id'])}.html").write_text(render(model(n, nodes, graph["edges"], also.get(n["id"], [])), lang), encoding="utf-8")
                urls.append(f"{SITE}static/{'en/' if lang == 'en' else ''}e/{slug(n['id'])}.html")
    for lang, d in (("pt", out / "static" / "e"), ("en", out / "static" / "en")):
        (d / "index.html").write_text(index_page(graph, lang), encoding="utf-8")
        urls.append(f"{SITE}static/{'en/' if lang == 'en' else 'e/'}index.html")
    sm = out / "sitemap.xml"
    if sm.exists():
        body = sm.read_text(encoding="utf-8").replace("</urlset>\n", "")
        sm.write_text(body + "".join(f"  <url><loc>{esc(u)}</loc></url>\n" for u in urls if f"<loc>{esc(u)}</loc>" not in body) + "</urlset>\n", encoding="utf-8")
    return urls


def check(out: Path) -> list[str]:
    """Problems in the written pages: every entity of the six types has both pages, each with OG tags and its own ID."""
    graph = json.loads((out / "graph.json").read_text(encoding="utf-8"))
    errs = []
    for n in graph["nodes"]:
        if n["type"] not in TYPES:
            continue
        for p in (out / "static" / "e" / f"{slug(n['id'])}.html", out / "static" / "en" / "e" / f"{slug(n['id'])}.html"):
            if not p.exists():
                errs.append(f"missing {p.relative_to(out)}")
                continue
            h = p.read_text(encoding="utf-8")
            if 'property="og:title"' not in h or esc(n["id"]) not in h:
                errs.append(f"{p.relative_to(out)}: no OG tags or ID")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path)
    ap.add_argument("--check", action="store_true", help="build the whole site into a temp dir and verify the entity pages")
    a = ap.parse_args()
    if a.check:
        sys.path.insert(0, str(ROOT / "scripts"))
        import build_site  # noqa: PLC0415
        with tempfile.TemporaryDirectory() as tmp:
            build_site.build(Path(tmp))
            errs = check(Path(tmp))
        for e in errs:
            print(e)
        print(f"entity pages: {'FAIL' if errs else 'ok'}")
        return 1 if errs else 0
    if not a.out:
        ap.error("--out is required")
    print(f"entity pages: {len(build(a.out))} written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
