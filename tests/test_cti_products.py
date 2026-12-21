"""Analytic registers (scripts/cti_products.py and the six builders): indicators and warnings, key assumptions, collection
gaps, victimology, attribution history and the reader feedback form. Synthetic documents exercise each validator; the real
files must pass as they are."""
import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_attribution_history as BA  # noqa: E402
import build_collection_gaps as BCG  # noqa: E402
import build_feedback_form as BFF  # noqa: E402
import build_victimology as BV  # noqa: E402
import cti_products as P  # noqa: E402

META = {"tlp": "CLEAR", "as_of": "2026-12-21"}
IDS = {"FEED-X", "VULN-A", "SRC-B", "ACTOR-A", "CAMPAIGN-C"}


def iw(**kw):
    r = {"id": "IW-001", "kj": ["KJ1"], "pir": [], "direction": "raises", "signal": "s", "observe": {"feeds": ["FEED-X"], "logs": ""},
         "status": "not-observed", "last_checked": "2026-12-21", "evidence": [], "baseline": [], "confidence": "média"}
    r.update(kw)
    return r


class ReportParsingTests(unittest.TestCase):
    def test_key_judgments_come_from_the_main_report(self):
        kjs = P.report_kjs()
        self.assertGreaterEqual(len(kjs), 10)
        self.assertEqual(kjs[0]["id"], "KJ1")
        for k in kjs:
            self.assertTrue(k["text"] and k["probability"] and k["confidence"], k["id"])
            self.assertNotIn("<!--", k["text"])

    def test_parser_strips_number_markers(self):
        row = "| KJ9 | Texto <!--n:x-->15<!--/n--> entradas | alto | provável | moderada | base | ação |\n"
        kj = P.report_kjs(row)[0]
        self.assertEqual(kj["id"], "KJ9")
        self.assertIn("15 entradas", kj["text"])


class IndicatorTests(unittest.TestCase):
    def doc(self, *rows):
        return {"meta": META, "indicators": list(rows)}

    def test_balanced_register_passes(self):
        d = self.doc(iw(), iw(id="IW-002", direction="lowers"))
        self.assertEqual(P.validate_iw(d, ["KJ1"], [], IDS), [])

    def test_observed_needs_evidence_and_not_observed_must_not_carry_it(self):
        d = self.doc(iw(status="observed"), iw(id="IW-002", direction="lowers", evidence=["VULN-A"]))
        err = " ".join(P.validate_iw(d, ["KJ1"], [], IDS))
        self.assertIn("needs evidence", err)
        self.assertIn("must not carry evidence", err)

    def test_every_judgment_needs_both_directions(self):
        err = P.validate_iw(self.doc(iw()), ["KJ1"], [], IDS)
        self.assertTrue(any("lowers" in e for e in err), err)

    def test_unknown_refs_confidence_and_ids(self):
        d = self.doc(iw(id="IW-1", confidence="moderada", evidence=["NOPE"], status="observed", kj=["KJ99"]))
        err = " ".join(P.validate_iw(d, ["KJ1"], [], IDS))
        for frag in ("confidence", "NOPE", "KJ99", "IW-1"):
            self.assertIn(frag, err)

    def test_tlp_must_be_clear(self):
        d = {"meta": {**META, "tlp": "AMBER"}, "indicators": [iw(), iw(id="IW-002", direction="lowers")]}
        self.assertTrue(any("tlp" in e for e in P.validate_iw(d, ["KJ1"], [], IDS)))


class AssumptionTests(unittest.TestCase):
    def test_each_judgment_needs_a_grounded_assumption(self):
        ok = {"id": "KA-001", "kj": "KJ1", "assumption": "a", "basis": ["SRC-B"], "solidity": "frágil", "if_fails": "f", "test": "t"}
        self.assertEqual(P.validate_ka({"meta": META, "assumptions": [ok]}, ["KJ1"], IDS), [])
        bad = {**ok, "basis": [], "solidity": "forte"}
        err = " ".join(P.validate_ka({"meta": META, "assumptions": [bad]}, ["KJ1", "KJ2"], IDS))
        self.assertIn("basis", err)
        self.assertIn("solidity", err)
        self.assertIn("KJ2 has no assumption", err)


