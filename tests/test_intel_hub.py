import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_intel_hub as hub  # noqa: E402


class IntelHubTests(unittest.TestCase):
    def test_hub_data_is_valid(self):
        self.assertEqual(hub.validate(), [])

    def test_document_is_current(self):
        self.assertEqual(hub.DOC.read_text(encoding="utf-8"), hub.doc(), "run: python3 scripts/build_intel_hub.py --doc")

    def test_every_family_has_the_four_lines(self):
        for fam in hub.payload()["families"]:
            for line in ("ioas", "attack_path", "signals"):
                self.assertTrue(fam[line], f"{fam['id']} {line}")
            self.assertIn("iocs", fam)

    def test_iocs_come_from_the_ioc_file_and_stay_defanged(self):
        for fam in hub.payload()["families"]:
            for row in fam["iocs"]:
                if row["type"] in ("ipv4", "domain"):
                    self.assertIn("[.]", row["indicator"], row["indicator"])

    def test_validator_catches_unknown_sources_and_detections(self):
        data = json.loads(hub.HUB.read_text(encoding="utf-8"))
        data["families"][0]["ioas"][0]["source_ids"] = ["SRC-DOES-NOT-EXIST"]
        data["families"][0]["ioas"][0]["detections"] = ["DET-AI-999"]
        errors = hub.validate(data)
        self.assertTrue(any("SRC-DOES-NOT-EXIST" in e for e in errors))
        self.assertTrue(any("DET-AI-999" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
