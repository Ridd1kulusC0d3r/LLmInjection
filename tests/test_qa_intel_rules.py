"""Rules added for the QA findings: landscape metric kinds, trends by event date, proxy IOC validity, Diamond English."""

import json
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_trends  # noqa: E402
import ioc_lifecycle as L  # noqa: E402
import landscape  # noqa: E402

AS_OF = date(2026, 12, 21)


def data(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


class Landscape(unittest.TestCase):
    def setUp(self):
        self.land, self.sources = data("threat-landscape-2026.json"), data("sources.json")

    def test_committed_file_passes(self):
        self.assertEqual(landscape.check(self.land, self.sources), [])

    def test_missing_kind_is_rejected(self):
        bad = json.loads(json.dumps(self.land))
        del bad["key_metrics"][0]["metric_kind"]
        self.assertTrue(any("metric_kind" in e for e in landscape.check(bad, self.sources)))

    def test_as_of_comes_from_the_sources(self):
        bad = json.loads(json.dumps(self.land))
        bad["meta"]["as_of"] = "2026-01-01"
        self.assertTrue(any("stale" in e for e in landscape.check(bad, self.sources)))


class Trends(unittest.TestCase):
    def test_partial_month_is_out_of_the_windows(self):
        p = build_trends.build("2026-12-21")
        m = p["meta"]
        self.assertTrue(m["partial"])
        self.assertNotIn("2026-12", m["recent"] + m["prior"])
        self.assertEqual(m["recent"], ["2026-09", "2026-10", "2026-11"])
        self.assertEqual(build_trends.check(p), [])
        self.assertTrue(p["event"][-1]["partial"])

    def test_last_day_is_a_complete_month(self):
        m = build_trends.build("2026-11-30")["meta"]
        self.assertFalse(m["partial"])
        self.assertEqual(m["recent"][-1], "2026-11")


class ProxyValidity(unittest.TestCase):
    def test_proxy_ip_capped_at_90_days_from_first_seen(self):
        r = L.compute({"type": "ipv4", "activity_window": "2026-10-01 to 2026-12-01", "context": "proxy exit"}, None, AS_OF)
        self.assertEqual(r["valid_until"], "2026-12-30")

    def test_residential_proxy_capped_at_30_days(self):
        r = L.compute({"type": "ipv4", "activity_window": "2026-12-01", "context": "residential proxy"}, None, AS_OF)
        self.assertEqual(r["valid_until"], "2026-12-31")

    def test_domain_is_not_affected(self):
        r = L.compute({"type": "domain", "activity_window": "2026-12-01", "context": "residential proxy"}, None, AS_OF)
        self.assertEqual(r["valid_until"], "2027-05-30")


class DiamondEnglish(unittest.TestCase):
    def test_every_portuguese_text_has_english(self):
        d = data("diamond-model.json")
        for k in ("method", "selection", "caveat"):
            self.assertTrue(d["meta"].get(k + "_en"), k)
        for x in d["diamonds"]:
            for k in ("title", "short", "bluf", "socio_political", "technological"):
                self.assertTrue(x.get(k + "_en"), f"{x['id']}.{k}")
                self.assertTrue(x.get(k), f"{x['id']}.{k} pt kept")
            for v in ("adversary", "capability", "infrastructure", "victim"):
                self.assertTrue(x[v].get("text_en"), f"{x['id']}.{v}")
                self.assertTrue(x[v].get("text"), f"{x['id']}.{v} pt kept")


if __name__ == "__main__":
    unittest.main()
