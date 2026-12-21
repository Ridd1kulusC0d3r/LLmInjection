import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import assign_ids  # noqa: E402
import import_digest  # noqa: E402


class AssignIdsTests(unittest.TestCase):
    def test_repository_passes_the_check(self):
        self.assertEqual(assign_ids.check(strict=False), [])

    def test_next_id_follows_each_numbering_style(self):
        self.assertRegex(assign_ids.next_id("DET-AI"), r"^DET-AI-\d{3}$")
        self.assertRegex(assign_ids.next_id("LLMI-T"), r"^LLMI-T\d{3}$")
        top = max(assign_ids.numbers("REL"))
        self.assertEqual(assign_ids.next_id("REL", {top + 1}), f"REL-{top + 2:03d}")

    def test_folded_candidate_numbers_stay_taken(self):
        items = [{"id": "CAND-003", "aliases": [{"provisional_id": "CAND-007", "proposal": "p.md"}]}]
        with mock.patch.object(assign_ids, "collection", return_value=items):
            self.assertEqual(assign_ids.numbers("CAND"), [3, 7])
            self.assertEqual(assign_ids.next_id("CAND"), "CAND-008")

    def test_apply_renumbers_tokens_and_files_in_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "data").mkdir()
            (root / "detections" / "sigma").mkdir(parents=True)
            (root / "data" / "detections.json").write_text('[{"id": "DET-AI-010"}]\n', encoding="utf-8")
            (root / "data" / "relationships.json").write_text('[{"id": "REL-005"}]\n', encoding="utf-8")
            (root / "data" / "notes.md").write_text(
                "DET-AI-PROV-20990102-01 then DET-AI-PROV-20990101-01 via REL-PROV-20990101-01\n", encoding="utf-8")
            rule = root / "detections" / "sigma" / "det-ai-prov-20990101-01-x.yml"
            rule.write_text("tags: [llminjection.det-ai-prov-20990101-01]\n", encoding="utf-8")
            with mock.patch.object(assign_ids, "ROOT", root), mock.patch.object(assign_ids, "DATA", root / "data"):
                mapping = assign_ids.plan()
                self.assertEqual(mapping["DET-AI-PROV-20990101-01"], "DET-AI-011")
                self.assertEqual(mapping["DET-AI-PROV-20990102-01"], "DET-AI-012")
                self.assertEqual(mapping["REL-PROV-20990101-01"], "REL-006")
                assign_ids.apply(mapping, dry_run=False)
                self.assertEqual((root / "data" / "notes.md").read_text(encoding="utf-8"),
                                 "DET-AI-012 then DET-AI-011 via REL-006\n")
                renamed = root / "detections" / "sigma" / "det-ai-011-x.yml"
                self.assertTrue(renamed.exists())
                self.assertIn("llminjection.det-ai-011", renamed.read_text(encoding="utf-8"))
                self.assertEqual(assign_ids.find_provisional(), {})


class OriginalReadTests(unittest.TestCase):
    BASE = {"id": "LLMI-20990101-01", "seal": "original", "source_grade": "A", "title": "t",
            "url": "https://example.org/a", "summary": "s"}

    def test_contradictions_are_named(self):
        self.assertIsNone(import_digest.seal_contradiction(self.BASE))
        self.assertIsNotNone(import_digest.seal_contradiction({**self.BASE, "original_read": False}))
        self.assertIsNotNone(import_digest.seal_contradiction({**self.BASE, "seal": "secondary", "original_read": True}))

    def test_regional_bonus_needs_a_reason(self):
        flagged = {**self.BASE, "brazil_latam": True}
        self.assertEqual(import_digest.score(flagged), import_digest.score(self.BASE))
        row = import_digest.to_queue(flagged, {"digest_id": "x"}, set(), "2099-01-01T00:00:00Z")
        self.assertNotIn("brazil-latam", row["matched_terms"])
        self.assertTrue(row["original_read"])
        reasoned = {**flagged, "brazil_latam_reason": "Names a Brazilian bank as a victim."}
        self.assertGreater(import_digest.score(reasoned), import_digest.score(self.BASE))


if __name__ == "__main__":
    unittest.main()
