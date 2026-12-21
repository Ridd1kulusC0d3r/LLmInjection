"""Actor -> incident links by rule (scripts/link_actor_incidents.py)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import link_actor_incidents as L  # noqa: E402
from common import load_data  # noqa: E402

SRC = [{"id": "SRC-A", "url": "https://a.example/r"}, {"id": "SRC-B", "url": "https://b.example/r"}]


def actor(**kw):
    return {"id": "ACTOR-X", "name": "Zephyr Panda", "aliases": [], "summary": "", "sources": [{"url": "https://a.example/r"}], **kw}


class Rule(unittest.TestCase):
    def test_name_plus_shared_source_links(self):
        inc = {"id": "INCIDENT-1", "name": "Case", "summary": "Zephyr Panda did it.", "source_ids": ["SRC-A"]}
        self.assertEqual([f["source"] for f in L.find([actor()], [inc], [], [], SRC)], ["ACTOR-X"])

    def test_name_alone_is_not_enough(self):
        inc = {"id": "INCIDENT-1", "name": "Case", "summary": "a name match only with Zephyr Panda", "source_ids": ["SRC-B"]}
        self.assertEqual(L.find([actor()], [inc], [], [], SRC), [])

    def test_actor_record_naming_the_incident_counts(self):
        inc = {"id": "INCIDENT-1", "name": "FROSTBITE loader", "summary": "attributed to Zephyr Panda", "source_ids": ["SRC-B"]}
        a = actor(summary="Zephyr Panda deploys FROSTBITE.")
        self.assertEqual(len(L.find([a], [inc], [], [], SRC)), 1)

    def test_repository_has_every_rule_link(self):
        rels = load_data("relationships")
        found = L.find(load_data("actors"), load_data("incidents"), load_data("campaigns"), rels, load_data("sources"))
        self.assertEqual(L.missing(found, rels), [])
        self.assertTrue(all(int(r["id"][4:]) >= 1100 for r in rels
                            if r["relationship"] == L.REL_TYPE and r["target"].startswith("INCIDENT-")))


if __name__ == "__main__":
    unittest.main()
