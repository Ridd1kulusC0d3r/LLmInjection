"""Evidence vs confidence, AI-role evidence, Admiralty grading, actor attribution, detection status and counts."""

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_stats  # noqa: E402
import detection_maturity  # noqa: E402
import tradecraft  # noqa: E402
import validate_intel  # noqa: E402

SOURCES = [
    {"id": "SRC-A", "type": "source", "publisher": "Vendor One", "grade": "A", "reliability": "B", "credibility": 2, "role": "threat-report"},
    {"id": "SRC-B", "type": "source", "publisher": "Vendor Two", "grade": "A", "reliability": "B", "credibility": 2, "role": "threat-report"},
    {"id": "SRC-A2", "type": "source", "publisher": "Vendor One", "grade": "A", "reliability": "B", "credibility": 2, "role": "threat-research"},
]


def campaign(**kw):
    rec = {"id": "CAMPAIGN-T", "type": "campaign", "name": "t", "evidence_status": "observed", "confidence": "moderate",
           "summary": "a test campaign record", "source_ids": ["SRC-A"], "ai_role_basis": "label-only", "ai_role_evidence": ["SRC-A"]}
    rec.update(kw)
    return rec


def actor(**kw):
    rec = {"id": "ACTOR-T", "type": "actor", "name": "t", "nexus": "China", "nexus_country": "CN", "nexus_type": "state-aligned",
           "attribution_basis": "Vendor attribution (Vendor One): country nexus as stated in the report.",
           "attribution_confidence": "moderate", "ai_role": ["tooling-development"], "evidence_status": "observed",
           "confidence": "moderate", "summary": "a test actor record", "sources": [{"title": "t", "publisher": "Vendor One", "grade": "A", "url": "https://example.org/a"}]}
    rec.update(kw)
    return rec


def errors(**datasets):
    base = {"sources": copy.deepcopy(SOURCES), "actors": [], "campaigns": [], "incidents": [], "relationships": []}
    base.update(datasets)
    lanes = base.pop("lanes", {"lanes": []})
    return validate_intel.check_tradecraft(base, lanes)


class ConfidenceRules(unittest.TestCase):
    def test_valid_records_pass(self):
        self.assertEqual(errors(campaigns=[campaign()], actors=[actor()]), [])

    def test_legacy_confidence_is_rejected(self):
        self.assertTrue(any("ICD 203" in e for e in errors(campaigns=[campaign(confidence="confirmed")])))

    def test_unknown_evidence_status_is_rejected(self):
        self.assertTrue(any("evidence_status" in e for e in errors(campaigns=[campaign(evidence_status="confirmed")])))

    def test_single_publisher_high_needs_a_basis(self):
        self.assertTrue(any("single publisher" in e for e in errors(campaigns=[campaign(confidence="high")])))
        # two reports from the same publisher are still one publisher
        same = campaign(confidence="high", source_ids=["SRC-A", "SRC-A2"], ai_role_evidence=["SRC-A"])
        self.assertTrue(any("single publisher" in e for e in errors(campaigns=[same])))
        based = campaign(confidence="high", confidence_basis="Single publisher, but it is the affected party's own disclosure.")
        self.assertEqual(errors(campaigns=[based]), [])
        two = campaign(confidence="high", source_ids=["SRC-A", "SRC-B"])
        self.assertEqual(errors(campaigns=[two]), [])

    def test_relationship_rule_uses_evidence_sources(self):
        rel = {"id": "REL-T", "type": "relationship", "source": "a", "relationship": "uses", "target": "b",
               "evidence_status": "observed", "confidence": "high", "evidence_sources": ["SRC-A"]}
        self.assertTrue(errors(relationships=[rel]))
        rel["evidence_sources"] = ["SRC-A", "SRC-B"]
        self.assertEqual(errors(relationships=[rel]), [])


