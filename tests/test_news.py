import copy
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_news  # noqa: E402
from common import load_data  # noqa: E402


class NewsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.news = load_data("news")
        cls.sources = {s["id"]: s for s in load_data("sources")}
        cls.ids = build_news.known_ids()

    def errors(self, news):
        return build_news.validate(news, self.sources, self.ids)

    def test_repository_news_is_valid_and_docs_are_current(self):
        self.assertEqual(self.errors(self.news), [])
        text = build_news.render_md(self.news, self.sources)
        self.assertEqual((ROOT / "docs" / "NEWS.md").read_text(encoding="utf-8"), text)

    def test_lag_warning_fires_only_when_news_falls_behind_cases(self):
        self.assertEqual(build_news.lag_warning(self.news), "")
        old = copy.deepcopy(self.news)
        for item in old["items"]:
            item["date"], item["updates"] = "2026-01-01", []
        self.assertIn("WARNING", build_news.lag_warning(old))

    def test_unknown_source_and_record_are_rejected(self):
        bad = copy.deepcopy(self.news)
        bad["items"][0]["sources"] = ["SRC-DOES-NOT-EXIST"]
        bad["items"][0]["related"] = ["INCIDENT-NOPE"]
        errs = self.errors(bad)
        self.assertTrue(any("SRC-DOES-NOT-EXIST" in e for e in errs))
        self.assertTrue(any("INCIDENT-NOPE" in e for e in errs))

    def test_id_date_status_translation_and_region_are_required(self):
        bad = copy.deepcopy(self.news)
        item = bad["items"][0]
        item["id"] = "NEWS-19990101-01"
        item["status"] = "rumour"
        item["summary"]["pt"] = ""
        item["regional_note"] = ""
        errs = " ".join(self.errors(bad))
        for needle in ("id date", "status", "summary.pt", "regional_note"):
            self.assertIn(needle, errs)

    def test_updates_must_cite_a_source_and_stay_in_order(self):
        bad = copy.deepcopy(self.news)
        item = bad["items"][0]
        item["updates"] = [{"date": "2026-12-21", "note": {"en": "a", "pt": "a"}, "sources": []},
                           {"date": "2026-12-01", "note": {"en": "b", "pt": "b"}, "sources": item["sources"]}]
        errs = " ".join(self.errors(bad))
        self.assertIn("cites no source", errs)
        self.assertIn("date order", errs)

    def test_feed_is_newest_first_and_resolves_sources(self):
        feed = build_news.feed(self.news, self.sources)
        acts = [i["last_activity"] for i in feed["items"]]
        self.assertEqual(acts, sorted(acts, reverse=True))
        for item in feed["items"]:
            for s in item["sources"]:
                self.assertTrue(s["url"].startswith("http"))
        json.dumps(feed)

    def test_add_update_appends_in_date_order(self):
        news = copy.deepcopy(self.news)
        nid = news["items"][0]["id"]
        src = news["items"][0]["sources"][0]
        build_news.add_update(news, nid, "2000-01-01", [src], "early", "cedo", [])
        self.assertEqual(news["items"][0]["updates"][0]["date"], "2000-01-01")
        with self.assertRaises(SystemExit):
            build_news.add_update(news, "NEWS-00000000-00", "2026-12-22", [src], "x", "x", [])

    def test_site_has_a_news_tab_backed_by_the_feed(self):
        html = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
        self.assertIn('data-tab="news"', html)
        self.assertIn('src="news.js"', html)
        self.assertIn("build_news.py", (ROOT / "scripts" / "build_site.py").read_text(encoding="utf-8"))
        js = (ROOT / "site" / "news.js").read_text(encoding="utf-8")
        en = json.loads((ROOT / "site" / "i18n" / "en.json").read_text(encoding="utf-8"))
        used = set(re.findall(r'\bt\("(news\.[\w.-]+)"', js))
        used |= {f"news.status.{s}" for s in self.news["meta"]["statuses"]}
        self.assertEqual(sorted(k for k in used if k not in en), [])


if __name__ == "__main__":
    unittest.main()
