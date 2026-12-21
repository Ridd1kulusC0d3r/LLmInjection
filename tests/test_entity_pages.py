"""Entity pages: model (timeline, sources with Admiralty, relationships) and the rendered static page."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import build_entity_pages as bep  # noqa: E402

GRAPH = {"nodes": [
    {"id": "ACTOR-X", "type": "actor", "label": "Actor X", "data": {"confidence": "moderate", "evidence_status": "observed", "summary": "S",
                                                                   "source_ids": ["SRC-A"]}},
    {"id": "CAMPAIGN-Y", "type": "campaign", "label": "Campaign Y", "data": {"reported": "2026-10-01"}},
    {"id": "CAMPAIGN-Z", "type": "campaign", "label": "Campaign Z", "data": {"reported": "2026-11-02"}},
    {"id": "SRC-A", "type": "source", "label": "Advisory A", "data": {"publisher": "P", "url": "https://example.org/a", "reliability": "B", "credibility": 2}},
    {"id": "SRC-B", "type": "source", "label": "Advisory B", "data": {"publisher": "Q", "url": "", "reliability": "A", "credibility": 1}},
], "edges": [
    {"source": "ACTOR-X", "target": "CAMPAIGN-Y", "relationship": "conducts", "confidence": "moderate", "evidence_sources": ["SRC-B"]},
    {"source": "ACTOR-X", "target": "CAMPAIGN-Z", "relationship": "conducts", "confidence": "low"},
    {"source": "CAMPAIGN-Y", "target": "SRC-A", "relationship": "sourced-by"},
]}


class EntityModelTest(unittest.TestCase):
    def setUp(self):
        nodes = {n["id"]: n for n in GRAPH["nodes"]}
        self.m = bep.model(nodes["ACTOR-X"], nodes, GRAPH["edges"], [{"t": "R", "h": "relatorios/r.html", "k": "report"}])

    def test_timeline_is_newest_first(self):
        self.assertEqual([r["id"] for r in self.m["timeline"]], ["CAMPAIGN-Z", "CAMPAIGN-Y"])

    def test_sources_carry_admiralty_and_are_deduplicated(self):
        self.assertEqual([(s["id"], s["admiralty"]) for s in self.m["sources"]], [("SRC-B", "A1"), ("SRC-A", "B2")])

    def test_page_has_og_tags_and_both_languages(self):
        for lang in ("pt", "en"):
            h = bep.render(self.m, lang)
            self.assertIn('property="og:title"', h)
            self.assertIn("ACTOR-X", h)
            self.assertIn("Admiralty A1", h)
            self.assertIn('hreflang="', h)

    def test_build_writes_pages_and_xref(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "graph.json").write_text(json.dumps(GRAPH), encoding="utf-8")
            urls = bep.build(out, [])
            self.assertEqual(len(urls), 8)  # 3 entities x 2 languages + 2 index pages
            self.assertEqual(bep.check(out), [])
            self.assertTrue((out / "entity-xref.json").exists())


if __name__ == "__main__":
    unittest.main()
