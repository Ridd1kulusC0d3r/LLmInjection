#!/usr/bin/env python3
"""Check MCP tool names before a client, tracer or logger uses them (digest 2026-12-21, CVE-2026-156489).

A tool name is chosen by the MCP server. Pydantic Logfire before 6.0.1 put that name into a str.format span
template (GHSA-rgqf-mf77-7rcf), so a name such as ``x{0.__class__}`` was evaluated. The advisory's workaround is to
validate names against ``[a-zA-Z0-9_-]+`` before calling tools. This guard reads a ``tools/list`` result, applies that
allowlist, names the reason for each rejection (format braces, percent formatting, attribute or item lookups,
non-NFKC Unicode such as full-width look-alikes, length) and exits 1 when any name fails, so a gateway can refuse
the server or queue it for review.

Heuristic layer, not a fix: upgrade Logfire to 6.0.1 or later and connect only to MCP servers you trust.
Not tested in production. Stdlib only.

    python examples/mcp_tool_name_guard.py < tools_list.json
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata

ALLOW = re.compile(r"[A-Za-z0-9_-]{1,64}")
SIGNALS = {
    "format-braces": re.compile(r"[{}]"),
    "percent-format": re.compile(r"%[-#0 +]*\d*[sdrifx(]"),
    "attribute-or-item-lookup": re.compile(r"\.__|\["),
}


def check(name: str) -> list[str]:
    """Return the reasons a tool name is unsafe; an empty list means it passes the allowlist."""
    reasons = [label for label, rx in SIGNALS.items() if rx.search(name)]
    if unicodedata.normalize("NFKC", name) != name:
        reasons.append("non-nfkc-unicode")
    if len(name) > 64:
        reasons.append("too-long")
    if not ALLOW.fullmatch(name):
        reasons.append("outside-allowlist")
    return reasons


def audit(tools_list: dict) -> list[dict]:
    """Audit every tool in a tools/list result (accepts the bare result or a JSON-RPC envelope)."""
    tools = tools_list.get("result", tools_list).get("tools", [])
    report = []
    for tool in tools:
        name = str(tool.get("name", ""))
        report.append({"name": name[:80], "ok": not check(name), "reasons": check(name)})
    return report


def main() -> int:
    report = audit(json.load(sys.stdin))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if any(not r["ok"] for r in report) else 0


if __name__ == "__main__":
    sys.exit(main())
