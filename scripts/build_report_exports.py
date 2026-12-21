#!/usr/bin/env python3
"""PDF and DOCX of the 2026 AI threat report, rendered from the same source as the web edition, stamped and checked.

One source: scripts/report_source.py assembles the analyst Markdown (reports/intel/...md, numbers and tables kept by
scripts/build_report_numbers.py) with the blocks generated from data/ (hot box, appendices A and B). The web page, the
print PDF (scripts/build_print_report.py + scripts/render_print_report.js) and the DOCX (scripts/build_report_docx.py)
all render that text, so a data batch changes the three editions together.

Each export carries a content hash of everything that decides what it shows:

  PDF   sha256 of the assembled source, the print HTML (cover, body, back; first pass, before page numbers), every local
        file the HTML or the Markdown references (SVG figures, art), the renderer script and EXPORT_FORMAT.
        Stamped into the PDF Info dictionary as /LLMISourceSHA256.
  DOCX  sha256 of the assembled source, the Markdown handed to pandoc, the CISA KEV chart, the referenced figures and
        EXPORT_FORMAT. Stamped as the custom document property llmi_source_sha256.

    python3 scripts/build_report_exports.py            # render both (needs Chromium via Playwright, pandoc, poppler), stamp, check parity
    python3 scripts/build_report_exports.py --pdf      # only the PDF   (--docx: only the DOCX)
    python3 scripts/build_report_exports.py --check    # stdlib only: fail when a stamp is missing or differs from the source
    python3 scripts/build_report_exports.py --parity   # compare headings, key judgments, appendices and numbers: web vs PDF vs DOCX
    python3 scripts/build_report_exports.py --digest   # print the two hashes

--check never renders, so CI runs it without Chromium. When it fails, run `make report-exports` locally and commit the
two files. Bump EXPORT_FORMAT when a change to the render step (pandoc options, page margins, footer) should force a
re-render that the hashed inputs would not catch.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
import zipfile
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_print_report as bpr  # noqa: E402
import build_report_docx as brd  # noqa: E402
import build_report_pages as brp  # noqa: E402
import report_source  # noqa: E402
import report_structure as rs  # noqa: E402
from common import ROOT  # noqa: E402

EXPORT_FORMAT = "1"
PDF = ROOT / "reports/pdf/LLMI-RI-2026-11-20-ameacas-sistemas-ia.pdf"
DOCX = brd.DEFAULT_OUT
PDF_KEY = "LLMISourceSHA256"
DOCX_KEY = "llmi_source_sha256"
RENDER_JS = ROOT / "scripts/render_print_report.js"
MD_ASSET = re.compile(r"\]\((\.\./\.\./assets/[\w/.-]+)\)")
TITLE = "Ameaças a sistemas de IA: vulnerabilidades, incidentes e operações com agentes em 2026"
PRINT_ONLY = ("G", "H")  # print-only appendices: the ARTEX dossier and the glossary


# --------------------------------------------------------------------------------------------------- digests

def _h(*parts: bytes | str) -> str:
    h = hashlib.sha256()
    for p in parts:
        b = p.encode("utf-8") if isinstance(p, str) else p
        h.update(len(b).to_bytes(8, "big"))
        h.update(b)
    return h.hexdigest()


def _md_assets(md: str) -> list[bytes]:
    out = []
    for rel in sorted(set(MD_ASSET.findall(md))):
        f = (report_source.REPORT.parent / rel).resolve()
        out += [rel.encode(), f.read_bytes() if f.exists() else b"missing"]
    return out


def print_html(out: Path) -> list[str]:
    """The print edition's HTML (first pass), with the checkout path replaced so the hash is the same on any machine."""
    bpr.build(out)
    root = ROOT.as_uri()
    return [(out / f).read_text(encoding="utf-8").replace(root, "@ROOT@") for f in ("cover.html", "body.html", "back.html")]


def pdf_digest() -> str:
    fm, md = report_source.assemble()
    with tempfile.TemporaryDirectory() as t:
        pages = print_html(Path(t))
    assets = []
    for rel in sorted(set(re.findall(r"@ROOT@/([^\"')\s<>]+)", "".join(pages)))):
        f = ROOT / unquote(rel)
        assets += [rel.encode(), f.read_bytes() if f.is_file() else b"missing"]
    return _h("pdf", EXPORT_FORMAT, json.dumps(fm, sort_keys=True, ensure_ascii=False), md, *pages, *assets, *_md_assets(md),
              RENDER_JS.read_bytes())


