"""The Explorer graph loses nothing: built from data/, the boot file (graph-site.json) plus the lazy detail
(graph-detail.json), unpacked the way site/app.js does, give back every node, every edge and every field of the full
graph (the same graph build_graph.py writes to graph.json). Every node type has a place in the graph page: a layer in
site/graph.js and a type toggle (TYPE_ORDER in site/app.js)."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tests"))
import build_graph  # noqa: E402
import build_site  # noqa: E402
from test_site_graph import merge, strip_null, unpack  # noqa: E402


class GraphParity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.full = json.loads(json.dumps(build_graph.graph()))
        boot, det = build_site.site_graph(cls.full)
        cls.boot = json.loads(json.dumps(boot))
        cls.det = json.loads(json.dumps(det))
        cls.out = merge(unpack(json.loads(json.dumps(boot))), cls.det)

    def test_every_node_id_survives(self):
        missing = sorted({n["id"] for n in self.full["nodes"]} - {n["id"] for n in self.out["nodes"]})
        self.assertEqual(missing, [], "nodes dropped from the Explorer graph")
        self.assertEqual(len(self.out["nodes"]), len(self.full["nodes"]))

    def test_every_edge_survives(self):
        key = lambda e: (e["id"], e["source"], e["target"], e["relationship"])  # noqa: E731
        missing = sorted({key(e) for e in self.full["edges"]} - {key(e) for e in self.out["edges"]})
        self.assertEqual(missing, [], "edges dropped from the Explorer graph")
        self.assertEqual(self.out["edges"], self.full["edges"])  # same order, ids, confidence, evidence and sources

    def test_every_field_survives(self):
        self.assertEqual(strip_null(self.out["nodes"]), self.full["nodes"])

    def test_edges_carry_evidence_status_from_relationships(self):
        rels = {r["id"]: r for r in json.loads((ROOT / "data" / "relationships.json").read_text(encoding="utf-8"))}
        by = {e["id"]: e for e in self.out["edges"]}
        for rid, r in rels.items():
            self.assertEqual(by[rid].get("evidence_status"), r.get("evidence_status"), rid)

    def test_every_type_has_a_layer_and_a_toggle(self):
        types = {n["type"] for n in self.full["nodes"]}
        graph_js = (ROOT / "site" / "graph.js").read_text(encoding="utf-8")
        app_js = (ROOT / "site" / "app.js").read_text(encoding="utf-8")
        rank = set(re.findall(r'"?([\w-]+)"?:\d', re.search(r"const GR_RANK=\{([^}]*)\}", graph_js).group(1)))
        order = set(re.findall(r'"([\w-]+)"', re.search(r"const TYPE_ORDER=\[([^\]]*)\]", app_js).group(1)))
        self.assertEqual(sorted(types - rank), [], "type with no layer in the graph")
        self.assertEqual(sorted(types - order), [], "type with no toggle in the graph")

    def test_boot_file_is_the_light_part(self):
        boot = len(json.dumps(self.boot, ensure_ascii=False, separators=(",", ":")).encode())
        full = len(json.dumps(self.full, ensure_ascii=False, separators=(",", ":")).encode())
        self.assertLess(boot, full * 0.4)


if __name__ == "__main__":
    unittest.main()
