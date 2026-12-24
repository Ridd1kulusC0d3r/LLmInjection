import datetime as dt
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import radar_to_queue as rq  # noqa: E402
import source_radar as radar  # noqa: E402

CFG = {"relevance": {"offensive_agent_terms": ["ai pentest", "agentic offensive", "exploitgym"], "offensive_tool_name_ignore": ["Guardian"]},
       "offensive_tool_names": ["PentAGI", "Strix", "Shannon", "Guardian"]}
TODAY = dt.date(2026, 12, 23)


def item(url, title, published="2026-12-22T00:00:00Z", **kw):
    return {"id": "RDR-X", "title": title, "url": url, "canonical_url": radar.canonical_url(url), "published": published,
            "first_seen": "2026-12-22T10:00:00Z", "source_grade": "B", "score": 40, "summary": "", "identifiers": [],
            "sources": [{"feed_id": "RADAR-T"}], **kw}


class OffensiveHits(unittest.TestCase):
    def test_vocabulary_matches(self):
        self.assertEqual(radar.offensive_hits(CFG, "Hunting for Agentic Offensive Frameworks"), ["agentic offensive"])

    def test_tool_names_need_agent_or_ai_context(self):
        self.assertEqual(radar.offensive_hits(CFG, "Strix and PentAGI agents seen in campaign"), ["PentAGI", "Strix"])
        self.assertEqual(radar.offensive_hits(CFG, "Claude Shannon centenary lecture"), [])
        self.assertEqual(radar.offensive_hits(CFG, "Guardian AI agent story"), [])

    def test_tool_names_from_tools_json_cover_tracked_frameworks(self):
        names = radar.offensive_tool_names()
        for n in ("ARTEX", "PentAGI", "PentestCode", "CyberStrikeAI"):
            self.assertIn(n, names)

    def test_radar_tags_agentic_offensive(self):
        self.assertIn("agentic-offensive", radar.tags_for(CFG, "new ai pentest agent", []))


class Candidates(unittest.TestCase):
    def run_c(self, items, queue=None, sources=(), vulns=()):
        return rq.candidates({"items": items}, CFG, queue or {"items": []}, list(sources), list(vulns), days=45, today=TODAY)

    def test_new_hit_becomes_unread_candidate(self):
        (c,) = self.run_c([item("https://ex.com/a", "PentAGI agents hit firewalls")])
        self.assertEqual((c["status"], c["source_feed_id"], c["original_read"]), ("candidate", rq.FEED_ID, False))
        self.assertTrue(c["id"].startswith("RQ-RAD-"))
        self.assertEqual(c["matched_terms"], ["PentAGI"])

    def test_known_urls_old_items_and_known_cves_are_skipped(self):
        items = [item("https://ex.com/known", "ai pentest news"), item("https://ex.com/q", "ai pentest in queue"),
                 item("https://ex.com/old", "ai pentest old", published="2026-09-01T00:00:00Z"),
                 item("https://ex.com/cve", "PentAGI agent flaw", identifiers=["CVE-2026-1"]),
                 item("https://ex.com/off", "Quarterly earnings")]
        out = self.run_c(items, queue={"items": [{"id": "RQ-1", "url": "https://ex.com/q"}]},
                         sources=[{"url": "https://www.ex.com/known/"}], vulns=[{"id": "VULN-1", "identifiers": ["CVE-2026-1"]}])
        self.assertEqual(out, [])

    def test_rerun_is_idempotent(self):
        first = self.run_c([item("https://ex.com/a", "ai pentest")])
        self.assertEqual(self.run_c([item("https://ex.com/a", "ai pentest")], queue={"items": first}), [])


class RepoState(unittest.TestCase):
    def test_queue_covers_current_radar(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "radar_to_queue.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_new_feeds_present(self):
        feeds = {f["id"]: f for f in json.loads((ROOT / "data" / "radar-feeds.json").read_text(encoding="utf-8"))["feeds"]}
        for fid in ("RADAR-CENSYS-TI", "RADAR-ECLYPSIUM", "RADAR-INFRATRUST-PULSE", "RADAR-CSIRT-ITALIA"):
            self.assertIn(fid, feeds)
        self.assertFalse(feeds["RADAR-CSIRT-ITALIA"]["enabled"])


if __name__ == "__main__":
    unittest.main()
