"""graph-site.json packing: unpacking it the way site/app.js does (unpackGraph, then mergeDetail with graph-detail.json)
gives back graph.json's nodes and edges exactly, including the sourced-by edges the browser rebuilds from source_ids."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_site  # noqa: E402


def unpack(g):
    """Python mirror of unpackGraph in site/app.js."""
    k = g["dkeys"]
    nodes = []
    for nid, ti, label, d in g["nodes"]:
        data = {k[int(c, 36)]: v for c, v in d.items()}
        for f, v in (("id", nid), ("type", g["types"][ti]), ("name", label)):
            if f not in data:
                data[f] = v
        nodes.append({"id": nid, "type": g["types"][ti], "label": label, "data": data})
    edges = []
    for eid, s, t, r, c, e, srcs in g["edges"]:
        x = {"id": eid, "source": s, "target": t, "relationship": g["rels"][r], "confidence": g["confs"][c]}
        if e is not None:
            x["evidence_status"] = g["evs"][e]
        x["evidence_sources"] = srcs
        edges.append(x)
    seen = {(e["source"], e["target"], e["relationship"]) for e in edges}
    n_edges = len(edges)
    for n in nodes:
        for sid in n["data"].get("source_ids") or []:
            key = (n["id"], sid, "sourced-by")
            if key in seen:
                continue
            n_edges += 1
            edges.append({"id": f"AUTO-SRC-{n_edges:04d}", "source": n["id"], "target": sid, "relationship": "sourced-by",
                          "confidence": n["data"].get("confidence", "high"), "evidence_sources": [sid]})
            seen.add(key)
    return {"nodes": nodes, "edges": edges, "dkeys": k}


def merge(g, det):
    """Python mirror of mergeDetail in site/app.js; null markers (absent id/type/name) are dropped at the end."""
    by = {n["id"]: n for n in g["nodes"]}
    for nid, d in det["detail"].items():
        by[nid]["data"].update({g["dkeys"][int(c, 36)]: v for c, v in d.items()})
    return g


def strip_null(nodes):
    """id, type and name come back as null when the source record lacks them (the page then knows they are absent)."""
    return [{**n, "data": {k: v for k, v in n["data"].items() if v is not None or k not in ("id", "type", "name")}} for n in nodes]


class SiteGraph(unittest.TestCase):
    def sample(self):
        return {
            "meta": {"node_count": 3},
            "nodes": [
                {"id": "A", "type": "actor", "label": "A", "data": {"id": "A", "type": "actor", "name": "A", "summary": "kept", "confidence": "high"}},
                {"id": "B", "type": "tool", "label": "B", "data": {"summary": "s", "source_ids": ["S"]}},
                {"id": "S", "type": "source", "label": "S", "data": {"id": "S", "type": "source", "name": "S", "url": "u", "grade": "A"}},
            ],
            "edges": [
                {"id": "REL-1", "source": "A", "target": "B", "relationship": "uses", "confidence": "low", "evidence_status": "observed",
                 "evidence_sources": ["S"]},
                {"id": "REL-2", "source": "B", "target": "A", "relationship": "related-to", "confidence": "moderate", "evidence_sources": []},
                {"id": "AUTO-SRC-0003", "source": "B", "target": "S", "relationship": "sourced-by", "confidence": "high", "evidence_sources": ["S"]},
            ],
        }

    def test_round_trip(self):
        graph = self.sample()
        boot, det = build_site.site_graph(graph)
        self.assertEqual(boot["packed"], 2)
        self.assertEqual(len(boot["edges"]), 2)  # the sourced-by edge is rebuilt, not shipped
        self.assertNotIn("summary", json.dumps(boot["nodes"][1]))
        out = merge(unpack(json.loads(json.dumps(boot))), json.loads(json.dumps(det)))
        self.assertEqual(out["edges"], graph["edges"])
        self.assertEqual(strip_null(out["nodes"]), graph["nodes"])
        self.assertEqual(out["nodes"][0]["data"]["summary"], "kept")  # actor summaries stay in the boot file

    def test_real_graph_round_trip(self):
        g = ROOT / "dist" / "graph.json"
        if not g.exists():
            self.skipTest("dist/graph.json not built")
        graph = json.loads(g.read_text(encoding="utf-8"))
        boot, det = build_site.site_graph(graph)
        out = merge(unpack(json.loads(json.dumps(boot))), json.loads(json.dumps(det)))
        self.assertEqual(out["edges"], graph["edges"])
        self.assertEqual(strip_null(out["nodes"]), graph["nodes"])


if __name__ == "__main__":
    unittest.main()
