"""The PDF and DOCX of the 2026 report render the web edition's source and carry its hash (no Chromium needed here)."""

import os
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_print_report as bpr  # noqa: E402
import build_report_docx as brd  # noqa: E402
import build_report_exports as bre  # noqa: E402
import build_report_pages as brp  # noqa: E402
import report_source  # noqa: E402


class ReportExportTests(unittest.TestCase):
    def test_every_edition_reads_the_same_sections(self):
        v = brp.view(report_source.REPORT, brp._data("vulnerabilities"))
        web = [bre.head_title(s["title"]) for s in v["sections"]] + [bre.head_title(a["title"]) for a in v["appendices"]]
        _, md = report_source.assemble()
        printed = [title for _, title, _ in bpr.md_sections(md)]
        self.assertEqual(printed, web)
        _, docx_md = brd.assemble(None)
        self.assertEqual([bre.head_title(h) for h in re.findall(r"^## (.+)$", docx_md, flags=re.M)], web)
        self.assertEqual(len(v["kj"]), 16)

    def test_docx_carries_the_numbers_block(self):
        fm, _ = report_source.assemble()
        _, docx_md = brd.assemble(None)
        for value, label in report_source.kpis(fm):
            self.assertIn(f"| **{value}** | {label} |", docx_md)

    def test_digest_ignores_hash_seed_and_checkout_path(self):
        code = "import build_report_exports as e; print(e.pdf_digest(), e.docx_digest())"
        runs = {subprocess.run([sys.executable, "-c", code], cwd=ROOT / "scripts", capture_output=True, text=True, check=True,
                               env={**os.environ, "PYTHONHASHSEED": seed}).stdout for seed in ("1", "2")}
        self.assertEqual(len(runs), 1)
        self.assertNotIn(ROOT.as_uri(), "".join(bre.print_html(Path(tempfile.mkdtemp()))))

    def test_digest_follows_the_source(self):
        before = bre.pdf_digest()
        orig = report_source.assemble
        try:
            report_source.assemble = lambda path=report_source.REPORT: (lambda fm_md: (fm_md[0], fm_md[1] + "\nmudou\n"))(orig(path))
            self.assertNotEqual(bre.pdf_digest(), before)
        finally:
            report_source.assemble = orig

    def test_stamps_are_read_without_a_pdf_library(self):
        with tempfile.TemporaryDirectory() as d:
            pdf = Path(d) / "x.pdf"
            pdf.write_bytes(b"%PDF-1.4\n1 0 obj\n<< /Title (x) /LLMISourceSHA256 (" + b"a" * 64 + b") >>\nendobj\n%%EOF\n")
            self.assertEqual(bre.pdf_stamp(pdf), "a" * 64)
            docx = Path(d) / "x.docx"
            with zipfile.ZipFile(docx, "w") as z:
                z.writestr("docProps/custom.xml", '<Properties><property name="llmi_source_sha256"><vt:lpwstr>' + "b" * 64 + "</vt:lpwstr></property></Properties>")
            self.assertEqual(bre.docx_stamp(docx), "b" * 64)
            self.assertIsNone(bre.pdf_stamp(Path(d) / "missing.pdf"))


if __name__ == "__main__":
    unittest.main()
