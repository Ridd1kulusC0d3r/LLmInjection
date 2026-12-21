"""Detection coverage matrix and timeline swimlanes: the derivation, and parity with the views they sit beside.

The owner's rule for these refactors is that no information is lost: every detection must still be reachable from the
coverage grid (a cell or the unmapped list) and every chronology item from the swimlanes, in both groupings.
"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_case_coverage  # noqa: E402
import build_detection_matrix as bdm  # noqa: E402
import build_graph  # noqa: E402


def det(i, level, tele, cat="network"):
    return {"id": i, "name": i, "category": cat, "severity": "low", "maturity_level": level, "telemetry": tele}


class MatrixDerivation(unittest.TestCase):
    def setUp(self):
        self.techs = [{"id": "T1", "name": "One"}, {"id": "T2", "name": "Two"}, {"id": "T3", "name": "Three"}, {"id": "T4", "name": "Four"}]
        self.dets = [det("D1", "N0", ["dns"]), det("D2", "N2", ["proxy", "mcp tool call"]), det("D3", "N1", ["mcp"], "agent"),
                     det("D4", "N0", ["nothing-known"], "misc"), det("D5", "N3", ["sysmon"], "endpoint")]
        self.rels = [
            {"source": "D1", "relationship": "detects", "target": "T1"},
            {"source": "D2", "relationship": "detects", "target": "T2"},
            {"source": "D3", "relationship": "detects", "target": "T2"},
            {"source": "D3", "relationship": "detects", "target": "T3"},
            {"source": "D4", "relationship": "detects", "target": "T3"},
            {"source": "C1", "relationship": "uses", "target": "T1"},
            {"source": "I1", "relationship": "demonstrates", "target": "T2"},
            {"source": "I1", "relationship": "demonstrates", "target": "T3"},
        ]
        self.m = bdm.build(self.dets, self.techs, self.rels, {"C1", "I1"})
        self.rows = {r["id"]: r for r in self.m["rows"]}

    def test_cells_hold_the_best_level_per_log_source(self):
        t2 = self.rows["T2"]["cells"]
        self.assertEqual(t2["network"], {"best": "N2", "detections": ["D2"]})
        self.assertEqual(t2["agent"], {"best": "N2", "detections": ["D2", "D3"]})
        self.assertEqual(self.rows["T3"]["cells"]["other"], {"best": "N0", "detections": ["D4"]})
        self.assertEqual(self.rows["T2"]["best"], "N2")
        self.assertIsNone(self.rows["T4"]["best"])

    def test_gap_is_event_linked_without_n2(self):
        self.assertTrue(self.rows["T1"]["gap"])       # campaign-linked, only N0
        self.assertFalse(self.rows["T2"]["gap"])      # incident-linked, has N2
        self.assertTrue(self.rows["T3"]["gap"])       # incident-linked, best N1
        self.assertFalse(self.rows["T4"]["gap"])      # no campaign or incident: not a gap however empty
        self.assertEqual(self.m["summary"]["gaps"], 2)

    def test_counts_per_column_and_unmapped(self):
        cols = {c["key"]: c for c in self.m["columns"]}
        self.assertEqual(cols["agent"]["techniques"], 2)
        self.assertEqual(cols["agent"]["detections"], 2)
        self.assertEqual(cols["agent"]["strong"], 1)
        self.assertEqual(cols["process"]["detections"], 1)   # D5 detects no technique but still reads processes
        self.assertEqual(cols["process"]["techniques"], 0)
        self.assertEqual(self.m["unmapped"], ["D5"])
        self.assertEqual(self.m["levels"]["N3"], 1)

    def test_log_sources_track_the_maturity_document(self):
        self.assertEqual([k for k, _, _ in bdm.log_sources()], bdm.SOURCE_KEYS)


class RealDataParity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.matrix = bdm.from_data()
        cls.dets = json.loads((ROOT / "data" / "detections.json").read_text(encoding="utf-8"))

    def test_every_detection_is_in_a_cell_or_unmapped(self):
        reach = {i for r in self.matrix["rows"] for c in r["cells"].values() for i in c["detections"]} | set(self.matrix["unmapped"])
        self.assertEqual(reach, {d["id"] for d in self.dets})
        self.assertEqual(set(self.matrix["detections"]), {d["id"] for d in self.dets})

    def test_matrix_gaps_follow_maturity_level(self):
        strong = {d["id"] for d in self.dets if d["maturity_level"] in ("N2", "N3", "N4")}
        for r in self.matrix["rows"]:
            self.assertEqual(r["gap"], r["events"] > 0 and not set(r["detections"]) & strong, r["id"])

    @unittest.skipUnless(shutil.which("node"), "node is needed to render the site modules")
    def test_rendered_views_reach_every_record(self):
        g = build_graph.graph()
        cases = build_case_coverage.build()
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "in.json"
            src.write_text(json.dumps({"graph": g, "matrix": self.matrix, "cases": cases}), encoding="utf-8")
            res = subprocess.run(["node", str(ROOT / "tests" / "parity_harness.js"), str(src)], capture_output=True, text=True, check=True)
        out = json.loads(res.stdout)
        items = {n["id"] for n in g["nodes"] if n["type"] in ("campaign", "incident", "vulnerability")}
        for by in ("actor", "case"):
            seen = set(out["lanes"][by]["cards"]) & items
            self.assertEqual(sorted(items - seen), [], f"timeline items missing from the {by} lanes")
            self.assertGreater(out["lanes"][by]["cells"], 0)
        self.assertEqual(set(out["matrix"]), {d["id"] for d in self.dets})
        self.assertTrue(out["listHidden"])  # the grid is the default view; the list is a toggle, not removed


class ListViewsStay(unittest.TestCase):
    def test_list_views_and_their_controls_are_still_there(self):
        app = (ROOT / "site" / "app.js").read_text(encoding="utf-8")
        spaces = (ROOT / "site" / "spaces.js").read_text(encoding="utf-8")
        self.assertIn('state.tlLimit=lim+100', app)                     # timeline list keeps its "more" pagination
        self.assertIn('renderTimelineLanes(items)', app)                # and the lanes see the same filtered items
        self.assertIn('rows=state.graph.nodes.filter(n=>n.type==="detection")', spaces)  # full detection table
        self.assertIn('renderDetMatrix', app)


if __name__ == "__main__":
    unittest.main()
