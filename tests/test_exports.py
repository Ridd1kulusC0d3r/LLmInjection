"""Generated detection maturity doc and STIX/MISP exports stay in sync with the data."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Exports(unittest.TestCase):
    def run_check(self, script):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / script), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_maturity_doc_in_sync(self):
        self.run_check("detection_maturity.py")

    def test_stix_and_misp_in_sync(self):
        self.run_check("export_stix.py")

    def test_stix_bundle_integrity(self):
        b = json.loads((ROOT / "exports/stix/llminjection-agentic-cti.json").read_text(encoding="utf-8"))
        ids = [o["id"] for o in b["objects"]]
        self.assertEqual(len(ids), len(set(ids)))
        known = set(ids)
        for o in b["objects"]:
            self.assertEqual(o.get("spec_version", "2.1"), "2.1")
            if o["type"] == "relationship":
                self.assertIn(o["source_ref"], known)
                self.assertIn(o["target_ref"], known)
            if o["type"] == "indicator" and o["pattern_type"] == "stix":
                self.assertNotIn("[.]", o["pattern"])
                if "file:hashes" not in o["pattern"]:
                    self.assertIn("[.]", o["name"], "human-readable name stays defanged")

    def test_one_bundle_with_indicators_and_incidents(self):
        b = json.loads((ROOT / "exports/stix/llminjection-agentic-cti.json").read_text(encoding="utf-8"))
        types = {o["type"] for o in b["objects"]}
        for t in ("indicator", "incident", "threat-actor", "campaign", "tool", "vulnerability", "relationship", "report"):
            self.assertIn(t, types)
        self.assertNotIn("x-llminjection-incident", types)

    def test_misp_expired_iocs_are_not_for_blocking(self):
        m = json.loads((ROOT / "exports/misp/llminjection-agentic-cti.json").read_text(encoding="utf-8"))
        for a in m["Event"]["Attribute"]:
            blockable = any(t["name"] == 'llminjection:lifecycle="active"' for t in a["Tag"])
            self.assertEqual(a["to_ids"], blockable, a["value"])


if __name__ == "__main__":
    unittest.main()
