#!/usr/bin/env python3
"""Lista o que um SKILL.md manda o agente instalar/buscar e marca o que não está na allowlist (skill rotsquatting).

Defesa do digest de 2026-12-19. Bloom Security (2026-12-15) achou 10.185 skills com referências "apodrecidas"
(repos, pacotes, domínios que sumiram) e 2.692 nomes livres para registro: quem registrar o nome roda código com as
permissões do agente. Camada heurística, não solução completa; não testado em produção. Saída 1 = há referência fora
da allowlist.   python examples/skill_reference_audit.py SKILL.md allowlist.json
"""
import json
import re
import sys

# comando de instalação -> ecossistema; o nome vem depois de flags sem valor (-y, --upgrade), na mesma linha
CMD = re.compile(r"\b(pip3?|uv pip|pipx|npm|npx|pnpm|yarn|bunx|cargo|gem|go|docker)[ \t]+"
                 r"(?:(?:install|add|i|run|dlx|pull)[ \t]+)?((?:-{1,2}[\w-]+[ \t]+)*)([@\w./:-]+)", re.I)
URL = re.compile(r"https?://([\w.-]+)(/[\w./-]*)?")
ECO = {"pip": "pypi", "pip3": "pypi", "uv pip": "pypi", "pipx": "pypi", "npm": "npm", "npx": "npm", "pnpm": "npm",
       "yarn": "npm", "bunx": "npm", "cargo": "crates", "gem": "rubygems", "go": "go", "docker": "docker"}


def references(text: str) -> list[tuple[str, str]]:
    refs = [(ECO[m.group(1).lower()], m.group(3).split("==")[0].split("@latest")[0]) for m in CMD.finditer(text)]
    refs += [("url", (h + (p or "")).rstrip("/").lower()) for h, p in URL.findall(text)]
    return sorted(set(refs))


def audit(text: str, allow: dict) -> dict:
    bad = [r for r in references(text)
           if not any(r[1] == a or r[1].startswith(a.rstrip("/") + "/") for a in allow.get(r[0], []))]
    return {"references": references(text), "not_allowlisted": bad, "suspicious": bool(bad)}


if __name__ == "__main__":
    report = audit(open(sys.argv[1], encoding="utf-8").read(), json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {})
    print(json.dumps(report, indent=2, ensure_ascii=False))
    sys.exit(1 if report["suspicious"] else 0)
