"""CTI analytic layer: references resolve, judgments use ICD 203, ACH and top-3 ranking stay consistent."""

import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import cti_model  # noqa: E402


class CtiModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.IX = cti_model.Intel()

    def test_check_is_clean(self):
        self.assertEqual(cti_model.check(self.IX), [])

    def test_hunt_packs_link_tools_directly(self):
        dms = [{"id": "DM-T", "kind": "tool", "subject": "TOOL-X"}, {"id": "DM-C", "kind": "campaign", "subject": "CAMPAIGN-Y"}]
        h = {"id": "HUNT-T", "diamonds": ["DM-T", "DM-C"]}
        self.assertEqual(cti_model.derived_hunt_tools(dms, h), ["TOOL-X"])  # a campaign Diamond adds no tool
        self.assertEqual(cti_model.hunt_tools(dms, h), ["TOOL-X"])  # fallback without the field
        self.assertEqual(cti_model.hunt_tools(dms, {**h, "tools": ["TOOL-Z"]}), ["TOOL-Z"])  # the direct link wins
        for hunt in self.IX.hunts:
            self.assertIsInstance(hunt.get("tools"), list, hunt["id"])
            self.assertTrue(set(cti_model.derived_hunt_tools(self.IX.diamonds, hunt)) <= set(hunt["tools"]), hunt["id"])

    def test_three_tool_diamonds_and_the_top_three_campaigns(self):
        kinds = [d["kind"] for d in self.IX.diamonds]
        self.assertEqual(kinds.count("tool"), 3)
        ranks = sorted(d["rank"] for d in self.IX.diamonds if d["kind"] == "campaign")
        self.assertEqual(ranks[:3], [1, 2, 3])  # a campaign that left the top 3 keeps its Diamond at its formula rank

    def test_every_vertex_with_text_has_evidence_or_is_a_declared_gap(self):
        for d in self.IX.diamonds:
            for key, _ in cti_model.VERTICES:
                if not d[key].get("evidence"):
                    self.assertTrue(any(key[:5] in g.lower() or "infraestrutura" in g.lower() for g in d["gaps"]),
                                    f"{d['id']}.{key} has no evidence and no gap note")

    def test_ioc_lifecycle(self):
        row = {"type": "ipv4", "activity_window": "2026-09"}
        lc = cti_model.ioc_lifecycle(row, date(2026, 12, 6))
        self.assertEqual(lc["last_seen"], date(2026, 9, 30))
        self.assertEqual(lc["status"], "envelhecendo")
        self.assertEqual(cti_model.ioc_lifecycle(row, date(2027, 3, 1))["status"], "expirado")
        self.assertEqual(cti_model.ioc_lifecycle({"type": "sha256", "activity_window": ""}, date(2026, 12, 6))["status"], "persistente")

    def test_ach_matrix_backs_conclusion(self):
        for a in self.IX.ach:
            scores = cti_model.ach_scores(self.IX, a)
            self.assertEqual(max(scores, key=scores.get), a["conclusion"]["preferred"], a["id"])

    def test_generated_blocks_are_in_sync(self):
        text = cti_model.REPORT.read_text(encoding="utf-8")
        regenerated = cti_model.replace_blocks(text, cti_model.blocks(self.IX, "../../assets/reports/", cti_model.report_as_of()))
        self.assertEqual(text, regenerated, "run: python3 scripts/cti_model.py")


if __name__ == "__main__":
    unittest.main()
