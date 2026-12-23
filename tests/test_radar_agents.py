"""Collector, CTI evaluator and explainer (scripts/radar_pipeline.py) on synthetic radar leads and the real data/."""

import datetime as dt
import html
import json
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import agent_collector as collector  # noqa: E402
import agent_cti_evaluator as evaluator  # noqa: E402
import agent_explainer as explainer  # noqa: E402
import radar_pipeline as rp  # noqa: E402

NOW = dt.datetime(2026, 12, 23, 12, 0, tzinfo=dt.UTC)
CTX = rp.Context()


def src(feed_id, grade="A", url="https://example.org/x"):
    return {"feed_id": feed_id, "name": feed_id, "grade": grade, "url": url}


def lead(n, title, *, sources=None, summary="", tags=("prompt-injection",), ids=(), score=70, cat="vendor-threat-intel",
         published="2026-12-20T10:00:00Z", url=None, links=(), terms=("prompt injection",)):
    url = url or f"https://research.example/{n}"
    return {"id": f"RDR-TEST{n:010d}", "title": title, "url": url, "canonical_url": url, "published": published,
            "first_seen": "2026-12-22T09:00:00Z", "last_seen": "2026-12-22T09:00:00Z", "source_grade": min(s["grade"] for s in (sources or [src("RADAR-MS-SECURITY")])),
            "feed_category": cat, "sources": sources or [src("RADAR-MS-SECURITY", url=url)], "summary": summary, "matched_terms": list(terms),
            "identifiers": list(ids), "tags": list(tags), "status": "lead", "score": score, **({"links": list(links)} if links else {})}


def case_of(item):
    return collector.collect({"items": [item]}, CTX, {}, now_iso="2026-12-23T12:00:00Z", min_score=0)[0]


def evaluate(item):
    c = case_of(item)
    return c, evaluator.evaluate(c, CTX, now=NOW)


class Collector(unittest.TestCase):
    def test_two_feeds_of_one_publisher_are_one_publisher(self):
        it = lead(1, "Indirect prompt injection in agents", cat="paper",
                  sources=[src("RADAR-ARXIV-CSCR-RSS", "B"), src("RADAR-ARXIV-API", "B")])
        c = case_of(it)
        self.assertEqual(c["publishers"], ["arXiv"])
        self.assertEqual(c["kind"], "paper")

    def test_score_floor_limit_and_kind_quota(self):
        items = [lead(i, f"CVE-2026-{1000 + i}: MCP server flaw allows prompt injection", ids=[f"CVE-2026-{1000 + i}"], cat="vulnerability",
                      sources=[src("RADAR-NVD")], score=80) for i in range(20)]
        items.append(lead(99, "Indirect prompt injection campaign against coding agents", score=50))
        items.append(lead(98, "Low score lead about prompt injection", score=10))
        cases = collector.collect({"items": items}, CTX, {}, now_iso="x", min_score=45, limit=40)
        kinds = [c["kind"] for c in cases]
        self.assertEqual(kinds.count("vulnerability"), collector.KIND_QUOTA["vulnerability"])
        self.assertIn("RDX-TEST0000000099", [c["case_id"] for c in cases])
        self.assertNotIn("RDX-TEST0000000098", [c["case_id"] for c in cases])

    def test_unchanged_lead_keeps_its_previous_case(self):
        it = lead(2, "Prompt injection against an AI browser")
        first = case_of(it)
        first["evaluation"] = {"verdict": "hold", "reasons": ["x"], "checks": []}
        again = collector.collect({"items": [it]}, CTX, {first["case_id"]: first}, now_iso="later", min_score=0)[0]
        self.assertIs(again, first)
        it["sources"].append(src("RADAR-THN", "C"))
        changed = collector.collect({"items": [it]}, CTX, {first["case_id"]: first}, now_iso="later", min_score=0)[0]
        self.assertNotIn("evaluation", changed)

    def test_catalog_match_carries_status_and_caveats(self):
        it = lead(3, "New tool on GitHub for prompt injection testing", url="https://github.com/Azure/PyRIT", cat="tooling",
                  sources=[src("RADAR-GITHUB-NEW-REPOS", "D", "https://github.com/Azure/PyRIT")])
        c = case_of(it)
        self.assertEqual(c["catalog_matches"][0]["id"], "FCAT-PYRIT-ENDERECO-ANTIGO-ARQUIVADO")
        self.assertEqual(c["catalog_matches"][0]["status"], "archived")


