import copy
import json
import tempfile
import unittest
from pathlib import Path

from scripts import calibration as cal

ROOT = Path(__file__).resolve().parents[1]


def pred(pid="PRED-2026-001", term="provável", status="open", resolution=None, **kw):
    lo, hi = cal.ICD_BANDS[term]
    p = {"id": pid, "statement": "x", "statement_en": "x", "made_on": "2026-12-01", "resolve_by": "2027-03-31",
         "horizon": "1º trimestre de 2027", "probability": {"term": term, "band": cal.band(term), "low": lo, "high": hi},
         "confidence": "baixa", "subject": None, "resolution_criteria": "y",
         "origin": {"file": "f.md", "pointer": "", "text": "x"}, "also_in": [], "sources": [], "status": status,
         "resolution": resolution}
    p.update(kw)
    return p


class CalibrationTest(unittest.TestCase):
    def test_repository_registry_is_valid_and_in_sync(self):
        doc = json.loads((ROOT / "data" / "predictions.json").read_text(encoding="utf-8"))
        sources, subjects = cal.known_ids()
        self.assertEqual(cal.validate(doc, sources, subjects), [])
        self.assertEqual(cal.main(["--check"]), 0)
        closed = {p["id"]: p["status"] for p in doc["predictions"] if p["status"] != "open"}
        self.assertEqual(closed, {"PRED-2026-014": "void"})  # voided on 2026-12-27: the event predates the forecast

    def test_band_must_match_term(self):
        p = pred()
        p["probability"]["band"] = "60-70%"
        errs = cal.validate({"predictions": [p]}, check_origin=False)
        self.assertTrue(any("band" in e for e in errs))

    def test_non_icd_term_and_bad_dates(self):
        p = pred()
        p["probability"]["term"] = "possível"
        p["resolve_by"] = "2026-11-01"
        errs = cal.validate({"predictions": [p]}, check_origin=False)
        self.assertTrue(any("ICD 203" in e for e in errs))
        self.assertTrue(any("after made_on" in e for e in errs))

    def test_resolved_needs_note_and_sources(self):
        p = pred(status="resolved-true", resolution={"date": "2027-01-10", "note": "", "sources": []})
        errs = cal.validate({"predictions": [p]}, check_origin=False)
        self.assertTrue(any("note" in e for e in errs))
        self.assertTrue(any("at least one source" in e for e in errs))
        void = pred(status="void", resolution={"date": "2027-01-10", "note": "renamed", "sources": []})
        self.assertEqual(cal.validate({"predictions": [void]}, check_origin=False), [])

    def test_origin_text_must_still_be_in_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "f.md").write_text("A frase publicada.", encoding="utf-8")
            ok = pred(origin={"file": "f.md", "text": "A frase publicada."})
            gone = pred(pid="PRED-2026-002", origin={"file": "f.md", "text": "Outra frase."})
            errs = cal.validate({"predictions": [ok, gone]}, root=root)
            self.assertEqual(len(errs), 1)
            self.assertIn("PRED-2026-002", errs[0])

    def test_brier_and_buckets(self):
        r = {"date": "2027-04-01", "note": "n", "sources": ["SRC-X"]}
        doc = {"predictions": [
            pred("PRED-2026-001", "provável", "resolved-true", r),
            pred("PRED-2026-002", "provável", "resolved-false", r),
            pred("PRED-2026-003", "quase certo", "resolved-true", r),
            pred("PRED-2026-004", "improvável", "void", r),
            pred("PRED-2026-005", "improvável", "open", resolve_by="2027-01-01"),
        ]}
        out = cal.score(doc, "2027-05-01")
        # forecasts 0.675, 0.675, 0.97 against outcomes 1, 0, 1
        expected = round(((0.675 - 1) ** 2 + 0.675 ** 2 + (0.97 - 1) ** 2) / 3, 4)
        self.assertEqual(out["brier"], expected)
        self.assertEqual(out["brier_resolved"], 3)
        b = {x["term"]: x for x in out["buckets"]}
        self.assertEqual(b["provável"]["observed_rate"], 0.5)
        self.assertFalse(b["provável"]["within_band"])
        self.assertEqual(b["quase certo"]["observed_rate"], 1.0)
        self.assertFalse(b["quase certo"]["within_band"])  # 1 of 1 is above the 95-99% band
        self.assertIsNone(b["improvável"]["observed_rate"])
        self.assertEqual(out["counts"]["void"], 1)
        self.assertEqual(out["overdue"], ["PRED-2026-005"])

    def test_no_resolved_means_no_brier(self):
        out = cal.score({"predictions": [pred()]}, "2026-12-21")
        self.assertIsNone(out["brier"])
        self.assertEqual(out["overdue"], [])

    def test_duplicate_id(self):
        p = pred()
        errs = cal.validate({"predictions": [p, copy.deepcopy(p)]}, check_origin=False)
        self.assertTrue(any("duplicate" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
