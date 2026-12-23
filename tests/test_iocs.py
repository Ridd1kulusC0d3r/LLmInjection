"""Historical IOC lists: every indicator is defanged, typed and tied to a source in the graph."""

from __future__ import annotations

import csv
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IOCS = ROOT / "detections" / "iocs"


class HistoricalIocs(unittest.TestCase):
    def test_defanged_and_sourced(self):
        sources = {s["id"] for s in json.loads((ROOT / "data" / "sources.json").read_text(encoding="utf-8"))}
        files = sorted(IOCS.glob("*.csv"))
        self.assertTrue(files)
        for path in files:
            for row in csv.DictReader(path.open(encoding="utf-8")):
                ind = row["indicator"]
                self.assertIn(row["type"], {"ipv4", "domain", "url", "sha256"}, ind)
                if row["type"] == "url":  # URLs never carry a live scheme (hxxp, or no scheme)
                    self.assertNotRegex(ind, r"(?i)^https?://", ind)
                if row["type"] == "sha256":
                    self.assertRegex(ind, r"^[0-9a-f]{64}$")  # file hashes are inert, nothing to defang
                else:
                    self.assertIn("[.]", ind, ind)
                    self.assertNotRegex(ind, r"\d+\.\d+\.\d+\.\d+")  # never a live dotted IPv4
                self.assertIn(row["source_id"], sources, ind)
                self.assertEqual(row["use"], "retro-hunt", ind)  # historical: never a blocklist
                for text in (row["context"],):
                    self.assertIsNone(re.search(r"\b\d+\.\d+\.\d+\.\d+\b", text), text)


if __name__ == "__main__":
    unittest.main()
