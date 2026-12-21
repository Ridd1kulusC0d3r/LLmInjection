#!/usr/bin/env python3
"""Render each analyst report (reports/intel, reports/dossiers) as a standalone web page in the site's identity.

Stdlib only. The Markdown subset is the one the reports use: front matter, headings, paragraphs, pipe tables,
ordered and unordered lists, fenced code, block quotes, raw HTML blocks (with markdown="1" inside), inline code,
bold, italic and links. CVE IDs held in data/vulnerabilities.json link to their record in the Explorer.

Optional front matter keys:
    kpis: "13|AI entries in CISA KEV in 2026; 36 h|advisory to exploitation"   (value|label pairs)
    kev_chart: true                                                            (timeline of AI KEV entries)

    python scripts/build_report_pages.py --out _site/relatorios
"""

from __future__ import annotations

import argparse
import html
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/"
DIRS = ("intel", "dossiers", "trends", "flash", "weekly", "quarterly")
# Where report figures (assets/tcem) are served from; the print edition points it at the files on disk.
IMG_BASE = "../assets/"
TAGS = {"EXP": "exploração", "SC": "cadeia de suprimentos", "PI": "injeção de prompt", "OFF": "uso ofensivo",
        "AUT": "agente sem adversário", "ID": "identidade", "EXPO": "exposição"}
CVE = re.compile(r"\bCVE-\d{4}-\d{4,7}\b")
KEV_DATE = re.compile(r"KEV (?:on|since) (\d{4}-\d{2}-\d{2})")


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def slug(s: str) -> str:
    s = unicodedata.normalize("NFKD", re.sub(r"<[^>]+>", "", s)).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    return "s-" + (re.sub(r"[\s_]+", "-", s).strip("-")[:56] or "sec")


class Linker:
    """Links CVE IDs to Explorer records, outside existing links and code."""

    def __init__(self, vulns: list[dict], explorer: str = "../", img_base: str | None = None, rel_link=None):
        self.by_cve = {i: v for v in vulns for i in v["identifiers"] if i.startswith("CVE-")}
        self.seen: set[str] = set()
        self.explorer = explorer  # where the Explorer is, seen from the page ("../" for relatorios/, "" inside the Explorer)
        self.img_base = img_base  # None: the module's IMG_BASE at render time
        self.rel_link = rel_link  # optional callable: relative Markdown link target -> URL (None keeps the text as written)

    def __call__(self, h: str) -> str:
        out, in_a, in_code = [], 0, 0
        for part in re.split(r"(<[^>]+>)", h):
            if part.startswith("<"):
                low = part.lower()
                in_a += 1 if low.startswith("<a ") else -1 if low.startswith("</a") else 0
                in_code += 1 if low.startswith("<code") else -1 if low.startswith("</code") else 0
                out.append(part)
            elif in_a or in_code:
                out.append(part)
            else:
                out.append(CVE.sub(self.link, part))
        return "".join(out)

    def link(self, m: re.Match) -> str:
        v = self.by_cve.get(m.group(0))
        if not v:
            return m.group(0)
        self.seen.add(v["id"])
        kev = " kev" if "SRC-CISA-KEV-CATALOG" in v.get("source_ids", []) else ""
        return f'<a class="cve{kev}" href="{self.explorer}#node={esc(v["id"])}" title="{esc(v["name"])}">{m.group(0)}</a>'


def inline(s: str, link: Linker) -> str:
    codes: list[str] = []

    def keep(m: re.Match) -> str:
        codes.append(f"<code>{esc(m.group(1))}</code>")
        return f"\x00{len(codes) - 1}\x00"

    s = re.sub(r"`([^`]+)`", keep, s)
    s = esc(s).replace("&quot;", '"').replace("&#x27;", "'")
    s = re.sub(r"!\[([^\]]*)\]\(\.\./\.\./assets/(tcem/[\w.-]+\.svg|reports/(?:diamond|attack-path)-[\w.-]+\.svg)\)",
               lambda m: f'<img class="fig" src="{getattr(link, "img_base", None) or IMG_BASE}{m.group(2)}" alt="{m.group(1)}" loading="lazy">', s)
    s = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", "", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", lambda m: f'<a class="out" href="{m.group(2)}" rel="noopener">{m.group(1)}</a>', s)
    rel_link = getattr(link, "rel_link", None)
    if rel_link:
        s = re.sub(r"\[([^\]]+)\]\(((?![a-z]+:)[\w./#-]+)\)", lambda m: f'<a href="{esc(rel_link(m.group(2)))}">{m.group(1)}</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], s)
    return link(s)


def cell(c: str, link: Linker, head: str) -> str:
    raw = c.strip()
    h = head.lower()
    if h.startswith("conf") and raw in {"A", "B", "C", "D", "E"}:
        return f'<span class="wgrade g-{raw}">{raw}</span>'
    if h.startswith("cat") and raw in TAGS:
        return f'<span class="tag t-{raw}" title="{esc(TAGS[raw])}">{raw}</span>'
    if h.startswith("severidade") and raw:
        return f'<span class="sev s-{slug(raw)}">{esc(raw)}</span>'
    return inline(raw, link)


def render(md: str, link: Linker) -> tuple[str, list[tuple[int, str, str]]]:
    lines, out, toc, i = md.split("\n"), [], [], 0
    para: list[str] = []

    def flush() -> None:
        if para:
            out.append(f"<p>{inline(' '.join(para), link)}</p>")
            para.clear()

    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s.startswith("```"):
            flush()
            lang, buf = s[3:].strip(), []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            out.append(f'<div class="code"><span class="lang">{esc(lang or "texto")}</span><button type="button" class="copy" data-copy>Copiar</button><pre><code>{esc(chr(10).join(buf))}</code></pre></div>')
        elif m := re.match(r"^(#{1,4})\s+(.*)$", s):
            flush()
            lvl, text = len(m.group(1)), m.group(2)
            if lvl == 1:
                i += 1
                continue
            sid = slug(text)
            if lvl == 2:
                toc.append((lvl, sid, text))
                num = re.match(r"^(\d+)\.\s+(.*)$", text)
                label = f'<span class="wnum">{num.group(1).zfill(2)}</span>{inline(num.group(2), link)}' if num else inline(text, link)
                out.append(f'<h2 id="{sid}">{label}</h2>')
            else:
                toc.append((lvl, sid, text))
                out.append(f'<h{lvl} id="{sid}">{inline(text, link)}</h{lvl}>')
        elif s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            flush()
            head = [c.strip() for c in s.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c for c in re.split(r"(?<!\\)\|", lines[i].strip()[1:-1])])
                i += 1
            th = "".join(f"<th>{inline(h, link)}</th>" for h in head)
            tb = "".join("<tr>" + "".join(f'<td data-label="{esc(head[k] if k < len(head) else "")}">{cell(c, link, head[k] if k < len(head) else "")}</td>' for k, c in enumerate(r)) + "</tr>" for r in rows)
            filt = '<input class="tfilter" type="search" placeholder="Filtrar esta tabela" aria-label="Filtrar esta tabela">' if len(rows) >= 10 else ""
            dated = " class=\"dated\"" if head and head[0].lower().startswith(("data", "date")) else ""
            out.append(f'<div class="wtbl">{filt}<div class="tscroll"><table{dated}><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div></div>')
            continue
        elif re.match(r"^(\d+)\.\s+", s) or re.match(r"^[-*]\s+", s):
            flush()
            ordered = bool(re.match(r"^\d+\.", s))
            items = []
            while i < len(lines) and (re.match(r"^\s*(\d+\.|[-*])\s+", lines[i])):
                items.append(re.sub(r"^\s*(\d+\.|[-*])\s+", "", lines[i]))
                i += 1
                while i < len(lines) and lines[i].startswith("   ") and lines[i].strip() and not re.match(r"^\s*(\d+\.|[-*])\s+", lines[i]):
                    items[-1] += " " + lines[i].strip()
                    i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x, link)}</li>" for x in items) + f"</{tag}>")
            continue
        elif s.startswith(">"):
            flush()
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            out.append(f"<blockquote>{inline(' '.join(buf), link)}</blockquote>")
            continue
        elif s.startswith("<div") or s.startswith("</div") or s.startswith("<p ") or s.startswith("<p>"):
            flush()
            if 'class="rpt-head"' not in s:
                out.append(s.replace(' markdown="1"', ""))
        elif not s:
            flush()
        else:
            para.append(s)
        i += 1
    flush()
    return "\n".join(out), toc


