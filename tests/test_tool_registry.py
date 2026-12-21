"""data/tools.json is the master registry: every dossier and exposure agent has exactly one record (scripts/check_tool_registry.py)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_tool_registry as R  # noqa: E402


def rec(tid: str, slug: str | None) -> dict:
    return {"id": tid, "type": "tool", "name": tid, "kind": "other", "origin": "x", "summary": "a summary long enough here",
            "source_ids": ["SRC-A"], "dossier_slug": slug, "exposure_slug": slug}


class Registry(unittest.TestCase):
    def test_repository_registry_is_consistent(self):
        self.assertEqual(R.check(*R.load()), [])

    def test_every_dossier_has_a_record(self):
        tools, dossiers, agents, _ = R.load()
        self.assertEqual({t["dossier_slug"] for t in tools if t["dossier_slug"]}, set(dossiers))
        self.assertEqual(len(dossiers), 41)

    def test_missing_record_and_dangling_slug_fail(self):
        tools = [rec("TOOL-A", "a"), rec("TOOL-B", "ghost")]
        dossiers = {"a": {"tool_id": "TOOL-A"}, "c": {"tool_id": None}}
        agents = {"a": {"tool_id": "TOOL-A"}}
        errs = R.check(tools, dossiers, agents, {"SRC-A"})
        self.assertTrue(any("dossier c has no registry record" in e for e in errs))
        self.assertTrue(any("ghost has no dossier" in e for e in errs))
        self.assertTrue(any("ghost has no exposure agent" in e for e in errs))

    def test_tool_id_mismatch_and_shape(self):
        bad = rec("TOOL-A", "a") | {"kind": "spaceship"}
        errs = R.check([bad], {"a": {"tool_id": "TOOL-X"}}, {}, {"SRC-A"})
        self.assertTrue(any("tool_id 'TOOL-X'" in e for e in errs))
        self.assertTrue(any("kind" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
