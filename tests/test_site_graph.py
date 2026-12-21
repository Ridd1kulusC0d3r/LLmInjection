"""graph-site.json packing: unpacking it the way site/app.js does gives back graph.json's nodes and edges."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_site  # noqa: E402


def unpack(g):
    """Python mirror of unpackGraph in site/app.js."""
    for n in g["nodes"]:
        d = n["data"]
        for k, v in (("id", n["id"]), ("type", n["type"]), ("name", n["label"])):
            if k not in d:
                d[k] = v
    cols = g.pop("edge_cols")
    g["edges"] = [{k: v for k, v in zip(cols, r, strict=True) if v is not None} for r in g["edges"]]
    return g


class SiteGraph(unittest.TestCase):
    def test_round_trip(self):
        graph = {
            "meta": {"node_count": 2},
            "nodes": [
                {"id": "A", "type": "actor", "label": "A", "data": {"id": "A", "type": "actor", "name": "A", "x": 1}},
                {"id": "B", "type": "tool", "label": "B", "data": {"summary": "s"}},
            ],
            "edges": [
                {"id": "REL-1", "source": "A", "target": "B", "relationship": "uses", "confidence": "low", "evidence_sources": ["S"]},
                {"id": "REL-2", "source": "B", "target": "A", "relationship": "related-to", "note": "n"},
            ],
        }
        packed = build_site.site_graph(graph)
        self.assertTrue(packed["packed"])
        self.assertEqual(packed["edge_cols"][:3], ["id", "source", "target"])
        self.assertTrue(all(isinstance(r, list) for r in packed["edges"]))
        out = unpack(packed)
        self.assertEqual(out["edges"], graph["edges"])
        self.assertEqual(out["nodes"][0]["data"], graph["nodes"][0]["data"])
        self.assertEqual(out["nodes"][1]["data"], {"summary": "s", "id": None, "type": None, "name": None})


if __name__ == "__main__":
    unittest.main()