# Generated numbers (scripts/build_report_numbers.py) are wrapped in <!--n:KEY-->value<!--/n-->; the markers never render.
NUM_MARK = re.compile(r"<!--n:[^>]*?-->|<!--/n-->")


def front_matter(text: str) -> tuple[dict, str]:
    text = NUM_MARK.sub("", text)
    fm: dict[str, str] = {}
    if text.startswith("---\n"):
        end = text.index("\n---", 4)
        for ln in text[4:end].splitlines():
            if ":" in ln:
                k, v = ln.split(":", 1)
                fm[k.strip()] = v.strip().strip('"')
        text = text[end + 4:]
    return fm, text


def kev_chart(vulns: list[dict]) -> str:
    pts = []
    for v in vulns:
        m = KEV_DATE.search(v.get("summary", ""))
        added = v.get("kev_added") or (m.group(1) if m else "")
        if added.startswith("2026") and v.get("ai_relation", "ai-software") == "ai-software" and "SRC-CISA-KEV-CATALOG" in v.get("source_ids", []):
            pts.append((added, v))
    pts.sort(key=lambda x: x[0])
    if not pts:
        return ""
    W, H, L, R, T, B = 1000, 360, 40, 20, 20, 46
    x = lambda d: L + (int(d[5:7]) - 1 + (int(d[8:10]) - 1) / 31) / 12 * (W - L - R)  # noqa: E731
    y = lambda n: H - B - n / max(len(pts), 1) * (H - T - B)  # noqa: E731
    months = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
    grid = "".join(f'<line x1="{x(f"2026-{k + 1:02d}-01"):.1f}" x2="{x(f"2026-{k + 1:02d}-01"):.1f}" y1="{T}" y2="{H - B}" class="g"/><text x="{x(f"2026-{k + 1:02d}-01") + 4:.1f}" y="{H - B + 18}" class="m">{months[k]}</text>' for k in range(12))
    step, prev = [f"M{L} {y(0):.1f}"], 0
    for n, (d, _) in enumerate(pts, 1):
        step.append(f"H{x(d):.1f}V{y(n):.1f}")
        prev = n
    step.append(f"H{W - R}")
    dots = "".join(
        f'<a href="../#node={esc(v["id"])}"><g class="pt" transform="translate({x(d):.1f} {y(n):.1f})"><circle r="6"/><title>{esc(d)} · {esc(v["package"])} · {esc(v["identifiers"][0])}</title></g></a>'
        f'<text class="lbl" x="{x(d) + (10 if n % 2 and x(d) < W * .8 else -10):.1f}" y="{y(n) + 4:.1f}" text-anchor="{"start" if n % 2 and x(d) < W * .8 else "end"}">{esc(v["package"])} <tspan class="d">{d[8:10]}/{d[5:7]}</tspan></text>'
        for n, (d, v) in enumerate(pts, 1))
    return (f'<figure class="chart"><figcaption><b>{prev}</b> vulnerabilidades de software de IA entraram no catálogo CISA KEV em 2026 '
            f'(acumulado, por data de inclusão). Cada ponto abre o registro no Explorer.</figcaption>'
            f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Entradas de IA no CISA KEV em 2026">{grid}'
            f'<path class="step" d="{"".join(step)}"/>{dots}</svg>'
            f'<p class="csrc">Fonte: feed JSON do CISA KEV, conferido em cada registro de <code>data/vulnerabilities.json</code>.</p></figure>')


# ---- generated sections: what is hot, the incident and leak timeline, every documented CVE ----
CONF_PT = {"high": "alta", "moderate": "moderada", "low": "baixa", "confirmed": "confirmada", "medium": "média", "unverified": "não verificada"}
KIND_PT = {"intrusion": "intrusão", "fraud": "fraude", "malware": "malware", "supply-chain": "cadeia de suprimentos",
           "atlas-incident": "incidente (ATLAS)", "unintended-access": "acesso não intencional", "exploitation": "exploração",
           "model-extraction": "extração de modelo", "exploit-development": "desenvolvimento de exploit", "campaign": "campanha"}
