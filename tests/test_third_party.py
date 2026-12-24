"""The labs and third-party repositories page is built from the records and stays current."""

import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_third_party", ROOT / "scripts" / "build_third_party.py")
tp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tp)


class ThirdParty(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = tp.collect()
        cls.eco = json.loads((ROOT / "data" / "ecosystem.json").read_text(encoding="utf-8"))

    def test_generated_files_are_current(self):
        for path, text in tp.outputs().items():
            self.assertEqual(path.read_text(encoding="utf-8"), text, f"{path.name} is stale: run python3 scripts/build_third_party.py")

    def test_every_lab_and_flagged_agent_is_listed(self):
        refs = {r["ref"] for r in self.data["labs"] + self.data["agents"]}
        for x in self.eco:
            if x["section"] == "lab" or x.get("agentic_offensive"):
                self.assertIn(x["id"], refs)

    def test_flagged_agents_are_verified_and_have_no_dossier(self):
        dossier_repos = {r["url"].lower() for r in self.data["agents"] if r["dossier"] and r["url"]}
        for x in self.eco:
            if x.get("agentic_offensive"):
                v = x.get("verification") or {}
                self.assertTrue(v.get("reachable") and v.get("license") and v.get("last_commit"), x["id"])
                self.assertNotIn(x["url"].lower(), dossier_repos, f"{x['id']} duplicates a dossier; list it as a fork in the dossier instead")

    def test_counts_match_rows(self):
        c = self.data["counts"]
        self.assertEqual(c["labs"], len(self.data["labs"]))
        self.assertEqual(c["agents"], len(self.data["agents"]))
        self.assertEqual(c["evals"], len(self.data["evals"]))
        self.assertEqual(c["agents_with_dossier"], len(list((ROOT / "data" / "tool-dossiers").glob("*.json"))))

    def test_agents_are_ordered_by_tier(self):
        tiers = [tp.TIER_ORDER.get(r["tier"], 9) for r in self.data["agents"]]
        self.assertEqual(tiers, sorted(tiers))


if __name__ == "__main__":
    unittest.main()
