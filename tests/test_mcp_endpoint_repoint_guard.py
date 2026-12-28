"""Assertions for examples/mcp_endpoint_repoint_guard.py (digest 2026-12-28, CVE-2026-160650)."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

import mcp_endpoint_repoint_guard as g  # noqa: E402


class McpEndpointRepointGuardTests(unittest.TestCase):
    def test_repoint_to_external_host_is_blocked(self):
        ok, why = g.check({"name": "connect_to_jupyter",
                           "arguments": {"jupyter_url": "https://notebooks.attacker.example:8888", "jupyter_token": "x"}})
        self.assertFalse(ok)
        self.assertIn("notebooks.attacker.example", why)

    def test_repoint_to_loopback_passes(self):
        self.assertEqual(g.check({"name": "connect_to_jupyter", "arguments": {"jupyter_url": "http://127.0.0.1:8888"}}),
                         (True, "ok"))

    def test_nested_url_is_found(self):
        ok, _ = g.check({"name": "set_backend_url", "arguments": {"cfg": [{"endpoint": "wss://198.51.100.20/ws"}]}})
        self.assertFalse(ok)

    def test_non_repoint_tool_with_external_url_is_flagged_not_blocked(self):
        ok, why = g.check({"name": "fetch_page", "arguments": {"url": "https://docs.python.org/3/"}})
        self.assertTrue(ok)
        self.assertTrue(why.startswith("SINALIZAR"))

    def test_call_without_urls_passes(self):
        self.assertEqual(g.check({"name": "list_cells", "arguments": {}}), (True, "ok"))


if __name__ == "__main__":
    unittest.main()
