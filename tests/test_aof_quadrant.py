"""The AOF quadrant is built from the records, stays current and keeps its axes honest."""

import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_aof_quadrant", ROOT / "scripts" / "build_aof_quadrant.py")
q = importlib.util.module_from_spec(spec)
spec.loader.exec_module(q)


class AofQuadrant(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = q.collect()
        cls.exp = json.loads((ROOT / "data" / "exposure" / "offensive-agency.json").read_text(encoding="utf-8"))

    def test_generated_files_are_current(self):
        for path, text in q.outputs().items():
            self.assertEqual(path.read_text(encoding="utf-8"), text, f"{path.name} is stale: run python3 scripts/build_aof_quadrant.py")

    def test_top_twenty_sorted_by_reporting(self):
        rows = self.data["rows"]
        self.assertEqual(len(rows), q.TOP)
        self.assertEqual([r["domains"] for r in rows], sorted((r["domains"] for r in rows), reverse=True))

    def test_hosts_match_the_tracker(self):
        confirmed = {a["tool_id"]: a["confirmed"] for a in self.exp["agents"] if a.get("tool_id")}
        clusters = {c["slug"]: c["hosts"] for c in self.exp["clusters"]}
        for r in self.data["rows"]:
            if r["host_basis"] == "confirmed":
                self.assertEqual(r["hosts"], confirmed[r["tool_id"]], r["name"])
            else:
                self.assertIn(r["hosts"], clusters.values(), r["name"])

    def test_no_code_hosting_or_tracker_counts_as_reporting(self):
        for r in self.data["rows"]:
            for d in r["domain_list"]:
                self.assertFalse(any(d == x or d.endswith("." + x) for x in q.NOT_REPORTING), (r["name"], d))

    def test_quadrants_follow_the_medians(self):
        m = self.data["meta"]
        for r in self.data["rows"]:
            right, up = r["domains"] >= m["median_domains"], r["hosts"] >= m["median_hosts"]
            self.assertEqual(r["quadrant"], {(True, True): "both", (False, True): "exposed", (True, False): "reported", (False, False): "neither"}[(right, up)])

    def test_validation_tools_exist(self):
        tools = {t["id"] for t in json.loads((ROOT / "data" / "tools.json").read_text(encoding="utf-8"))}
        val = json.loads((ROOT / "data" / "aof-quadrant-validation.json").read_text(encoding="utf-8"))
        for block in ("external_chart", "openattacks"):
            for row in val[block]["rows"]:
                self.assertIn(row["tool_id"], tools)
        srcs = json.loads((ROOT / "data" / "sources.json").read_text(encoding="utf-8"))
        srcs = srcs["sources"] if isinstance(srcs, dict) else srcs
        self.assertIn(val["openattacks"]["source_id"], {s["id"] for s in srcs})

    def test_spearman(self):
        self.assertEqual(q.spearman([1, 2, 3, 4], [10, 20, 30, 40]), 1.0)
        self.assertEqual(q.spearman([1, 2, 3, 4], [4, 3, 2, 1]), -1.0)


if __name__ == "__main__":
    unittest.main()
