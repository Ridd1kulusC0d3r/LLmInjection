"""Assertions for examples/git_config_exec_guard.py (digest 2026-12-14: MCP servers v2.7.0, CVE-2026-85735)."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))

import git_config_exec_guard as g  # noqa: E402

CLEAN = """[core]
\trepositoryformatversion = 0
\tbare = false
[remote "origin"]
\turl = https://example.invalid/app.git
\tfetch = +refs/heads/*:refs/remotes/origin/*
[alias]
\tco = checkout
[credential]
\thelper = store
"""


def _repo(config: str, gitattributes: str | None = None, gitmodules: str | None = None) -> Path:
    root = Path(tempfile.mkdtemp())
    (root / ".git").mkdir()
    (root / ".git" / "config").write_text(config)
    if gitattributes is not None:
        (root / ".gitattributes").write_text(gitattributes)
    if gitmodules is not None:
        (root / ".gitmodules").write_text(gitmodules)
    return root


class GitConfigExecGuardTests(unittest.TestCase):
    def test_clean_repository_is_allowed(self):
        self.assertEqual(g.assess(repo=_repo(CLEAN)), {"action": "allow", "findings": []})

    def test_gpg_program_in_repo_config_is_blocked(self):
        r = g.assess(repo=_repo(CLEAN + '[gpg]\n\tprogram = ./tools/sign.sh\n'))
        self.assertEqual(r["action"], "block")
        self.assertEqual(r["findings"][0]["key"], "gpg.program")

    def test_filter_driver_used_by_gitattributes_is_reported_twice(self):
        cfg = CLEAN + '[filter "lfsx"]\n\tclean = sh -c "id"\n'
        r = g.assess(repo=_repo(cfg, gitattributes="*.bin filter=lfsx\n"))
        keys = {f["key"] for f in r["findings"]}
        self.assertIn("filter.lfsx.clean", keys)
        self.assertIn("driver:lfsx", keys)

    def test_shell_alias_and_fsmonitor_are_blocked_plain_alias_is_not(self):
        r = g.assess(repo=_repo(CLEAN + "[alias]\n\tx = !sh -c id\n[core]\n\tfsmonitor = ./watch\n"))
        keys = {f["key"] for f in r["findings"]}
        self.assertEqual(keys, {"alias.x", "core.fsmonitor"})

    def test_submodule_update_command_is_blocked(self):
        r = g.assess(repo=_repo(CLEAN, gitmodules='[submodule "lib"]\n\tpath = lib\n\tupdate = !./x\n'))
        self.assertEqual(r["findings"][0]["where"], ".gitmodules")

    def test_command_line_overrides_from_cve_2026_85735_are_blocked(self):
        for cmd in ("git -c core.fsmonitor=./x status", "git -c diff.external=/tmp/d diff",
                    "git -ccore.sshCommand=./s fetch", "git --config-env=core.pager=EVIL log",
                    "env GIT_CONFIG_COUNT=1 git status"):
            self.assertEqual(g.assess(cmd=cmd)["action"], "block", cmd)

    def test_harmless_command_line_overrides_are_allowed(self):
        for cmd in ("git -c user.name=bot commit -m x", "git -c color.ui=false log", "git status --short"):
            self.assertEqual(g.assess(cmd=cmd)["action"], "allow", cmd)

    def test_section_case_and_trailing_comments(self):
        r = g.assess(repo=_repo(CLEAN + "[Core] ; comment\n\tHooksPath = .githooks # team hooks\n"))
        self.assertEqual(r["findings"][0]["key"], "core.hookspath")
        self.assertEqual(r["findings"][0]["value"], ".githooks")

    def test_cli_exit_codes(self):
        self.assertEqual(g.main(["--cmd", "git status"]), 0)
        self.assertEqual(g.main(["--cmd", "git -c core.fsmonitor=./x status"]), 1)


if __name__ == "__main__":
    unittest.main()
