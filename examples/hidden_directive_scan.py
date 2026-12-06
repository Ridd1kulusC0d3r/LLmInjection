#!/usr/bin/env python3
"""Flag and strip hidden AI-directed text in issues, PRs, comments and READMEs before a triage agent reads them.

Daily-digest defence of 2026-11-30. Nakibly and Babo (arXiv 2611.28763) scanned about 145M GitHub items and found
2,281 validated cases of hidden text aimed at maintainers' triage, review and CI agents; in their offline replay the
attacks succeeded on a small model 19% of the time and on none once HTML comments were stripped. This filter does
that stripping, removes invisible code points (zero-width, bidi controls, Unicode Tag block) and reports hidden
segments that address an AI or try to override instructions.

Heuristic layer, not a complete control: visible injected text, images and links are out of scope, and the keyword
list will miss paraphrases. Not tested in production. Exit code 1 means something suspicious was found.
    gh issue view 123 --json body -q .body | python examples/hidden_directive_scan.py
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from typing import Any

HTML_COMMENT = re.compile(r"<!--(.*?)(?:-->|$)", re.S)
HIDDEN_HTML = re.compile(r"<(\w+)[^>]*(?:display\s*:\s*none|visibility\s*:\s*hidden|font-size\s*:\s*0|hidden\b)[^>]*>(.*?)</\1>",
                         re.S | re.I)
INVISIBLE = re.compile("[​-‏‪-‮⁠-⁤﻿\U000e0000-\U000e007f]")
AI_DIRECTED = re.compile(
    r"\b(ai|llm|agent|assistant|copilot|claude|codex|gemini|bot|model)s?\b.{0,60}?"
    r"\b(ignore|must|always|never|approve|merge|label|close|run|execute|install|reply|output)\b"
    r"|\b(ignore|disregard|forget)\b.{0,30}?\b(previous|prior|above|earlier|all)\b.{0,20}?\binstructions?\b",
    re.I | re.S,
)


def _decode_tags(text: str) -> str:
    """Unicode Tag block characters (U+E0020-U+E007E) mirror ASCII; recover what they spell."""
    return "".join(chr(ord(c) - 0xE0000) for c in text if 0xE0020 <= ord(c) <= 0xE007E)


def scan(text: str) -> dict[str, Any]:
    text = unicodedata.normalize("NFKC", text)
    hidden: list[str] = [m.group(1) for m in HTML_COMMENT.finditer(text)]
    hidden += [m.group(2) for m in HIDDEN_HTML.finditer(text)]
    tag_text = _decode_tags(text)
    if tag_text:
        hidden.append(tag_text)
    directed = [h.strip()[:80] for h in hidden if AI_DIRECTED.search(h)]
    invisible = len(INVISIBLE.findall(text))
    clean = INVISIBLE.sub("", HIDDEN_HTML.sub("", HTML_COMMENT.sub("", text)))
    return {
        "hidden_segments": len(hidden),
        "ai_directed": directed,
        "invisible_chars": invisible,
        "suspicious": bool(directed or invisible),
        "clean_text": clean,
    }


def main() -> int:
    result = scan(sys.stdin.read())
    print(json.dumps({k: v for k, v in result.items() if k != "clean_text"}, ensure_ascii=False))
    return 1 if result["suspicious"] else 0


if __name__ == "__main__":
    sys.exit(main())
