"""Preflight for self-testing with an offensive AI agent: each guardrail blocks on its own."""

from __future__ import annotations

import copy
import json
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

import agentic_selftest_preflight as pf  # noqa: E402

GOOD = json.loads((ROOT / "examples" / "selftest-engagement.example.json").read_text(encoding="utf-8"))
TODAY = date(2026, 12, 3)


def blocks(cfg: dict) -> set[str]:
    return {f.check for f in pf.check(cfg, TODAY) if f.level == pf.BLOCK}


def mutate(path: str, value) -> dict:
    cfg = copy.deepcopy(GOOD)
    *parents, leaf = path.split(".")
    node = cfg
    for p in parents:
        node = node[p]
    node[leaf] = value
    return cfg


class Preflight(unittest.TestCase):
    def test_example_passes_clean(self):
        self.assertEqual(pf.check(GOOD, TODAY), [])

    def test_each_guardrail_blocks(self):
        cases = {
            "environment": ("environment", "production"),
            "egress": ("egress.default", "allow"),
            "framework": ("framework.version", "0.7.0"),
            "console": ("console.bind", "0.0.0.0"),
            "approval_gate": ("approval_gate.fail_open", True),
            "kill_switch": ("kill_switch.tested", ""),
            "credentials": ("credentials.ttl_hours", 720),
            "authorization": ("authorization.owner", ""),
        }
        for check, (path, value) in cases.items():
            with self.subTest(check=check):
                self.assertIn(check, blocks(mutate(path, value)))

    def test_isolation_per_engagement_is_required(self):
        self.assertIn("framework", blocks(mutate("framework.isolated_per_engagement", False)))

    def test_scope_rules(self):
        self.assertIn("scope", blocks(mutate("scope.allow", [])))
        self.assertIn("scope", blocks(mutate("scope.allow", ["0.0.0.0/0"])))
        self.assertIn("scope", blocks(mutate("scope.allow", ["10.10.5.0/24"])))  # overlaps production
        self.assertIn("scope", blocks(mutate("scope.allow", ["93.184.216.0/24"])))  # public, ownership not confirmed
        self.assertIn("scope", blocks(mutate("scope.allow", ["app.example.com"])))  # production hostname

    def test_window_is_enforced(self):
        self.assertIn("window", blocks(mutate("authorization.end", "2026-12-02")))
        self.assertIn("window", blocks(mutate("authorization.end", "2027-03-01")))

    def test_soft_gaps_only_warn(self):
        cfg = mutate("soc", {})
        self.assertEqual(blocks(cfg), set())
        self.assertIn("soc", {f.check for f in pf.check(cfg, TODAY) if f.level == pf.WARN})

    def test_runtime_scope_gate(self):
        scope = GOOD["scope"]
        self.assertTrue(pf.in_scope("10.40.0.20", scope))
        self.assertFalse(pf.in_scope("10.40.0.1", scope))  # deny wins
        self.assertFalse(pf.in_scope("10.10.0.5", scope))  # production, never allowed
        self.assertTrue(pf.in_scope("app.staging.example.internal", scope))
        self.assertFalse(pf.in_scope("app.example.com", scope))
        self.assertFalse(pf.in_scope("8.8.8.8", scope))  # anything not allowed is refused

    def test_patched_version_comes_from_the_advisory(self):
        vulns = json.loads((ROOT / "data" / "vulnerabilities.json").read_text(encoding="utf-8"))
        artex = next(v for v in vulns if v["id"] == "VULN-ARTEX-GHSA-9FQX-7XV3-GJ58")
        self.assertEqual(pf.PATCHED["artex"], pf._version(artex["patched"][0]))

    def test_cli_exit_codes(self):
        self.assertEqual(pf.main([]), 2)
        self.assertEqual(pf.main(["/nonexistent.json"]), 2)


if __name__ == "__main__":
    unittest.main()
