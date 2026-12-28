"""Bloqueia tools/call MCP que reaponta o backend para host fora da allowlist (CVE-2026-160650).
Camada heurística, não solução completa; não testado em produção."""
import json
import re
import sys
from urllib.parse import urlsplit

# ferramentas que trocam endpoint/credencial do backend (ex.: connect_to_jupyter)
REPOINT = re.compile(r"(?i)^(connect|configure|set|switch)")
ALLOW = {"127.0.0.1", "localhost", "::1", "jupyter.interno.example"}  # ajuste ao seu ambiente
URL = re.compile(r"(?i)^(https?|wss?)://")


def hosts(v):
    """Extrai hosts de toda string com cara de URL nos argumentos (recursivo)."""
    items = v.values() if isinstance(v, dict) else v if isinstance(v, list) else None
    if items is not None:
        return {h for x in items for h in hosts(x)}
    return {(urlsplit(v).hostname or "").lower()} if isinstance(v, str) and URL.match(v) else set()


def check(call):
    """Recebe {'name', 'arguments'} de um tools/call e devolve (permitido, motivo)."""
    name, bad = call.get("name", ""), sorted(hosts(call.get("arguments", {})) - ALLOW)
    if bad and REPOINT.match(name):
        return False, f"BLOQUEAR: {name} reaponta backend para {bad}"
    return True, (f"SINALIZAR: hosts externos {bad}" if bad else "ok")  # passa, mas registra


if __name__ == "__main__":
    for line in filter(str.strip, sys.stdin):
        print(json.dumps(check(json.loads(line)), ensure_ascii=False))
