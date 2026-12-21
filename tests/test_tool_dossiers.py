import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_tool_dossiers as btd  # noqa: E402


class ToolDossierTests(unittest.TestCase):
    def test_all_dossiers_valid(self):
        self.assertEqual(btd.check(), [])

    def test_slugs_match_exposure(self):
        exp = btd.exposure()
        untracked = {t["dossier_slug"] for t in json.loads((btd.ROOT / "data" / "tools.json").read_text(encoding="utf-8"))
                     if t.get("dossier_slug") and t.get("exposure_slug", "") is None}
        for d in btd.dossiers():
            if d["meta"]["slug"] not in untracked:
                self.assertIn(d["meta"]["slug"], exp)

    def test_render_and_index(self):
        with tempfile.TemporaryDirectory() as t:
            pages = btd.build(Path(t))
            self.assertIn("dossiers.html", pages)
            idx = json.loads((Path(t) / "dossiers.json").read_text(encoding="utf-8"))
            self.assertEqual(len(idx["index"]), len(btd.dossiers()))
            for x in idx["index"]:
                html = (Path(t) / x["page"]).read_text(encoding="utf-8")
                self.assertIn("Modelo Diamond", html)
                self.assertNotIn("<script", html.lower())

    def test_bad_patterns_flagged(self):
        flagged = [why for rx, why in btd.BAD if rx.search("C2 at 203.0.113.7 senha: hunter2")]
        self.assertIn("undefanged IPv4", flagged)
        self.assertIn("credential-looking text", flagged)
        self.assertFalse(btd.BAD[0][0].search("203.0.113[.]7"))
        self.assertFalse(btd._public_ip("127.0.0.1"))
        self.assertFalse(btd._public_ip("10.0.0.5"))
        self.assertTrue(btd._public_ip("8.8.8.8"))


if __name__ == "__main__":
    unittest.main()


def test_lineage_follows_derived_from_edges():
    """Every derived-from edge between two tools shows up in the lineage map, with the parent and the chain root."""
    import build_tool_dossiers as b
    rels = [r for r in json.loads((ROOT / "data" / "relationships.json").read_text(encoding="utf-8"))
            if r.get("relationship") == "derived-from" and r["source"].startswith("TOOL-") and r["target"].startswith("TOOL-")]
    lin = b.lineage(b.dossiers())
    for r in rels:
        assert lin[r["source"]]["parent"] == r["target"]
        assert r["source"] in lin[r["target"]]["children"]
        assert lin[r["source"]]["root"] == lin[r["target"]]["root"]
