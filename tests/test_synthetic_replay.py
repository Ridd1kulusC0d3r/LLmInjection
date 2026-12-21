import random
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import sigma_eval  # noqa: E402
import synthetic_replay as sr  # noqa: E402
from common import load_data  # noqa: E402

TOY = {
    "logsource": {"category": "process_creation"},
    "level": "high",
    "detection": {
        "selection_git": {"Image|endswith": "/git"},
        "selection_agent": {"ParentCommandLine|re": "(?i)(claude|codex)"},
        "selection_push": {"CommandLine|contains": " push ", "CommandLine|re": r"(?i)\spush\b.*\s--all\b"},
        "filter_host": {"CommandLine|contains": "git.corp.example"},
        "condition": "selection_git and selection_agent and selection_push and not filter_host",
    },
}


class RegexSampler(unittest.TestCase):
    def test_samples_match_the_rule_regexes(self):
        r = random.Random(1)
        for pattern in [r"/_i[0-9]{3,6}_probe", r"(?i)[/\\](site|dist)-packages[/\\][^/\\]+\.pth$", r"^[^;]*[A-Z]",
                        r"[^A-Za-z0-9_\-]", r"^(localhost|127\.0\.0\.1|\[::1\])(:\d+)?$", r"[\u200b-\u200f\u2060-\u2064\ufeff]"]:
            for _ in range(5):
                self.assertRegex(sr.sample_regex(pattern, r), re.compile(pattern), pattern)


class Generation(unittest.TestCase):
    def setUp(self):
        self.gen = sr.generate(TOY, random.Random(7))

    def test_positives_fire_and_negatives_do_not(self):
        self.assertTrue(self.gen["positives"])
        self.assertTrue(all(sigma_eval.evaluate(TOY, p["event"]) for p in self.gen["positives"]))
        self.assertTrue(self.gen["negatives"])
        self.assertFalse(any(sigma_eval.evaluate(TOY, n["event"]) for n in self.gen["negatives"]))

    def test_every_and_term_and_the_filter_get_a_boundary_negative(self):
        flipped = {n["flipped"] for n in self.gen["negatives"]}
        self.assertEqual(flipped, {"selection_git", "selection_agent", "selection_push", "filter_host"})
        self.assertEqual(self.gen["unreachable_selections"], [])

    def test_dead_selection_is_reported(self):
        dead = {"detection": {"selection": {"Image|endswith": "/git"}, "selection_never": {"Image": "nothing"},
                              "condition": "selection or (selection and selection_never)"}}
        self.assertEqual(sr.generate(dead, random.Random(1))["unreachable_selections"], ["selection_never"])

    def test_events_are_benign_filler_and_rule_literals_only(self):
        for item in self.gen["positives"] + self.gen["negatives"]:
            for value in item["event"].values():
                self.assertLess(len(value), 200)
                self.assertNotRegex(value, r"[;&|`$]\s*\w")  # no chained shell commands are synthesised


class RepositoryReplay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = sr.run()

    def test_every_tested_rule_is_replayed_and_logic_holds(self):
        self.assertEqual(self.result["summary"]["rules"], len(list(sigma_eval.FIXTURES.glob("*.json"))))
        self.assertEqual(self.result["summary"]["logic_failures"], [])

    def test_replay_never_lifts_maturity(self):
        for det in load_data("detections"):
            if "replay_validated" in det and not det.get("validation") and det.get("fp_rate") is None:
                self.assertNotIn(det["maturity_level"], {"N3", "N4"}, det["id"])
        self.assertIn("does not raise any detection to N3", self.result["maturity_note"])

    def test_background_is_scoped_to_the_rule_log_source(self):
        # DET-AI-011 (file_event) must not be charged for DET-AI-073's file_access fixtures
        v = self.result["detections"]["DET-AI-011"]
        self.assertFalse(any("det-ai-073" in s for s in v["background_fp_sources"]))

    def test_check_mode_is_clean(self):
        self.assertEqual(sr.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
