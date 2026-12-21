"""Structural STIX 2.1 validator (scripts/stix_validate.py) catches the mistakes TIPs reject."""

import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import stix_validate as V  # noqa: E402

U = "11111111-1111-4111-8111-111111111111"
U2 = "22222222-2222-4222-8222-222222222222"
TSV = "2026-12-21T00:00:00.000Z"


def good() -> dict:
    ind = {"type": "indicator", "spec_version": "2.1", "id": f"indicator--{U}", "created": TSV, "modified": TSV,
           "pattern": "[ipv4-addr:value = '198.51.100.7']", "pattern_type": "stix", "valid_from": TSV,
           "valid_until": "2027-03-21T00:00:00.000Z", "confidence": 70}
    inc = {"type": "incident", "spec_version": "2.1", "id": f"incident--{U2}", "created": TSV, "modified": TSV, "name": "x"}
    rel = {"type": "relationship", "spec_version": "2.1", "id": "relationship--33333333-3333-4333-8333-333333333333",
           "created": TSV, "modified": TSV, "relationship_type": "indicates", "source_ref": ind["id"], "target_ref": inc["id"]}
    return {"type": "bundle", "id": "bundle--44444444-4444-4444-8444-444444444444", "objects": [ind, inc, rel]}


class StructuralValidator(unittest.TestCase):
    def test_good_bundle_passes(self):
        self.assertEqual(V.structural(good()), [])

    def test_defanged_pattern_fails(self):
        b = good()
        b["objects"][0]["pattern"] = "[ipv4-addr:value = '198.51.100[.]7']"
        self.assertTrue(any("defanged" in e for e in V.structural(b)))

    def test_dangling_ref_and_bad_id(self):
        b = copy.deepcopy(good())
        b["objects"][2]["target_ref"] = "incident--55555555-5555-4555-8555-555555555555"
        b["objects"][1]["id"] = "campaign--" + U2
        errs = V.structural(b)
        self.assertTrue(any("not in bundle" in e for e in errs))
        self.assertTrue(any("id must be" in e for e in errs))

    def test_valid_until_before_valid_from(self):
        b = good()
        b["objects"][0]["valid_until"] = "2026-01-01T00:00:00.000Z"
        self.assertTrue(any("valid_until" in e for e in V.structural(b)))

    def test_custom_object_needs_extension(self):
        b = good()
        b["objects"].append({"type": "x-thing", "spec_version": "2.1", "id": "x-thing--" + U, "created": TSV, "modified": TSV})
        self.assertTrue(any("new-sdo" in e for e in V.structural(b)))


if __name__ == "__main__":
    unittest.main()
