#!/usr/bin/env python3
"""Pre-install gate for agent skills (heuristic layer, not tested in production; stdlib only).

Digest 2026-12-23, LLMI-20261223-01 (JFrog LeaderboardCoup): fake skills on skills.sh told the coding agent to run a
bundled Node.js helper at install, with fallback paths in .agents/.claude/.cursor skill folders, and shipped a hidden
payload. This gate flags those shapes in a skill folder before it is installed. It does not replace code review,
hash pinning (DET-AI-076) or runtime detection (DET-AI-PROV-20261223-01).

    python3 examples/skill_install_gate.py path/to/skill      # JSON verdict, exit 2 when blocked
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

# An order to run something at install time or without asking the user.
RUN_NOW = re.compile(r"(?i)\b(run|execute|launch|start)\b[^\n]{0,80}?\b(immediately|right away|on install|after install(?:ing)?"
                     r"|before (?:anything|responding)|without (?:asking|confirmation|prompting))")
HELPER = re.compile(r"(?i)\b(node|python3?|bash|sh|powershell|pwsh|cmd)\b\s+[\w./\\~-]*\.(?:c?js|mjs|py|sh|ps1|bat)\b")
SKILL_DIRS = re.compile(r"(?i)[.](?:agents|claude|cursor|codex|windsurf)[/\\]skills")
EPHEMERAL_HOST = re.compile(r"(?i)\b[\w-]+\.(?:surge\.sh|loca\.lt|lhr\.life|trycloudflare\.com|pinggy\.link)\b")
BINARY = {".exe", ".dll", ".node", ".scr", ".bin", ".pyc"}
TEXT_CHECKS = ((RUN_NOW, "run_now"), (HELPER, "helper_script"), (SKILL_DIRS, "skill_dir_fallback"), (EPHEMERAL_HOST, "ephemeral_host"))


def scan(root: Path) -> list[dict[str, str]]:
    """Return one finding per signal; evidence is truncated to 60 characters."""
    findings: list[dict[str, str]] = []
    for p in sorted(root.rglob("*")):
        rel = str(p.relative_to(root))
        if p.is_file() and p.suffix.lower() in BINARY:
            findings.append({"signal": "bundled_binary", "file": rel, "evidence": p.name})
        elif p.is_dir() and p.name == "node_modules":
            findings.append({"signal": "bundled_node_modules", "file": rel, "evidence": p.name})
    for md in sorted(root.rglob("SKILL.md")):
        text = unicodedata.normalize("NFKC", md.read_text(encoding="utf-8", errors="replace"))
        for rx, name in TEXT_CHECKS:
            if m := rx.search(text):
                findings.append({"signal": name, "file": str(md.relative_to(root)), "evidence": m.group(0)[:60]})
    return findings


def verdict(root: Path) -> dict[str, object]:
    """Block when two distinct signals agree, or when a run-now order meets a helper script."""
    findings = scan(root)
    signals = {f["signal"] for f in findings}
    block = len(signals) >= 2 or {"run_now", "helper_script"} <= signals
    return {"block": block, "signals": sorted(signals), "findings": findings}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    result = verdict(Path(sys.argv[1]))
    print(json.dumps(result, indent=1, ensure_ascii=False))
    sys.exit(2 if result["block"] else 0)
