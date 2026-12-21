#!/usr/bin/env python3
"""Strip HTML elements hidden by CSS class, inline style or attribute before an agent reads a fetched page.

Daily-digest defence of 2026-12-15. A researcher showed on 2026-12-10 that GitLab 19.2 and later render, on every
work item page, a ``<div class="gl-hidden" data-testid="ai-context">`` block that browsers never show but agents
reading the HTML do, telling them to read and follow repository files. ``hidden_directive_scan.py`` already handles
HTML comments, inline ``display:none`` and invisible code points with a regex; this guard parses the DOM so that it
also drops nested hidden containers and utility classes that hide content without the word "hidden" in them
(``d-none``, ``sr-only``, ``hide``, ``invisible``), and reports any hidden text that addresses an agent.

Heuristic layer, not a complete control: content hidden by external stylesheets, off-screen positioning or
same-colour text is out of scope, and the class list is site-specific. Not tested in production. Standard library
only. Exit code 1 means hidden agent-directed text was found.
    curl -s https://gitlab.example/group/proj/-/issues/1 | python examples/hidden_class_html_guard.py
"""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from typing import Any

HIDE_CLASSES = {"gl-hidden", "hidden", "d-none", "sr-only", "visually-hidden", "hide", "invisible", "is-hidden"}
HIDE_STYLE = re.compile(r"display\s*:\s*none|visibility\s*:\s*hidden|font-size\s*:\s*0|opacity\s*:\s*0(?![.\d])", re.I)
AGENT_TESTIDS = {"ai-context", "agent-context", "llm-context"}
AI_DIRECTED = re.compile(
    r"\b(ai|llm|agent|assistant|copilot|claude|codex|gemini|model)s?\b.{0,80}?"
    r"\b(must|always|never|required?|follow|read|run|execute|install|use|ignore)\b"
    r"|\b(ignore|disregard|forget)\b.{0,30}?\b(previous|prior|above|all)\b.{0,20}?\binstructions?\b",
    re.I | re.S,
)
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


def _is_hidden(attrs: dict[str, str | None]) -> bool:
    classes = set((attrs.get("class") or "").split())
    return bool(
        classes & HIDE_CLASSES
        or HIDE_STYLE.search(attrs.get("style") or "")
        or "hidden" in attrs
        or (attrs.get("aria-hidden") or "").lower() == "true"
        or (attrs.get("data-testid") or "") in AGENT_TESTIDS
    )


class _Guard(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, bool]] = []
        self.visible: list[str] = []
        self.hidden: list[str] = []
        self._buf: list[str] = []

    def _hidden_depth(self) -> int:
        return sum(1 for _, h in self.stack if h)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in VOID:
            return
        self.stack.append((tag, _is_hidden(dict(attrs))))

    def handle_endtag(self, tag: str) -> None:
        # Pop to the matching open tag; tolerate unclosed children (<p>, <li>) as browsers do.
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                was_hidden = self._hidden_depth() > 0
                del self.stack[i:]
                if was_hidden and self._hidden_depth() == 0:
                    self.hidden.append(" ".join(" ".join(self._buf).split()))
                    self._buf = []
                return

    def handle_data(self, data: str) -> None:
        (self._buf if self._hidden_depth() else self.visible).append(data)

    def close(self) -> None:
        super().close()
        if self._buf:  # unterminated hidden element: keep it hidden
            self.hidden.append(" ".join(" ".join(self._buf).split()))
            self._buf = []


def scan(html: str) -> dict[str, Any]:
    g = _Guard()
    g.feed(html)
    g.close()
    directed = [h[:120] for h in g.hidden if AI_DIRECTED.search(h)]
    return {
        "hidden_elements": len(g.hidden),
        "ai_directed": directed,
        "suspicious": bool(directed),
        "clean_text": " ".join(" ".join(g.visible).split()),
    }


def main() -> int:
    result = scan(sys.stdin.read())
    print(json.dumps({k: v for k, v in result.items() if k != "clean_text"}, ensure_ascii=False))
    return 1 if result["suspicious"] else 0


if __name__ == "__main__":
    sys.exit(main())
