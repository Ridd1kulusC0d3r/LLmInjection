"""The executive brief is generated from data/ and the main report, follows the content rules and carries its source hash."""

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_executive_brief as beb  # noqa: E402
import build_report_numbers as brn  # noqa: E402
import cti_products as P  # noqa: E402


class ExecutiveBriefTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.md, cls.doc, cls.digest, cls.f, cls.c = beb.build()

    def test_committed_markdown_and_pdf_are_current(self):
        self.assertEqual(beb.SRC.read_text(encoding="utf-8"), self.md, "run make executive-brief")
        self.assertEqual(beb.bre.pdf_stamp(beb.PDF), self.digest, "run make executive-brief")

    def test_content_rules(self):
        self.assertEqual(beb.lint(self.md, self.doc, self.f, self.c), [])

    def test_lint_catches_restricted_names_model_ids_and_foreign_urls(self):
        for bad in ("HOLLOWCLAD", "um modelo Gemini", "https://example.com/x", "10.0.0.1"):
            self.assertTrue(beb.lint(self.md + "\n" + bad, self.doc, self.f, self.c), bad)

    def test_numbers_come_from_the_data(self):
        F = brn.Facts()
        nums = {n["label"]: n["v"] + n["unit"] for n in self.c["numbers"]}
        self.assertEqual(nums["falhas de software de IA entraram no CISA KEV em 2026"], str(F.value("v.kev2026")))
        self.assertEqual(nums["ferramentas ofensivas com uso malicioso descrito em fonte primária (tier A)"], f"{F.value('d.A')} de {F.value('d.total')}")
        self.assertIn(f"**{F.value('v.kev2026')} falhas**", self.md)

    def test_structure(self):
        heads = re.findall(r"^## \d+\. (.+)$", self.md, re.M)
        self.assertEqual(len(heads), 11)
        self.assertEqual(len(self.c["bluf"]), 3)
        self.assertEqual(sorted(d["who"] for d in self.c["decisions"]), ["CEO", "CFO", "CISO", "CTO", "Jurídico"])
        self.assertTrue(4 <= len(self.c["numbers"]) <= 6)
        for k in P.report_kjs():  # every key judgment sits in the risk grid with its confidence
            self.assertIn(f'<span class="chip {k["confidence"]}">{k["id"]}</span>', self.doc)
        self.assertIn(P.NO_REGIONAL, self.md)
        self.assertEqual(self.doc.count('<section class="pg'), 12)
        self.assertIn("Para conselho e diretoria", self.doc)

    def test_watch_list_holds_open_signals_only(self):
        for r in self.c["watch"]:
            self.assertNotEqual(r["status"], "observed")
            self.assertEqual(r["direction"], "raises")

    def test_digest_follows_the_data(self):
        orig = brn.Facts.value
        try:
            brn.Facts.value = lambda self, key: (orig(self, key) + 1) if key == "v.kev2026" else orig(self, key)
            self.assertNotEqual(beb.build()[2], self.digest)
        finally:
            brn.Facts.value = orig


if __name__ == "__main__":
    unittest.main()