class AiRoleEvidenceRules(unittest.TestCase):
    def test_fields_are_required(self):
        rec = campaign()
        del rec["ai_role_evidence"]
        self.assertTrue(any("ai_role_evidence is required" in e for e in errors(campaigns=[rec])))
        self.assertTrue(any("ai_role_basis" in e for e in errors(campaigns=[campaign(ai_role_basis="vibes")])))

    def test_evidence_must_resolve(self):
        self.assertTrue(any("unknown source" in e for e in errors(campaigns=[campaign(ai_role_evidence=["SRC-NOPE"])])))

    def test_basis_must_agree_with_case_lanes(self):
        lane = {"lanes": [{"id": "x", "cases": [{"id": "CAMPAIGN-T", "ai_role": "code-generation", "runtime_ai_confirmed": True}]}]}
        self.assertTrue(any("label-only" in e for e in errors(campaigns=[campaign()], lanes=lane)))
        self.assertTrue(any("runtime-observed" in e for e in errors(campaigns=[campaign(ai_role_basis="source-stated")], lanes=lane)))
        self.assertEqual(errors(campaigns=[campaign(ai_role_basis="runtime-observed")], lanes=lane), [])
        self.assertTrue(any("needs a case-lane review" in e for e in errors(campaigns=[campaign(ai_role_basis="source-stated")])))

    def test_rule_derives_basis(self):
        ctx = type("C", (), {"lanes": {"X": [{"ai_role": "none-confirmed", "runtime_ai_confirmed": False}],
                                       "Y": [{"ai_role": "code-generation", "runtime_ai_confirmed": False}]}})()
        self.assertEqual(tradecraft.ai_role_basis("X", ctx), "not-shown")
        self.assertEqual(tradecraft.ai_role_basis("Y", ctx), "source-stated")
        self.assertEqual(tradecraft.ai_role_basis("Z", ctx), "label-only")


class ActorAttributionRules(unittest.TestCase):
    def test_constraints(self):
        self.assertTrue(any("ISO 3166" in e for e in errors(actors=[actor(nexus_country="XX")])))
        self.assertTrue(any("needs a nexus_country" in e for e in errors(actors=[actor(nexus_country=None, attribution_confidence="low")])))
        self.assertTrue(any("unattributed actor" in e for e in errors(actors=[actor(nexus_type="unattributed")])))
        self.assertTrue(any("must be low" in e for e in errors(actors=[actor(nexus_country=None, nexus_type="criminal")])))
        self.assertTrue(any("two publishers" in e for e in errors(actors=[actor(attribution_confidence="high")])))
        missing = actor()
        del missing["attribution_basis"]
        self.assertTrue(any("missing attribution_basis" in e for e in errors(actors=[missing])))

    def derive(self, nexus, summary="An actor used a model.", publishers=("Vendor One",)):
        ctx = tradecraft.Context({"sources": [], "case-lanes": {"lanes": []}})
        rec = {"type": "actor", "nexus": nexus, "summary": summary,
               "sources": [{"publisher": p, "url": f"https://example.org/{i}"} for i, p in enumerate(publishers)]}
        return tradecraft.actor_attribution(rec, ctx)

    def test_rules(self):
        self.assertEqual(self.derive("China")["nexus_country"], "CN")
        self.assertEqual(self.derive("China")["nexus_type"], "state-aligned")
        self.assertEqual(self.derive("Iran", "the Iranian state-sponsored actor")["nexus_type"], "state-sponsored")
        self.assertEqual(self.derive("North Korea nexus")["nexus_country"], "KP")
        crim = self.derive("Cambodia-based, financially motivated (Microsoft)")
        self.assertEqual((crim["nexus_country"], crim["nexus_type"]), ("KH", "criminal"))
        loc = self.derive("China (report: Chinese-speaking operators likely residing in a city)")
        self.assertEqual((loc["nexus_type"], loc["attribution_confidence"]), ("other", "low"))
        none = self.derive("Unattributed, financially motivated (UK-based per the vendor)")
        self.assertEqual((none["nexus_country"], none["nexus_type"], none["attribution_confidence"]), (None, "criminal", "low"))
        self.assertEqual(self.derive("Not stated in report")["nexus_type"], "unattributed")
        self.assertEqual(self.derive("Not stated in report (single French-speaking hacktivist actor)")["nexus_type"], "hacktivist")
        self.assertIn("Government attribution", self.derive("Russia", publishers=("CISA, NSA, FBI",))["attribution_basis"])


