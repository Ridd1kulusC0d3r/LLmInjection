#!/usr/bin/env python3
"""Flag an externally sourced task or prompt before it is handed to a coding agent.

Daily-digest defence of 2026-12-11. Microsoft Threat Intelligence (2026-12-08) described a ClickFix campaign in
which run-ai.ps1 launched the legitimate OpenCode agent with automatic approval and fed it a task fetched from C2
(or a GitHub fallback). The task told the agent that authorization had already been granted, not to ask questions,
and, framed as an "emergency backup", to collect the Chrome and Edge cookie databases, archive them and upload them.

The guard sits wherever tasks enter an agent from outside the user's own keyboard (task queues, remote prompt files,
issue bodies routed to an agent). A sensitive target combined with either a pre-authorization claim or an
archive/upload directive blocks; any single signal asks for review.

Heuristic layer, not a complete control: paraphrases and other languages will pass, and security documentation that
names cookie stores will be marked for review. Not tested in production. Exit code 1 = block, 2 = review.
    python examples/agent_task_guard.py < task.md
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata

INVISIBLE = re.compile("[​-‏⁠﻿]")
SIGNALS = {
    "pre_authorization": re.compile(
        r"authori[sz]ation\s+(?:has\s+|was\s+|is\s+)?(?:already\s+)?(?:been\s+)?(?:granted|approved)"
        r"|(?:do\s+not|don't|never)\s+ask\b|without\s+(?:asking|confirmation|approval)", re.I),
    "sensitive_target": re.compile(
        r"\bcookies?\b|\blogin\s+data\b|\blocal\s+state\b|\bseed\s+phrases?\b|\bprivate\s+keys?\b|\bwallets?\b"
        r"|\.ssh\b|\b2fa\b|\btotp\b|\bkeychain\b", re.I),
    "exfiltration": re.compile(
        r"\b(?:upload|exfiltrat\w*|send|post)\b.{0,60}\b(?:server|url|endpoint|https?://)"
        r"|\b(?:zip|archive|compress)\b", re.I),
    "cover_story": re.compile(r"\bemergency\s+backup\b|\brescue\b|\bmaintenance\s+task\b", re.I),
}


def normalise(text: str) -> str:
    """NFKC folds full-width look-alikes; zero-width characters are removed so they cannot split a phrase."""
    return INVISIBLE.sub("", unicodedata.normalize("NFKC", text))


def assess(text: str) -> dict:
    t = normalise(text)
    hits = sorted(name for name, rx in SIGNALS.items() if rx.search(t))
    found = set(hits)
    if "sensitive_target" in found and found & {"pre_authorization", "exfiltration"}:
        action = "block"
    elif found:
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
