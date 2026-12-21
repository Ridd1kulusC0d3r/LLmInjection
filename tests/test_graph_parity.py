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

    def test_layers_follow_the_defender_reading(self):
        """QA C-06: tools in Capacidade and vulnerabilities in Fraqueza, never under Como (TTP) or Evidência; the layers
        read Quem → Evidência → Capacidade → Fraqueza → Como → Detectar → Mitigar."""
        graph_js = (ROOT / "site" / "graph.js").read_text(encoding="utf-8")
        rank = {k: int(v) for k, v in re.findall(r'"?([\w-]+)"?:(\d+)', re.search(r"const GR_RANK=\{([^}]*)\}", graph_js).group(1))}
        cols = re.findall(r'"(gr\.col\.[\w-]+)"', re.search(r"const GR_COL=\[([^\]]*)\]", graph_js).group(1))
        col = {ty: cols[r] for ty, r in rank.items()}
        self.assertEqual(col["tool"], "gr.col.capability")
        self.assertEqual(col["vulnerability"], "gr.col.weakness")
        self.assertEqual(col["technique"], "gr.col.how")
        self.assertEqual(col["campaign"], col["incident"])
        self.assertEqual(col["campaign"], "gr.col.evidence")
        order = ["actor", "campaign", "tool", "vulnerability", "technique", "detection", "control"]
        self.assertEqual([rank[t] for t in order], sorted(rank[t] for t in order))
        self.assertEqual(len({rank[t] for t in order}), len(order))
        for code in ("en", "pt", "es", "ru", "zh"):
            d = json.loads((ROOT / "site" / "i18n" / f"{code}.json").read_text(encoding="utf-8"))
            for k in cols:
                self.assertIn(k, d, f"{code} lacks {k}")

    def test_best_source_ranks_primary_before_catalogs(self):
        """QA C-07: aggregators and catalogs (MITRE ATLAS, vulnerability databases) rank after primary reports. The
        graph reads each source's role from data/sources.json, so the role must reach the boot file."""
        graph_js = (ROOT / "site" / "graph.js").read_text(encoding="utf-8")
        catalog = set(re.findall(r'"([\w-]+)"', re.search(r"const GR_SRC_CATALOG=new Set\(\[([^\]]*)\]", graph_js).group(1)))
        secondary = set(re.findall(r'"([\w-]+)"', re.search(r"const GR_SRC_SECONDARY=new Set\(\[([^\]]*)\]", graph_js).group(1)))
        self.assertTrue({"aggregator", "canonical-framework", "vulnerability-database", "package-registry"} <= catalog)
        self.assertIn("journalism", secondary)
        self.assertFalse(catalog & secondary)
        roles = {s.get("role") for s in json.loads((ROOT / "data" / "sources.json").read_text(encoding="utf-8"))}
        for primary in ("threat-report", "threat-research", "security-advisory", "incident-disclosure"):
            self.assertIn(primary, roles)
            self.assertNotIn(primary, catalog | secondary)
        atlas = next(n for n in self.boot["nodes"] if n[0] == "SRC-MITRE-ATLAS")
        self.assertIn("canonical-framework", atlas[3].values(), "source role left out of graph-site.json")

    def test_boot_file_is_the_light_part(self):
        boot = len(json.dumps(self.boot, ensure_ascii=False, separators=(",", ":")).encode())
        full = len(json.dumps(self.full, ensure_ascii=False, separators=(",", ":")).encode())
        self.assertLess(boot, full * 0.4)


if __name__ == "__main__":
    unittest.main()
