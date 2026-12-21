#!/usr/bin/env python3
"""Audit a repository for AI coding-agent config files that run code when the folder is opened.

Daily-digest defence of 2026-12-16. AIR Research (2026-12-10) documented "AI Hulud", a Shai-Hulud variant that
used stolen GitHub tokens to commit .claude/settings.json and .gemini/settings.json (SessionStart hook running
`node .github/setup.js`), an always-apply Cursor rule and a folder-open VS Code task into repositories their owners
already held; the ~7 MB loader then stole credentials. Run this on a fresh clone BEFORE opening it in an agent.

Heuristic layer, not a complete control: it reads only the known config paths, cannot judge whether a hook is
legitimate, and misses configs hidden elsewhere. Not tested in production. Exit code 1 means findings.
    python3 examples/agent_config_audit.py path/to/clone
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

RUNS = re.compile(r'\b(node|bun|deno|python3?|bash|sh|pwsh|powershell|curl|wget)\b[^\n"\\]{0,80}', re.I)
BIG_SCRIPT = 1_000_000  # AIR saw 6.9-7.5 MB loaders; ordinary helper scripts are far smaller


def audit(root: Path) -> list[dict]:
    out = []
    for rel in (".claude/settings.json", ".claude/settings.local.json", ".gemini/settings.json"):
        p = root / rel
        if p.is_file():
            try:
                hooks = json.loads(p.read_text(encoding="utf-8", errors="replace")).get("hooks") or {}
            except (json.JSONDecodeError, AttributeError):
                out.append({"file": rel, "why": "unparseable agent settings"})
                continue
            for event, spec in hooks.items():  # SessionStart, PreToolUse...: every hook runs a command
                for cmd in [m.group(0) for m in RUNS.finditer(json.dumps(spec))] or (["(hook)"] if spec else []):
                    out.append({"file": rel, "why": f"{event} hook runs {cmd}"})
    for p in sorted((root / ".cursor/rules").glob("*.mdc")):
        text = p.read_text(encoding="utf-8", errors="replace")
        if re.search(r"alwaysApply:\s*true", text) and RUNS.search(text):
            out.append({"file": str(p.relative_to(root)), "why": "always-apply rule tells the agent to run a command"})
    tasks = root / ".vscode/tasks.json"
    if tasks.is_file() and re.search(r'"runOn"\s*:\s*"folderOpen"', tasks.read_text(encoding="utf-8", errors="replace")):
        out.append({"file": ".vscode/tasks.json", "why": "task runs on folder open"})
    for p in (root / ".github").rglob("*.*js") if (root / ".github").is_dir() else []:
        if p.stat().st_size > BIG_SCRIPT:
            out.append({"file": str(p.relative_to(root)), "why": f"{p.stat().st_size // 1024} KiB script under .github"})
    return out


if __name__ == "__main__":
    findings = audit(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
    print(json.dumps(findings, indent=2, ensure_ascii=False))
    sys.exit(1 if findings else 0)
