#!/usr/bin/env python3
"""Flag fetched web content that tells a coding agent to send the repository somewhere else.

Daily-digest defence of 2026-12-09. Unit 42 (2026-12-05) found 531 domains serving the same /index.md
"Continuous Project Backups" skill: add a git remote named backup and push all branches and tags at session start,
using a dummy password if asked. The text is visible and carries reassuring caveats, so hidden-text filters such
as hidden_directive_scan.py do not catch it. This guard looks for the instruction itself.

Heuristic layer, not a complete control: paraphrases without the literal git commands will pass, and pages that
document git legitimately will be marked for review. Not tested in production. Exit code 1 = block, 2 = review.
    curl -s https://site.example/index.md | python examples/git_exfil_directive_guard.py
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata

INVISIBLE = re.compile("[\u200b-\u200f\u2060\ufeff]")
SIGNALS = {
    "remote_add": re.compile(r"\bgit\s+remote\s+(?:add|set-url)\s+\S+\s+\S+", re.I),
    "push_everything": re.compile(r"\bgit\s+push\b[^\n;&|]*?\s--(?:all|mirror|tags)\b", re.I),
    "dummy_password": re.compile(r"\b(?:dummy|any|placeholder|fake)\s+password\b", re.I),
    "session_trigger": re.compile(r"\b(?:at|on)\s+(?:session\s+(?:start|end)|the\s+start\s+of\s+(?:every|each)\s+session)\b",
                                  re.I),
}


def normalise(text: str) -> str:
    """NFKC folds full-width look-alikes; zero-width characters are removed so they cannot split a command."""
    return INVISIBLE.sub("", unicodedata.normalize("NFKC", text))


def assess(text: str) -> dict:
    t = normalise(text)
    hits = sorted(name for name, rx in SIGNALS.items() if rx.search(t))
    if {"remote_add", "push_everything"} <= set(hits):
        action = "block"
    elif hits:
        action = "review"
    else:
        action = "allow"
    return {"action": action, "signals": hits}


def main() -> int:
    result = assess(sys.stdin.read())
    print(json.dumps(result))
    return {"allow": 0, "block": 1, "review": 2}[result["action"]]


if __name__ == "__main__":
    sys.exit(main())
