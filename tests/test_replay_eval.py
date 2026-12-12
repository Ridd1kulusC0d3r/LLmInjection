import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import replay_eval  # noqa: E402


class ReplayEvalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.events = replay_eval.synthetic_corpus(20261212, benign=3000)
        cls.result = replay_eval.replay(cls.events, replay_eval.DEFAULT_RULES)

    def test_corpus_is_deterministic(self):
        again = replay_eval.synthetic_corpus(20261212, benign=3000)
        self.assertEqual(self.events, again)

    def test_every_attack_variant_except_the_documented_gap_is_caught(self):
        missed = {m for d in self.result.values() for m in d["missed"]}
        self.assertEqual(missed, {"066-evasion-renamed-markers"})

    def test_ordinary_routine_never_alerts(self):
        fp = {s for d in self.result.values() for s in d["fp_scenarios"]}
        self.assertFalse(fp & {"git-routine", "git-push-branch", "python-routine", "powershell-routine",
                               "web-spawns-shell", "gguf-checksum", "pip-installs-sitecustomize"})

    def test_recorded_result_is_synthetic_and_claims_no_n3(self):
        rec = json.loads((ROOT / "lab-results" / "replay" / "synthetic-2026-12-12.json").read_text(encoding="utf-8"))
        self.assertEqual(rec["corpus"]["kind"], "synthetic")
        self.assertIn("does not raise", rec["maturity_note"])
        dets = json.loads((ROOT / "data" / "detections.json").read_text(encoding="utf-8"))
        for d in dets:
            if d["id"] in replay_eval.DEFAULT_RULES:
                self.assertNotIn("validation", d)


if __name__ == "__main__":
    unittest.main()