class CollectionGapTests(unittest.TestCase):
    def gap(self, **kw):
        r = {"id": "CG-001", "pir": "PIR-01", "unknown": "u", "why": "w", "collection_type": "feed", "collection_source": "s",
             "feeds": [], "priority": "alta", "status": "aberta", "review": "analista", "refs": [],
             "origin": [{"file": "data/pirs.json", "pointer": "x", "text": "gap text"}]}
        r.update(kw)
        return r

    def test_every_harvested_gap_must_be_registered(self):
        harvested = [{"file": "data/pirs.json", "pointer": "x", "text": "gap text"}, {"file": "data/pirs.json", "pointer": "y", "text": "other"}]
        err = P.validate_cg({"meta": META, "gaps": [self.gap()]}, ["PIR-01"], IDS, harvested)
        self.assertEqual(len([e for e in err if "not registered" in e]), 1)

    def test_vanished_origin_is_reported_unless_written_by_the_analyst(self):
        doc = {"meta": META, "gaps": [self.gap()]}
        self.assertTrue(any("no longer exists" in e for e in P.validate_cg(doc, ["PIR-01"], IDS, [])))
        doc["gaps"][0]["origin"][0]["kind"] = "analyst"
        self.assertEqual(P.validate_cg(doc, ["PIR-01"], IDS, []), [])

    def test_one_origin_maps_to_one_entry(self):
        doc = {"meta": META, "gaps": [self.gap(), self.gap(id="CG-002")]}
        self.assertTrue(any("already mapped" in e for e in P.validate_cg(doc, ["PIR-01"], IDS)))

    def test_sync_adds_new_origins_with_the_next_id(self):
        pirs = {p["id"]: p for p in P._rows(P.load("pirs"), "pirs")}
        doc = {"meta": META, "gaps": [self.gap(id="CG-007")]}
        new = {"file": "data/diamond-model.json", "pointer": "DM-X.gaps", "text": "Nenhuma telemetria de gateway LLM no Brasil",
               "context": "DM-X", "subject": "TOOL-X"}
        out, added = BCG.sync(copy.deepcopy(doc), [doc["gaps"][0]["origin"][0], new], pirs)
        self.assertEqual(added, 1)
        self.assertEqual(out["gaps"][-1]["id"], "CG-008")
        self.assertEqual(out["gaps"][-1]["review"], "pendente")
        self.assertIn(out["gaps"][-1]["pir"], pirs)


class VictimologyTests(unittest.TestCase):
    def test_region_names_in_portuguese_or_codes(self):
        self.assertEqual(BV.region_code("BR"), "BR")
        self.assertEqual(BV.region_code("Brasil"), "BR")
        self.assertEqual(BV.region_code("América Latina"), "LATAM")
        self.assertIsNone(BV.region_code("Atlântida"))

    def test_cells_must_match_their_records(self):
        doc = {"meta": META, "records": [{"id": "CAMPAIGN-C", "record": "CAMPAIGN-C", "pairs": [{"sector": P.NOT_STATED, "region": "BR"}]}],
               "cells": [{"sector": P.NOT_STATED, "region": "BR", "count": 2, "records": ["CAMPAIGN-C"]}]}
        self.assertTrue(any("count" in e for e in P.validate_victimology(doc, IDS)))
        doc["cells"][0]["count"] = 1
        self.assertEqual(P.validate_victimology(doc, IDS), [])

    def test_real_file_never_guesses(self):
        v = P.load("victimology")
        for r in v["records"]:
            for p in r["pairs"]:
                self.assertTrue(p["sector"] and p["region"])
            if not r["sectors"]:
                self.assertTrue(all(p["sector"] == P.NOT_STATED for p in r["pairs"]), r["id"])
        self.assertEqual(sum(c["count"] for c in v["cells"]), sum(len(r["pairs"]) for r in v["records"]))


class AttributionTests(unittest.TestCase):
    def test_history_must_end_at_the_current_value(self):
        doc = {"meta": META, "changes": [{"actor": "ACTOR-A", "date": "2026-11-01", "field": "nexus_country", "from": None, "to": "IR",
                                          "reason": "registro criado", "commit": "abc1234", "origin": "git"}]}
        self.assertEqual(P.validate_attribution(doc, {"ACTOR-A": {"nexus_country": "IR"}}), [])
        err = P.validate_attribution(doc, {"ACTOR-A": {"nexus_country": "KP"}})
        self.assertTrue(any("history ends" in e for e in err), err)

    def test_pending_entry_matches_its_later_commit(self):
        c = {"actor": "ACTOR-A", "field": "aliases", "from": None, "to": ["x"], "origin": "git"}
        self.assertEqual(BA.stale({"changes": [{**c, "commit": None}]}, {"changes": [{**c, "commit": "abc1234"}]}), [])
        self.assertTrue(BA.stale({"changes": []}, {"changes": [{**c, "commit": "abc1234"}]}))


class FeedbackFormTests(unittest.TestCase):
    def pirs(self):
        return P._rows(P.load("pirs"), "pirs")

    def test_form_lists_every_pir_and_has_no_email(self):
        text = BFF.render(self.pirs())
        self.assertEqual(P.validate_feedback(text, [p["id"] for p in self.pirs()]), [])
        self.assertTrue(P.validate_feedback(text + "\n# contato: alguem@example.org\n", [p["id"] for p in self.pirs()]))

    def test_committed_form_is_current(self):
        self.assertEqual((ROOT / ".github/ISSUE_TEMPLATE/feedback-inteligencia.yml").read_text(encoding="utf-8"), BFF.render(self.pirs()))


class RepositoryTests(unittest.TestCase):
    def test_all_registers_validate(self):
        self.assertEqual(P.validate_all(), [])

    def test_builders_are_in_sync(self):
        for name in ("build_indicators_warnings", "build_key_assumptions", "build_collection_gaps", "build_victimology", "build_feedback_form"):
            r = subprocess.run([sys.executable, f"scripts/{name}.py", "--check"], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, name + r.stdout + r.stderr)

    def test_site_payload_is_small_and_complete(self):
        p = P.site_payload()
        self.assertEqual({"kjs", "pirs", "iw", "ka", "cg", "repo"}, set(p))
        self.assertLess(len(json.dumps(p, ensure_ascii=False, separators=(",", ":"))), 400_000)

    def test_new_ids_are_in_the_collision_check(self):
        import assign_ids  # noqa: PLC0415
        for k in ("IW", "KA", "CG"):
            self.assertIn(k, assign_ids.KINDS)


if __name__ == "__main__":
    unittest.main()