class AdmiraltyRules(unittest.TestCase):
    def test_role_and_grade_floor(self):
        self.assertEqual(tradecraft.admiralty({"role": "security-advisory", "grade": "A"}, False), ("A", 2))
        self.assertEqual(tradecraft.admiralty({"role": "threat-report", "grade": "A"}, False), ("B", 2))
        self.assertEqual(tradecraft.admiralty({"role": "threat-research", "grade": "C"}, False), ("C", 2))
        self.assertEqual(tradecraft.admiralty({"role": "aggregator", "grade": "B"}, False), ("D", 6))
        self.assertEqual(tradecraft.admiralty({"role": "journalism", "grade": "C"}, True), ("C", 1))
        self.assertEqual(tradecraft.admiralty({"role": "never-seen", "grade": "A"}, False), ("F", 6))

    def test_validator(self):
        bad = copy.deepcopy(SOURCES)
        bad[0]["reliability"], bad[1]["credibility"] = "G", 7
        bad.append({"id": "SRC-AGG", "publisher": "x", "role": "aggregator", "reliability": "B", "credibility": 6})
        errs = errors(sources=bad)
        self.assertTrue(any("reliability must be A-F" in e for e in errs))
        self.assertTrue(any("credibility must be" in e for e in errs))
        self.assertTrue(any("aggregator" in e for e in errs))

    def test_repository_distribution(self):
        sources = json.loads((ROOT / "data" / "sources.json").read_text(encoding="utf-8"))
        share_a = sum(s["reliability"] == "A" for s in sources) / len(sources)
        self.assertLess(share_a, 0.5, "reliability A should stay a minority (critique P0-3)")


class SplitRules(unittest.TestCase):
    def ctx(self, role="threat-report"):
        srcs = [{"id": "SRC-X", "publisher": "P", "role": role, "url": "https://example.org/x"}]
        return tradecraft.Context({"sources": srcs, "case-lanes": {"lanes": []}})

    def test_single_publisher_confirmed_becomes_observed_moderate(self):
        out = tradecraft.split_confidence({"confidence": "confirmed", "source_ids": ["SRC-X"]}, "campaigns", self.ctx(), set())
        self.assertEqual(out, {"evidence_status": "observed", "confidence": "moderate"})

    def test_first_party_disclosure_keeps_high_with_basis(self):
        out = tradecraft.split_confidence({"confidence": "confirmed", "source_ids": ["SRC-X"]}, "incidents", self.ctx("incident-disclosure"), set())
        self.assertEqual(out["confidence"], "high")
        self.assertIn("SRC-X", out["confidence_basis"])

    def test_research_incident_is_demonstrated(self):
        rec = {"confidence": "high", "status": "research", "source_ids": ["SRC-X"]}
        self.assertEqual(tradecraft.split_confidence(rec, "incidents", self.ctx(), set())["evidence_status"], "demonstrated")

    def test_mapping_relationship_is_assessed_and_press_only_is_reported(self):
        rel = {"confidence": "confirmed", "relationship": "detects", "source": "DET-AI-001", "evidence_sources": ["SRC-X"]}
        self.assertEqual(tradecraft.split_confidence(rel, "relationships", self.ctx(), set())["evidence_status"], "assessed")
        rec = {"confidence": "confirmed", "source_ids": ["SRC-X"]}
        self.assertEqual(tradecraft.split_confidence(rec, "campaigns", self.ctx("journalism"), set())["evidence_status"], "reported")

    def test_vulnerability_mapping_and_advisory_basis(self):
        vc = tradecraft.vulnerability_confidence
        self.assertEqual(vc({"confidence": "medium", "source_ids": ["SRC-X"]}, self.ctx()), {"confidence": "moderate"})
        self.assertEqual(vc({"confidence": "confirmed", "source_ids": ["SRC-X"]}, self.ctx()), {"confidence": "moderate"})
        out = vc({"confidence": "confirmed", "source_ids": ["SRC-X"]}, self.ctx("security-advisory"))
        self.assertEqual(out["confidence"], "high")
        self.assertIn("SRC-X", out["confidence_basis"])
        self.assertEqual(vc({"confidence": "moderate", "source_ids": ["SRC-X"]}, self.ctx()), {"confidence": "moderate"})

    def test_no_legacy_confidence_left(self):
        legacy = set(tradecraft.LEGACY_CONFIDENCE) - set(tradecraft.CONFIDENCE)
        d = tradecraft.load_all()
        self.assertFalse({v["confidence"] for v in d["vulnerabilities"]} & legacy)
        for section in tradecraft.LANDSCAPE_SECTIONS:
            self.assertFalse({i.get("confidence") for i in d["threat-landscape-2026"][section]} & legacy, section)

    def test_validator_rejects_legacy_vulnerability_confidence(self):
        self.assertIn("confirmed", validate_intel.LEGACY_CONFIDENCE)
        self.assertNotIn("confirmed", validate_intel.CONFIDENCE)

    def test_repository_data_is_migrated(self):
        before = tradecraft.load_all()
        after = tradecraft.apply(before)
        for name in tradecraft.NAMES:
            self.assertEqual(tradecraft.dumps(after[name]), (tradecraft.DATA / tradecraft.NAMES[name]).read_text(encoding="utf-8"),
                             f"{name} is stale: run python3 scripts/tradecraft.py")


