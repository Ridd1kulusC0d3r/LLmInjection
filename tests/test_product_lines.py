import re
import unittest

from scripts import build_product_lines as pl


class ProductLinesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = pl.Data()

    def test_examples_render_with_required_blocks(self):
        for spec in pl.EXAMPLES:
            path, text = pl.render(self.d, spec)
            self.assertEqual(pl.check_text(spec[0], text), [], spec)
            self.assertTrue(path.as_posix().split("/reports/")[1].startswith(spec[0]))
        self.assertEqual(pl.main(["--check"]), 0)

    def test_check_text_flags_missing_and_placeholders(self):
        errs = pl.check_text("flash", "TLP:CLEAR A PREENCHER")
        self.assertTrue(any("bluf" in e for e in errs))
        self.assertTrue(any("A PREENCHER" in e for e in errs))

    def test_flash_rejects_non_case_records(self):
        with self.assertRaises(SystemExit):
            pl.flash(self.d, "TOOL-ARTEX", "2026-12-21")

    def test_quarter_bounds(self):
        self.assertEqual(pl.quarter_bounds("2026-Q4"), ("2026-10-01", "2026-12-31"))
        self.assertEqual(pl.quarter_bounds("2027-Q1"), ("2027-01-01", "2027-03-31"))
        with self.assertRaises(SystemExit):
            pl.quarter_bounds("2026-4")

    def test_weekly_window_is_seven_days(self):
        path, text = pl.weekly(self.d, "2026-12-20")
        self.assertTrue(path.name == "2026-W51.md")
        self.assertIn("Entre 2026-12-14 e 2026-12-20", text)

    def test_judgments_are_only_published_ones(self):
        """Every judgment row in the quarterly product comes from ACH or the predictions registry."""
        _, text = pl.quarterly(self.d, "2026-Q4")
        known = {p["statement"] for p in self.d.predictions} | {a["conclusion"]["text"] for a in self.d.ach}
        rows = re.findall(r"^\| `(?:PRED-\d{4}-\d{3}|ACH-\d+)` .*$", text, re.M)
        self.assertGreater(len(rows), 0)
        for row in rows:
            self.assertTrue(any(pl.cell(k) in row for k in known), row)
        for term in pl.ICD_BANDS:
            for m in re.finditer(r"\| " + re.escape(term) + r" \((\d\d-\d\d%)\)", text):
                self.assertEqual(m.group(1), pl.ICD_BANDS[term])

    def test_tool_judgments_come_from_dossier(self):
        js = pl.published_judgments(self.d, {"TOOL-ARTEX"})
        self.assertTrue(any(j["origin"].startswith("`PRED-") for j in js))
        self.assertTrue(all(j["term"] in pl.ICD_BANDS for j in js))


if __name__ == "__main__":
    unittest.main()
