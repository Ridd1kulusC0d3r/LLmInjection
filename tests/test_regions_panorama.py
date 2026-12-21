"""Region vocabulary (scripts/regions.py) and the generated Panorama blocks (scripts/build_panorama.py)."""

import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_panorama  # noqa: E402
import regions  # noqa: E402


class Regions(unittest.TestCase):
    def test_data_uses_only_codes(self):
        self.assertEqual(regions.problems(regions.load()), [])

    def test_normalise_names(self):
        self.assertEqual([regions.normalise(x) for x in ("United States", "Latin America", "Global", "UK", "BR")],
                         ["US", "LATAM", "GLOBAL", "GB", "BR"])

    def test_migrate_dedupes_and_flags_unknown(self):
        rows = [{"id": "X", "regions": ["US", "United States", "Atlantis"]}]
        regions.migrate(rows)
        self.assertEqual(rows[0]["regions"], ["US", "Atlantis"])
        self.assertTrue(regions.problems({"campaigns": rows}))

    def test_diamond_victims_use_codes(self):
        self.assertEqual(regions.problems(regions.diamond_victims(regions.load_diamonds())), [])
        bad = {"diamonds": [{"id": "DM-X", "victim": {"regions": ["Sudeste Asiático"]}}]}
        self.assertTrue(regions.problems(regions.diamond_victims(bad)))

    def test_portuguese_names_and_labels(self):
        self.assertEqual([regions.normalise(x) for x in ("Sudeste Asiático", "Estados Unidos", "global (14+ países)", "Índia")],
                         ["SOUTHEAST-ASIA", "US", "GLOBAL", "IN"])
        self.assertEqual(sorted(regions.REGION_PT), sorted(regions.REGION_CODES))
        self.assertEqual(regions.label_pt("SOUTHEAST-ASIA"), "Sudeste Asiático")
        self.assertEqual(regions.label_pt("KR"), "Coreia do Sul")


class Panorama(unittest.TestCase):
    def test_blocks_in_sync_and_consistent(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_panorama.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_count_sentence_matches_table(self):
        b = build_panorama.blocks()
        rows = len([x for x in b["latam-records"].splitlines()[2:] if x.startswith("| ")])
        n = sum(int(x) for x in re.findall(r"\*\*(\d+) campanhas e (\d+) incidentes\*\*", b["latam-count"])[0])
        self.assertEqual(rows, n)


if __name__ == "__main__":
    unittest.main()