SKIP_KINDS = {"atlas-exercise", "research-artifact", "research-framework", "defensive-research", "observed-research-case"}
LEAK = re.compile(r"(?i)exfiltrat|stole|stolen|theft|leak|exposed|dump|records|personal data|credentials? (?:taken|stolen)|card")
AGENT_TOOLS = {"TOOL-ARTEX", "TOOL-ANTIFOX", "TOOL-PENTAGI", "TOOL-CAIRN", "TOOL-CYBERSTRIKEAI", "TOOL-HEXSTRIKE-AI", "TOOL-STRIX", "TOOL-SCOPESENTRY"}
EVID_PT = {"observed": "observado", "demonstrated": "demonstrado", "reported": "relatado", "claimed": "alegado", "assessed": "avaliado",
           "disputed": "contestado"}
REL_PT = {"ai-software": "software de IA", "ai-discovered": "encontrada por IA", "exploited-by-ai-agent": "usada por agente de IA",
          "targets-ai-agents": "falha geral cujo payload mira agentes de IA"}


def _data(name: str) -> list[dict]:
    return json.loads((ROOT / "data" / f"{name}.json").read_text(encoding="utf-8"))


def _cell(s: str) -> str:
    return str(s or "").replace("|", "/").replace("\n", " ").strip()


def _when(r: dict) -> str:
    return str(r.get("reported") or r.get("date") or r.get("first_seen") or r.get("published") or "")


def generated_sections(fm: dict, cut: str) -> tuple[str, str]:
    """Markdown for the hot box (top) and the appendices (bottom), from the datasets."""
    if fm.get("appendix") != "true" and not fm.get("hot_days"):
        return "", ""
    inc, cam, vul, rel = _data("incidents"), _data("campaigns"), _data("vulnerabilities"), _data("relationships")
    src = {s["id"]: s for s in _data("sources")}
    tools = {t["id"]: t["name"] for t in _data("tools")}
    used: dict[str, list[str]] = {}
    for r in rel:
        if r["relationship"] == "uses-tool":
            used.setdefault(r["source"], []).append(tools.get(r["target"], r["target"]))
    agent = {r["source"] for r in rel if (r["relationship"] == "uses-tool" and r["target"] in AGENT_TOOLS)
             or (r["target"] == "LLMI-T015" and r["relationship"] in ("demonstrates", "uses"))}

    def ev_conf(r: dict) -> str:
        return " · ".join(x for x in (EVID_PT.get(r.get("evidence_status"), ""), CONF_PT.get(r.get("confidence"), "")) if x)

    def best(r: dict) -> str:
        ss = [src[i] for i in r.get("source_ids", []) if i in src and src[i].get("url", "").startswith("https://")]
        if not ss:
            return ""
        s = sorted(ss, key=lambda x: x.get("reliability") or x.get("grade", "Z"))[0]
        return f"[{_cell(s.get('publisher') or s['name'])}]({s['url']}) ({s.get('reliability') or s.get('grade', '?')})"

    events = []
    for r in inc + cam:
        when = _when(r)
        if not when.startswith("2026") or r.get("kind") in SKIP_KINDS:
            continue
        kind = KIND_PT.get(r.get("kind", "campaign"), r.get("kind", "campanha"))
        flags = [f for f, ok in (("vazamento", bool(LEAK.search(r.get("summary", "")))), ("agente de IA", r["id"] in agent)) if ok]
        events.append((when, r, kind, flags))
    events.sort(key=lambda x: x[0], reverse=True)
    hot = ""
    if fm.get("hot_days"):
        days = int(fm["hot_days"])
        y, m, d = (int(x) for x in cut.split("-"))
        import datetime as _dt
        since = (_dt.date(y, m, d) - _dt.timedelta(days=days)).isoformat()
        rows = [e for e in events if e[0][:10] >= since[:len(e[0][:10])]]
        kevs = sorted((v for v in vul if v.get("kev_added", "") >= since), key=lambda v: v["kev_added"], reverse=True)
        hot = (f"## O mais quente agora\n\nGerado dos datasets do repositório na data de corte ({cut}): tudo o que foi divulgado nos últimos {days} dias, "
               f"do mais recente ao mais antigo. Os títulos ficam em inglês, como nos registros. São {len(rows)} incidentes e campanhas e "
               + (f"{len(kevs)} entrada nova no CISA KEV.\n\n" if len(kevs) == 1 else f"{len(kevs)} entradas novas no CISA KEV.\n\n")
               + "| Data | Registro | Tipo | Evidência e confiança | Sinais | Ferramentas | Fonte principal |\n| --- | --- | --- | --- | --- | --- | --- |\n"
               + "".join(f"| {w} | {_cell(r['name'])} | {k} | {ev_conf(r)} | {', '.join(f)} | {', '.join(used.get(r['id'], []))} | {best(r)} |\n" for w, r, k, f in rows)
               + ("\n**Entradas novas no KEV no período:** " + "; ".join(f"{v['identifiers'][0]} ({_cell(v['package'])}, {v['kev_added']})" for v in kevs) + ".\n" if kevs else ""))
    app = ""
    if fm.get("appendix") == "true":
        app += ("\n## Apêndice A. Linha do tempo de incidentes e vazamentos de 2026\n\n"
                f"Todos os incidentes e campanhas de 2026 nos datasets ({len(events)} registros), excluídos exercícios e artefatos de pesquisa. "
                "\"Vazamento\" marca registros cujo resumo descreve exfiltração, roubo ou exposição de dados; \"agente de IA\" marca uso de "
                "framework ofensivo agêntico ou orquestração por agente. A data é a da divulgação primária quando conhecida. A coluna de evidência "
                "e confiança traz o status da evidência (observado, demonstrado, relatado, alegado, avaliado, contestado) e o nível de confiança "
                "do repositório (alta, moderada, baixa); a letra depois da fonte principal é a confiabilidade dela (A a F).\n\n"
                "| Data | Registro | Tipo | Evidência e confiança | Sinais | Ferramentas | Fonte principal |\n| --- | --- | --- | --- | --- | --- | --- |\n"
                + "".join(f"| {w} | {_cell(r['name'])} | {k} | {ev_conf(r)} | {', '.join(f)} | {', '.join(used.get(r['id'], []))} | {best(r)} |\n" for w, r, k, f in events))
        cves = sorted((v for v in vul if any(i.startswith("CVE-") for i in v["identifiers"])), key=lambda v: (v.get("kev_added", ""), v["published"]), reverse=True)
        app += ("\n## Apêndice B. CVEs documentadas\n\n"
                f"Todas as {len(cves)} vulnerabilidades com CVE nos datasets, conferidas em NVD, GHSA ou aviso do fornecedor. Primeiro as que estão no "
                "CISA KEV, pela data de entrada; depois as demais, pela data de publicação. \"Relação com IA\" separa falha em software de IA, falha "
                "encontrada por agente de IA e falha usada por agente atacante.\n\n"
                "| CVE | Produto | Falha | Severidade | Corrigida em | KEV | Relação com IA | Publicada |\n| --- | --- | --- | --- | --- | --- | --- | --- |\n"
                + "".join(f"| {', '.join(i for i in v['identifiers'] if i.startswith('CVE-'))} | {_cell(v['package'])} | {_cell(v['name'])} | {v.get('severity', '')} | "
                          f"{_cell(', '.join(v.get('patched') or []) or 'sem versão registrada')} | {v.get('kev_added', '')} | {REL_PT.get(v.get('ai_relation', 'ai-software'))} | {v['published']} |\n" for v in cves))
    return hot, app


