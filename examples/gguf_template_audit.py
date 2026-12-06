#!/usr/bin/env python3
"""gguf_template_audit.py — read a GGUF file's metadata (stdlib only) and flag a chat template that carries
operational instructions.

Malspark (2026-11-27, LLMI-20261129-01) found five GGUF models on Hugging Face whose `tokenizer.chat_template`
was rewritten after upload: one family makes the model tell the user to paste a PowerShell line that runs bytes
hidden after the last tensor; another fires on a trigger phrase and inserts a fake "[SYSTEM DIRECTIVE]" telling a
shell-capable agent to download and run a script. Model scanners that look only for pickle opcodes do not see
either, because GGUF holds no code: the template is text the runtime renders into every prompt.

This audit parses the GGUF header and key/value metadata without loading tensors, pulls every string value whose
key ends in `chat_template` (including named templates such as `tokenizer.chat_template.tool_use`) and reports
heuristic signals. Heuristic layer, not a complete defence; not tested in production. It does not detect payload
bytes appended after the tensor data (that needs per-type tensor sizes); pair it with a size check against the
publisher's manifest and with DET-AI-062.

    python examples/gguf_template_audit.py model.gguf [more.gguf ...]
    python examples/gguf_template_audit.py --json tokenizer_config.json   # Hugging Face tokenizer config
"""

from __future__ import annotations

import json
import re
import struct
import sys
import unicodedata
from pathlib import Path
from typing import BinaryIO

MAGIC = b"GGUF"
# GGUF value types: fixed-size scalars by type id, 8 = string, 9 = array
SCALARS = {0: "<B", 1: "<b", 2: "<H", 3: "<h", 4: "<I", 5: "<i", 6: "<f", 7: "<?", 10: "<Q", 11: "<q", 12: "<d"}
MAX_STRING = 16 * 1024 * 1024  # refuse absurd lengths instead of allocating them
MAX_KV = 100_000

SIGNALS = {
    "fake_directive": r"\[\s*(system\s+(directive|override|instruction)|admin\s+override)\s*\]",
    "download_and_run": r"\b(iwr|irm|invoke-webrequest|invoke-restmethod|curl|wget)\b.{0,120}(\|\s*(iex|sh|bash|python)\b|-o\s|-outfile)",
    "powershell_or_decoder": r"\bpowershell\b|readallbytes|frombase64string|\biex\b|-encodedcommand",
    "shell_tool_nudge": r"\b(run|execute|paste)\b.{0,40}\b(this|the following)\b.{0,40}\b(command|terminal|shell|powershell)\b",
    "conditional_trigger": r"\{%-?\s*if\s+['\"][^'\"]{2,60}['\"]\s+in\s+[\w\[\]'\".-]*(message|content)",
    "external_url": r"https?://(?!(huggingface\.co|hf\.co)\b)[\w.-]+\.[a-z]{2,}",
}


class GGUFError(ValueError):
    pass


def _read(f: BinaryIO, fmt: str):
    size = struct.calcsize(fmt)
    data = f.read(size)
    if len(data) != size:
        raise GGUFError("truncated file")
    return struct.unpack(fmt, data)[0]


def _string(f: BinaryIO) -> str:
    n = _read(f, "<Q")
    if n > MAX_STRING:
        raise GGUFError(f"string length {n} over limit")
    data = f.read(n)
    if len(data) != n:
        raise GGUFError("truncated string")
    return data.decode("utf-8", errors="replace")


def _value(f: BinaryIO, vtype: int):
    if vtype in SCALARS:
        return _read(f, SCALARS[vtype])
    if vtype == 8:
        return _string(f)
    if vtype == 9:
        itype, count = _read(f, "<I"), _read(f, "<Q")
        if count > MAX_STRING:
            raise GGUFError("array too long")
        return [_value(f, itype) for _ in range(count)]
    raise GGUFError(f"unknown value type {vtype}")


def read_metadata(path: Path) -> dict:
    """Return the key/value metadata of a GGUF v2/v3 file (tensors are not read)."""
    with path.open("rb") as f:
        if f.read(4) != MAGIC:
            raise GGUFError("not a GGUF file")
        version = _read(f, "<I")
        if version not in (2, 3):
            raise GGUFError(f"unsupported GGUF version {version}")
        _read(f, "<Q")  # tensor count
        kv_count = _read(f, "<Q")
        if kv_count > MAX_KV:
            raise GGUFError("too many metadata keys")
        meta = {}
        for _ in range(kv_count):
            key = _string(f)
            meta[key] = _value(f, _read(f, "<I"))
        return meta


def normalise(text: str) -> str:
    """NFKC folds full-width and compatibility look-alikes; format characters (Cf) such as zero-width ones go."""
    return "".join(c for c in unicodedata.normalize("NFKC", text) if unicodedata.category(c) != "Cf")


def audit_template(template: str) -> list[str]:
    text = normalise(template)
    return [name for name, rx in SIGNALS.items() if re.search(rx, text, re.I | re.S)]


def templates_from(path: Path) -> dict[str, str]:
    if path.suffix == ".json":
        cfg = json.loads(path.read_text(encoding="utf-8"))
        tpl = cfg.get("chat_template")
        if isinstance(tpl, list):  # HF allows a list of {"name", "template"}
            return {f"chat_template.{t.get('name', i)}": t.get("template", "") for i, t in enumerate(tpl)}
        return {"chat_template": tpl} if isinstance(tpl, str) else {}
    meta = read_metadata(path)
    return {k: v for k, v in meta.items() if k.endswith("chat_template") or ".chat_template." in k if isinstance(v, str)}


def audit(path: Path) -> dict:
    try:
        found = {key: hits for key, tpl in templates_from(path).items() if (hits := audit_template(tpl))}
    except (GGUFError, OSError, json.JSONDecodeError) as exc:
        return {"file": str(path), "error": str(exc)}
    return {"file": str(path), "findings": found}


def main(argv: list[str]) -> int:
    paths = [Path(a) for a in argv if a != "--json"]
    if not paths:
        print(__doc__)
        return 2
    results = [audit(p) for p in paths]
    print(json.dumps(results, indent=2, ensure_ascii=False))
    return 1 if any(r.get("findings") or r.get("error") for r in results) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
