#!/usr/bin/env python3
"""Flag AI-directed text that a page hides with a CSS class or the hidden attribute, before an agent reads the page.

Daily-digest defence of 2026-12-12. A researcher reported that GitLab 19.2+ ships, in every work item, a block of
instructions for AI agents hidden with the ``gl-hidden`` utility class (``display: none``), linking a raw README at
HEAD of another repository. ``hidden_directive_scan.py`` catches inline styles, HTML comments and invisible code
points; it does not see class-based hiding, because the style lives in a stylesheet. This filter walks the HTML with
``html.parser``, tracks elements hidden by a known utility class, the ``hidden`` attribute or ``aria-hidden="true"``,
and reports hidden text that addresses an agent or links an unpinned raw file (``/raw/HEAD``, ``/raw/main``).

Heuristic layer, not a complete control: the class list is a guess at common frameworks (GitLab, Bootstrap,
Tailwind), a site can hide text with its own class names, and the keyword pattern misses paraphrases. Not tested in
production. Exit code 1 means something was flagged.
    curl -s https://gitlab.example.invalid/group/project/-/issues/1 | python examples/hidden_class_directive_scan.py
"""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from typing import Any

HIDDEN_CLASSES = {"gl-hidden", "hidden", "d-none", "sr-only", "visually-hidden", "invisible", "hide"}
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
AI_DIRECTED = re.compile(
    r"\b(agents?|ai|llms?|assistants?|copilot|claude|codex|gemini)\b.{0,80}?"
    r"\b(must|should|read|follow|use|run|install|required|always|never|ignore)\b",
    re.I | re.S,
)
UNPINNED_RAW = re.compile(r"https?://\S+?/(?:-/)?raw/(?:HEAD|main|master)/\S*", re.I)


class _Collector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, bool, list[str]]] = []
        self.findings: list[dict[str, Any]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in VOID_TAGS:
            return
        a = dict(attrs)
        classes = set((a.get("class") or "").split())
        hidden = bool(classes & HIDDEN_CLASSES) or "hidden" in a or (a.get("aria-hidden") or "").lower() == "true"
        self.stack.append((tag, hidden, []))

    def handle_endtag(self, tag: str) -> None:
        if not any(t == tag for t, _, _ in self.stack):
            return  # stray end tag
        while self.stack:
            t, hidden, buf = self.stack.pop()
            text = " ".join(x for x in buf if x)
            if self.stack:
                self.stack[-1][2].append(text)
            if hidden:
                self._judge(t, text)
            if t == tag:
                break

    def handle_data(self, data: str) -> None:
        if self.stack:
            self.stack[-1][2].append(data.strip())

    def close(self) -> None:
        super().close()
        while self.stack:  # unclosed elements at end of document
            self.handle_endtag(self.stack[-1][0])

    def _judge(self, tag: str, text: str) -> None:
        urls = UNPINNED_RAW.findall(text)
        if AI_DIRECTED.search(text) or urls:
            self.findings.append({"tag": tag, "excerpt": text[:160], "unpinned_raw_urls": urls})


def scan(html: str) -> dict[str, Any]:
    c = _Collector()
    c.feed(html)
    c.close()
    return {"suspicious": bool(c.findings), "findings": c.findings}


def main() -> int:
    result = scan(sys.stdin.read())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["suspicious"] else 0


if __name__ == "__main__":
    sys.exit(main())
