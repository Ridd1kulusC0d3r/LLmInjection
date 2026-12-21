#!/usr/bin/env python3
"""Editable DOCX of the 2026 AI threat report, for review in Word or Google Docs.

Renders the text scripts/report_source.py assembles, the same the web page and the PDF use (hot box, generated
appendices A and B before C and D), adds the numbers block (front matter kpis) and the CISA KEV chart the web page
shows, rasterizes the SVG figures to PNG with the preinstalled Playwright/Chromium (Word and Google Docs drop SVG),
and converts with pandoc.

    python3 scripts/build_report_exports.py --docx     # the supported entry point: builds, stamps, checks parity
    python3 scripts/build_report_docx.py [--out ...]   # the bare conversion, unstamped

Needs pandoc and node with Playwright; not run in CI.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_report_pages as brp  # noqa: E402
import report_source  # noqa: E402
from common import ROOT  # noqa: E402

REPORT = report_source.REPORT
DEFAULT_OUT = ROOT / "reports/docx/LLMI-RI-2026-11-20-ameacas-sistemas-ia.docx"

RASTER_JS = """
const {chromium} = require('playwright');
const fs = require('fs');
(async () => {
  const [, , ...pairs] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({deviceScaleFactor: 2});
  for (let i = 0; i < pairs.length; i += 2) {
    if (pairs[i].endsWith('.html')) {  // a styled figure (the KEV chart): screenshot its <svg> at the page's width
      await p.setViewportSize({width: 1000, height: 400});
      await p.goto('file://' + pairs[i]);
      await p.evaluate(() => document.fonts.ready);
      await p.locator('svg').first().screenshot({path: pairs[i + 1]});
      continue;
    }
    const svg = fs.readFileSync(pairs[i], 'utf8');
    const vb = (svg.match(/viewBox="0 0 ([\\d.]+) ([\\d.]+)"/) || [0, 800, 600]).slice(1).map(Number);
    await p.setViewportSize({width: Math.ceil(vb[0]), height: Math.ceil(vb[1])});
    await p.setContent('<body style="margin:0">' + svg.replace('<svg ', `<svg width="${vb[0]}" height="${vb[1]}" `) + '</body>');
    await p.screenshot({path: pairs[i + 1], clip: {x: 0, y: 0, width: vb[0], height: vb[1]}});
  }
  await b.close();
})();
"""


def kpi_table(fm: dict) -> str:
    rows = report_source.kpis(fm)
    if not rows:
        return ""
    return ("| Número | O que mede |\n| --- | --- |\n" + "".join(f"| **{v}** | {lbl} |\n" for v, lbl in rows)) + "\n"


def kev_figure(fm: dict, tmp: Path | None) -> str:
    """The web page's CISA KEV chart: the SVG as an image (rasterized with the print CSS), caption and source as text."""
    if fm.get("kev_chart") != "true" or tmp is None:
        return ""
    fig = brp.kev_chart(brp._data("vulnerabilities"))
    if not fig:
        return ""
    cap = re.search(r"<figcaption>(.*?)</figcaption>", fig, re.S).group(1)
    srcl = re.search(r'<p class="csrc">(.*?)</p>', fig, re.S).group(1)
    svg = re.search(r"<svg.*?</svg>", fig, re.S).group(0)
    css = (ROOT / "scripts" / "print_report.css").read_text(encoding="utf-8")
    (tmp / "kev-chart.html").write_text(f'<!doctype html><meta charset="utf-8"><style>{css} body{{background:#fff;width:1000px}}</style>'
                                        f'<body class="doc"><figure class="chart" style="border:0;padding:0;margin:0">{svg}</figure></body>', encoding="utf-8")
    plain = lambda h: re.sub(r"<code>(.*?)</code>", r"`\1`", re.sub(r"<b>(.*?)</b>", r"**\1**", h))  # noqa: E731
    return f"![Gráfico: entradas de software de IA no CISA KEV em 2026](kev-chart.html)\n\n{plain(cap)}\n\n*{plain(srcl)}*\n\n"


def assemble(tmp: Path | None = None) -> tuple[str, str]:
    """(title, Markdown for pandoc) from the shared report source."""
    fm, body = report_source.assemble(REPORT)
    body = re.sub(r"^!\[Masthead\]\([^)]*\)\n", "", body, flags=re.M)
    head = re.search(r'<p class="rpt-head">(.*?)</p>', body)
    if head:
        spans = re.findall(r"<span[^>]*>(.*?)</span>", head.group(1))
        body = body.replace(head.group(0), "**" + " · ".join(spans) + "**\n\n" + kpi_table(fm).rstrip("\n"))
    body = re.sub(r'<div class="injected" markdown="1">\n', '::: {custom-style="Block Text"}\n', body)
    body = body.replace("\n</div>\n", "\n:::\n")
    fig = kev_figure(fm, tmp)
    if fig:  # the web page shows the chart with section 6
        m = re.search(r"^## 6\..*$", body, re.M)
        if m:
            body = body[:m.end()] + "\n\n" + fig + body[m.end():].lstrip("\n")
    return fm.get("title", "Relatório"), body


def rasterize(body: str, tmp: Path) -> str:
    svgs = sorted(set(re.findall(r"\]\((\.\./\.\./assets/[\w/.-]+\.svg)\)", body)))
    if "](kev-chart.html)" in body:
        svgs.append("kev-chart.html")
    if not svgs:
        return body
    pairs, mapping = [], {}
    for rel in svgs:
        src = tmp / rel if rel == "kev-chart.html" else (REPORT.parent / rel).resolve()
        png = tmp / (src.stem + ".png")
        pairs += [str(src), str(png)]
        mapping[rel] = png
    js = tmp / "raster.js"
    js.write_text(RASTER_JS, encoding="utf-8")
    subprocess.run(["node", str(js), *pairs], check=True, cwd=ROOT / "scripts")
    for rel, png in mapping.items():
        body = body.replace(f"]({rel})", f"]({png.name}){{width=16cm}}")
    return body


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = ap.parse_args()
    build(args.out)
    print(f"wrote {args.out.relative_to(ROOT)} ({args.out.stat().st_size // 1024} KiB)")
    return 0


def build(out: Path, extra_meta: dict[str, str] | None = None) -> None:
    """Render the DOCX; extra_meta lands in docProps/custom.xml (build_report_exports.py stamps the source hash there)."""
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        title, body = assemble(tmp)
        code = re.search(r"\*\*(LLMI-[^*]+?) · TLP:CLEAR", body)
        code = code.group(1) if code else "LLMI-RI-2026-11-20"
        body = rasterize(body, tmp)
        md = tmp / "report.md"
        md.write_text(f"---\ntitle: \"{title}\"\nsubtitle: \"{code} · TLP:CLEAR\"\nlang: pt-BR\n---\n\n" + body, encoding="utf-8")
        out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["pandoc", str(md), "-f", "markdown+pipe_tables+fenced_divs-raw_html+raw_attribute", "-o", str(out),
                        "--toc", "--toc-depth=2", "--resource-path", str(tmp),
                        *[f"--metadata={k}:{v}" for k, v in (extra_meta or {}).items()]], check=True, cwd=tmp,
                       env={**os.environ, "SOURCE_DATE_EPOCH": "1797811200"})  # 2026-12-21: same input, same bytes


if __name__ == "__main__":
    sys.exit(main())
