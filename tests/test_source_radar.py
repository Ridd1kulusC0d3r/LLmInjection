import datetime as dt
import html
import json
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import source_radar as radar  # noqa: E402

FIX = ROOT / "tests" / "fixtures" / "radar"
NOW = dt.datetime(2026, 12, 20, 12, 0, tzinfo=dt.UTC)


def run(state=None, now=NOW):
    config = json.loads((FIX / "config.json").read_text(encoding="utf-8"))
    fixture = json.loads((FIX / "responses.json").read_text(encoding="utf-8"))
    return radar.collect(config, state or radar.empty_state(), now=now, fixture=fixture)


class Helpers(unittest.TestCase):
    def test_canonical_url_drops_tracking_www_fragment_and_slash(self):
        self.assertEqual(radar.canonical_url("https://WWW.Example.com/a/b/?utm_source=x&id=3#top"), "https://example.com/a/b?id=3")

    def test_canonical_url_folds_arxiv_versions_and_pdf(self):
        self.assertEqual(radar.canonical_url("http://arxiv.org/pdf/2612.01234v3.pdf"), radar.canonical_url("https://arxiv.org/abs/2612.01234v1"))

    def test_parse_date_formats(self):
        self.assertEqual(radar.parse_date("Thu, 17 Dec 2026 15:00:00 +0000"), "2026-12-17T15:00:00Z")
        self.assertEqual(radar.parse_date("2026-12-18T09:00:00-03:00"), "2026-12-18T12:00:00Z")
        self.assertEqual(radar.parse_date("2026-12-10"), "2026-12-10T00:00:00Z")
        self.assertIsNone(radar.parse_date("not a date"))

    def test_clean_text_strips_html_and_truncates(self):
        self.assertEqual(radar.clean_text("<p>a &amp; <b>b</b></p>"), "a & b")
        self.assertTrue(radar.clean_text("x" * 50, 10).endswith("…"))

    def test_safe_url_only_http(self):
        self.assertIsNone(radar.safe_url("javascript:alert(1)"))
        self.assertEqual(radar.safe_url(" https://a.example/x "), "https://a.example/x")

    def test_defanged_links_are_skipped_not_fatal(self):
        # RADAR-ZSCALER-THREATLABZ failed on 2026-12-25 and 2026-12-26: one defanged indicator broke the whole feed.
        self.assertIsNone(radar.safe_url("https://evil[.]com/a"))
        self.assertEqual(radar.safe_url("https://[2001:db8::1]/a"), "https://[2001:db8::1]/a")
        body = '<a href="https://evil[.]com/a">IOC</a> <a href="https://vendor.example/report">report</a>'
        self.assertEqual(radar.extract_links(body, "https://blog.example/post"), ["https://vendor.example/report"])

    def test_feed_xml_refuses_entities(self):
        evil = '<?xml version="1.0"?><!DOCTYPE r [<!ENTITY x "y">]><rss><channel><item><title>&x;</title></item></channel></rss>'
        with self.assertRaises(ValueError):
            radar.parse_feed_xml(evil)

    def test_parses_rss1_rdf(self):
        rdf = ('<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns="http://purl.org/rss/1.0/" '
               'xmlns:dc="http://purl.org/dc/elements/1.1/"><item><title>LLM jailbreak</title><link>https://r.example/1</link>'
               '<dc:date>2026-12-01</dc:date></item></rdf:RDF>')
        rows = radar.parse_feed_xml(rdf)
        self.assertEqual(rows[0]["title"], "LLM jailbreak")
        self.assertEqual(rows[0]["url"], "https://r.example/1")

    def test_extract_links_skips_own_host(self):
        links = radar.extract_links('<a href="https://own.example/x">a</a> see https://primary.example/report.', "https://own.example/post")
        self.assertEqual(links, ["https://primary.example/report"])

    def test_nvd_query_uses_bounded_window(self):
        feed = {"id": "N", "kind": "nvd", "url": "https://services.nvd.nist.gov/rest/json/cves/2.0", "queries": ["LLM"], "lookback_days": 14}
        url = radar.query_urls(feed, NOW)[0]
        self.assertIn("pubStartDate=2026-12-06T12", url)
        self.assertIn("pubEndDate=2026-12-20T12", url)


