import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_cadence as bc  # noqa: E402


def dataset(incident_dates: list[str], actor: str = "ACTOR-X", tool_first_seen: str | None = None) -> dict:
    incidents = [{"id": f"INCIDENT-{i}", "date": d, "source_ids": []} for i, d in enumerate(incident_dates)]
    rels = [{"source": actor, "relationship": "conducts", "target": i["id"]} for i in incidents]
    rels += [{"source": incidents[0]["id"], "relationship": "uses-tool", "target": "TOOL-Y"}] if incidents else []
    return {"actors": [{"id": actor, "name": "X"}], "tools": [{"id": "TOOL-Y", "name": "Y", "first_seen": tool_first_seen}],
            "incidents": incidents, "campaigns": [], "sources": [], "relationships": rels}


def entity(result: dict, eid: str) -> dict:
    return next(e for e in result["entities"] if e["entity"] == eid)


class Dates(unittest.TestCase):
    def test_precision(self):
        self.assertEqual(bc.parse_date("2026-03-04"), (date(2026, 3, 4), "day"))
        self.assertEqual(bc.parse_date("2026-03"), (date(2026, 3, 15), "month"))
        self.assertIsNone(bc.parse_date("2026"))
        self.assertIsNone(bc.parse_date("2026-02-30"))
        self.assertIsNone(bc.parse_date(None))

    def test_close_dates_form_one_episode(self):
        eps = bc.episodes([date(2026, 1, 1), date(2026, 1, 10), date(2026, 1, 20), date(2026, 3, 1)])
        self.assertEqual([len(e) for e in eps], [3, 1])


class Cadence(unittest.TestCase):
    REGULAR = ["2026-01-01", "2026-03-02", "2026-05-01", "2026-06-30"]  # ~60-day rhythm

    def test_intervals_median_and_window(self):
        e = entity(bc.build(dataset(self.REGULAR), date(2026, 7, 10)), "ACTOR-X")
        self.assertEqual(e["intervals_days"], [60, 60, 60])
        self.assertEqual(e["median_gap_days"], 60.0)
        self.assertEqual(e["last_seen"], "2026-06-30")
        self.assertEqual(e["expected_next"], {"from": "2026-08-29", "to": "2026-08-29", "basis": "interquartile"})
        self.assertEqual(e["status"], "active")

    def test_due_overdue_quiet(self):
        data = dataset(self.REGULAR)
        self.assertEqual(entity(bc.build(data, date(2026, 8, 29)), "ACTOR-X")["status"], "due")
        self.assertEqual(entity(bc.build(data, date(2026, 10, 1)), "ACTOR-X")["status"], "overdue")
        self.assertEqual(entity(bc.build(data, date(2027, 6, 1)), "ACTOR-X")["status"], "quiet")

    def test_insufficient_without_two_episodes(self):
        e = entity(bc.build(dataset(["2026-01-01", "2026", "2026-01-05"]), date(2026, 6, 1)), "ACTOR-X")
        self.assertEqual(e["status"], "insufficient")
        self.assertIsNone(e["expected_next"])

    def test_burst_is_flagged_and_does_not_stretch_cadence(self):
        dates = ["2026-01-01", "2026-03-01", "2026-03-05", "2026-03-09", "2026-03-12"]
        e = entity(bc.build(dataset(dates), date(2026, 3, 20)), "ACTOR-X")
        self.assertEqual(len(e["bursts"]), 1)
        self.assertEqual(e["bursts"][0]["observations"], 4)
        self.assertTrue(e["recent_burst"])
        self.assertEqual(e["intervals_days"], [59])
        self.assertEqual(e["status"], "active")  # the burst episode is still open

    def test_tool_gets_linked_incident_dates_and_its_own_first_seen(self):
        e = entity(bc.build(dataset(["2026-05-01"], tool_first_seen="2026-02"), date(2026, 6, 1)), "TOOL-Y")
        self.assertEqual(e["episodes"], ["2026-02-15", "2026-05-01"])
        self.assertEqual(e["approximate_observations"], 1)

    def test_future_dates_are_ignored(self):
        e = entity(bc.build(dataset(self.REGULAR + ["2027-01-01"]), date(2026, 7, 10)), "ACTOR-X")
        self.assertEqual(e["last_seen"], "2026-06-30")


class Repository(unittest.TestCase):
    def test_brief_and_check(self):
        result = bc.build(bc.load_all())
        self.assertGreater(result["summary"]["entities"], 0)
        md = bc.brief(result)
        self.assertIn("not telemetry", md)
        self.assertEqual(bc.main(["--check"]), 0)

    def test_output_uses_entity_not_id(self):
        # data/cadence.json must not look like a second record of each actor to id scanners
        result = bc.build(bc.load_all())
        self.assertTrue(all("id" not in e for e in result["entities"]))


if __name__ == "__main__":
    unittest.main()