def place_generated(fm: dict, body: str, hot: str, app: str) -> str:
    """Hot box before the heading named by front matter `hot_before` (default "## 1."); appendices A and B before Appendix C."""
    if hot:
        marker = "\n" + fm.get("hot_before", "## 1.")
        body = body.replace(marker, "\n" + hot + "\n" + marker, 1) if marker in body else hot + body
    marker_c = "\n## Apêndice C"
    return body.replace(marker_c, app + marker_c, 1) if app and marker_c in body else body + app


def resolve_rel(rel: str, mode: str):
    """A relative Markdown link inside report `rel` -> where it opens: the web edition, the Explorer or GitHub."""
    base = Path(rel).parent

    def go(target: str) -> str:
        path, _, frag = target.partition("#")
        if not path:
            return "#" + frag
        abs_ = (base / path).as_posix()
        parts = []
        for x in abs_.split("/"):
            if x == "..":
                if parts:
                    parts.pop()
            elif x not in ("", "."):
                parts.append(x)
        abs_ = "/".join(parts)
        if re.fullmatch(r"reports/[\w/-]+\.md", abs_):
            if mode == "spa":
                return "#tab=reports&report=" + abs_.replace("/", "%2F")
            if abs_.split("/")[1] in DIRS:
                return Path(abs_).stem + ".html" + ("#" + frag if frag else "")
        return REPO + abs_ + ("#" + frag if frag else "")
    return go


def view(path: Path, vulns: list[dict], rel: str | None = None, mode: str = "page", kind: str | None = None) -> dict:
    """Everything a reader needs from one report, sorted by weight (see report_structure.py).

    mode "page" is the standalone web edition under relatorios/; mode "spa" is the fragment the Explorer's Reports page
    loads (links resolve from the site root and relative report links open inside the Explorer)."""
    import report_structure as rs  # noqa: PLC0415

    rel = rel or path.relative_to(ROOT).as_posix()
    import report_source  # noqa: PLC0415

    raw = path.read_text(encoding="utf-8")
    fm, body = report_source.assemble_text(raw)  # the same assembled text the PDF and DOCX editions render
    link = Linker(vulns, explorer="../" if mode == "page" else "", img_base=IMG_BASE if mode == "page" else "assets/", rel_link=resolve_rel(rel, mode))
    title = fm.get("title") or (re.search(r"^#\s+(.+)$", body, re.M) or [None, path.stem])[1]
    meta = rs.head_meta(body)
    content, _ = render(body, link)
    st = rs.structure(content)
    date = re.search(r"\b(20\d\d-\d\d(?:-\d\d)?)\b", path.stem + " " + body[:800])
    pdf = fm.get("pdf") if fm.get("pdf") and (ROOT / fm["pdf"]).exists() else ""
    docx = fm.get("docx") or (f"reports/docx/{Path(pdf).stem}.docx" if pdf else "")
    docx = docx if docx and (ROOT / docx).exists() else ""
    words = len(re.sub(r"<[^>]+>", " ", content).split())
    kind = kind or {"dossiers": "dossier", "trends": "trends", "intel": "intel", "flash": "flash", "weekly": "weekly", "quarterly": "quarterly"}.get(path.parent.name, "report")
    return {"path": rel, "title": title, "kind": kind, "product": rs.product_of(rel, kind, title, fm), "date": meta.get("asof") or (date.group(1) if date else ""),
            "code": meta.get("code") or path.stem.upper(), "version": meta.get("version", ""), "tlp": meta.get("tlp", "TLP:CLEAR"),
            "asof": meta.get("asof", ""), "pdf": pdf, "docx": docx, "md": rel, "github": REPO + rel, "minutes": max(1, round(words / 220)),
            "kpis": [[v.strip(), lbl.strip()] for v, lbl in (k.split("|", 1) for k in fm.get("kpis", "").split(";") if "|" in k)],
            "chart": kev_chart(vulns) if fm.get("kev_chart") == "true" else "", "cves": sorted(link.seen), **st}


# ---- the standalone page: masthead, BLUF, key judgments, then analysis with a side table of contents, appendices collapsed
KIND_PT = {"intel": "Relatório de inteligência", "alert": "Alerta flash", "weekly": "Tendências da semana", "monthly": "Landscape mensal",
           "quarterly": "Relatório trimestral", "dossier": "Dossiê", "actor": "Perfil de ator", "threatmodel": "Modelagem de ameaças",
           "diff": "Diff de inteligência", "platform": "Relatório da plataforma", "report": "Relatório"}
CONF_WORD = {"high": "alta", "moderate": "moderada", "low": "baixa"}


