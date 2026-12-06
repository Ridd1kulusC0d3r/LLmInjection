#!/usr/bin/env python3
"""Editable DOCX of the 2026 AI threat report, for review in Word or Google Docs.

Assembles the same Markdown the web page uses (hot box, generated appendices A and B
before C and D), rasterizes the report's SVG figures to PNG with the preinstalled
Playwright/Chromium (Word and Google Docs drop SVG), and converts with pandoc.

    python3 scripts/build_report_docx.py [--out reports/docx/LLMI-RI-2026-11-20-ameacas-sistemas-ia.docx]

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
from common import ROOT  # noqa: E402

REPORT = ROOT / "reports/intel/2026-11-20-vulnerabilidades-e-incidentes-ia.md"
DEFAULT_OUT = ROOT / "reports/docx/LLMI-RI-2026-11-20-ameacas-sistemas-ia.docx"

RASTER_JS = """
const {chromium} = require('playwright');
const fs = require('fs');
(async () => {
  const [, , ...pairs] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({deviceScaleFactor: 2});
  for (let i = 0; i < pairs.length; i += 2) {
    const svg = fs.readFileSync(pairs[i], 'utf8');
    const vb = (svg.match(/viewBox="0 0 ([\\d.]+) ([\\d.]+)"/) || [0, 800, 600]).slice(1).map(Number);
    await p.setViewportSize({width: Math.ceil(vb[0]), height: Math.ceil(vb[1])});
    await p.setContent('<body style="margin:0">' + svg.replace('<svg ', `<svg width="${vb[0]}" height="${vb[1]}" `) + '</body>');
    await p.screenshot({path: pairs[i + 1], clip: {x: 0, y: 0, width: vb[0], height: vb[1]}});
  }
  await b.close();
})();
"""


def assemble() -> tuple[str, str]:
    fm, body = brp.front_matter(REPORT.read_text(encoding="utf-8"))
    cut = re.search(r"Corte (\d{4}-\d{2}-\d{2})", body).group(1)
    hot, app = brp.generated_sections(fm, cut)
    body = re.sub(r"<!-- (?:BEGIN|END) cti:[\w-]+ -->\n?", "", body)
    body = re.sub(r"^!\[Masthead\]\([^)]*\)\n", "", body, flags=re.M)
    head = re.search(r'<p class="rpt-head">(.*?)</p>', body)
    if head:
        spans = re.findall(r"<span[^>]*>(.*?)</span>", head.group(1))
        body = body.replace(head.group(0), "**" + " · ".join(spans) + "**")
    body = re.sub(r'<div class="injected" markdown="1">\n', '::: {custom-style="Block Text"}\n', body)
    body = body.replace("\n</div>\n", "\n:::\n")
    if hot:
        body = body.replace("\n## 1.", "\n" + hot + "\n## 1.", 1)
    marker = "\n## Apêndice C"
    body = body.replace(marker, app + marker, 1) if marker in body else body + app
    return fm.get("title", "Relatório"), body


def rasterize(body: str, tmp: Path) -> str:
    svgs = sorted(set(re.findall(r"\]\((\.\./\.\./assets/[\w/.-]+\.svg)\)", body)))
    if not svgs:
        return body
    pairs, mapping = [], {}
    for rel in svgs:
        src = (REPORT.parent / rel).resolve()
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
    title, body = assemble()
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        body = rasterize(body, tmp)
        md = tmp / "report.md"
        md.write_text(f"---\ntitle: \"{title}\"\nsubtitle: \"LLMI-RI-2026-11-20 · v3.0 · TLP:CLEAR\"\nlang: pt-BR\n---\n\n" + body, encoding="utf-8")
        args.out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["pandoc", str(md), "-f", "markdown+pipe_tables+fenced_divs-raw_html+raw_attribute", "-o", str(args.out),
                        "--toc", "--toc-depth=2", "--resource-path", str(tmp)], check=True, cwd=tmp,
                       env={**os.environ, "SOURCE_DATE_EPOCH": "1796515200"})  # 2026-12-06: same input, same bytes
    print(f"wrote {args.out.relative_to(ROOT)} ({args.out.stat().st_size // 1024} KiB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
