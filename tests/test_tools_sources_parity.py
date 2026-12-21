"""Parity for the two reorganised pages: nothing the old Offensive tools and Sources pages showed may be lost.

Offensive tools (site/tools-page.js): every dossier is still listed, in exactly one tier/evidence section, with every
field the old card showed (name, tier, malicious-use evidence, BLUF, active IPs, as-of date, deep link) plus the new ones;
tools without a dossier are listed too, and the per-dossier deep link still resolves.
Sources (site/sources-panel.js + renderSources in site/app.js): every source in data/sources.json is still a graph node
the paged list shows, the list keeps every field and facet, and every panel cell or bar filters to exactly the sources
it counts."""

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
sys.path.insert(0, str(ROOT / "scripts"))

import build_exposure_brief  # noqa: E402
import build_graph  # noqa: E402
import build_source_panel  # noqa: E402
import build_tool_dossiers  # noqa: E402

OLD_CARD_FIELDS = ["slug", "name", "tier", "malicious_use_evidence", "bluf_pt", "bluf_en", "active", "as_of", "page"]
NEW_CARD_FIELDS = ["kind", "evidence", "confidence", "exposure_slug", "kj_first", "classification", "dual_use"]


def _load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


class ToolsPageParity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        out = Path(cls.tmp.name)
        cls.pages = build_tool_dossiers.build(out)
        cls.idx = json.loads((out / "dossiers-index.json").read_text(encoding="utf-8"))
        cls.out = out
        cls.js = (SITE / "tools-page.js").read_text(encoding="utf-8")
        cls.brief = build_exposure_brief.build()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_every_dossier_and_every_tool_is_listed(self):
        slugs = sorted(p.stem for p in (ROOT / "data" / "tool-dossiers").glob("*.json"))
        self.assertEqual(sorted(x["slug"] for x in self.idx["index"]), slugs)
        tools = {t["id"] for t in _load("data/tools.json")}
        listed = {x["tool_id"] for x in self.idx["index"]} | set(self.idx["no_dossier"])
        self.assertEqual(listed, tools, "a tool in data/tools.json is neither a dossier card nor in the no-dossier list")
        self.assertIn("I.no_dossier", self.js)

    def test_every_card_keeps_the_old_fields_and_has_the_new_ones(self):
        for x in self.idx["index"]:
            for k in OLD_CARD_FIELDS + NEW_CARD_FIELDS:
                self.assertIn(k, x, f"{x['slug']} lacks {k}")
            self.assertTrue(x["bluf_pt"].strip(), x["slug"])
        # the page reads each of them
        for needle in ("x.name", "x.tier", "malicious_use_evidence", "blufOf(x)", "x.as_of", "dosHref(x.slug)", "x.page",
                       "x.kind", "x.confidence", "x.classification", "x.dual_use", "x.kj_first", "a.active", "d28"):
            self.assertIn(needle, self.js, needle)

    def test_every_card_lands_in_exactly_one_section_in_weight_order(self):
        tiers = re.search(r'TP_TIERS=\[([^\]]*)\]', self.js).group(1)
        evs = re.search(r'TP_EV=\[([^\]]*)\]', self.js).group(1)
        self.assertEqual(re.findall(r'"(\w)"', tiers), ["A", "B", "C"])
        self.assertEqual(re.findall(r'"([\w-]+)"', evs), ["confirmed", "single-source", "not-found"])
        for x in self.idx["index"]:
            self.assertIn(x["tier"], {"A", "B", "C"}, x["slug"])
            self.assertIn(x["evidence"], {"confirmed", "single-source", "not-found"}, x["slug"])
        self.assertIn("rest", self.js)  # a value outside the known sets still shows, at the end

    def test_exposure_link_and_counts_match_the_old_card(self):
        agents = self.brief["agents"]
        for x in self.idx["index"]:
            if x["active"] is None:
                continue
            a = agents.get(x["exposure_slug"] or x["slug"])
            self.assertIsNotNone(a, f"{x['slug']}: exposure data the old card showed is gone")
            self.assertEqual(a["active"], x["active"], x["slug"])
            self.assertIn("d28", a)
            self.assertIn("s28", a)
        self.assertIn("tp.noexp", self.js)

    def test_deep_links_still_resolve(self):
        explore = (SITE / "explore.js").read_text(encoding="utf-8")
        self.assertIn('p.get("dossier")', explore)
        self.assertIn("async function renderDossier(slug)", explore)
        self.assertIn("renderToolsPage(box)", explore)
        for x in self.idx["index"]:
            self.assertTrue((self.out / "dossiers" / f"{x['slug']}.json").is_file(), x["slug"])
            self.assertTrue((self.out / x["page"]).is_file(), x["page"])

    def test_table_view_has_every_card_field(self):
        table = self.js[self.js.index("function tpTable"):self.js.index("const tpSort")]
        for needle in ("x.name", "x.tier", "tpKind(x.kind)", "x.classification", "tpEvBadge(x)", "tpConf(x.confidence)", "x.kj_first",
                       "x.dual_use", "e.a.active", "e.a.d28", "x.as_of", "blufOf(x)", "x.page"):
            self.assertIn(needle, table, needle)

    def test_lazy_hooks(self):
        app = (SITE / "app.js").read_text(encoding="utf-8")
        self.assertIn('js_tools:["tools-page.js"', app)
        self.assertRegex(app, r'dossiers:\[[^\]]*"js_tools"')
        self.assertNotIn("tools-page.js", (SITE / "index.html").read_text(encoding="utf-8"), "the module must load lazily")