class Collect(unittest.TestCase):
    def setUp(self):
        self.state, self.new, self.health = run()
        self.by_title = {i["title"]: i for i in self.state["items"]}

    def test_all_enabled_feeds_ran_and_disabled_skipped(self):
        self.assertEqual([h["feed_id"] for h in self.health if h["status"] == "ok"],
                         ["RADAR-DEMO-VENDOR", "RADAR-DEMO-NEWS", "RADAR-DEMO-NVD", "RADAR-DEMO-HN", "RADAR-DEMO-OPENALEX", "RADAR-DEMO-REPOS"])

    def test_irrelevant_items_are_dropped(self):
        titles = " ".join(self.by_title)
        self.assertNotIn("earnings", titles)
        self.assertNotIn("Ransomware hits hospital", titles)  # only the bare acronym AI, nothing about attacks on or with AI
        self.assertIn("AI phishing kit sold on forums", self.by_title)  # bare AI in the title plus an abuse tag

    def test_same_story_from_two_outlets_is_merged_and_corroborated(self):
        it = next(i for i in self.state["items"] if "MCP server lets attackers" in i["title"])
        self.assertEqual(sorted(s["feed_id"] for s in it["sources"]), ["RADAR-DEMO-NEWS", "RADAR-DEMO-VENDOR"])
        self.assertEqual(it["source_grade"], "A")
        self.assertIn("CVE-2026-99001", it["identifiers"])
        self.assertIn("prompt-injection", it["tags"])
        self.assertEqual(it["canonical_url"], "https://vendor.example/blog/mcp-pi")
        self.assertGreaterEqual(it["score"], max(i["score"] for i in self.state["items"]))

    def test_repos_below_star_floor_are_skipped(self):
        self.assertFalse(any("tiny/toy" in t for t in self.by_title))

    def test_discovery_lists_unknown_hosts_and_repos_only(self):
        keys = {d["key"]: d for d in self.state["discovered_sources"]}
        self.assertIn("newblog.example", keys)  # cited inside a news summary
        self.assertIn("newtool.example", keys)
        self.assertEqual(keys["github.com/someone/mcp-guard"]["kind"], "repository")
        self.assertNotIn("vendor.example", keys)  # already a radar feed
        self.assertNotIn("doi.org", keys)  # skip list

    def test_second_run_adds_nothing_and_keeps_first_seen(self):
        later = NOW + dt.timedelta(hours=6)
        state2, new2, _ = run(self.state, later)
        self.assertEqual(new2, [])
        self.assertEqual(len(state2["items"]), len(self.state["items"]))
        it = state2["items"][0]
        self.assertEqual(it["first_seen"], radar.iso(NOW))
        self.assertEqual(it["last_seen"], radar.iso(later))

    def test_window_drops_items_not_seen_for_window_days(self):
        state2, _, _ = run(self.state, NOW + dt.timedelta(days=60))
        # every fixture item is seen again in the new run, so nothing ages out; age the state by hand instead
        for it in state2["items"]:
            it["last_seen"] = "2026-01-01T00:00:00Z"
        config = json.loads((FIX / "config.json").read_text(encoding="utf-8"))
        aged, _, _ = radar.collect(config, state2, now=NOW + dt.timedelta(days=60), fixture={}, only={"none"})
        self.assertEqual(aged["items"], [])

    def test_failed_feed_is_reported_not_fatal(self):
        config = json.loads((FIX / "config.json").read_text(encoding="utf-8"))
        state, _, health = radar.collect(config, radar.empty_state(), now=NOW, fixture={"RADAR-DEMO-VENDOR": "<rss><channel><item>"},
                                         only={"RADAR-DEMO-VENDOR", "RADAR-DEMO-NVD"})
        status = {h["feed_id"]: h["status"] for h in health}
        self.assertEqual(status["RADAR-DEMO-VENDOR"], "failed")
        self.assertEqual(status["RADAR-DEMO-NVD"], "ok")


class Outputs(unittest.TestCase):
    def setUp(self):
        self.state, self.new, self.health = run()

    def test_atom_is_well_formed_and_escaped(self):
        xml = radar.atom_feed(self.state, min_score=0)
        root = ET.fromstring(xml)
        entries = root.findall("{http://www.w3.org/2005/Atom}entry")
        self.assertEqual(len(entries), len(self.state["items"]))
        self.assertNotIn("<script>", xml)

    def test_html_body_escapes_titles(self):
        body = radar.html_body(self.state, lambda s: html.escape(str(s), quote=True))
        self.assertNotIn("<script", body)
        self.assertIn("Radar de fontes", body)
        self.assertIn("newblog.example", body)

    def test_report_lists_sections(self):
        md = radar.render_report(self.state, self.new, self.health)
        for heading in ("Pistas novas", "Sites e blogs novos", "Repositórios novos", "Saúde dos feeds"):
            self.assertIn(heading, md)

    def test_publish_writes_site_files(self):
        import tempfile

        with tempfile.TemporaryDirectory() as d:
            paths = radar.publish(Path(d), self.state)
            self.assertEqual(sorted(p.name for p in paths), ["radar.json", "radar.xml"])
            self.assertEqual(json.loads((Path(d) / "radar.json").read_text())["meta"]["item_count"], len(self.state["items"]))


