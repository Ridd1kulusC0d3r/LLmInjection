import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_case_coverage  # noqa: E402


class CaseCoverageTest(unittest.TestCase):
    def test_lanes_validate(self):
        self.assertEqual(build_case_coverage.validate(), [])

    def test_status_matches_links(self):
        data = build_case_coverage.build()
        self.assertEqual({lane["id"] for lane in data["lanes"]}, {"ai-malware", "brazil", "ai-fraud"})
        for lane in data["lanes"]:
            for c in lane["cases"]:
                expected = "direct" if c["direct"] else ("technique" if c["via_technique"] else "gap")
                self.assertEqual(c["status"], expected, c["id"])
        cases = {c["id"]: c for lane in data["lanes"] for c in lane["cases"]}
        self.assertIn("DET-AI-043", {d["id"] for d in cases["INCIDENT-NEURAL-OVERRIDE-RAT-2026"]["direct"]})


if __name__ == "__main__":
    unittest.main()