class SourcesPageParity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = _load("data/sources.json")
        cls.panel = build_source_panel.build()
        cls.rows = [dict(zip(cls.panel["cols"], r, strict=True)) for r in cls.panel["rows"]]
        cls.app = (SITE / "app.js").read_text(encoding="utf-8")
        cls.js = (SITE / "sources-panel.js").read_text(encoding="utf-8")

    def test_panel_checks_pass(self):
        self.assertEqual(build_source_panel.check(self.panel), [])

    def test_every_source_is_a_graph_node_the_list_shows(self):
        g = build_graph.graph()
        nodes = {n["id"] for n in g["nodes"] if n["type"] == "source"}
        self.assertEqual(nodes, {s["id"] for s in self.sources})
        self.assertEqual({r["id"] for r in self.rows}, nodes)

    def test_list_keeps_every_field_facet_and_the_pager(self):
        body = self.app[self.app.index("function renderSources"):self.app.index("/* what's new")]
        for needle in ("n.label", "n.data.publisher", "n.data.role", "n.data.published", "n.data.reliability", "n.data.credibility",
                       "n.data.url", "n.data.grade", 'data-id="${esc(n.id)}"', 'facet("rel"', 'facet("grade"', 'pager(rows.length,page,"sp")'):
            self.assertIn(needle, body, needle)
        # the panel only narrows the list when a panel filter is on
        self.assertIn("(!sel||sel.has(n.id))", body)

    def test_every_cell_and_bar_filters_to_exactly_what_it_counts(self):
        P, rows = self.panel, self.rows
        for cell, n in P["grid"].items():
            self.assertEqual(n, sum(1 for r in rows if f"{r['rel']}{r['cred']}" == cell), cell)
        for k, n in P["ages"].items():
            self.assertEqual(n, sum(1 for r in rows if r["age"] == k), k)
        for k, n in P["families"].items():
            self.assertEqual(n, sum(1 for r in rows if r["family"] == k), k)
        self.assertEqual(P["alta"]["sources"], sum(1 for r in rows if r["alta"]))
        self.assertEqual(P["feed"], sum(1 for r in rows if r["feed"]))
        self.assertEqual(P["concentration"]["sources_sole"], sum(1 for r in rows if r["sole"]))
        self.assertEqual(P["concentration"]["uncited"], sum(1 for r in rows if not r["cites"]))
        # each filter kind the panel emits has a predicate in the page
        emitted = set(re.findall(r'sf:"(\w+):', self.js)) | set(re.findall(r'sqBtn\("(\w+):', self.js))
        preds = set(re.findall(r"(\w+):\(?v?\)?=>r=>", self.js))
        self.assertTrue(emitted, "no filters found")
        self.assertEqual(sorted(emitted - preds), [], "a panel filter has no predicate")

    def test_lazy_hooks(self):
        self.assertIn('js_src:["sources-panel.js"', self.app)
        self.assertIn('srcpanel:["sources-panel.json"', self.app)
        html = (SITE / "index.html").read_text(encoding="utf-8")
        self.assertIn('<div id="srcPanel"></div>', html)
        self.assertNotIn("sources-panel.js", html)


if __name__ == "__main__":
    unittest.main()