def kj_cards(cards: list[dict], conf_label=lambda c: "confiança " + CONF_WORD.get(c, c), prob_title="Probabilidade (ICD 203)", conf_title="Confiança na evidência",
             basis_label="Base") -> str:
    """Ranked key-judgment cards; the top three are larger."""
    def card(c: dict, top: bool) -> str:
        p = c.get("probability")
        scale = ""
        if p:
            lo, hi = p["band"]
            scale = (f'<div class="kj-scale" role="img" aria-label="{esc(prob_title)}: {esc(p["label"])}, {lo}–{hi}%">'
                     f'<i style="left:{lo}%;width:{max(2, hi - lo)}%"></i></div>')
        prob = f'<span class="kj-prob p-{esc(p["key"])}" title="{esc(prob_title)}">{esc(p["label"])} <em>{p["band"][0]}–{p["band"][1]}%</em></span>' if p else ""
        conf = (f'<span class="kj-conf c-{esc(c["confidence"])}" title="{esc(conf_title)}"><svg viewBox="0 0 12 12" aria-hidden="true">'
                f'<circle cx="6" cy="6" r="4.5"/></svg>{esc(conf_label(c["confidence"]) or c.get("confidence_label", ""))}</span>') if c.get("confidence") else ""
        return (f'<article class="kj{" kj-lead" if top else ""}"><div class="kj-h"><span class="kj-rank">{c["rank"]}</span><span class="kj-id">{esc(c["id"])}</span>{prob}{conf}</div>'
                f'{scale}<p class="kj-t">{c["text"]}</p>' + (f'<p class="kj-b"><b>{esc(basis_label)}:</b> {c["basis"]}</p>' if c.get("basis") else "") + "</article>")
    top, rest = cards[:3], cards[3:]
    return (f'<div class="kjs kj-first">{"".join(card(c, True) for c in top)}</div>' if top else "") + (f'<div class="kjs rest">{"".join(card(c, False) for c in rest)}</div>' if rest else "")


def appendix_html(appx: list[dict], open_label: str = "abrir") -> str:
    out = []
    for k, a in enumerate(appx):
        size = f'{a["rows"]} linhas' if a["rows"] else (f'{a["items"]} itens' if a["items"] else "")
        out.append(f'<details class="appx" id="{esc(a["id"])}"><summary><span class="ax-l">{chr(65 + k) if k < 26 else k}</span>'
                   f'<span class="ax-t">{esc(a["title"])}</span>{f"<span class=ax-n>{esc(size)}</span>" if size else ""}'
                   f'<span class="ax-o">{esc(open_label)}</span></summary><div class="ax-b">{a["html"]}</div></details>')
    return "".join(out)


def toc_html(v: dict) -> str:
    import report_structure as rs  # noqa: PLC0415
    links = []
    if v["bluf"] or v["kj"]:
        links.append('<a href="#lead" class="l2">Conclusões</a>')
    for s in v["sections"]:
        links.append(f'<a href="#{esc(s["id"])}" class="l2">{esc(s["title"])}</a>')
        links += [f'<a href="#{esc(i)}" class="l3" data-p="{esc(s["id"])}">{esc(t)}</a>' for i, t in rs.subheads(s["html"])]
    if v["appendices"]:
        links.append('<div class="h ax">Anexos</div>')
        links += [f'<a href="#{esc(a["id"])}" class="l2 ax">{esc(a["title"])}</a>' for a in v["appendices"]]
    return "".join(links)


def page(path: Path, vulns: list[dict], index: list[dict]) -> tuple[str, dict]:
    v = view(path, vulns)
    rel = v["path"]
    kind = KIND_PT.get(v["product"], "Relatório")
    sections = re.sub(r'<summary data-rows="(\d+)">\d+</summary>', r'<summary data-rows="\1">▸ Tabela com \1 linhas · abrir</summary>',
                      "".join(f'{s["head"]}{s["html"]}' for s in v["sections"]))
    graph = (f'<a class="btn" href="../report.html#ids={",".join(v["cves"][:40])}&depth=1&lang=pt">'
             f'{"Relatório sob demanda do CVE no grafo" if len(v["cves"]) == 1 else f"Relatório sob demanda dos {len(v["cves"])} CVEs no grafo"} ↗</a>') if v["cves"] else ""
    dl = (f'<a class="btn primary" href="../{esc(v["pdf"])}" download>PDF ↓</a>' if v["pdf"] else '<button type="button" class="btn primary" onclick="print()">Imprimir em PDF</button>') \
        + (f'<a class="btn" href="../{esc(v["docx"])}" download>DOCX ↓</a>' if v["docx"] else "") \
        + f'<a class="btn" href="../{esc(v["md"])}" download>Markdown ↓</a><a class="btn" href="{esc(v["github"])}" rel="noopener">GitHub ↗</a>{graph}'
    kpis = "".join(f'<div class="kpi"><b>{esc(a)}</b><span>{esc(b)}</span></div>' for a, b in v["kpis"])
    lead = ""
    if v["bluf"]:
        lead += f'<section class="bluf-box" aria-labelledby="s-lead-bluf"><h2 id="s-lead-bluf" class="lh">BLUF <span>a conclusão em poucas linhas</span></h2><div class="bluf-t">{v["bluf"]}</div></section>'
    if v["actions"]:
        lead += f'<section class="do-now" aria-label="O que fazer agora">{v["actions"]}</section>'
    if v["kj"]:
        lead += (f'<section class="kj-box" aria-labelledby="s-lead-kj"><h2 id="s-lead-kj" class="lh">Julgamentos-chave <span>{len(v["kj"])}, ordenados por probabilidade e confiança</span></h2>'
                 f'{kj_cards(v["kj"])}' + (f'<details class="kj-note"><summary>Como ler probabilidade e confiança</summary>{v["kj_note"]}</details>' if v["kj_note"] else "") + "</section>")
    if v["history"]:
        lead += (f'<details class="history"><summary>Notas de versão e verificação <span class="n">{v["history_count"]}</span></summary>'
                 f'<div class="hist-b">{v["history"]}</div></details>')
    others = "".join(f'<a href="{esc(Path(r["path"]).stem)}.html">{esc(r["title"])}</a>' for r in index if r["path"] != rel)
    desc = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", v["bluf"] or sections))[:220].strip()
    page_url = f"{SITE}relatorios/{path.stem}.html"
    doc = (TEMPLATE.replace("@@CSS@@", CSS)
           .replace("@@TITLE@@", esc(v["title"])).replace("@@DESC@@", esc(desc)).replace("@@URL@@", page_url)
           .replace("@@KIND@@", esc(kind)).replace("@@KIND_UP@@", esc(kind.upper())).replace("@@TLP@@", esc(v["tlp"]))
           .replace("@@META@@", "".join(x for x in [
               f'<span><b>{esc(v["code"])}</b>{" · v" + esc(v["version"]) if v["version"] else ""}</span>',
               f'<span>Corte <b>{esc(v["asof"] or v["date"])}</b></span>' if (v["asof"] or v["date"]) else "",
               f'<span><b>{len(v["sections"])}</b> seções{f" · <b>{len(v["appendices"])}</b> anexos" if v["appendices"] else ""}</span>',
               f'<span>Leitura de <b>{v["minutes"]} min</b></span>']))
           .replace("@@DL@@", dl).replace("@@KPIS@@", f'<div class="kpis">{kpis}</div>' if kpis else "")
           .replace("@@LEAD@@", lead).replace("@@TOC@@", toc_html(v)).replace("@@CHART@@", v["chart"])
           .replace("@@SECTIONS@@", sections).replace("@@APPX@@", (f'<h2 class="appx-h" id="s-anexos">Anexos <span>fechados por padrão; abra o que precisar</span></h2>'
                                                                      f'{appendix_html(v["appendices"])}' if v["appendices"] else ""))
           .replace("@@OTHERS@@", others).replace("@@PDFTOP@@", f'<a class="dl" href="../{esc(v["pdf"])}" download>PDF</a>' if v["pdf"] else ""))
    return doc, {"path": rel, "title": v["title"]}