class Evaluator(unittest.TestCase):
    def test_primary_grade_a_single_publisher_is_approved_with_low_confidence(self):
        c, ev = evaluate(lead(10, "Indirect prompt injection hijacks an email agent", summary="Attackers planted hidden instructions in mail."))
        self.assertEqual(ev["verdict"], "approved", ev["reasons"])
        self.assertEqual(ev["confidence"], "low")
        self.assertEqual(ev["admiralty"]["code"], "A2")

    def test_corroborated_lead_gets_moderate_never_high(self):
        it = lead(11, "Indirect prompt injection hijacks an email agent", summary="Attackers planted hidden instructions.",
                  sources=[src("RADAR-MS-SECURITY"), src("RADAR-UNIT42"), src("RADAR-GTIG")])
        _, ev = evaluate(it)
        self.assertEqual(ev["verdict"], "approved")
        self.assertEqual(ev["confidence"], "moderate")
        self.assertEqual(ev["admiralty"]["credibility"], 1)

    def test_discovery_only_is_held(self):
        it = lead(12, "Show HN: prompt injection scanner", cat="community", sources=[src("RADAR-HN", "D")])
        _, ev = evaluate(it)
        self.assertEqual(ev["verdict"], "hold")
        self.assertIn("só fonte de descoberta", ev["reasons"])
        self.assertEqual(ev["admiralty"]["reliability"], "D")

    def test_survey_metric_is_held_as_perception(self):
        it = lead(13, "94% of respondents fear prompt injection attacks", summary="A survey of 500 CISOs about AI threats.")
        _, ev = evaluate(it)
        self.assertEqual(ev["evidence_class"], "survey")
        self.assertIn("métrica de pesquisa de opinião", ev["reasons"])

    def test_link_to_catalog_not_found_address_is_rejected(self):
        it = lead(14, "Lethal trifecta prompt injection writeup leaks keys", links=["https://github.com/0x4447/0x4447_article_lethal_trifecta"])
        _, ev = evaluate(it)
        self.assertEqual(ev["verdict"], "rejected")

    def test_ambiguous_name_without_owner_is_held(self):
        _, ev = evaluate(lead(15, "RAG-Shield blocks prompt injection in retrieval pipelines"))
        self.assertIn("nome de projeto ambíguo", ev["reasons"])

    def test_new_jailbreak_repository_is_held_as_lure(self):
        it = lead(16, "someone/free-gpt-jailbreak: uncensored jailbreak prompts", url="https://github.com/someone/free-gpt-jailbreak", cat="tooling",
                  tags=("jailbreak",), terms=("jailbreak",), sources=[src("RADAR-GITHUB-NEW-REPOS", "D", "https://github.com/someone/free-gpt-jailbreak")])
        _, ev = evaluate(it)
        self.assertIn("possível isca de malware", ev["reasons"])

    def test_future_date_is_held_not_trusted(self):
        _, ev = evaluate(lead(17, "Prompt injection defense paper", published="2027-03-01T00:00:00Z"))
        self.assertIn("data de publicação futura", ev["reasons"])

    def test_registered_source_url_is_enrichment(self):
        some = next(s for s in json.loads((ROOT / "data" / "sources.json").read_text(encoding="utf-8")) if s.get("url", "").startswith("https://"))
        _, ev = evaluate(lead(18, "Prompt injection attack on an agent", url=some["url"]))
        self.assertEqual(ev["verdict"], "hold")
        self.assertTrue(any(r.startswith("já registrado") for r in ev["reasons"]))

    def test_ai_topic_without_a_threat_is_held(self):
        it = lead(19, "Company expands access to OpenAI models", tags=("agents-mcp",), terms=("openai", "codex"), cat="model-provider",
                  sources=[src("RADAR-OPENAI-NEWS")])
        _, ev = evaluate(it)
        self.assertIn("sem ameaça explícita", ev["reasons"])

    def test_off_topic_is_rejected(self):
        _, ev = evaluate(lead(20, "Quarterly results", tags=(), terms=("AI",)))
        self.assertEqual(ev["verdict"], "rejected")


class Explainer(unittest.TestCase):
    def approved(self, **kw):
        c, ev = evaluate(lead(30, kw.pop("title", "Indirect prompt injection hijacks a coding agent"),
                              summary=kw.pop("summary", "Hidden instructions in a README made Claude Code run a command."), **kw))
        self.assertEqual(ev["verdict"], "approved", ev["reasons"])
        return c, ev

    def test_refuses_cases_that_were_not_approved(self):
        c, ev = evaluate(lead(31, "Show HN: prompt injection", cat="community", sources=[src("RADAR-HN", "D")]))
        with self.assertRaises(ValueError):
            explainer.explain(c, ev, CTX)

    def test_indirect_does_not_count_as_direct_injection(self):
        c, ev = self.approved()
        ids = [t["id"] for t in explainer.explain(c, ev, CTX)["techniques"]]
        self.assertIn("LLMI-T002", ids)
        self.assertNotIn("LLMI-T001", ids)
        self.assertIn("LLMI-T018", ids)

    def test_mcp_server_flaw_maps_to_tool_misuse(self):
        c, ev = self.approved(title="CVE-2026-1: an MCP server lets the agent read any file", summary="Path traversal in an MCP server.",
                              ids=["CVE-2026-1"], cat="vulnerability", sources=[src("RADAR-NVD")], tags=("agents-mcp", "ai-vulnerability"))
        ex = explainer.explain(c, ev, CTX)
        self.assertEqual(ex["techniques"][0]["id"], "LLMI-T008")
        self.assertTrue(all(t["relation"] == "related (automatic)" for t in ex["techniques"]))

    def test_graph_edges_point_to_nodes_and_renderers_escape(self):
        c, ev = self.approved(title='Prompt injection "<script>alert(1)</script>" in a coding agent')
        ex = explainer.explain(c, ev, CTX)
        nodes = {n["id"] for n in ex["graph"]["nodes"]}
        for e in ex["graph"]["edges"]:
            self.assertIn(e["from"], nodes)
            self.assertIn(e["to"], nodes)
        mm = explainer.mermaid(ex["graph"])
        self.assertTrue(mm.startswith("graph LR"))
        self.assertNotIn("<script>", mm)
        drawing = explainer.svg(ex["graph"])
        ET.fromstring(drawing)
        self.assertNotIn("<script>", drawing)
        self.assertIn(html.escape("<script>"), drawing)

    def test_sections_say_what_is_not_known(self):
        c, ev = self.approved()
        ex = explainer.explain(c, ev, CTX)
        titles = [s["title"] for s in ex["sections"]]
        self.assertIn("Lacunas e limites", titles)
        self.assertIn("Próximo passo do analista", titles)
        limits = next(s for s in ex["sections"] if s["title"] == "Lacunas e limites")["body"]
        self.assertTrue(any("Ninguém abriu a fonte primária" in b for b in limits))


