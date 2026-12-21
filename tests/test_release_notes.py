import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_release_notes  # noqa: E402


class ReleaseNotesTest(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads((ROOT / "data" / "release-notes.json").read_text())

    def test_repository_notes_are_valid(self):
        self.assertEqual(build_release_notes.check_data(self.doc), [])

    def test_rendered_doc_is_current(self):
        self.assertEqual(
            (ROOT / "docs" / "RELEASE-NOTES.md").read_text(), build_release_notes.render(self.doc)
        )

    def test_unknown_kind_is_rejected(self):
        doc = copy.deepcopy(self.doc)
        doc["notes"][0]["kinds"] = ["ingest"]
        self.assertTrue(build_release_notes.check_data(doc))

    def test_order_is_enforced(self):
        doc = copy.deepcopy(self.doc)
        doc["notes"].reverse()
        self.assertIn("notes must be sorted newest first (date, id)", build_release_notes.check_data(doc))

    def test_missing_translation_is_rejected(self):
        doc = copy.deepcopy(self.doc)
        del doc["notes"][0]["summary"]["en"]
        self.assertTrue(build_release_notes.check_data(doc))


if __name__ == "__main__":
    unittest.main()
