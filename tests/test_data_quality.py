import json
import tempfile
import unittest
from pathlib import Path

from scripts import data_quality as dq


def write(root, name, rows):
    (root / "data" / f"{name}.json").write_text(json.dumps({name: rows}), encoding="utf-8")


class DataQualityTest(unittest.TestCase):
    def fixture(self, root):
        (root / "data").mkdir()
        write(root, "sources", [
            {"id": "SRC-A", "publisher": "Pub A", "url": "https://a.example/x", "last_verified": "2026-12-01"},
            {"id": "SRC-B", "publisher": "Pub A", "url": "https://a.example/y", "last_verified": "2026-06-01"},
            {"id": "SRC-C", "publisher": "Pub C", "url": "https://c.example/", "last_verified": "2025-01-01"},
        ])
        write(root, "actors", [{"id": "ACTOR-1", "evidence_status": "observed", "confidence": "moderate",
                                "attribution_basis": "x", "last_verified": "2026-12-01",
                                "sources": [{"url": "https://www.a.example/x/", "publisher": "Pub A"},
                                            {"url": "https://other.example/", "publisher": "Other"}]}])
        write(root, "campaigns", [
            {"id": "CAMPAIGN-1", "evidence_status": "observed", "confidence": "moderate", "ai_role_evidence": "x",
             "source_ids": ["SRC-A", "SRC-B"]},
            {"id": "CAMPAIGN-2", "evidence_status": "", "confidence": "low", "ai_role_evidence": "x",
             "source_ids": ["SRC-C"]},
        ])
        write(root, "incidents", [])
        write(root, "tools", [{"id": "TOOL-1", "source_ids": ["SRC-A", "SRC-C"], "malicious_use_evidence": None}])
        write(root, "vulnerabilities", [])
        write(root, "relationships", [{"source": "ACTOR-1", "target": "CAMPAIGN-1"}])

    def test_metrics(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            iocs = [{"indicator": "a", "status": "active", "valid_until": "2027-01-01"},
                    {"indicator": "b", "status": "expired", "valid_until": "2026-10-01"},
                    {"indicator": "c", "status": "active", "valid_until": ""}]
            out, errors = dq.measure(root, as_of="2026-12-21", iocs=iocs)
            self.assertEqual(errors, [])
            c = out["datasets"]["campaigns"]
            self.assertEqual((c["single_source"], c["single_publisher"]), (1, 2))  # SRC-A and SRC-B share a publisher
            self.assertEqual(c["orphan_ids"], ["CAMPAIGN-2"])
            self.assertEqual(c["missing_evidence_records"], [{"id": "CAMPAIGN-2", "missing": ["evidence_status"]}])
            a = out["datasets"]["actors"]
            self.assertEqual((a["single_source"], a["single_publisher"]), (0, 0))  # URL matched to SRC-A + one unknown URL
            self.assertEqual(out["datasets"]["tools"]["missing_evidence"], 1)
            self.assertEqual(out["publisher_concentration"]["top"][0], {"publisher": "Pub A", "citations": 4, "share": 0.571})
            self.assertEqual(out["verification_age"]["sources"]["buckets"],
                             {"0-90": 1, "91-180": 0, "181-365": 1, ">365": 1, "missing": 0})
            self.assertEqual(out["iocs"]["past_valid_until"], 1)
            self.assertEqual(out["summary"]["records"], 4)

    def test_hard_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            write(root, "incidents", [{"id": "INCIDENT-1", "evidence_status": "observed", "confidence": "low",
                                       "ai_role_evidence": "x", "source_ids": ["SRC-NOPE"]}])
            iocs = [{"indicator": "z", "status": "active", "valid_until": "2026-01-01"}]
            _, errors = dq.measure(root, as_of="2026-12-21", iocs=iocs)
            self.assertTrue(any("unknown source SRC-NOPE" in e for e in errors))
            self.assertTrue(any("still marked active" in e for e in errors))

    def test_repository_report_in_sync(self):
        self.assertEqual(dq.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
