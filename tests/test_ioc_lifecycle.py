"""IOC lifecycle rules (scripts/ioc_lifecycle.py) and the committed CSV columns."""

import subprocess
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import ioc_lifecycle as L  # noqa: E402

AS_OF = date(2026, 12, 21)


class Rules(unittest.TestCase):
    def test_ip_expires_90_days_after_last_seen(self):
        r = L.compute({"type": "ipv4", "activity_window": "2026-08-18"}, None, AS_OF)
        self.assertEqual((r["first_seen"], r["last_seen"], r["valid_until"]), ("2026-08-18", "2026-08-18", "2026-11-16"))
        self.assertEqual(r["status"], "expired")

    def test_domain_180_days_and_month_bounds(self):
        r = L.compute({"type": "domain", "activity_window": "2026-10 to 2026-11"}, None, AS_OF)
        self.assertEqual((r["first_seen"], r["last_seen"], r["valid_until"], r["status"]), ("2026-10-01", "2026-11-30", "2027-05-29", "active"))

    def test_hash_never_expires(self):
        r = L.compute({"type": "sha256", "activity_window": "2025-01"}, None, AS_OF)
        self.assertEqual((r["valid_until"], r["status"]), ("", "active"))

    def test_open_window_uses_source_date(self):
        r = L.compute({"type": "ipv4", "activity_window": "since 2026-10"}, {"published": "2026-12-05"}, AS_OF)
        self.assertEqual((r["last_seen"], r["dates_basis"]), ("2026-12-05", "open-window+source-date"))

    def test_no_date_falls_back_to_source(self):
        r = L.compute({"type": "ipv4", "activity_window": "not stated"}, {"published": "2026-11"}, AS_OF)
        self.assertEqual((r["first_seen"], r["last_seen"], r["dates_basis"]), ("2026-11-30", "2026-11-30", "source-date"))
        self.assertEqual(L.compute({"type": "ipv4", "activity_window": ""}, None, AS_OF)["status"], "expired")

    def test_committed_csv_in_sync(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "ioc_lifecycle.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_every_row_has_status_and_expiring_types_have_valid_until(self):
        for row in L.load_all():
            self.assertIn(row["status"], L.STATUSES)
            if L.TTL_DAYS.get(row["type"]) is not None:
                self.assertTrue(row["valid_until"], row["indicator"])


if __name__ == "__main__":
    unittest.main()
