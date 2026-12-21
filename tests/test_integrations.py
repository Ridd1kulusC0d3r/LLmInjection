"""MISP feed and the integrations catalog (pivot links)."""

import hashlib
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_integrations as bi  # noqa: E402
import build_misp_feed as bmf  # noqa: E402


class MispFeedTests(unittest.TestCase):
    def setUp(self):
        self.files = bmf.build()
        self.manifest = json.loads(self.files["manifest.json"])

    def test_every_manifest_entry_has_an_event_file_with_the_same_metadata(self):
        for uid, meta in self.manifest.items():
            ev = json.loads(self.files[uid + ".json"])["Event"]
            self.assertEqual(ev["uuid"], uid)
            for k in ("info", "date"):
                self.assertEqual(ev[k], meta[k])
            self.assertEqual(int(ev["timestamp"]), meta["timestamp"])
            self.assertEqual(set(meta), {"Orgc", "Tag", "info", "date", "analysis", "threat_level_id", "timestamp"})
            self.assertIn({"name": "tlp:clear", "colour": "#ffffff", "local": False}, ev["Tag"])

    def test_hashes_csv_is_md5_of_each_attribute_value(self):
        rows = {tuple(line.split(",")) for line in self.files["hashes.csv"].split()}
        for uid in self.manifest:
            for a in json.loads(self.files[uid + ".json"])["Event"]["Attribute"]:
                self.assertIn((hashlib.md5(a["value"].encode()).hexdigest(), uid), rows)  # noqa: S324

    def test_values_are_refanged_and_vulnerabilities_present(self):
        values = [a["value"] for uid in self.manifest for a in json.loads(self.files[uid + ".json"])["Event"]["Attribute"]]
        self.assertFalse([v for v in values if "[.]" in v or "hxxp" in v])
        vulns = json.loads((ROOT / "data/vulnerabilities.json").read_text(encoding="utf-8"))
        self.assertTrue({i for v in vulns for i in v["identifiers"]} <= set(values))

    def test_build_is_deterministic(self):
        self.assertEqual(self.files, bmf.build())


class IntegrationsTests(unittest.TestCase):
    def test_catalog_is_valid(self):
        self.assertEqual(bi.check(json.loads((ROOT / "data/intel-integrations.json").read_text(encoding="utf-8"))), [])

    def test_pivot_urls(self):
        self.assertEqual(bi.pivot_url("https://x.test/f/{v}", "abc"), "https://x.test/f/abc")
        self.assertEqual(bi.pivot_url("https://x.test/?q={v}", "*.dnslog.cn"), "https://x.test/?q=dnslog.cn")
        self.assertEqual(bi.pivot_url({"url": "https://x.test/r?qbase64={q64}", "query": 'ip="{v}"'}, "1.2.3.4"),
                         "https://x.test/r?qbase64=aXA9IjEuMi4zLjQi")

    def test_indicators_stay_defanged_and_links_are_https(self):
        d = bi.build(with_links=True)
        self.assertTrue(d["iocs"])
        for r in d["iocs"]:
            if r["type"] in ("ipv4", "domain"):
                self.assertIn("[.]", r["indicator"])
            for link in r["links"]:
                self.assertTrue(link["url"].startswith("https://"))
                self.assertNotIn("[.]", link["url"])

    def test_js_mirror_exists(self):
        js = (ROOT / "site/integrations.js").read_text(encoding="utf-8")
        self.assertIn("function intPivot", js)
        self.assertIn('startsWith("*.")', js)


if __name__ == "__main__":
    unittest.main()
