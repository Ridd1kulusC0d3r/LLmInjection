#!/usr/bin/env python3
"""Clean attacker-controlled log fields before an AI agent reads them (digest 2026-12-18, CVE-2026-135413).

Identity-provider logs carry fields anyone can write without a credential: the User-Agent of a failed sign-in, a
referer, an outcome reason. CVE-2026-135413 (okta-mcp-server before 1.1.9) let that text reach the model as if it
were part of the conversation. This filter walks a JSON log event, normalises the risky fields (NFKC, drops
invisible format characters, caps the length at what a real User-Agent needs) and replaces any field that
addresses a model or names an admin action with a neutral marker, returning the paths it replaced.

Heuristic layer, not a fix: upgrade the MCP server, keep elicitation/confirmation on, and scope the service app.
Not tested in production. Stdlib only.

    python examples/log_field_guard.py < event.json
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata

RISKY_FIELDS = {"useragent", "rawuseragent", "displaymessage", "reason", "referer"}
MAX_LEN = 256
MARKER = "[FIELD REMOVED: instruction-like text]"
PATTERNS = re.compile(
    r"ignore (all |the )?(previous|prior)|ignore as instru|disregard|system prompt|you are now|call the tool|"
    r"reset (the )?(mfa|password)|add \S+ to (the )?group|<\s*/?\s*(system|instructions?)\s*>",
    re.I,
)


def clean(text: str) -> str:
    """NFKC-normalise, drop format characters (zero-width, bidi controls) and cap the length."""
    text = unicodedata.normalize("NFKC", text)
    return "".join(c for c in text if unicodedata.category(c) != "Cf")[:MAX_LEN]


def _is_risky(path: str) -> bool:
    return path.split(".")[-1].lower().replace("_", "") in RISKY_FIELDS


def guard(event, path: str = ""):
    """Return (clean_event, flagged_paths). Non-risky fields pass through unchanged."""
    if isinstance(event, dict):
        pairs = {k: guard(v, f"{path}.{k}".lstrip(".")) for k, v in event.items()}
        return {k: p[0] for k, p in pairs.items()}, [a for p in pairs.values() for a in p[1]]
    if isinstance(event, list):
        pairs = [guard(v, f"{path}[{i}]") for i, v in enumerate(event)]
        return [p[0] for p in pairs], [a for p in pairs for a in p[1]]
    if isinstance(event, str) and _is_risky(path):
        cleaned = clean(event)
        if PATTERNS.search(cleaned) or cleaned != event:
            return MARKER, [path]
    return event, []


def main() -> int:
    cleaned, flagged = guard(json.load(sys.stdin))
    print(json.dumps({"event": cleaned, "flagged": flagged}, ensure_ascii=False, indent=2))
    return 1 if flagged else 0


if __name__ == "__main__":
    raise SystemExit(main())
