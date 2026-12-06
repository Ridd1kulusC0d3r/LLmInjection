"""Detection-as-code: every Sigma rule matches its positive fixtures and none of its negatives."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import sigma_eval  # noqa: E402


class SigmaFixtures(unittest.TestCase):
    def test_every_fixture_passes(self):
        for path in sorted(sigma_eval.FIXTURES.glob("*.json")):
            with self.subTest(fixture=path.name):
                self.assertEqual(sigma_eval.run_fixture(path), [])

    def test_every_rule_has_a_fixture(self):
        _, untested = sigma_eval.coverage()
        self.assertEqual(untested, [], "add tests/sigma/<rule>.json for each new Sigma rule")

    def test_evaluator_semantics(self):
        rule = {"detection": {
            "selection_a": {"Image|endswith": ["\\\\cmd.exe", "/sh"]},
            "selection_b": {"CommandLine|contains|all": ["curl", "| sh"]},
            "filter_x": {"User": "svc_*"},
            "condition": "1 of selection_* and not filter_x",
        }}
        self.assertTrue(sigma_eval.evaluate(rule, {"Image": "C:\\Windows\\cmd.exe", "User": "bob"}))
        self.assertTrue(sigma_eval.evaluate(rule, {"CommandLine": "CURL x | sh", "User": "bob"}))
        self.assertFalse(sigma_eval.evaluate(rule, {"CommandLine": "curl x", "User": "bob"}))
        self.assertFalse(sigma_eval.evaluate(rule, {"Image": "/bin/sh", "User": "SVC_backup"}))
        cidr = {"detection": {"s": {"DestinationIp|cidr": "169.254.0.0/16"}, "condition": "s"}}
        self.assertTrue(sigma_eval.evaluate(cidr, {"DestinationIp": "169.254.169.254"}))
        self.assertFalse(sigma_eval.evaluate(cidr, {"DestinationIp": "not-an-ip"}))

    def test_unsupported_modifier_is_an_error(self):
        rule = {"detection": {"s": {"x|base64offset|contains": "a"}, "condition": "s"}}
        with self.assertRaises(sigma_eval.SigmaError):
            sigma_eval.evaluate(rule, {"x": "a"})


if __name__ == "__main__":
    unittest.main()
