import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_graph  # noqa: E402

TS = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z$")


class StixBundleTest(unittest.TestCase):
    def setUp(self):
        self.objects = build_graph.stix_bundle(build_graph.graph())["objects"]

    def test_identity_marking_and_extension(self):
        types = {o["type"] for o in self.objects}
        self.assertIn("identity", types)
        self.assertIn("extension-definition", types)
        for o in self.objects:
            if o["type"] != "identity":
                self.assertEqual(o.get("created_by_ref"), build_graph.IDENTITY, o["id"])
            self.assertEqual(o.get("object_marking_refs"), [build_graph.TLP_CLEAR], o["id"])
            if o["type"].startswith("x-"):
                self.assertEqual(o["extensions"][build_graph.EXTENSION]["extension_type"], "new-sdo")

    def test_timestamps_and_refs(self):
        ids = {o["id"] for o in self.objects}
        for o in self.objects:
            self.assertRegex(o["created"], TS)
            self.assertGreaterEqual(o["modified"], o["created"])
            if o["type"] == "relationship":
                self.assertIn(o["source_ref"], ids)
                self.assertIn(o["target_ref"], ids)
                self.assertNotIn(o["relationship_type"], ("conducts", "mitigated-by", "uses-tool"))

    def test_sources_carry_links(self):
        src = [o for o in self.objects if o["type"] == "x-llminjection-source"]
        self.assertTrue(src)
        self.assertTrue(all(o.get("external_references", [{}])[0].get("url") for o in src))


if __name__ == "__main__":
    unittest.main()
