"""examples/redirect_hop_guard.py: every redirect hop is checked, including literal and IPv4-mapped IPv6 targets."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

import redirect_hop_guard as guard  # noqa: E402


def fake_resolve(table):
    def resolve(host, _port):
        if host not in table:
            raise OSError("no such host")
        return [(None, None, None, "", (ip, 0)) for ip in table[host]]
    return resolve


PUBLIC = fake_resolve({"example.com": ["93.184.216.34"], "rebind.test": ["10.0.0.5"]})


class RedirectHopGuard(unittest.TestCase):
    def test_public_https_passes(self):
        self.assertEqual(guard.check_hop("https://example.com/page", PUBLIC), "")

    def test_literal_metadata_ip_blocked(self):
        self.assertIn("link_local", guard.check_hop("http://169.254.169.254/latest/", PUBLIC))

    def test_ipv4_mapped_ipv6_loopback_blocked(self):
        self.assertIn("loopback", guard.check_hop("http://[::ffff:127.0.0.1]/", PUBLIC))

    def test_name_resolving_to_private_blocked(self):
        self.assertIn("private", guard.check_hop("https://rebind.test/", PUBLIC))

    def test_scheme_and_credentials(self):
        self.assertIn("esquema", guard.check_hop("file:///etc/passwd", PUBLIC))
        self.assertIn("credenciais", guard.check_hop("https://user:pw@example.com/", PUBLIC))

    def test_cgnat_and_unresolvable(self):
        self.assertIn("cgnat", guard.check_hop("http://100.64.1.1/", PUBLIC))
        self.assertIn("não resolve", guard.check_hop("https://nope.invalid/", PUBLIC))

    def test_chain_blocks_on_second_hop(self):
        r = guard.check_chain(["https://example.com/a", "http://127.0.0.1:8080/admin"], PUBLIC)
        self.assertFalse(r["allowed"])
        self.assertEqual(r["hops"][0]["blocked"], "")

    def test_chain_all_public(self):
        self.assertTrue(guard.check_chain(["https://example.com/a", "https://example.com/b"], PUBLIC)["allowed"])


if __name__ == "__main__":
    unittest.main()
