"""Assertions for examples/mcp_tool_name_guard.py (digest 2026-12-21, CVE-2026-156489)."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

import mcp_tool_name_guard as g  # noqa: E402


class McpToolNameGuardTests(unittest.TestCase):
    def test_plain_names_pass(self):
        for name in ("search_docs", "get-issue", "ListFiles2"):
            with self.subTest(name=name):
                self.assertEqual(g.check(name), [])

    def test_format_template_name_is_rejected(self):
        # Defanged: an attribute lookup that str.format would evaluate, no payload.
        reasons = g.check("x{0.__class__}")
        self.assertIn("format-braces", reasons)
        self.assertIn("attribute-or-item-lookup", reasons)
        self.assertIn("outside-allowlist", reasons)

    def test_percent_and_item_lookup_are_rejected(self):
        self.assertIn("percent-format", g.check("run%s"))
        self.assertIn("attribute-or-item-lookup", g.check("list[0]"))

    def test_fullwidth_lookalike_is_rejected(self):
        self.assertIn("non-nfkc-unicode", g.check("\uff53earch"))

    def test_namespaced_name_is_flagged_for_review(self):
        # Dotted names are a documented false positive: flagged, but with no template signal.
        self.assertEqual(g.check("github.search"), ["outside-allowlist"])

    def test_audit_accepts_jsonrpc_envelope(self):
        report = g.audit({"jsonrpc": "2.0", "id": 1, "result": {"tools": [{"name": "ok_tool"}, {"name": "a{b}"}]}})
        self.assertEqual([r["ok"] for r in report], [True, False])


if __name__ == "__main__":
    unittest.main()
