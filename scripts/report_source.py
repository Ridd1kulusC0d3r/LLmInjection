#!/usr/bin/env python3
"""The one source of the 2026 AI threat report: the analyst Markdown plus the blocks generated from data/.

Every edition reads the report through this module, so the web page (relatorios/), the Explorer's Reports page, the
print PDF (reports/pdf) and the editable DOCX (reports/docx) render the same text:

  1. reports/intel/2026-11-20-vulnerabilidades-e-incidentes-ia.md, with its inline numbers and report-* tables kept
     current by scripts/build_report_numbers.py;
  2. the hot box and appendices A and B, generated from the datasets by build_report_pages.generated_sections() and
     placed by build_report_pages.place_generated().

Stdlib only.
"""

from __future__ import annotations

import re
from pathlib import Path

import build_report_pages as brp

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports/intel/2026-11-20-vulnerabilidades-e-incidentes-ia.md"
CTI_MARK = re.compile(r"<!-- (?:BEGIN|END) cti:[\w-]+ -->\n?")


def cut_date(body: str, default: str = "2026-11-20") -> str:
    """Cut-off date from the header strip (<p class="rpt-head">… Corte YYYY-MM-DD …</p>)."""
    import report_structure as rs  # noqa: PLC0415

    meta = rs.head_meta(body)
    m = re.search(r"Corte (\d{4}-\d{2}-\d{2})", body)
    return meta.get("asof") or (m.group(1) if m else default)


def assemble_text(raw: str) -> tuple[dict, str]:
    """(front matter, assembled Markdown) for a report's raw text: number markers stripped, generated blocks placed,
    cti block markers removed. This is exactly what every edition renders."""
    fm, body = brp.front_matter(raw)
    hot, app = brp.generated_sections(fm, cut_date(body))
    body = brp.place_generated(fm, body, hot, app)
    return fm, CTI_MARK.sub("", body)


def assemble(path: Path = REPORT) -> tuple[dict, str]:
    return assemble_text(path.read_text(encoding="utf-8"))


def kpis(fm: dict) -> list[tuple[str, str]]:
    """The numbers block: front matter `kpis` as (value, label) pairs."""
    return [(v.strip(), lbl.strip()) for v, lbl in (k.split("|", 1) for k in fm.get("kpis", "").split(";") if "|" in k)]
