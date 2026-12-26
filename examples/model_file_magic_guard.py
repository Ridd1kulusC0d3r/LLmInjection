#!/usr/bin/env python3
"""Check that a model file is what its extension says, and that it is the same bytes that were checked.

Heuristic layer, not a complete defense; not tested in production. Motivated by the 2026-12-26 digest item
LLMI-20261226-02 (JFrog, 23 Dec 2026): a Hugging Face repository whose ``.safetensors`` files alternated between
tensor fixtures and pickle content in the commit history, read as a check-then-use (TOCTOU) test against model
ingestion. Read the file once, hash and sniff those bytes, and hand the same bytes to the loader.

    python examples/model_file_magic_guard.py model.safetensors [expected_sha256]
"""

from __future__ import annotations

import hashlib
import json
import struct
import sys

MAX_SAFETENSORS_HEADER = 100_000_000


def sniff(head: bytes) -> str:
    """Name the container from its first bytes: pickle, zip (torch.save), safetensors or unknown."""
    # pickle protocol 2-5 starts with PROTO (0x80) followed by the version byte
    if len(head) >= 2 and head[0] == 0x80 and 2 <= head[1] <= 5:
        return "pickle"
    if head[:4] == b"PK\x03\x04":
        return "zip"
    # safetensors: little-endian u64 header length, then a JSON object
    if len(head) >= 10:
        size = struct.unpack("<Q", head[:8])[0]
        if 2 <= size <= MAX_SAFETENSORS_HEADER and head[8:9] == b"{":
            return "safetensors"
    return "unknown"


def check(path: str, expected_sha256: str | None = None) -> dict:
    with open(path, "rb") as handle:
        data = handle.read()  # one read: the hash and the sniff cover the bytes that will be loaded
    kind = sniff(data[:64])
    sha = hashlib.sha256(data).hexdigest()
    problems = []
    if path.endswith(".safetensors") and kind != "safetensors":
        problems.append(f"extensão .safetensors mas conteúdo {kind}")
    if kind == "pickle":
        problems.append("pickle executa código ao carregar: não carregue fora de sandbox")
    if expected_sha256 and sha != expected_sha256.lower():
        problems.append("hash difere do verificado (possível troca entre checagem e uso)")
    return {"path": path, "kind": kind, "sha256": sha, "ok": not problems, "problems": problems}


def main(argv: list[str]) -> int:
    result = check(argv[1], argv[2] if len(argv) > 2 else None)
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