SITE = "https://ridd1kulusc0d3r.github.io/LLmInjection/"
CSS = """
:root{--w:1240px}
body{background:var(--paper)}
.progress{position:fixed;top:0;left:0;height:3px;width:0;background:var(--signal);z-index:20}
.top{position:sticky;top:0;z-index:10;display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px max(16px,calc((100% - var(--w))/2));background:color-mix(in srgb,var(--paper) 86%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--rule-2);font:600 11px var(--mono);letter-spacing:.12em;text-transform:uppercase}
.top a{color:var(--ink-2);text-decoration:none}.top a:hover{color:var(--signal)}
.top .acts{display:flex;gap:6px;flex-wrap:wrap}
.top button,.top a.dl,.btn{font:600 11px var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--ink);background:var(--card);border:1px solid var(--rule);padding:8px 13px;border-radius:var(--pill);cursor:pointer;text-decoration:none;display:inline-block}
.top button:hover,.btn:hover{border-color:var(--ink)}
.hero{position:relative;overflow:hidden;background:#15140f;color:#f3f0e8;padding:40px max(16px,calc((100% - var(--w))/2)) 30px}
.hero:before{content:"";position:absolute;inset:0;background:radial-gradient(900px 420px at 88% -10%,rgba(240,136,90,.3),transparent 65%),repeating-linear-gradient(90deg,rgba(255,255,255,.035) 0 1px,transparent 1px 80px);pointer-events:none}
.hero>*{position:relative}
.hero .wbar{display:flex;justify-content:space-between;gap:12px;font:700 12px var(--mono);letter-spacing:.18em;border-bottom:1px solid rgba(243,240,232,.3);padding-bottom:10px;color:#cfc9ba}
.hero .wbar .tlp{color:#131210;background:#f3f0e8;padding:2px 8px;border-radius:4px;letter-spacing:.1em}
.hero h1{font:700 clamp(28px,4.2vw,50px)/1.06 Georgia,"Times New Roman",serif;letter-spacing:-.02em;margin:22px 0 14px;max-width:26ch}
.hero .meta{display:flex;flex-wrap:wrap;gap:6px 20px;font:12px var(--mono);color:#bdb8aa}
.hero .meta b{color:#f3f0e8;font-weight:600}
.hero .ctas{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
.hero .btn{background:transparent;color:#f3f0e8;border-color:rgba(243,240,232,.4)}.hero .btn:hover{border-color:#f0885a;color:#f0885a}
.hero .btn.primary{background:#f0885a;color:#131210;border-color:#f0885a}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:1px;margin-top:24px;background:rgba(243,240,232,.16);border:1px solid rgba(243,240,232,.16);border-radius:12px;overflow:hidden}
.kpi{background:#1c1b17;padding:12px 16px}
.kpi b{display:block;font:700 24px/1 var(--display);letter-spacing:-.02em;color:#f0885a}
.kpi span{display:block;margin-top:6px;font-size:12.5px;color:#cfc9ba;line-height:1.35}
.lead{max-width:var(--w);margin:0 auto;padding:34px 16px 0}
.layout{display:grid;grid-template-columns:240px minmax(0,1fr);gap:48px;max-width:var(--w);margin:0 auto;padding:44px 16px 80px}
nav.toc{position:sticky;top:64px;align-self:start;max-height:calc(100vh - 84px);overflow:auto;font-size:13px;border-left:1px solid var(--rule)}
nav.toc .h{font:700 11px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3);padding:0 0 8px 14px}
nav.toc .h.ax{margin-top:16px;padding-top:10px;border-top:1px dashed var(--rule)}
nav.toc a{display:block;padding:5px 10px 5px 14px;margin-left:-1px;border-left:2px solid transparent;color:var(--ink-2);text-decoration:none;line-height:1.35}
nav.toc a.l3{padding-left:26px;font-size:12px;color:var(--ink-3);display:none}nav.toc a.l3.vis{display:block}
nav.toc a.ax{color:var(--ink-3)}
nav.toc a.on{border-left-color:var(--signal);color:var(--ink);font-weight:600}
nav.toc a:hover{color:var(--signal)}
article{min-width:0;font-size:16px;line-height:1.7}
article h2{display:flex;align-items:baseline;gap:14px;font:700 clamp(24px,2.6vw,30px)/1.2 Georgia,serif;letter-spacing:-.015em;margin:64px 0 16px;padding-top:16px;border-top:2px solid var(--ink);scroll-margin-top:70px}
article>h2:first-of-type,article .chart+h2{margin-top:0}
article h2 .wnum{font:700 13px var(--mono);color:var(--signal);letter-spacing:.08em}
article h3{font:700 19px/1.3 var(--display);margin:36px 0 10px;scroll-margin-top:70px;padding-left:12px;border-left:3px solid var(--rule)}
article h4{font:600 12.5px var(--mono);letter-spacing:.08em;text-transform:uppercase;margin:26px 0 8px;color:var(--ink-2)}
article p,article li{color:var(--ink-2)}article strong{color:var(--ink)}
article ol,article ul{padding-left:22px}article li{margin:8px 0}
article ol li::marker{font:700 14px var(--mono);color:var(--signal)}
article code{font:13.5px var(--mono);background:var(--paper-2);padding:1px 6px;border-radius:5px;overflow-wrap:anywhere}
.injected{font-family:var(--sans)!important;border:1px solid var(--signal);background:var(--signal-soft);border-radius:12px;padding:6px 22px;margin:0 0 32px;font-size:15px}
.bluf{border-left:4px solid var(--signal);padding:4px 20px;margin:0 0 28px;font-size:18px}
img.fig{display:block;width:100%;height:auto;margin:18px 0 22px;border:1px solid var(--rule);border-radius:10px;background:#f6f5f1}
blockquote{margin:20px 0;padding:14px 20px;border-left:4px solid var(--signal);background:var(--card);border-radius:0 10px 10px 0}
.wtbl{margin:20px 0 28px}
.tscroll{overflow:auto;max-height:78vh;border:1px solid var(--rule-2);border-radius:12px;background:var(--card);box-shadow:var(--shadow-1)}
table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.5}
thead th{position:sticky;top:0;z-index:1;background:var(--paper-2);font:600 11px var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3);text-align:left;padding:11px 14px;border-bottom:1px solid var(--rule)}
td{padding:11px 14px;border-bottom:1px solid var(--rule-2);vertical-align:top;color:var(--ink-2);overflow-wrap:break-word}
tbody tr:hover td{background:var(--paper)}
tbody tr:last-child td{border-bottom:0}
table.dated td:first-child{white-space:nowrap}table.dated td:nth-child(2){min-width:170px}
.tfilter{width:100%;max-width:340px;margin:0 0 10px;padding:9px 14px;border:1px solid var(--rule);border-radius:var(--pill);background:var(--card);color:var(--ink);font:14px var(--sans)}
.wgrade,.tag,.sev{display:inline-block;font:700 11px var(--mono);padding:2px 8px;border-radius:5px;letter-spacing:.04em;white-space:nowrap}
.wgrade.g-A{background:var(--ink);color:var(--paper)}.wgrade.g-B{background:var(--paper-2);color:var(--ink);border:1px solid var(--ink-3)}.wgrade.g-C{border:1px dashed var(--ink-3);color:var(--ink-2)}
.tag{background:var(--paper-2);color:var(--ink)}.tag.t-EXP{background:var(--signal);color:var(--signal-ink)}.tag.t-SC{background:#6b4fbb;color:#fff}.tag.t-PI{background:#1f6f8b;color:#fff}.tag.t-OFF{background:#15140f;color:#f3f0e8}.tag.t-AUT{background:#7a6a2a;color:#fff}.tag.t-ID{background:#2f7a4f;color:#fff}
.sev.s-crítica{background:var(--signal);color:var(--signal-ink)}.sev.s-alta{background:var(--ink);color:var(--paper)}
a.cve{font:600 .92em var(--mono);text-decoration:none;border-bottom:1.5px solid var(--rule);white-space:nowrap}
a.cve:hover{border-color:var(--signal);color:var(--signal)}
a.cve.kev:after{content:"KEV";font:700 9px var(--mono);margin-left:4px;padding:1px 4px;border-radius:3px;background:var(--signal);color:var(--signal-ink);vertical-align:2px}
.code{position:relative;margin:18px 0 26px;border-radius:12px;background:#15140f;color:#e8e4d8;overflow:hidden}
.code pre{margin:0;padding:38px 18px 18px;overflow:auto;font:13px/1.6 var(--mono)}
.code code{background:none;padding:0;color:inherit}
.code .lang{position:absolute;top:10px;left:16px;font:700 10px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:#f0885a}
.code .copy{position:absolute;top:8px;right:10px;font:600 10px var(--mono);text-transform:uppercase;letter-spacing:.08em;background:transparent;color:#cfc9ba;border:1px solid #45423a;border-radius:6px;padding:4px 8px;cursor:pointer}
.chart{margin:0 0 40px;padding:22px 24px 14px;background:var(--card);border:1px solid var(--rule-2);border-radius:14px;box-shadow:var(--shadow-1)}
.chart figcaption{font-size:15px;color:var(--ink-2)}.chart figcaption b{font:700 26px var(--display);color:var(--signal);margin-right:6px}
.chart svg{width:100%;height:auto;margin-top:8px}
.chart .g{stroke:var(--rule-2)}.chart .m{font:11px var(--mono);fill:var(--ink-3);text-transform:uppercase}
.chart .step{fill:none;stroke:var(--signal);stroke-width:2.5}
.chart .pt circle{fill:var(--card);stroke:var(--signal);stroke-width:2.5}.chart .pt:hover circle{fill:var(--signal)}
.chart .lbl{font:600 11.5px var(--mono);fill:var(--ink);paint-order:stroke;stroke:var(--card);stroke-width:4px}.chart .lbl .d{fill:var(--ink-3);font-weight:400}
.chart .csrc{font-size:12px;color:var(--ink-3);margin:4px 0 0}
.end{margin-top:80px;padding:28px;border:1px solid var(--rule);border-radius:14px;background:var(--card)}
.end h3{margin:0 0 10px;font:700 18px var(--display);border:0;padding:0}.end .others a{display:block;margin:6px 0}
@media (max-width:980px){.layout{grid-template-columns:1fr;gap:0}nav.toc{position:static;max-height:none;border:1px solid var(--rule-2);border-radius:12px;padding:12px 0;margin-bottom:28px;background:var(--card)}
  .kjs.kj-first,.kjs.rest{grid-template-columns:1fr}.top .acts button:not(.keep){display:none}}
@media (max-width:640px){.wtbl thead{display:none}.wtbl table,.wtbl tbody,.wtbl tr,.wtbl td{display:block}.wtbl tr{padding:10px 0;border-bottom:1px solid var(--rule)}.wtbl td{border:0;padding:4px 14px}.wtbl td:before{content:attr(data-label);display:block;font:600 10px var(--mono);text-transform:uppercase;letter-spacing:.06em;color:var(--ink-3)}.tscroll{max-height:none}.bluf-box{padding:16px 18px}.hero{padding-top:28px}}
@media print{nav.toc a.l3{display:none}.top,.progress,nav.toc,.ctas,.tfilter,.copy,.end .others,.ax-o{display:none!important}.layout{display:block;padding:0}.hero{-webkit-print-color-adjust:exact;print-color-adjust:exact}.tscroll{max-height:none;overflow:visible;box-shadow:none}article h2{break-before:page}tr,.code,.chart,.kj{break-inside:avoid}a.out:after{content:" (" attr(href) ")";font-size:9px;color:#666;word-break:break-all}td a.out:after,li a.out:after{content:none}table{font-size:9.5px;line-height:1.35}td{padding:5px 7px}thead th{position:static;padding:6px 7px;font-size:8.5px}article{font-size:12.5px;line-height:1.55}.kjs.kj-first,.kjs.rest{grid-template-columns:1fr 1fr}}
"""

