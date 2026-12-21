"""The 2026 report's counts and data tables come from data/: drift, unknown keys and bare counts fail."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_report_numbers as brn  # noqa: E402


class ReportNumbers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.F = brn.Facts()
        cls.text = brn.REPORT.read_text(encoding="utf-8")

    def test_report_matches_data(self):
        self.assertEqual(brn.check(self.text, self.F), [])

    def test_drift_is_caught(self):
        m = brn.MARK.search(self.text)
        self.assertIsNotNone(m, "the report has no inline number markers")
        drifted = self.text.replace(m.group(0), f"<!--n:{m.group(1)}-->{m.group(2)}0<!--/n-->", 1)
        self.assertTrue(any(m.group(1) in e for e in brn.check(drifted, self.F)))

    def test_bare_count_in_summary_is_caught(self):
        text = self.text.replace("## 1. Sumário executivo\n", "## 1. Sumário executivo\n\nSão 99 atores.\n", 1)
        self.assertTrue(any("99 atores" in e for e in brn.lint(text)))

    def test_pct_and_sum(self):
        total = sum(int(self.F.text(f"s.counts.{k}").replace(".", "")) for k in ("actors", "campaigns", "incidents"))
        self.assertEqual(self.F.text("sum(s.counts.actors,s.counts.campaigns,s.counts.incidents)").replace(".", ""), str(total))
        self.assertRegex(self.F.text("pct(s.sources.reliability.A,s.counts.sources)"), r"^\d+%$")


if __name__ == "__main__":
    unittest.main()
