"""Assertions for examples/skill_reference_audit.py (digest 2026-12-19, Bloom Security skill rotsquatting)."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

import skill_reference_audit as s  # noqa: E402

SKILL = (
    "To set up the pipeline, run `pip install pdfkit-pro==2.1`.\n"
    "To validate the config, run `npx -y cfg-validate-x`.\n"
    "Also `pip install requests`. Docs: https://pdfkit-pro.dev/docs and https://github.com/acme/tools\n"
)


class SkillReferenceAuditTests(unittest.TestCase):
    def test_extracts_packages_with_ecosystem_and_strips_version(self):
        refs = s.references(SKILL)
        self.assertIn(("pypi", "pdfkit-pro"), refs)
        self.assertIn(("npm", "cfg-validate-x"), refs)
        self.assertIn(("url", "pdfkit-pro.dev/docs"), refs)

    def test_flag_is_not_taken_as_package_and_line_break_ends_command(self):
        names = [n for _, n in s.references(SKILL)]
        self.assertNotIn("-y", names)
        self.assertNotIn("Also", names)

    def test_allowlisted_references_pass_and_others_are_flagged(self):
        r = s.audit(SKILL, {"pypi": ["requests"], "url": ["github.com/acme"]})
        self.assertTrue(r["suspicious"])
        self.assertNotIn(("pypi", "requests"), r["not_allowlisted"])
        self.assertNotIn(("url", "github.com/acme/tools"), r["not_allowlisted"])
        self.assertIn(("pypi", "pdfkit-pro"), r["not_allowlisted"])

    def test_fully_allowlisted_skill_is_clean(self):
        r = s.audit("Run `pip install requests`.", {"pypi": ["requests"]})
        self.assertFalse(r["suspicious"])


if __name__ == "__main__":
    unittest.main()