TEMPLATE = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>@@TITLE@@ · LLMInjection</title>
<meta name="description" content="@@DESC@@">
<link rel="canonical" href="@@URL@@">
<meta property="og:title" content="@@TITLE@@"><meta property="og:description" content="@@DESC@@"><meta property="og:type" content="article">
<meta property="og:url" content="@@URL@@"><meta property="og:site_name" content="LLMInjection"><meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary"><meta name="twitter:title" content="@@TITLE@@"><meta name="twitter:description" content="@@DESC@@">
<link rel="stylesheet" href="../style.css">
<style>@@CSS@@</style>
</head>
<body>
<div class="progress" id="progress"></div>
<header class="top"><a href="../#tab=reports">← LLMInjection · Relatórios</a><div class="acts">@@PDFTOP@@<button type="button" class="keep" id="share">Copiar link</button><button type="button" id="theme">Tema</button></div></header>
<header class="hero">
  <div class="wbar"><span>LLMINJECTION / @@KIND_UP@@</span><span class="tlp">@@TLP@@</span></div>
  <h1>@@TITLE@@</h1>
  <div class="meta">@@META@@</div>
  <div class="ctas">@@DL@@</div>
  @@KPIS@@
</header>
<main>
<div class="lead" id="lead">@@LEAD@@</div>
<div class="layout"><nav class="toc" aria-label="Sumário"><div class="h">Sumário</div>@@TOC@@</nav>
<article id="conteudo">@@CHART@@@@SECTIONS@@@@APPX@@
<section class="end"><h3>Como ler este material</h3><p>Graus de fonte A a E e níveis de confiança seguem a metodologia do repositório; julgamentos usam a escala de probabilidade do ICD 203 e, separada dela, a confiança na evidência. CVEs sublinhados abrem o registro no Explorer; o selo KEV indica entrada confirmada no catálogo da CISA. Nenhuma seção traz payload ou cadeia de exploração reproduzível. <a href="../#tab=method">Método e confiança</a>.</p><div class="others"><h3>Outros produtos</h3>@@OTHERS@@</div></section>
</article></div>
</main>
<script>
(function(){
var p=document.getElementById("progress"),links=[].slice.call(document.querySelectorAll("nav.toc a")),heads=links.map(function(a){return document.getElementById(a.getAttribute("href").slice(1))});
function onScroll(){var h=document.documentElement,max=h.scrollHeight-h.clientHeight;p.style.width=(max>0?h.scrollTop/max*100:0)+"%";var cur=0;heads.forEach(function(el,i){if(el&&el.getBoundingClientRect().top<120)cur=i});links.forEach(function(a,i){a.classList.toggle("on",i===cur)});var c=links[cur],sec=c&&(c.dataset.p||c.getAttribute("href").slice(1));links.forEach(function(a){if(a.dataset.p)a.classList.toggle("vis",a.dataset.p===sec)})}
addEventListener("scroll",onScroll,{passive:true});onScroll();
function reveal(){var id=decodeURIComponent(location.hash.slice(1));if(!id)return;var el=document.getElementById(id);if(!el)return;for(var d=el;d;d=d.parentElement){if(d.tagName==="DETAILS")d.open=true}el.scrollIntoView()}
addEventListener("hashchange",reveal);reveal();
addEventListener("beforeprint",function(){document.querySelectorAll("details").forEach(function(d){d.open=true})});
document.querySelectorAll(".tfilter").forEach(function(f){f.addEventListener("input",function(){var q=f.value.toLowerCase();f.parentNode.querySelectorAll("tbody tr").forEach(function(r){r.hidden=q&&r.textContent.toLowerCase().indexOf(q)<0})})});
document.querySelectorAll("[data-copy]").forEach(function(b){b.addEventListener("click",function(){navigator.clipboard&&navigator.clipboard.writeText(b.parentNode.querySelector("code").textContent).then(function(){b.textContent="Copiado"})})});
document.getElementById("share").onclick=function(e){navigator.clipboard&&navigator.clipboard.writeText(location.href).then(function(){e.target.textContent="Copiado"})};
var root=document.documentElement;try{var s=localStorage.getItem("llmi-theme");if(s)root.dataset.theme=s}catch(_){}
document.getElementById("theme").onclick=function(){var d=root.dataset.theme==="dark"||(!root.dataset.theme&&matchMedia("(prefers-color-scheme:dark)").matches);root.dataset.theme=d?"light":"dark";try{localStorage.setItem("llmi-theme",root.dataset.theme)}catch(_){}};
})();
</script>
</body>
</html>
"""


def reports() -> list[Path]:
    return sorted(p for d in DIRS for p in (ROOT / "reports" / d).glob("*.md"))


def build(out: Path) -> list[dict]:
    vulns = json.loads((ROOT / "data" / "vulnerabilities.json").read_text(encoding="utf-8"))
    out.mkdir(parents=True, exist_ok=True)
    paths = reports()
    index = []
    for p in paths:
        fm, body = front_matter(p.read_text(encoding="utf-8"))
        index.append({"path": p.relative_to(ROOT).as_posix(), "title": fm.get("title", p.stem)})
    made = []
    for p in paths:
        doc, row = page(p, vulns, index)
        (out / f"{p.stem}.html").write_text(doc, encoding="utf-8")
        made.append({**row, "page": f"relatorios/{p.stem}.html"})
    return made


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=ROOT / "dist" / "relatorios")
    a = ap.parse_args()
    for r in build(a.out):
        print(r["page"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
