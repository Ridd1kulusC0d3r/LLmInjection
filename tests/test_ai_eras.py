"""The AI threat eras whitepaper: era windows, defining cases and generated files stay consistent with data/."""

import json
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_ai_eras as E  # noqa: E402


class AiErasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.f = E.facts()
        cls.pt, cls.en, cls.doc, cls.digest, _ = E.build()

    def test_content_rules_pass(self):
        self.assertEqual(E.lint(self.pt, self.doc, self.f), [])

    def test_eras_are_ordered_and_contiguous(self):
        eras = self.f["spec"]["eras"]
        self.assertEqual([e["n"] for e in eras], list(range(1, len(eras) + 1)))
        for a, b in zip(eras, eras[1:], strict=False):
            self.assertEqual(date.fromisoformat(b["start"]).toordinal(), date.fromisoformat(a["end"]).toordinal() + 1)

    def test_every_incident_is_counted_once(self):
        placed = sum(p["n"] for p in self.f["per"].values())
        self.assertEqual(placed + len(self.f["unplaced"]), self.f["n"])
        incidents = json.loads((ROOT / "data/incidents.json").read_text(encoding="utf-8"))
        self.assertEqual(self.f["n"], len(incidents))

    def test_a_month_date_in_the_current_month_lands_in_the_open_era(self):
        last = self.f["spec"]["eras"][-1]["id"]
        _, end = self.f["per"][last]["window"]
        self.assertGreaterEqual(end, E.span(self.f["spec"]["meta"]["as_of"][:7])[1])

    def test_year_only_dates_spanning_two_eras_are_not_placed(self):
        a, b = E.span("2026")
        self.assertEqual((a, b), (date(2026, 1, 1), date(2026, 12, 31)))
        self.assertTrue(all(len(i["date"]) == 4 for i in self.f["unplaced"]))

    def test_defining_cases_fall_inside_their_era(self):
        for eid, p in self.f["per"].items():
            for c in p["cases"]:
                self.assertTrue(c["exists"] and c["inside"], f"{eid} {c['id']}")

    def test_regional_wording(self):
        empty = [eid for eid, p in self.f["per"].items() if not p["latam"]]
        if empty:
            self.assertIn(E.NO_REGIONAL, self.pt)

    def test_generated_files_are_current(self):
        self.assertEqual(E.MD_PT.read_text(encoding="utf-8"), self.pt)
        self.assertEqual(E.MD_EN.read_text(encoding="utf-8"), self.en)


if __name__ == "__main__":
    unittest.main()
