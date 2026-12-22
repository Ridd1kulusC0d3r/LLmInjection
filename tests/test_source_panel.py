import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_source_panel as bsp  # noqa: E402


class UnverifiedLeads(unittest.TestCase):
    def test_only_unread_open_leads_not_already_sources(self):
        u = bsp.unverified()
        held = {x["url"] for x in json.loads((ROOT / "data" / "sources.json").read_text(encoding="utf-8"))}
        q = {x["id"]: x for x in json.loads((ROOT / "data" / "research-queue.json").read_text(encoding="utf-8"))["items"]}
        self.assertEqual(u["meta"]["count"], len(u["rows"]))
        for r in u["rows"]:
            row = dict(zip(u["cols"], r, strict=True))
            item = q[row["id"]]
            self.assertFalse(item.get("original_read"))
            self.assertIn(item["status"], ("candidate", "reviewing"))
            self.assertNotIn(row["url"], held)


if __name__ == "__main__":
    unittest.main()
