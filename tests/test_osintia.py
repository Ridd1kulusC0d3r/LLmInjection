"""The OsintIA page is built from the records, stays current and copies no signature content."""

import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_osintia", ROOT / "scripts" / "build_osintia.py")
oi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(oi)


class Osintia(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = oi.collect()
        cls.sig = json.loads((ROOT / "data" / "agent-signatures.json").read_text(encoding="utf-8"))

    def test_generated_files_are_current(self):
        for path, text in oi.outputs().items():
            self.assertEqual(path.read_text(encoding="utf-8"), text, f"{path.name} is stale: run python3 scripts/build_osintia.py")

    def test_snapshot_matches_its_own_headline(self):
        h, rows = self.sig["headline"], self.sig["frameworks"]
        self.assertEqual(h["audited"], len(rows))
        for k in ("yes", "partial", "no"):
            self.assertEqual(h["attributable_" + k], sum(1 for r in rows if r["attribution"] == k), k)

    def test_source_is_registered_and_read(self):
        sources = {s["id"] for s in json.loads((ROOT / "data" / "sources.json").read_text(encoding="utf-8"))}
        self.assertIn(self.sig["source_id"], sources)
        self.assertRegex(self.sig["read_on"], r"^\d{4}-\d{2}-\d{2}$")

    def test_every_exposed_or_confirmed_tool_is_listed(self):
        refs = {r["ref"] for r in self.data["rows"]}
        exp = json.loads((ROOT / "data" / "exposure" / "offensive-agency.json").read_text(encoding="utf-8"))
        for a in exp["agents"]:
            if a["active"]:
                self.assertIn(a["tool_id"], refs)
        for t in json.loads((ROOT / "data" / "tools.json").read_text(encoding="utf-8")):
            if t.get("malicious_use_evidence") == "confirmed":
                self.assertIn(t["id"], refs)

    def test_lens_follows_attribution_and_exposure(self):
        for r in self.data["rows"]:
            self.assertEqual(r["lens"], oi.lens(r["attribution"], r["active"]), r["name"])
        self.assertEqual(sum(self.data["counts"]["lens"].values()), len(self.data["rows"]))

    def test_no_user_agent_or_rule_literal_is_copied(self):
        ua = re.compile(r"\b[A-Za-z][\w.-]*/\d[\w.]*\b")
        for r in self.sig["frameworks"]:
            self.assertIsNone(ua.search(r["note"]), r["framework"])
        text = (ROOT / "site" / "osintia.json").read_text(encoding="utf-8")
        for marker in ("detection:", "condition:", "alert http", "sourcetype="):
            self.assertNotIn(marker, text)


if __name__ == "__main__":
    unittest.main()
