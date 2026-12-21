import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_explorer_data as bx  # noqa: E402
import build_static_pages  # noqa: E402
import release_notes_view as rn  # noqa: E402


class ExplorerDataTest(unittest.TestCase):
    def test_check_is_clean(self):
        self.assertEqual(bx.check(), [])

    def test_search_index_covers_every_entity_type(self):
        rows = bx.search_index()["rows"]
        types = {r["t"] for r in rows}
        for t in ("tool", "actor", "campaign", "incident", "vulnerability", "detection", "source", "dossier", "pir", "ach", "diamond"):
            self.assertIn(t, types)
        self.assertTrue(all(r["h"].startswith("#") for r in rows))
        self.assertEqual(len({r["i"] for r in rows}), len(rows))

    def test_analysis_ach_survivors_hold_the_preferred_hypothesis(self):
        a = bx.analysis()
        self.assertTrue(a["pirs"] and a["ach"] and a["diamonds"])
        for x in a["ach"]:
            best = max(x["scores"].values())
            self.assertTrue(all(x["scores"][h] == best for h in x["survivors"]))
            self.assertIn(x["conclusion"]["preferred"], x["survivors"])

    def test_actors_by_country_places_every_actor_once_and_keeps_the_caveat(self):
        c = bx.actors_by_country()
        seen = [i for g in [*c["countries"], c["unattributed"]] for i in g.get("actors", [])]
        self.assertEqual(sorted(seen), sorted(c["actors"]))
        self.assertIn("não", c["caveat_pt"])
        self.assertEqual(c["no_regional_pt"], "Impacto regional não demonstrado nas fontes consultadas.")
        for r in c["actors"].values():
            if r["nexus_country"]:
                self.assertTrue(r["attribution_basis"], r["id"])

    def test_provisional_grouping_when_the_contract_is_missing(self):
        actors = [{"id": "ACTOR-A", "name": "A", "nexus": "China-nexus espionage"}, {"id": "ACTOR-B", "name": "B", "nexus": "Unattributed"}]
        real = bx._rows

        def rows(name):
            return actors if name == "actors.json" else real(name)

        with tempfile.TemporaryDirectory() as d, mock.patch.object(bx, "_rows", rows), mock.patch.object(bx, "DATA", Path(d)):
            c = bx.actors_by_country()
        self.assertEqual(c["mode"], "provisional-from-nexus-text")
        self.assertEqual([g["country"] for g in c["countries"]], ["CN"])
        self.assertEqual(c["unattributed"]["actors"], ["ACTOR-B"])

    def test_whats_new_lists_records_with_dates(self):
        diff = {"baseline": "2026-11-01", "current": "2026-12-21", "datasets": {"actors.json": {
            "added": [next(iter(bx._rows("actors.json")))["id"]], "removed": ["ACTOR-GONE"], "changed": []}}}
        w = bx.whats_new(diff)
        st = {i["status"] for i in w["items"]}
        self.assertEqual(st, {"added", "removed"})
        added = next(i for i in w["items"] if i["status"] == "added")
        self.assertTrue(added["href"].startswith("#") and added["label"])

    def test_write_emits_site_files_and_api_export(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            (out / "api" / "v1").mkdir(parents=True)
            (out / "api" / "v1" / "index.json").write_text("{}", encoding="utf-8")
            names = bx.write(out, None)
            for n in ("analysis.json", "search-index.json", "geo-view.json", "explorer-summary.json", "release-notes-view.json"):
                self.assertIn(n, names)
                json.loads((out / n).read_text(encoding="utf-8"))
            self.assertIn("analysis.json", json.loads((out / "api" / "v1" / "index.json").read_text())["generated_exports"])
            self.assertIn("counts", json.loads((out / "explorer-summary.json").read_text())["stats"])


class ReleaseNotesViewTest(unittest.TestCase):
    def test_markdown_becomes_html_without_raw_markup(self):
        h = rn.md_html("## T\n\nText **bold** `code`.\n\n- a\n  - b\n- c\n\n| x | y |\n|---|---|\n| 1 | 2 |\n")
        self.assertIn("<h4>T</h4>", h)
        self.assertIn("<ul><li>a<ul><li>b</li></ul></li><li>c</li></ul>", h)
        self.assertIn("<td>1</td>", h)
        self.assertNotIn("**", h)
        self.assertNotIn("|", h)

    def test_html_in_data_is_escaped(self):
        self.assertNotIn("<script", rn.md_html("<script>alert(1)</script> [x](javascript:alert(1))"))
        self.assertIn('href="#"', rn.md_html("[x](javascript:alert(1))"))

    def test_view_has_both_languages_and_known_kinds(self):
        v = rn.view()
        self.assertTrue(v["scope"]["pt"] and v["scope"]["en"])
        for n in v["notes"]:
            self.assertTrue(set(n["kinds"]) <= set(rn.KINDS))
            self.assertTrue(n["body_html"]["pt"] and n["body_html"]["en"])
        self.assertEqual([n["date"] for n in v["notes"]], sorted((n["date"] for n in v["notes"]), reverse=True))


class NewStaticPagesTest(unittest.TestCase):
    def test_new_pages_render(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            build_static_pages.build(out)
            st = out / "static"
            for name in ("analysis.html", "actors-by-country.html", "method.html", "release-notes.html"):
                text = (st / name).read_text(encoding="utf-8")
                self.assertNotIn("<script", text)
                self.assertIn(f"static/{name}", (out / "sitemap.xml").read_text(encoding="utf-8"))
            geo = (st / "actors-by-country.html").read_text(encoding="utf-8")
            self.assertIn("não é um ranking", geo)
            self.assertIn('id="ach"', (st / "analysis.html").read_text(encoding="utf-8"))
            self.assertIn("ICD 203", (st / "method.html").read_text(encoding="utf-8"))
            notes = (st / "release-notes.html").read_text(encoding="utf-8")
            self.assertNotIn("**", notes)
            self.assertIn("<table>", notes.replace('<table class="tbl">', "<table>"))


if __name__ == "__main__":
    unittest.main()