def docx_digest() -> str:
    fm, md = report_source.assemble()
    with tempfile.TemporaryDirectory() as t:
        _, body = brd.assemble(Path(t))  # the Markdown pandoc gets, with the KEV chart figure and its styled page
        chart = (Path(t) / "kev-chart.html").read_text(encoding="utf-8") if (Path(t) / "kev-chart.html").exists() else ""
    return _h("docx", EXPORT_FORMAT, json.dumps(fm, sort_keys=True, ensure_ascii=False), md, body, chart, brd.RASTER_JS, *_md_assets(md))


# --------------------------------------------------------------------------------------------------- stamps

def pdf_stamp(path: Path = PDF) -> str | None:
    """The hash stamped in the PDF Info dictionary, read from the raw bytes (stdlib, no PDF library)."""
    if not path.exists():
        return None
    m = re.findall(rb"/" + PDF_KEY.encode() + rb"\s*\(([0-9a-f]{64})\)", path.read_bytes())
    return m[-1].decode() if m else None  # the last Info written wins


def docx_stamp(path: Path = DOCX) -> str | None:
    if not path.exists():
        return None
    with zipfile.ZipFile(path) as z:
        if "docProps/custom.xml" not in z.namelist():
            return None
        xml = z.read("docProps/custom.xml").decode("utf-8")
    m = re.search(rf'name="{DOCX_KEY}"[^>]*>\s*<vt:lpwstr>([0-9a-f]{{64}})</vt:lpwstr>', xml)
    return m.group(1) if m else None


def stamp_pdf(src: Path, dst: Path, digest: str, version: str) -> None:
    from pypdf import PdfReader, PdfWriter  # noqa: PLC0415 - local render only

    w = PdfWriter(clone_from=PdfReader(src))
    w.add_metadata({"/Title": TITLE, "/Author": "LLMInjection", "/Subject": f"{bpr.CODE} · {version} · TLP:CLEAR",
                    "/Keywords": f"llmi-source-sha256:{digest}", "/Creator": "scripts/build_report_exports.py", f"/{PDF_KEY}": digest})
    dst.parent.mkdir(parents=True, exist_ok=True)
    with dst.open("wb") as f:
        w.write(f)
    if pdf_stamp(dst) != digest:
        raise SystemExit(f"stamp not readable back from {dst}")


# --------------------------------------------------------------------------------------------------- render

# A table, figure or code block wider than the A4 text column is cut at the page edge, silently: fail the render instead.
OVERFLOW_JS = """
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.setViewportSize({width: 673, height: 1000});  // 210 mm - 2 x 16 mm margins at 96 dpi
  await p.emulateMedia({media: 'print'});
  await p.goto('file://' + process.argv[2]); await p.evaluate(() => document.fonts.ready);
  const bad = await p.evaluate(() => [...document.querySelectorAll('table, pre, figure, img, svg')]
    .filter(t => t.getBoundingClientRect().right > 674 || t.scrollWidth > t.clientWidth + 1)
    .map(t => t.tagName + ': ' + (t.innerText || t.getAttribute('aria-label') || '').slice(0, 80).replace(/\\s+/g, ' ')));
  console.log(JSON.stringify(bad)); await b.close();
})();
"""


def overflow(body_html: Path) -> list[str]:
    js = body_html.parent / "overflow.js"
    js.write_text(OVERFLOW_JS, encoding="utf-8")
    out = subprocess.run(["node", str(js), str(body_html)], capture_output=True, text=True, check=True, cwd=ROOT / "scripts").stdout
    return json.loads(out.strip().splitlines()[-1])

def render_pdf() -> None:
    digest = pdf_digest()
    with tempfile.TemporaryDirectory() as t:
        out = Path(t) / "print"
        bpr.build(out)
        wide = overflow(out / "body.html")
        if wide:
            raise SystemExit("content wider than the page would be cut off in the PDF:\n  " + "\n  ".join(wide))
        raw = Path(t) / "unstamped.pdf"
        subprocess.run(["node", str(RENDER_JS), str(out), str(raw)], check=True, cwd=ROOT)
        version, _ = bpr.report_meta(report_source.assemble()[1])
        stamp_pdf(raw, PDF, digest, version)
    print(f"wrote {PDF.relative_to(ROOT)} ({PDF.stat().st_size // 1024} KiB, {pdf_pages(PDF)} pages, source {digest[:12]})")


