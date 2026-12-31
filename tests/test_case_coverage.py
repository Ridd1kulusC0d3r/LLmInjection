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
        self.assertEqual({lane["id"] for lane in data["lanes"]}, {"agentic-operators", "ai-malware", "brazil", "ai-fraud", "skill-supply-chain",
                          "agent-config-supply-chain", "influence-ops", "model-access-hijack", "ai-infrastructure-compromise",
                          "agent-operational-failure", "ot-ai-capability", "biometric-kyc-bypass", "asia-scam-compounds"})
        for lane in data["lanes"]:
            for c in lane["cases"]:
                expected = "direct" if c["direct"] else ("technique" if c["via_technique"] else "gap")
                self.assertEqual(c["status"], expected, c["id"])
        cases = {c["id"]: c for lane in data["lanes"] for c in lane["cases"]}
        self.assertIn("DET-AI-043", {d["id"] for d in cases["INCIDENT-NEURAL-OVERRIDE-RAT-2026"]["direct"]})

    def test_evidence_fields(self):
        data = build_case_coverage.build()
        for lane in data["lanes"]:
            for c in lane["cases"]:
                ev = c["evidence"]
                self.assertIn(ev["ai_role"], build_case_coverage.AI_ROLES, c["id"])
                self.assertIsInstance(ev["runtime_ai_confirmed"], bool, c["id"])
                self.assertIsInstance(ev["observed_in_campaign"], bool, c["id"])
                self.assertTrue(ev["geography"], c["id"])
                self.assertIn(ev["confidence"], build_case_coverage.CONFIDENCE, c["id"])
                if ev["ai_role"] == "none-confirmed":  # nothing AI-enabled was shown, so no runtime claim either
                    self.assertFalse(ev["runtime_ai_confirmed"], c["id"])
        lanes_of = {}
        for lane in data["lanes"]:
            for c in lane["cases"]:
                lanes_of.setdefault(c["id"], set()).add(lane["id"])
        self.assertEqual(lanes_of["INCIDENT-BR-OPERACAO-CARITAS-DEEPFAKE-DOACOES"], {"ai-fraud", "brazil"})
        sesame = next(c for lane in data["lanes"] for c in lane["cases"] if c["id"] == "INCIDENT-SESAMEOP-OPENAI-ASSISTANTS-C2")
        self.assertEqual(sesame["evidence"]["ai_role"], "none-confirmed")

    def test_rejects_bad_evidence(self):
        import json
        import tempfile
        lanes = json.loads(build_case_coverage.LANES.read_text(encoding="utf-8"))
        case = lanes["lanes"][0]["cases"][0]
        case["ai_role"], case["runtime_ai_confirmed"] = "magic", "yes"
        lanes["lanes"][0]["cases"].append(dict(case))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "case-lanes.json"
            path.write_text(json.dumps(lanes), encoding="utf-8")
            orig, build_case_coverage.LANES = build_case_coverage.LANES, path
            try:
                errs = build_case_coverage.validate()
            finally:
                build_case_coverage.LANES = orig
        self.assertTrue(any("ai_role" in e for e in errs))
        self.assertTrue(any("runtime_ai_confirmed" in e for e in errs))
        self.assertTrue(any("listed twice" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
