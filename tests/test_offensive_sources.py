"""Offensive-agent watch, radar relevance by framework name, and the daily source discovery (no network)."""

from __future__ import annotations

import datetime as dt
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import offensive_watch  # noqa: E402
import radar_pipeline  # noqa: E402
import source_discovery as sd  # noqa: E402
import source_radar as sr  # noqa: E402

RSS = (b'<?xml version="1.0"?><rss version="2.0"><channel><title>t</title><link>https://x.example</link><description>d</description>'
       b'<item><title>PentAGI used in a campaign</title><link>https://blog.example.org/p1</link><pubDate>Tue, 22 Dec 2026 10:00:00 +0000</pubDate></item>'
       b'</channel></rss>')


class Watch(unittest.TestCase):
    def setUp(self):
        self.watch = offensive_watch.load_watch(ROOT)

    def test_watchlist_comes_from_the_dossiers(self):
        slugs = {w["slug"] for w in self.watch}
        self.assertTrue({"pentestcode", "pentagi", "artex", "cyberstrikeai"} <= slugs)
        self.assertGreaterEqual(len(self.watch), 50)

    def test_a_name_needs_an_attack_word(self):
        self.assertEqual(offensive_watch.hits("Strix is a genus of owls", self.watch), [])
        self.assertIn("strix", offensive_watch.hits("Strix AI pentest agent used against a bank", self.watch))

    def test_an_alias_that_is_another_dossiers_name_stays_with_that_dossier(self):
        hit = offensive_watch.hits("ARTEX campaign exploited GeoServer", self.watch)
        self.assertIn("artex", hit)
        self.assertNotIn("artex-cc", hit)

    def test_censys_title_is_caught(self):
        t = "Russian-language operator leverages Agentic Offensive Framework to swap downloads for malware; it ran PentestCode"
        self.assertEqual(offensive_watch.hits(t, self.watch), ["pentestcode"])


class Radar(unittest.TestCase):
    def setUp(self):
        self.cfg = json.loads((ROOT / "data" / "radar-feeds.json").read_text(encoding="utf-8"))
        self.feed = {"id": "T", "name": "t", "kind": "rss", "source_grade": "B", "category": "exposure", "relevance_mode": "keywords"}

    def test_framework_name_makes_an_item_relevant_and_tagged(self):
        now = dt.datetime(2026, 12, 23, tzinfo=dt.UTC)
        raw = {"title": "Operator used PentestCode to swap downloads for malware", "url": "https://censys.com/blog/x/", "published": "2026-12-22"}
        item = sr.make_item(self.feed, self.cfg, raw, now)
        self.assertIsNotNone(item)
        self.assertIn("agentic-offensive", item["tags"])
        self.assertIn("watch:pentestcode", item["matched_terms"])

    def test_without_the_watch_flag_the_name_alone_is_not_enough(self):
        cfg = json.loads(json.dumps(self.cfg))
        cfg["relevance"]["offensive_watch"] = False
        cfg["offensive_tool_names"] = ()  # isolate the dossier watch from the tools.json names in offensive_hits
        raw = {"title": "Operator used PentestCode to swap downloads for malware", "url": "https://censys.com/blog/x/"}
        self.assertIsNone(sr.make_item(self.feed, cfg, raw, dt.datetime(2026, 12, 23, tzinfo=dt.UTC)))

    def test_date_without_time(self):
        self.assertEqual(sr.parse_date("Thu, 17 Dec 2026"), "2026-12-17T00:00:00Z")

    def test_new_feeds_are_present_and_parked_ones_say_why(self):
        feeds = {f["id"]: f for f in self.cfg["feeds"]}
        for fid in ("RADAR-ENDOR-LABS", "RADAR-STEPSECURITY", "RADAR-ELASTIC-SECLABS", "RADAR-ECLYPSIUM", "RADAR-INTAKE-RELEASES"):
            self.assertTrue(feeds[fid]["enabled"], fid)
        for fid in ("RADAR-CSIRT-ITALIA", "RADAR-SHADOWSERVER"):
            self.assertFalse(feeds[fid]["enabled"], fid)
            self.assertTrue(feeds[fid]["notes"], fid)


class Pipeline(unittest.TestCase):
    def test_lead_newer_than_dossier_raises_an_alert_and_unread_host_is_a_candidate(self):
        ctx = radar_pipeline.Context()
        radar = {"items": [{"title": "PentestCode operator swaps downloads for malware", "url": "https://newblog.example.net/post",
                            "published": "2099-01-02T00:00:00Z", "summary": "", "matched_terms": [], "links": [], "sources": [{"feed_id": "RADAR-HN"}]}]}
        w = radar_pipeline.offensive_agent_watch(radar, ctx)
        self.assertEqual([a["slug"] for a in w["dossier_alerts"]], ["pentestcode"])
        self.assertEqual(w["source_candidates"][0]["host"], "newblog.example.net")

    def test_hosts_the_radar_reads_are_not_candidates(self):
        ctx = radar_pipeline.Context()
        radar = {"items": [{"title": "ARTEX exploit campaign", "url": "https://cloud.google.com/blog/x", "published": "2026-12-01",
                            "summary": "", "matched_terms": [], "links": [], "sources": [{"feed_id": "RADAR-GTIG"}]}]}
        self.assertEqual(radar_pipeline.offensive_agent_watch(radar, ctx)["source_candidates"], [])


class Discovery(unittest.TestCase):
    def test_feed_links_from_html(self):
        html = '<head><link rel="alternate" type="application/rss+xml" href="/feed/"><link rel="stylesheet" href="/a.css"></head>'
        self.assertEqual(sd.feed_links(html, "https://blog.example.org/"), ["https://blog.example.org/feed/"])

    def test_check_feed_needs_dated_entries(self):
        self.assertEqual(sd.check_feed(RSS), {"entries": 1, "newest": "2026-12-22"})
        self.assertIsNone(sd.check_feed(b"<html><body>no</body></html>"))

    def test_probe_finds_feed_and_honours_robots(self):
        pages = {"https://blog.example.org/": b'<link rel="alternate" type="application/rss+xml" href="https://blog.example.org/rss.xml">',
                 "https://blog.example.org/rss.xml": RSS}

        def fetch(url, **_):
            if url in pages:
                return pages[url]
            raise OSError("404")

        got = sd.probe("blog.example.org", fetch=fetch, robots_fetch=lambda u: "")
        self.assertEqual((got["status"], got["feed_url"]), ("proposed", "https://blog.example.org/rss.xml"))
        blocked = sd.probe("blog.example.org", fetch=fetch, robots_fetch=lambda u: "User-agent: *\nDisallow: /\n")
        self.assertEqual(blocked["status"], "robots-disallowed")

    def test_validate_rejects_bad_rows(self):
        st = {"candidates": [{"host": "a", "status": "proposed"}, {"host": "a", "status": "nope"}]}
        errs = sd.validate(st)
        self.assertTrue(any("duplicate" in e for e in errs))
        self.assertTrue(any("bad status" in e for e in errs))
        self.assertTrue(any("feed_url" in e for e in errs))

    def test_committed_candidates_are_valid(self):
        st = json.loads((ROOT / "data" / "source-candidates.json").read_text(encoding="utf-8"))
        self.assertEqual(sd.validate(st), [])


if __name__ == "__main__":
    unittest.main()