def render_docx() -> None:
    digest = docx_digest()
    brd.build(DOCX, extra_meta={DOCX_KEY: digest})
    if docx_stamp(DOCX) != digest:
        raise SystemExit(f"stamp not readable back from {DOCX}")
    print(f"wrote {DOCX.relative_to(ROOT)} ({DOCX.stat().st_size // 1024} KiB, source {digest[:12]})")


def pdf_pages(path: Path) -> int:
    m = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True, check=True).stdout)
    return int(m.group(1)) if m else 0


# --------------------------------------------------------------------------------------------------- parity

def norm(s: str) -> str:
    """Comparable text: NFC, case-folded, without whitespace, hyphens (pdftotext drops a hyphen that ends a line),
    soft hyphens and zero-width spaces."""
    s = unicodedata.normalize("NFC", s).replace("\u00ad", "").replace("\u200b", "")
    return re.sub(r"[\s\-\u2010\u2011]+", "", s).casefold()


def head_title(t: str) -> str:
    return re.sub(r"^(?:\d+\.\s*|Apêndice [A-Z][.:]\s*)", "", t.strip())


def web_facts() -> dict:
    v = brp.view(report_source.REPORT, brp._data("vulnerabilities"))
    fm, _ = report_source.assemble()
    kp = report_source.kpis(fm)
    shown = [v["bluf"], v["actions"], v["kj_note"], v["history"], v["lead"], *(c["text"] + " " + c["basis"] for c in v["kj"]),
             *(s["head"] + s["html"] for s in v["sections"]), *(a["head"] + a["html"] for a in v["appendices"]), *(a + " " + b for a, b in kp)]
    return {"sections": [head_title(s["title"]) for s in v["sections"]], "appendices": [head_title(a["title"]) for a in v["appendices"]],
            "kj": sorted(c["id"] for c in v["kj"]), "kpis": kp, "numbers": inline_numbers(), "rows": generated_rows(),
            "text": norm(" ".join(rs.text(h) for h in shown))}


def generated_rows() -> list[tuple[str, str]]:
    """(block, first cell as plain text) for every row of the report-* tables build_report_numbers.py writes."""
    raw = report_source.REPORT.read_text(encoding="utf-8")
    out = []
    for name, block in re.findall(r"<!-- BEGIN cti:(report-[\w-]+) -->\n(.*?)<!-- END cti:\1 -->", raw, re.S):
        _, block = brp.front_matter(block)
        for row in re.findall(r"^\|(.+)\|\s*$", block, re.M)[2:]:
            cell = rs.text(re.sub(r"[*_`]|\]\([^)]*\)|\[", "", row.split("|")[0]))
            if cell:
                out.append((name, cell))
    return out


def inline_numbers() -> list[tuple[str, str]]:
    """(key, value + the words after it) for every generated inline number in the report, as plain text."""
    raw = report_source.REPORT.read_text(encoding="utf-8")
    _, body = brp.front_matter(raw.replace("<!--n:", "\x00n:").replace("<!--/n-->", "\x00/n"))  # keep markers through front_matter
    out = []
    for m in re.finditer(r"\x00n:([^>]+?)-->(.*?)\x00/n", body, re.S):
        tail = body[m.end():m.end() + 200].split("\n", 1)[0].split("|", 1)[0]
        tail = re.sub(r"\x00/?n[^\x00]*?(?:-->|$)", "", tail)
        # "12 faixas de" carries the words that follow it up to the first punctuation; "12%" or "12)" stands alone
        w = re.match(r"\s+([^\W\d_][\w-]*(?: [^\W\d_][\w-]*)?)", re.sub(r"[*_`]|\]\([^)]*\)|\[", "", tail))
        out.append((m.group(1), f"{m.group(2)} {w.group(1)}" if w else m.group(2)))
    return out