class DetectionStatus(unittest.TestCase):
    def test_n0_carries_no_severity(self):
        err = validate_intel.detection_severity_errors
        self.assertTrue(err({"id": "DET-AI-X", "maturity_level": "N0", "severity": "high"}))
        self.assertEqual(err({"id": "DET-AI-X", "maturity_level": "N0"}), [])
        self.assertTrue(err({"id": "DET-AI-X", "maturity_level": "N1"}))
        self.assertEqual(err({"id": "DET-AI-X", "maturity_level": "N2", "severity": "medium"}), [])
        for d in json.loads((ROOT / "data/detections.json").read_text(encoding="utf-8")):
            self.assertEqual(err(d), [], d["id"])

    def test_status_follows_level(self):
        dets = [{"id": "DET-AI-001", "status": "specification", "hypothesis": "h"}]
        out = detection_maturity.with_levels(dets, {"DET-AI-001": "N2"})
        self.assertEqual(out[0]["status"], "tested")
        self.assertEqual(list(out[0]), ["id", "status", "maturity_level", "hypothesis"])

    def test_repository_detections_match_computed_levels(self):
        dets = json.loads((ROOT / "data" / "detections.json").read_text(encoding="utf-8"))
        levels = detection_maturity.derived_levels()
        for det in dets:
            self.assertEqual(det["maturity_level"], levels[det["id"]], det["id"])
            self.assertEqual(det["status"], detection_maturity.STATUS[det["maturity_level"]], det["id"])


class Counts(unittest.TestCase):
    def test_files_are_current(self):
        d = build_stats.load_all()
        self.assertEqual(build_stats.render(build_stats.stats(d)), build_stats.STATS.read_text(encoding="utf-8"), "run python3 scripts/build_stats.py")
        self.assertEqual(build_stats.render(build_stats.by_country(d)), build_stats.BY_COUNTRY.read_text(encoding="utf-8"), "run python3 scripts/build_stats.py")

    def test_actors_by_country_contract(self):
        data = json.loads(build_stats.BY_COUNTRY.read_text(encoding="utf-8"))
        self.assertEqual(set(data) - {"generated_by"}, {"as_of", "countries", "unattributed"})
        keys = {"actors", "actor_count", "campaign_count", "incident_count", "ai_roles"}
        for row in data["countries"]:
            self.assertEqual(set(row), keys | {"country"})
            self.assertIn(row["country"], tradecraft.ISO_3166_ALPHA2)
            self.assertEqual(row["actor_count"], len(row["actors"]))
        self.assertEqual(set(data["unattributed"]), keys)
        actors = json.loads((ROOT / "data" / "actors.json").read_text(encoding="utf-8"))
        total = sum(r["actor_count"] for r in data["countries"]) + data["unattributed"]["actor_count"]
        self.assertEqual(total, len(actors))

    def test_readme_counts_come_from_stats(self):
        stats = json.loads(build_stats.STATS.read_text(encoding="utf-8"))
        self.assertEqual(stats["counts"]["actors"], len(json.loads((ROOT / "data" / "actors.json").read_text(encoding="utf-8"))))


if __name__ == "__main__":
    unittest.main()
