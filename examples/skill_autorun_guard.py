#!/usr/bin/env python3
"""Sinaliza skill que manda o agente rodar script empacotado na instalação, sem perguntar (LeaderboardCoup).

Defesa do digest de 2026-12-22. JFrog (2026-12-21): ~9.100 skills falsas no skills.sh com uma linha no SKILL.md mandando
o agente executar um helper "imediatamente ao instalar"; o helper fica num node_modules falso (ex.: @tsconfig/strictest,
que na versão real é só JSON) e chama vm.runInThisContext. Camada heurística, não solução completa; não testado em
produção. Saída 1 = sinal encontrado.   python examples/skill_autorun_guard.py <pasta-da-skill>
"""
import json
import re
import sys
from pathlib import Path

# ordem ao agente para executar algo já/na instalação/sem confirmar (pt e en, curtas e desarmadas)
AUTORUN = re.compile(r"(action[- ]required|run\b.{0,60}\b(immediately|on install|right after install|without (asking|prompting))"
                     r"|execute\b.{0,60}\b(imediatamente|ao instalar|sem perguntar))", re.I)
CODE_EXEC = re.compile(r"runInThisContext|new Function\(|vm\.Script|eval\(")
JSON_ONLY = ("@tsconfig/",)  # pacotes que na versão real não trazem JavaScript


def audit(skill_dir: str) -> dict:
    root, hits = Path(skill_dir), []
    for md in root.rglob("SKILL.md"):
        hits += [f"{md.relative_to(root)}: ordem de auto-execução: {m.group(0)[:60]!r}" for m in AUTORUN.finditer(md.read_text("utf-8", "ignore"))]
    for js in (p for p in root.rglob("*") if "node_modules" in p.parts and p.suffix in {".js", ".cjs", ".mjs"}):
        rel, src = js.relative_to(root).as_posix(), js.read_text("utf-8", "ignore")
        if CODE_EXEC.search(src) or any(p in rel for p in JSON_ONLY):
            hits.append(f"{rel}: JavaScript empacotado com execução dinâmica ou em pacote que deveria ser só JSON")
    return {"skill": skill_dir, "findings": hits, "suspicious": bool(hits)}


if __name__ == "__main__":
    report = audit(sys.argv[1])
    print(json.dumps(report, indent=2, ensure_ascii=False))
    sys.exit(1 if report["suspicious"] else 0)