def pdf_facts(path: Path = PDF) -> dict:
    lay = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True, check=True).stdout.split("\f")
    raw = subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True, check=True).stdout.split("\f")
    # table of contents: "NN   Title   page", the page being the body page number printed in the footer
    footer, body_page = {}, {}
    for i, pg in enumerate(raw):
        m = re.search(r"TLP:CLEAR · (\d+)\s*$", pg.strip())
        if m:
            footer[int(m.group(1))] = i
            body_page[i] = int(m.group(1))
    toc: list[tuple[str, str, str]] = []
    start = next((i for i, pg in enumerate(lay) if "O que está neste relatório" in pg), None)
    for i in range(start, len(lay)) if start is not None else ():
        # the contents run until the page the first entry points at
        if toc and body_page.get(i, 0) >= int(toc[0][2]):
            break
        toc += re.findall(r"^\s*(\d\d|—|[A-Z])\s{2,}(.+?)\s{2,}(\d+)\s*$", lay[i], re.M)
    misplaced = []
    for label, title, p in toc:
        i = footer.get(int(p))
        if i is None or norm(re.sub(r"^Apêndice [A-Z]: ", "", title)) not in norm(raw[i]):
            misplaced.append(f"{label} {title} (p. {p})")
    titles = [head_title(re.sub(r"^Apêndice ([A-Z]):", r"Apêndice \1.", t)) for _, t, _ in toc]
    labels = [lab for lab, _, _ in toc]
    s1 = footer.get(int(next(p for lab, _, p in toc if lab == "01")))
    s2 = footer.get(int(next(p for lab, _, p in toc if lab == "02")))
    kj_text = "\n".join(raw[s1:s2]) if s1 is not None and s2 is not None else ""
    return {"toc": list(zip(labels, titles, strict=True)), "misplaced": misplaced, "kj": sorted(set(re.findall(r"\bKJ\d+\b", kj_text))),
            "text": norm("\n".join(raw)), "pages": len([p for p in raw if p.strip()])}


def docx_facts(path: Path = DOCX) -> dict:
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    paras = []
    for p in re.findall(r"<w:p[ >].*?</w:p>", xml, re.S):
        style = re.search(r'<w:pStyle w:val="([^"]+)"', p)
        txt = "".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", p))
        paras.append((style.group(1) if style else "", rs.text(txt)))
    heads = [t for st, t in paras if st == "Heading2"]
    i1 = next((k for k, (st, t) in enumerate(paras) if st == "Heading2" and t.startswith("1.")), None)
    i2 = next((k for k, (st, t) in enumerate(paras) if st == "Heading2" and t.startswith("2.")), None)
    kj = sorted(set(re.findall(r"\bKJ\d+\b", " ".join(t for _, t in paras[i1:i2])))) if i1 is not None and i2 is not None else []
    return {"heads": [head_title(h) for h in heads], "kj": kj, "text": norm(" ".join(t for _, t in paras))}


