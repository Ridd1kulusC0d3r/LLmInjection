"""The generated Wazuh rules fire on every Sigma positive fixture and on no negative one.

Each compiled rule is a map of Wazuh field -> PCRE2 regex; this test evaluates them with Python's re (the regex
features used, lookaheads and alternation, behave the same in PCRE2) against the fixture events after mapping
Sigma field names to Wazuh fields. Fixture paths use single backslashes; the rules also accept doubled ones.
"""

import json
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_wazuh as bw  # noqa: E402


def fires(fields: dict[str, str], event: dict[str, str]) -> bool:
    for field, rx in fields.items():
        value = event.get(field)
        if value is None or not re.search(rx, str(value)):
            return False
    return True


class WazuhRules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.xml, cls.coverage, cls.compiled = bw.build_rules()

    def test_xml_is_well_formed_and_ids_unique(self):
        root = ET.fromstring(self.xml)
        ids = [r.get("id") for r in root.iter("rule")]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(bw.BASE_ID <= int(i) < bw.IOC_BASE_ID for i in ids))
        ET.fromstring(bw.ioc_rules())

    def test_converted_rules_agree_with_sigma_fixtures(self):
        converted = {c[1] for c in self.coverage if c[2].startswith("converted")}
        self.assertGreaterEqual(len(converted), 7)
        for name in sorted(converted):
            fixture = ROOT / "tests/sigma" / (Path(name).stem + ".json")
            if not fixture.exists():
                continue
            fx = json.loads(fixture.read_text(encoding="utf-8"))
            rule = bw.load_rule(bw.SIGMA / name)
            _, mapping = bw.LOGSOURCES[rule["logsource"]["category"]]
            mine = [c["fields"] for c in self.compiled if c["sigma"] == name]
            for kind, expected in (("positive", True), ("negative", False)):
                for i, ev in enumerate(fx.get(kind, [])):
                    event = {mapping[k]: v for k, v in ev.items() if k in mapping}
                    with self.subTest(rule=name, kind=kind, index=i):
                        self.assertEqual(any(fires(f, event) for f in mine), expected)

    def test_doubled_backslashes_still_match(self):
        rx = bw.merge_field([(bw.value_regex("\\opencode.exe", ["endswith"]), False)])
        self.assertTrue(re.search(rx, "C:\\\\Users\\\\bob\\\\opencode.exe"))
        self.assertTrue(re.search(rx, "C:\\Users\\bob\\opencode.exe"))

    def test_lists_are_refanged_and_without_wildcards(self):
        lists = bw.build_lists()
        body = "".join(lists.values())
        self.assertNotIn("[.]", body)
        self.assertNotIn("*.", body)

    def test_committed_files_are_current(self):
        for rel, content in bw.render().items():
            with self.subTest(file=rel):
                self.assertEqual((bw.OUT / rel).read_text(encoding="utf-8"), content,
                                 "run python3 scripts/build_wazuh.py")


if __name__ == "__main__":
    unittest.main()
