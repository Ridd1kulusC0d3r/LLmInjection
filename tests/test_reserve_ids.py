import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import reserve_ids as r  # noqa: E402

TODAY = date(2026, 12, 21)


class Sandbox(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.data = Path(self.tmp.name)
        self.res = self.data / "id-reservations.json"
        self.write("relationships.json", [{"id": "REL-001"}, {"id": "REL-002"}])
        self.write("detections.json", [{"id": "DET-AI-001"}])
        self.write("research-queue.json", {"meta": {}, "items": []})

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, obj):
        (self.data / name).write_text(json.dumps(obj), encoding="utf-8")

    def reserve(self, prefix, count, day=None, branch="b1", today=TODAY):
        return r.reserve(prefix, count, branch, "test block", today, day, self.data, self.res)

    def check(self, today=TODAY, strict=False):
        return r.check(today, 14, strict, self.data, self.res)


class Reserve(Sandbox):
    def test_blocks_follow_data_and_each_other(self):
        a = self.reserve("REL", 3)
        b = self.reserve("REL", 2, branch="b2")
        self.assertEqual((a["first"], a["last"]), ("REL-003", "REL-005"))
        self.assertEqual((b["first"], b["last"]), ("REL-006", "REL-007"))
        self.assertEqual(self.check(), ([], []))

    def test_dated_prefixes(self):
        self.write("research-queue.json", {"items": [{"id": "RQ-DIG-20261222-01", "status": "candidate"}]})
        e = self.reserve("RQ-DIG", 2, day="20261222")
        self.assertEqual((e["first"], e["last"]), ("RQ-DIG-20261222-02", "RQ-DIG-20261222-03"))
        self.assertEqual(self.reserve("NEWS", 1, day="20261222")["first"], "NEWS-20261222-01")
        self.assertEqual(self.reserve("RN", 1, day="20261222")["first"], "RN-2026-12-22-01")
        with self.assertRaises(ValueError):
            r.stem_for("RQ-DIG", None)

    def test_unknown_prefix_and_empty_purpose_are_refused(self):
        with self.assertRaises(ValueError):
            r.stem_for("FOO", "20261222")
        with self.assertRaises(ValueError):
            r.reserve("REL", 1, "b", "  ", TODAY, None, self.data, self.res)

    def test_closed_block_is_never_reissued(self):
        a = self.reserve("REL", 5)
        r.close(a["first"], TODAY, self.res)
        self.assertEqual(self.reserve("REL", 1)["first"], "REL-008")


class Checks(Sandbox):
    def test_duplicate_ids_across_files(self):
        self.write("incidents.json", [{"id": "DET-AI-001"}])
        errors, _ = self.check()
        self.assertTrue(any("duplicate id DET-AI-001" in e for e in errors))

    def test_overlap_after_a_bad_merge(self):
        self.reserve("REL", 3)
        doc = json.loads(self.res.read_text())
        doc["reservations"].append({**doc["reservations"][0], "branch": "b2", "first": "REL-004", "last": "REL-006"})
        self.res.write_text(json.dumps(doc))
        errors, _ = self.check()
        self.assertTrue(any("overlaps" in e for e in errors))

    def test_stale_reservation_warns_then_fails_strict(self):
        self.reserve("REL", 3, today=date(2026, 11, 1))
        errors, warnings = self.check()
        self.assertEqual(errors, [])
        self.assertTrue(any("3 unused" in w for w in warnings))
        errors, _ = self.check(strict=True)
        self.assertTrue(errors)

    def test_used_block_is_not_stale(self):
        self.reserve("REL", 1, today=date(2026, 11, 1))
        self.write("relationships.json", [{"id": "REL-001"}, {"id": "REL-002"}, {"id": "REL-003"}])
        self.assertEqual(self.check(strict=True), ([], []))

    def test_promotion_requires_original_read(self):
        items = [
            {"id": "RQ-A", "status": "accepted", "observed_at": "2026-12-20T00:00:00Z", "original_read": True},
            {"id": "RQ-B", "status": "accepted", "observed_at": "2026-12-20T00:00:00Z", "original_read": False},
            {"id": "RQ-C", "status": "accepted", "observed_at": "2026-12-20T00:00:00Z"},
            {"id": "RQ-D", "status": "candidate", "observed_at": "2026-12-20T00:00:00Z", "original_read": False},
            {"id": "RQ-E", "status": "accepted", "observed_at": "2026-11-20T00:00:00Z"},  # before the seal: legacy
        ]
        self.write("research-queue.json", {"items": items})
        errors, _ = self.check()
        flagged = sorted(e.split(": ")[1].split()[0] for e in errors)
        self.assertEqual(flagged, ["RQ-B", "RQ-C"])

    def test_waivers_cover_expire_and_go_stale(self):
        self.write("research-queue.json", {"items": [
            {"id": "RQ-B", "status": "accepted", "observed_at": "2026-12-20T00:00:00Z", "original_read": False},
            {"id": "RQ-F", "status": "accepted", "observed_at": "2026-12-20T00:00:00Z", "original_read": True}]})
        self.res.write_text(json.dumps({"reservations": [], "waivers": [
            {"queue_id": "RQ-B", "until": "2027-01-31", "reason": "flag not yet set"}]}))
        self.assertEqual(self.check()[0], [])
        self.assertTrue(any("expired" in e for e in self.check(today=date(2027, 2, 1))[0]))
        self.res.write_text(json.dumps({"reservations": [], "waivers": [
            {"queue_id": "RQ-B", "until": "2027-01-31", "reason": "x"}, {"queue_id": "RQ-F", "until": "2027-01-31", "reason": "x"}]}))
        self.assertTrue(any("no longer needed" in e for e in self.check()[0]))


class Repository(unittest.TestCase):
    def test_repository_check_passes(self):
        errors, _ = r.check(TODAY)
        self.assertEqual(errors, [])

    def test_assign_ids_skips_reserved_numbers(self):
        import assign_ids

        top = max(r.reserved_numbers("REL-") | r.numbers(r.held_ids(r.DATA), "REL-"))
        self.assertEqual(assign_ids.next_id("REL"), f"REL-{top + 1:03d}")


if __name__ == "__main__":
    unittest.main()
