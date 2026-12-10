#!/usr/bin/env python3
"""Strip HTML text hidden from people and list the links inside it before an agent or AI search reads the page.

Daily-digest defence of 2026-12-10. Unit 42 (timely threat intel, 2026-12-08, read via secondary coverage) found
casino-promotion text in 13 languages pushed far off-screen with CSS or shrunk to one pixel on compromised sites. The
sentences give no orders, so phrase filters such as examples/hidden_directive_scan.py miss them: the signal is
the hiding plus the outbound link, not the wording. This filter returns the visible text only and reports what was
hidden (off-screen offsets, 0/1px sizes or boxes, display:none, visibility:hidden, opacity:0, hidden attributes).

Heuristic layer, not a complete control: styles from <style> blocks or external CSS, clipping and colour tricks are
out of scope. Not tested in production. Exit code 1 means hidden text was found ("block" when it carries links).
    curl -s https://example.org/ | python examples/offscreen_link_guard.py
"""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser

HIDE = re.compile(
    r"display\s*:\s*none|visibility\s*:\s*hidden|opacity\s*:\s*0(?:\.0+)?\s*(?:;|$)"
    r"|font-size\s*:\s*[01](?:px)?\s*(?:;|$)|(?:left|top|text-indent|margin-left)\s*:\s*-\d{3,}"
    r"|(?:width|height)\s*:\s*[01]px",
    re.I,
)
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class _Guard(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.stack: list[bool] = []
        self.visible: list[str] = []
        self.hidden: list[str] = []
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        hid = bool(HIDE.search(a.get("style") or "")) or "hidden" in a or a.get("aria-hidden") == "true"
        if tag == "a" and a.get("href") and (hid or any(self.stack)):
            self.links.append(a["href"] or "")
        if tag not in VOID:
            self.stack.append(hid)

    def handle_endtag(self, tag: str) -> None:
        if self.stack and tag not in VOID:
            self.stack.pop()

    def handle_data(self, data: str) -> None:
        (self.hidden if any(self.stack) else self.visible).append(data)


def scan(html: str) -> dict:
    g = _Guard()
    g.feed(html)
    hidden = " ".join(" ".join(g.hidden).split())
    verdict = "block" if g.links else ("review" if hidden else "pass")
    return {
        "clean_text": " ".join(" ".join(g.visible).split()),
        "hidden_text": hidden[:300],
        "hidden_links": g.links,
        "verdict": verdict,
    }


if __name__ == "__main__":
    result = scan(sys.stdin.read())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(1 if result["verdict"] != "pass" else 0)