class Pipeline(unittest.TestCase):
    def test_run_only_explains_approved_and_keeps_explained_after_window(self):
        items = [lead(40, "Indirect prompt injection hijacks a coding agent", summary="Hidden README instructions ran a command in Claude Code."),
                 lead(41, "Show HN: prompt injection", cat="community", sources=[src("RADAR-HN", "D")])]
        state = rp.run({"items": items, "meta": {"generated_at": "2026-12-22T09:00:00Z"}}, CTX, rp.empty_state(), now=NOW, min_score=0)
        self.assertEqual(rp.validate_state(state), [])
        by = {c["case_id"]: c for c in state["cases"]}
        self.assertIn("explanation", by["RDX-TEST0000000040"])
        self.assertNotIn("explanation", by["RDX-TEST0000000041"])
        later = rp.run({"items": [], "meta": {}}, CTX, state, now=NOW, min_score=0)
        self.assertEqual([c["case_id"] for c in later["cases"]], ["RDX-TEST0000000040"])
        self.assertFalse(later["cases"][0]["in_radar"])

    def test_renders_are_deterministic_and_html_escapes(self):
        items = [lead(42, "Indirect prompt injection <b>hijacks</b> a coding agent", summary="Hidden README instructions ran a command in Claude Code.")]
        state = rp.run({"items": items, "meta": {}}, CTX, rp.empty_state(), now=NOW, min_score=0)
        cat = json.loads((ROOT / "data" / "feed-catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(rp.renders(state, cat), rp.renders(json.loads(json.dumps(state)), cat))
        body = rp.html_body(state, html.escape)
        self.assertNotIn("<b>hijacks</b>", body)
        self.assertIn("Radar explicado", body)

    def test_stored_state_is_valid(self):
        path = ROOT / "data" / "radar-pipeline.json"
        self.assertEqual(rp.validate_state(json.loads(path.read_text(encoding="utf-8"))), [])


class Catalog(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cat = json.loads((ROOT / "data" / "feed-catalog.json").read_text(encoding="utf-8"))
        cls.by = {e["id"]: e for e in cls.cat["entries"]}

    def test_catalog_is_valid(self):
        self.assertEqual(rp.validate_catalog(self.cat, CTX), [])

    def test_spreadsheet_errors_stay_flagged(self):
        """The two pasted spreadsheets had wrong addresses; the catalog must keep saying so."""
        self.assertEqual(self.by["FCAT-MICROSOFT-ARTEX"]["status"], "not-found")
        self.assertEqual(self.by["FCAT-PYRIT-ENDERECO-ANTIGO-ARQUIVADO"]["use_instead"], "FCAT-PYRIT")
        self.assertEqual(self.by["FCAT-RAG-SHIELD"]["status"], "ambiguous")
        self.assertEqual(self.by["FCAT-SHIELDAGENT"]["status"], "not-found")
        self.assertIn("2503.15754", self.by["FCAT-AUTOREDTEAMER"]["url"])
        self.assertEqual(self.by["FCAT-SAFERAG"]["url"], "https://github.com/IAAR-Shanghai/SafeRAG")
        self.assertIn("aisi.gov.uk", self.by["FCAT-UK-AISI-UNSANCTIONED-AGENT-BEHAVIOUR-DUR"]["url"])

    def test_every_entry_says_when_and_how_it_was_checked(self):
        for e in self.cat["entries"]:
            v = e["verification"]
            self.assertTrue(v["date"] and v["method"] and v["result"], e["id"])
            if e["status"] in {"verified", "corrected"}:
                self.assertNotEqual(v["method"], "none", e["id"])

    def test_wire_and_scores_carry_their_caveats(self):
        self.assertIn("wire-unverified", self.by["FCAT-AI-THREAT-WATCH"]["caveats"])
        self.assertIn("proprietary-score", self.by["FCAT-OX-RADAR"]["caveats"])
        self.assertIn("lab-evaluation-not-prevalence", self.by["FCAT-AI-RISK-EXPLORER"]["caveats"])


if __name__ == "__main__":
    unittest.main()
