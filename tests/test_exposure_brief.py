"""Exposure brief: tiers partition the tracker's agents, numbers come from data/, no indicator leaks."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_exposure_brief as eb  # noqa: E402


class ExposureBriefTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = eb.build()
        cls.snap = json.loads((ROOT / "data" / "exposure" / "offensive-agency.json").read_text(encoding="utf-8"))
        cls.tools = {t["id"]: t for t in json.loads((ROOT / "data" / "tools.json").read_text(encoding="utf-8"))}

    def test_check_passes(self):
        self.assertEqual(eb.check(self.b), [])

    def test_confirmed_group_is_exactly_the_confirmed_tools(self):
        g = {x["key"]: x["agents"] for x in self.b["groups"]}
        want = sorted(a["slug"] for a in self.snap["agents"] if self.tools.get(a["tool_id"], {}).get("malicious_use_evidence") == "confirmed")
        self.assertEqual(sorted(g["confirmed"]), want)
        for s in g["tail"]:
            self.assertLess(self.b["agents"][s]["active"], eb.TAIL_MAX)
        actives = [self.b["agents"][s]["active"] for s in g["confirmed"]]
        self.assertEqual(actives, sorted(actives, reverse=True))

    def test_bluf_numbers_match_the_snapshot(self):
        f = self.b["bluf"]
        self.assertEqual(f["c2"], self.snap["totals"]["ips_with_c2"])
        self.assertEqual(f["latam"], self.snap["latam"]["total"])
        self.assertEqual(f["pairs"], sum(a["active"] for a in self.snap["agents"]))
        lead = next(a for a in self.snap["agents"] if a["slug"] == f["lead"])
        self.assertAlmostEqual(f["lead_share"], round(100 * lead["active"] / self.snap["totals"]["active_ips"], 1))

    def test_top_judgment_is_the_highest_probability(self):
        for slug, a in self.b["agents"].items():
            if not a["kj"] or not a["kj"]["probability"]:
                continue
            d = json.loads((ROOT / "data" / "tool-dossiers" / f"{slug}.json").read_text(encoding="utf-8"))
            best = max(eb.probability(j["probability"])["index"] for j in d["judgments"] if eb.probability(j["probability"]))
            got = eb.probability(a["kj"]["probability"]["label"])["index"]
            self.assertEqual(got, best, slug)


if __name__ == "__main__":
    unittest.main()
