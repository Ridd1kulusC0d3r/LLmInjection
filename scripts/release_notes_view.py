#!/usr/bin/env python3
"""Render data/release-notes.json for the site: Markdown bodies become HTML once, at build time.

The SPA (site/explore.js) and the no-JS page (static/release-notes.html) both use this output, so a note reads the
same everywhere. The renderer covers what the notes use: headings, paragraphs, nested lists, pipe tables, inline code,
bold, italics and links. Everything is HTML-escaped first; no raw HTML from the data is passed through.
Read-only: data/ is never written.
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/"
KINDS = ("logic", "structure", "assessment")
LANGS = ("pt", "en")


def inline(s: str) -> str:
    s = html.escape(s, quote=True)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{_url(m.group(2))}" rel="noopener">{m.group(1)}</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"(^|[\s(])\*([^*\s][^*]*)\*", r"\1<em>\2</em>", s)


def _url(u: str) -> str:
    u = html.unescape(u)
    if re.match(r"^(https?://|#)", u):
        return html.escape(u, quote=True)
    if re.match(r"^[a-z]+:", u, re.I):
        return "#"
    return html.escape(REPO + u.lstrip("./"), quote=True)


_ITEM = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")


def _list(lines: list[str], i: int, indent: int) -> tuple[str, int]:
    """One list level starting at lines[i]; deeper indentation opens a nested list inside the current item."""
    ordered = bool(re.match(r"\d+\.", _ITEM.match(lines[i]).group(2)))
    items: list[str] = []
    while i < len(lines):
        m = _ITEM.match(lines[i])
        if not m or len(m.group(1)) < indent:
            break
        if len(m.group(1)) > indent:
            sub, i = _list(lines, i, len(m.group(1)))
            items[-1] += sub
            continue
        text = m.group(3)
        i += 1
        while i < len(lines) and lines[i].strip() and not _ITEM.match(lines[i]) and re.match(r"^\s{2,}\S", lines[i]):
            text += " " + lines[i].strip()
            i += 1
        items.append(inline(text))
    tag = "ol" if ordered else "ul"
    return f"<{tag}>" + "".join(f"<li>{x}</li>" for x in items) + f"</{tag}>", i


def md_html(text: str) -> str:
    lines = text.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    para: list[str] = []

    def flush() -> None:
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()

    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            flush()
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            flush()
            level = min(6, len(m.group(1)) + 2)  # a note's ## sits under the card title
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue
        if line.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
            flush()

            def cells(row: str) -> list[str]:
                return [c.strip() for c in row.strip().strip("|").split("|")]

            head = cells(line)
            i += 2
            body = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                body.append(cells(lines[i]))
                i += 1
            out.append('<div class="table-wrap" tabindex="0"><table class="tbl"><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head)
                       + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
                       + "</tbody></table></div>")
            continue
        if _ITEM.match(line):
            flush()
            block, i = _list(lines, i, len(_ITEM.match(line).group(1)))
            out.append(block)
            continue
        para.append(line.strip())
        i += 1
    flush()
    return "".join(out)


def view() -> dict:
    """data/release-notes.json with each body rendered, per language; en falls back to pt and pt to en."""
    p = ROOT / "data" / "release-notes.json"
    doc = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"scope": {}, "notes": []}

    def both(x: dict | str | None) -> dict:
        x = x if isinstance(x, dict) else {"pt": x or "", "en": x or ""}
        return {lang: x.get(lang) or x.get("pt" if lang == "en" else "en") or "" for lang in LANGS}

    notes = []
    for n in sorted(doc.get("notes", []), key=lambda n: (n.get("date", ""), n.get("id", "")), reverse=True):
        body = both(n.get("body"))
        notes.append({"id": n["id"], "date": n.get("date", ""), "kinds": [k for k in n.get("kinds", []) if k in KINDS],
                      "title": both(n.get("title")), "summary": both(n.get("summary")),
                      "body_html": {lang: md_html(body[lang]) for lang in LANGS},
                      "docs": [{"path": d, "url": REPO + d} for d in n.get("docs", [])]})
    return {"scope": both(doc.get("scope")), "notes": notes}
