#!/usr/bin/env python3
"""Refuse a git repository, or a git command line, whose config can make git run a program.

Daily-digest defence of 2026-12-14. The MCP reference servers release v2.7.0 (2026-12-05) fixed 32 advisories; all
five criticals let settings supplied by the repository itself (gpg.program, filter drivers, core.worktree...) make
mcp-server-git run a program with the server's privileges. CVE-2026-85735 (mcp-shell-server < 1.1.2, 2026-12-11)
is the same class on the command line: an allowlisted ``git`` plus ``-c core.fsmonitor=...`` or
``-c diff.external=...`` runs anything. Run this before an agent or an MCP git/shell tool touches an untrusted
repository, or on each git command an agent proposes.

Heuristic layer, not a complete control: it reads .git/config, .gitmodules and .gitattributes of one repository,
not global/system config, includes resolved elsewhere, or hooks already in .git/hooks (check those separately).
Not tested in production. Exit code 1 means something execution-capable was found.

    python examples/git_config_exec_guard.py --repo path/to/clone
    python examples/git_config_exec_guard.py --cmd "git -c core.fsmonitor=./x status"
"""

from __future__ import annotations

import argparse
import json
import re
import shlex
import sys
from pathlib import Path
from typing import Any

# Config keys whose value git executes (exact names, lower-case section.key; subsection wildcards as regex).
EXEC_KEYS = re.compile(
    r"^(core\.(fsmonitor|sshcommand|pager|editor|askpass|gitproxy|hookspath|worktree)"
    r"|diff\.(external|[^.]+\.(textconv|command))|merge\.[^.]+\.driver|filter\.[^.]+\.(clean|smudge|process)"
    r"|gpg(\.[^.]+)?\.program|sequence\.editor|uploadpack\.packobjectshook|credential(\..+)?\.helper"
    r"|include(if\..+)?\.path|alias\..+|pager\..+|sendemail\.(sendmail|smtpserver)|protocol\.ext\.allow)$",
    re.I,
)
SECTION = re.compile(r'^\s*\[\s*([A-Za-z0-9.-]+)(?:\s+"((?:[^"\\]|\\.)*)")?\s*\]')
ENTRY = re.compile(r"^\s*([A-Za-z][A-Za-z0-9-]*)\s*(?:=\s*(.*))?$")


def _benign(key: str, value: str) -> bool:
    """Values that name a program but are commonly harmless: aliases without '!', the built-in credential stores."""
    if key.startswith("alias."):
        return not value.lstrip().startswith("!")
    if key.endswith(".helper"):
        return value.strip() in {"", "cache", "store", "osxkeychain", "manager", "manager-core"}
    if key == "protocol.ext.allow":
        return value.strip().lower() == "never"
    return False


def parse_config(text: str) -> list[tuple[str, str]]:
    """Minimal git-config reader: returns (section[.subsection].key, value) pairs, keys lower-cased."""
    out, section = [], ""
    for raw in text.splitlines():
        line = re.split(r"\s[#;]", raw, maxsplit=1)[0] if not raw.lstrip().startswith(("#", ";")) else ""
        if m := SECTION.match(line):
            sec, sub = m.group(1).lower(), m.group(2)
            section = f"{sec}.{sub}" if sub is not None else sec
            rest = line[m.end():]
            if not rest.strip() or not ENTRY.match(rest):
                continue
            line = rest
        if (m := ENTRY.match(line)) and section:
            out.append((f"{section}.{m.group(1).lower()}", (m.group(2) or "true").strip().strip('"')))
    return out


def findings_for(pairs: list[tuple[str, str]], where: str) -> list[dict[str, str]]:
    return [{"where": where, "key": k, "value": v[:120]} for k, v in pairs if EXEC_KEYS.match(k) and not _benign(k, v)]


def scan_repo(repo: Path) -> list[dict[str, str]]:
    found: list[dict[str, str]] = []
    cfg = repo / ".git" / "config"
    if (repo / ".git").is_file():  # worktree or submodule: .git is a "gitdir:" pointer we do not follow
        found.append({"where": ".git", "key": "gitdir-pointer", "value": (repo / ".git").read_text(errors="replace")[:120]})
    if cfg.is_file():
        found += findings_for(parse_config(cfg.read_text(errors="replace")), ".git/config")
    mods = repo / ".gitmodules"
    if mods.is_file():
        for k, v in parse_config(mods.read_text(errors="replace")):
            if k.endswith(".update") and v.lstrip().startswith("!"):
                found.append({"where": ".gitmodules", "key": k, "value": v[:120]})
    attrs = repo / ".gitattributes"
    if attrs.is_file():
        drivers = set(re.findall(r"\b(?:filter|diff|merge)=([A-Za-z0-9_.-]+)", attrs.read_text(errors="replace")))
        configured = {k.split(".")[1] for k, _ in parse_config(cfg.read_text(errors="replace"))} if cfg.is_file() else set()
        for d in sorted(drivers & configured):
            found.append({"where": ".gitattributes", "key": f"driver:{d}", "value": "attribute uses a driver defined in .git/config"})
    return found


def scan_command(cmd: str) -> list[dict[str, str]]:
    """Inspect `git -c k=v`, `--config-env=k=ENV` and `-c` passed through env (GIT_CONFIG_COUNT) in one command line."""
    try:
        argv = shlex.split(cmd)
    except ValueError:
        argv = cmd.split()
    pairs, i = [], 0
    while i < len(argv):
        a = argv[i]
        if a == "-c" and i + 1 < len(argv):
            k, _, v = argv[i + 1].partition("=")
            pairs.append((k.lower(), v))
            i += 2
            continue
        if a.startswith("-c") and "=" in a[2:]:
            k, _, v = a[2:].partition("=")
            pairs.append((k.lower(), v))
        elif a.startswith("--config-env="):
            k, _, v = a[len("--config-env="):].partition("=")
            pairs.append((k.lower(), f"$({v})"))
        elif re.match(r"GIT_CONFIG_(COUNT|KEY_\d+|PARAMETERS)=", a):
            pairs.append(("env." + a.split("=", 1)[0].lower(), a.split("=", 1)[1]))
        i += 1
    found = findings_for(pairs, "command")
    found += [{"where": "command", "key": k, "value": v[:120]} for k, v in pairs if k.startswith("env.")]
    return found


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", type=Path)
    ap.add_argument("--cmd")
    ns = ap.parse_args(argv)
    if not ns.repo and ns.cmd is None:
        ap.error("give --repo and/or --cmd")
    found = (scan_repo(ns.repo) if ns.repo else []) + (scan_command(ns.cmd) if ns.cmd is not None else [])
    print(json.dumps({"action": "block" if found else "allow", "findings": found}, indent=2))
    return 1 if found else 0


def assess(repo: Path | None = None, cmd: str | None = None) -> dict[str, Any]:
    found = (scan_repo(repo) if repo else []) + (scan_command(cmd) if cmd is not None else [])
    return {"action": "block" if found else "allow", "findings": found}


if __name__ == "__main__":
    sys.exit(main())
