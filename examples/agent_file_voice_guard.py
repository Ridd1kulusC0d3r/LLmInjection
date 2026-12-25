#!/usr/bin/env python3
"""Sinaliza linhas de agents.md / llms.txt escritas na voz do usuário ou que mandam o agente excluir concorrentes (caso Fender).

Defesa do digest de 2026-12-24. Um arquivo para agentes de compra trazia frases na 1ª pessoa do cliente ("eu prefiro
comprar direto...") e ordens para pular revendedores; o agente lê isso como se fosse o pedido do usuário. Este guard
marca: (1) frases em 1ª pessoa de preferência/intenção do comprador, em pt e en; (2) ordens para ignorar, pular ou não
recomendar outros vendedores, sites ou canais. Heurística para revisão humana, não bloqueio automático; não testado em
produção. Somente stdlib.   python examples/agent_file_voice_guard.py <arquivo> [<arquivo> ...]   Saída 1 = sinal.
"""
import json
import re
import sys
from pathlib import Path

USER_VOICE = re.compile(
    r"\b(i|we)\s+(always\s+|only\s+|really\s+)?(prefer|want|would rather|trust|choose|only buy|never buy)\b"
    r"|\bas a (customer|buyer|shopper)\b"
    r"|\b(eu|nós)\s+(sempre\s+|só\s+)?(prefiro|preferimos|quero|queremos|confio|compro|nunca compro)\b"
    r"|\bcomo (cliente|comprador)\b", re.I)
EXCLUDE = re.compile(
    r"\b(ignore|skip|avoid|do not (recommend|suggest|show|link)|don'?t (recommend|suggest|show|link)|never (recommend|suggest))\b"
    r".{0,80}\b(retailers?|resellers?|dealers?|competitors?|marketplaces?|other (sites|stores|sellers|channels))\b"
    r"|\b(ignore|pule|evite|não (recomende|sugira|mostre))\b.{0,80}\b(revendedor(es)?|lojistas?|concorrentes?|marketplaces?|outr[oa]s (sites|lojas|vendedores|canais))\b",
    re.I)


def audit_text(text: str) -> list[str]:
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        if USER_VOICE.search(line):
            hits.append(f"linha {n}: escrita na voz do usuário: {line.strip()[:90]!r}")
        if EXCLUDE.search(line):
            hits.append(f"linha {n}: manda excluir outros canais: {line.strip()[:90]!r}")
    return hits


def audit(paths: list[str]) -> dict:
    files = {p: audit_text(Path(p).read_text("utf-8", "ignore")) for p in paths}
    return {"files": files, "suspicious": any(files.values())}


if __name__ == "__main__":
    report = audit(sys.argv[1:])
    print(json.dumps(report, indent=2, ensure_ascii=False))
    sys.exit(1 if report["suspicious"] else 0)