def parity(pdf: Path = PDF, docx: Path = DOCX) -> int:
    w, p, d = web_facts(), pdf_facts(pdf), docx_facts(docx)
    errs: list[str] = []
    web_all = w["sections"] + w["appendices"]  # document order: "Fontes e referências" (26) is the first appendix on the web
    pdf_main = [t for (lab, t) in p["toc"] if lab not in PRINT_ONLY]
    extras = [f"{lab} {t}" for (lab, t) in p["toc"] if lab in PRINT_ONLY]
    for name, got in (("PDF", pdf_main), ("DOCX", d["heads"])):
        if got != web_all:
            errs.append(f"{name} headings differ from the web: missing {[x for x in web_all if x not in got]}, "
                        f"extra {[x for x in got if x not in web_all]}" + ("" if set(got) != set(web_all) else " (order differs)"))
    if p["misplaced"]:
        errs.append(f"PDF table of contents points at pages without the heading: {p['misplaced']}")
    for name, kj in (("PDF", p["kj"]), ("DOCX", d["kj"])):
        if kj != w["kj"]:
            errs.append(f"{name} key judgments {len(kj)} vs web {len(w['kj'])}: missing {sorted(set(w['kj']) - set(kj))}")
    nums_missing: dict[str, list[str]] = {"PDF": [], "DOCX": []}
    rows_missing: dict[str, list[str]] = {"PDF": [], "DOCX": []}
    for name, text in (("PDF", p["text"]), ("DOCX", d["text"])):
        for v, lbl in w["kpis"]:
            if norm(v) not in text or norm(lbl) not in text:
                errs.append(f"{name} lacks the numbers-block tile {v} | {lbl}")
        for key, frag in w["numbers"]:
            # as often as the web edition shows it, so a stale copy elsewhere on the page does not count
            if norm(frag) not in text or (" " in frag and text.count(norm(frag)) < w["text"].count(norm(frag))):
                nums_missing[name].append(f"{key}={frag}")
        for block, cell in w["rows"]:
            if norm(cell) not in text:
                rows_missing[name].append(f"{block}: {cell}")
    for name, miss in nums_missing.items():
        if miss:
            errs.append(f"{name} lacks {len(miss)} of {len(w['numbers'])} generated numbers: {miss[:12]}")
    for name, miss in rows_missing.items():
        if miss:
            errs.append(f"{name} lacks {len(miss)} of {len(w['rows'])} rows of the generated tables: {miss[:12]}")
    stats = json.loads((ROOT / "data/stats.json").read_text(encoding="utf-8"))["counts"]
    sheet = f"{stats['actors']} atores"
    if norm(sheet) not in p["text"]:
        errs.append(f"PDF report sheet does not show the current count ({sheet})")
    print(f"web : {len(w['sections'])} sections, {len(w['kj'])} key judgments, {len(w['appendices'])} appendices, "
          f"{len(w['kpis'])} numbers-block tiles, {len(w['numbers'])} generated inline numbers")
    print(f"PDF : {len(pdf_main)} headings in the table of contents, {len(p['toc']) - len(p['misplaced'])} of {len(p['toc'])} entries on the page they point at, "
          f"{len(p['kj'])} key judgments, {p['pages']} pages; print-only: {', '.join(extras) or 'none'}")
    print(f"DOCX: {len(d['heads'])} headings, {len(d['kj'])} key judgments")
    print(f"numbers: PDF {len(w['numbers']) - len(nums_missing['PDF'])}/{len(w['numbers'])}, DOCX {len(w['numbers']) - len(nums_missing['DOCX'])}/{len(w['numbers'])} "
          f"inline numbers found with their words, as often as on the web; generated-table rows PDF {len(w['rows']) - len(rows_missing['PDF'])}/{len(w['rows'])}, "
          f"DOCX {len(w['rows']) - len(rows_missing['DOCX'])}/{len(w['rows'])}; numbers block {len(w['kpis'])} tiles checked in both")
    for e in errs:
        print(f"ERROR {e}")
    print("parity OK" if not errs else "parity FAILED")
    return 1 if errs else 0


# --------------------------------------------------------------------------------------------------- check

def check() -> int:
    errs = []
    for path, want, got in ((PDF, pdf_digest(), pdf_stamp()), (DOCX, docx_digest(), docx_stamp())):
        rel = path.relative_to(ROOT)
        if got is None:
            errs.append(f"{rel} has no source stamp")
        elif got != want:
            errs.append(f"{rel} is stale: rendered from source {got[:12]}, the report source is now {want[:12]}")
        else:
            print(f"{rel}: current (source {want[:12]})")
    for e in errs:
        print(f"ERROR {e}")
    if errs:
        print("the PDF/DOCX lag the web report: run `make report-exports` (needs Chromium via Playwright, pandoc and poppler) and commit both files")
        return 1
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--check", action="store_true", help="fail when an export is stale (stdlib only, no rendering)")
    g.add_argument("--parity", action="store_true", help="compare web, PDF and DOCX structure and numbers (needs pdftotext)")
    g.add_argument("--digest", action="store_true", help="print the source hashes")
    g.add_argument("--pdf", action="store_true", help="render only the PDF")
    g.add_argument("--docx", action="store_true", help="render only the DOCX")
    a = ap.parse_args()
    if a.check:
        return check()
    if a.parity:
        return parity()
    if a.digest:
        print(f"pdf  {pdf_digest()}\ndocx {docx_digest()}")
        return 0
    if not a.docx:
        render_pdf()
    if not a.pdf:
        render_docx()
    return parity() if not (a.pdf or a.docx) else 0


if __name__ == "__main__":
    sys.exit(main())
