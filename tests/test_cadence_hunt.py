import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

import cadence_hunt  # noqa: E402

FIX = ROOT / "tests" / "fixtures" / "cadence"


def label(name: str) -> str:
    sessions = cadence_hunt.read_events(FIX / f"{name}.jsonl", "ts", "session")
    (session, times), = sessions.items()
    return cadence_hunt.classify(session, times).label


class CadenceHuntTests(unittest.TestCase):
    def test_fixtures_get_their_labels(self):
        self.assertEqual(label("human"), "human")
        self.assertEqual(label("autonomous"), "autonomous-agent")
        self.assertEqual(label("guided"), "human-guided-agent")

    def test_one_pasted_script_is_not_an_agent(self):
        self.assertEqual(label("human_paste"), "human")

    def test_two_bursts_and_one_pause_stay_indeterminate(self):
        burst = [0.0, 0.2, 0.4, 0.6, 0.8]
        times = burst + [600 + t for t in burst] + [1200 + t for t in burst]
        v = cadence_hunt.classify("s", [t for t in times if t < 1000])
        self.assertEqual(v.label, "indeterminate")

    def test_short_sessions_are_insufficient(self):
        self.assertEqual(cadence_hunt.classify("s", [0, 0.1, 0.2]).label, "insufficient")

    def test_csv_with_iso_timestamps(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "e.csv"
            rows = ["ts,session,cmd"] + [f"2026-10-04T02:{m:02d}:{s * 2:02d}Z,h1,id" for m in (0, 7, 15) for s in range(4)]
            path.write_text("\n".join(rows) + "\n", encoding="utf-8")
            (session, times), = cadence_hunt.read_events(path, "ts", "session").items()
            self.assertEqual(len(times), 12)
            self.assertEqual(cadence_hunt.classify(session, times).bursts, 0)


if __name__ == "__main__":
    unittest.main()