class NewKinds(unittest.TestCase):
    CFG = {"relevance": {"strong_terms": ["llm", "mcp", "litellm", "langflow"], "weak_terms": ["AI"]},
           "taxonomy": {"agents-mcp": ["mcp"], "ai-vulnerability": ["vulnerability"]}, "discovery": {}, "window_days": 45, "max_items": 50}

    def test_research_queue_reads_intake_candidates_without_fetching(self):
        feed = {"id": "K", "name": "KEV via intake", "kind": "research-queue", "url": "https://example.org/q.json", "local_path": "x.json",
                "queue_feeds": ["FEED-CISA-KEV"], "source_grade": "A", "enabled": True, "relevance_mode": "keywords", "lookback_days": 30}
        queue = {"items": [
            {"source_feed_id": "FEED-CISA-KEV", "status": "candidate", "kind": "known-exploited-vulnerability", "title": "LiteLLM auth bypass",
             "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog", "published": "2026-12-15", "identifiers": ["CVE-2026-40217"], "summary": "x"},
            {"source_feed_id": "FEED-CISA-KEV", "status": "candidate", "kind": "known-exploited-vulnerability", "title": "Langflow code injection",
             "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog", "published": "2026-12-12", "identifiers": ["CVE-2026-1111"], "summary": "y"},
            {"source_feed_id": "FEED-CISA-KEV", "status": "rejected", "kind": "known-exploited-vulnerability", "title": "Veeam agent bypass",
             "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog", "published": "2026-12-16", "identifiers": ["CVE-2026-2222"], "summary": "z"},
            {"source_feed_id": "FEED-CISA-KEV", "status": "candidate", "kind": "known-exploited-vulnerability", "title": "Old LLM bug",
             "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog", "published": "2025-01-01", "identifiers": ["CVE-2025-1"], "summary": ""},
            {"source_feed_id": "FEED-GITHUB-ADVISORIES", "status": "candidate", "kind": "security-advisory", "title": "mcp thing",
             "url": "https://github.com/advisories/GHSA-aaaa-bbbb-cccc", "published": "2026-12-15"}]}
        cfg = {**self.CFG, "feeds": [feed]}
        state, new, health = radar.collect(cfg, radar.empty_state(), now=NOW, fixture={"K": queue})
        urls = sorted(i["url"] for i in state["items"])
        # one item per KEV entry (not one per shared catalog URL), rejected, old and other-feed rows skipped
        self.assertEqual(urls, ["https://nvd.nist.gov/vuln/detail/CVE-2026-1111", "https://nvd.nist.gov/vuln/detail/CVE-2026-40217"])
        self.assertTrue(all(i["title"].startswith("CISA KEV: CVE-") for i in state["items"]))

    def test_kev_item_merges_with_nvd_item_for_same_cve(self):
        kev = {"id": "K", "kind": "research-queue", "url": "https://example.org/q.json", "queue_feeds": ["FEED-CISA-KEV"],
               "source_grade": "A", "enabled": True, "relevance_mode": "all", "lookback_days": 30}
        nvd = {"id": "N", "kind": "nvd", "url": "https://services.nvd.nist.gov/rest/json/cves/2.0", "queries": ["llm"],
               "source_grade": "A", "enabled": True, "relevance_mode": "all"}
        fx = {"K": {"items": [{"source_feed_id": "FEED-CISA-KEV", "status": "candidate", "kind": "known-exploited-vulnerability",
                                "title": "LiteLLM bypass", "published": "2026-12-15", "identifiers": ["CVE-2026-40217"]}]},
              "N": [{"vulnerabilities": [{"cve": {"id": "CVE-2026-40217", "published": "2026-12-10T00:00:00",
                                                   "descriptions": [{"lang": "en", "value": "LiteLLM proxy vulnerability"}]}}]}]}
        state, _, _ = radar.collect({**self.CFG, "feeds": [kev, nvd]}, radar.empty_state(), now=NOW, fixture=fx)
        self.assertEqual(len(state["items"]), 1)
        self.assertEqual(sorted(s["feed_id"] for s in state["items"][0]["sources"]), ["K", "N"])

    def test_camara_tramitacoes_one_item_per_step_in_window(self):
        feed = {"id": "PL", "kind": "camara-tramitacoes", "url": "https://dadosabertos.camara.leg.br/api/v2/proposicoes/2487262/tramitacoes",
                "bill_label": "PL 2.338/2023", "bill_page": "https://www.camara.leg.br/propostas-legislativas/2487262",
                "source_grade": "A", "enabled": True, "relevance_mode": "all", "lookback_days": 60}
        fx = {"PL": [{"dados": [
            {"dataHora": "2026-12-10T15:00", "sequencia": 120, "siglaOrgao": "PLEN", "descricaoTramitacao": "Votação", "despacho": "Aprovado o substitutivo."},
            {"dataHora": "2026-11-30T10:00", "sequencia": 119, "siglaOrgao": "CESP", "descricaoTramitacao": "Parecer", "despacho": "Parecer do relator."},
            {"dataHora": "2025-05-27T14:00", "sequencia": 96, "siglaOrgao": "CESP", "descricaoTramitacao": "Aprovação de Requerimento", "despacho": "x"}]}]}
        state, _, _ = radar.collect({**self.CFG, "feeds": [feed]}, radar.empty_state(), now=NOW, fixture=fx)
        titles = sorted(i["title"] for i in state["items"])
        self.assertEqual(titles, ["PL 2.338/2023: Parecer (CESP)", "PL 2.338/2023: Votação (PLEN)"])
        self.assertEqual(len({i["canonical_url"] for i in state["items"]}), 2)

    def test_score_weight_halves_index_only_feed_until_corroborated(self):
        rss = '<rss><channel><item><title>LLM jailbreak in MCP tool</title><link>https://idx.example/a</link></item></channel></rss>'
        idx = {"id": "IDX", "kind": "rss", "url": "https://idx.example/feed", "source_grade": "D", "enabled": True, "relevance_mode": "keywords",
               "score_weight": 0.5}
        full = {**idx, "id": "IDX", "score_weight": 1.0}
        half, _, _ = radar.collect({**self.CFG, "feeds": [idx]}, radar.empty_state(), now=NOW, fixture={"IDX": rss})
        whole, _, _ = radar.collect({**self.CFG, "feeds": [full]}, radar.empty_state(), now=NOW, fixture={"IDX": rss})
        self.assertEqual(half["items"][0]["score"], round(whole["items"][0]["score"] * 0.5))
        other = {**idx, "id": "PRIMARY", "url": "https://primary.example/feed", "source_grade": "A"}
        other.pop("score_weight")
        both, _, _ = radar.collect({**self.CFG, "feeds": [idx, other]}, radar.empty_state(), now=NOW, fixture={"IDX": rss, "PRIMARY": rss})
        self.assertGreater(both["items"][0]["score"], whole["items"][0]["score"])


class RegistryConfig(unittest.TestCase):
    def test_radar_feed_config_is_consistent(self):
        cfg = json.loads((ROOT / "data" / "radar-feeds.json").read_text(encoding="utf-8"))
        ids = [f["id"] for f in cfg["feeds"]]
        self.assertEqual(len(ids), len(set(ids)))
        kinds = {"rss", "nvd", "openalex", "hn", "github-search-repos", "research-queue", "camara-tramitacoes"}
        for f in cfg["feeds"]:
            self.assertIn(f["kind"], kinds, f["id"])
            self.assertIn(f["source_grade"], "ABCD", f["id"])
            self.assertTrue(f["url"].startswith("https://"), f["id"])
            self.assertIn("verified", f, f["id"])
            if f["kind"] in {"nvd", "openalex", "hn", "github-search-repos"}:
                self.assertTrue(f.get("queries"), f["id"])
            if f["kind"] == "research-queue":
                self.assertTrue((ROOT / f["local_path"]).exists(), f["id"])
            if not f["enabled"]:
                self.assertTrue(f.get("notes"), f["id"])  # a parked feed says why
        self.assertGreaterEqual(sum(f["enabled"] for f in cfg["feeds"]), 25)


if __name__ == "__main__":
    unittest.main()
