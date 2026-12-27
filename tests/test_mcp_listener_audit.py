"""Tests for examples/mcp_listener_audit.py (CVE-2026-81735: MCP servers bound to every interface)."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

import mcp_listener_audit as a  # noqa: E402

NODE_ALL = 'LISTEN 0 511 *:8089 *:* users:(("node",pid=4121,fd=21))'
NODE_LO = 'LISTEN 0 511 127.0.0.1:8090 0.0.0.0:* users:(("node",pid=4200,fd=20))'
SSHD = 'LISTEN 0 128 [::]:22 [::]:* users:(("sshd",pid=900,fd=4))'


class McpListenerAuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        proc = Path(self.tmp.name)
        for pid, cmd in {"4121": b"node\0/usr/lib/node_modules/@agent-infra/mcp-server-commands/dist/index.js\0",
                         "4200": b"node\0mcp-server-filesystem\0", "900": b"/usr/sbin/sshd\0-D\0"}.items():
            (proc / pid).mkdir()
            (proc / pid / "cmdline").write_bytes(cmd)
        self.proc = str(proc)

    def tearDown(self):
        self.tmp.cleanup()

    def test_all_interfaces_mcp_is_flagged_using_proc_cmdline(self):
        found = a.auditar(NODE_ALL, self.proc)
        self.assertEqual(len(found), 1)
        self.assertIn("@agent-infra/mcp-server-commands", found[0])

    def test_loopback_mcp_and_non_mcp_are_not_flagged(self):
        self.assertEqual(a.auditar("\n".join([NODE_LO, SSHD]), self.proc), [])

    def test_routable_and_ipv6_any_addresses_count_as_exposed(self):
        self.assertTrue(a.exposto("192.168.0.10"))
        self.assertTrue(a.exposto("[::]"))
        self.assertFalse(a.exposto("[::1]"))
        self.assertFalse(a.exposto("127.0.0.1%lo"))

    def test_command_line_in_the_line_itself_is_enough_without_proc(self):
        line = 'LISTEN 0 5 0.0.0.0:9000 0.0.0.0:* users:(("python3",pid=1,fd=3)) python3 -m fastmcp run s.py'
        self.assertEqual(len(a.auditar(line, "/nonexistent")), 1)


if __name__ == "__main__":
    unittest.main()
