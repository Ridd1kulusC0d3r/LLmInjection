#!/usr/bin/env python3
"""Build the labs and third-party repositories page from the records that already exist.

One page lists every third-party repository a reader might run in a lab: practice labs (data/ecosystem.json,
section "lab"), agentic pentest and red-team frameworks (the tool dossiers in data/tool-dossiers plus ecosystem
entries flagged agentic_offensive) and LLM red-team and evaluation tools (ecosystem sections evaluation and
agent-security). Nothing here is typed by hand: licence, last commit, threat tier, evidence of malicious use and
exposed hosts come from the records, so the page cannot drift from them.

Writes docs/pt-BR/LABS-E-REPOS-TERCEIROS.md, docs/THIRD-PARTY-REPOS.md and site/third-party.json.
--check fails when any of them is stale.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC_PT = ROOT / "docs" / "pt-BR" / "LABS-E-REPOS-TERCEIROS.md"
DOC_EN = ROOT / "docs" / "THIRD-PARTY-REPOS.md"
SITE = ROOT / "site" / "third-party.json"
REPO_RE = re.compile(r"^https://github\.com/[^/\s]+/[^/\s#?]+/?$")
TIER_ORDER = {"A": 0, "B": 1, "C": 2}
EV_EN = {"confirmada": "confirmed", "relatada por fonte única": "single-source", "não encontrada": "not-found"}
EVAL_SECTIONS = ("evaluation", "agent-security")


def _load(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def _repo(d: dict) -> str:
    for u in d["identity"].get("upstream", []):
        if u.get("kind") == "repo" and REPO_RE.match(u.get("url", "")):
            return u["url"].rstrip("/")
    return ""


def _short(s: str, n: int = 40) -> str:
    s = (s or "").strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def collect() -> dict:
    eco = _load(ROOT / "data" / "ecosystem.json")
    exp = {a["slug"]: a for a in _load(ROOT / "data" / "exposure" / "offensive-agency.json")["agents"]}
    tools = {t["id"]: t for t in _load(ROOT / "data" / "tools.json")}
    dossiers = [_load(p) for p in sorted((ROOT / "data" / "tool-dossiers").glob("*.json"))]

    def eco_row(x: dict) -> dict:
        v = x.get("verification") or {}
        return {"name": x["name"], "url": x["url"], "license": v.get("license", ""), "last_commit": v.get("last_commit", ""),
                "ref": x["id"], "techniques": x.get("techniques", []), "status": x["status"]}

    labs = [eco_row(x) for x in eco if x["section"] == "lab"]
    agents = []
    for d in dossiers:
        m = d["meta"]
        slug = (tools.get(m["tool_id"]) or {}).get("exposure_slug", m["slug"])
        a = exp.get(slug) if slug else None
        agents.append({"name": m["name"], "url": _repo(d), "license": d["identity"].get("license", ""),
                       "last_activity": _short(d["identity"].get("last_activity", "")), "tier": m["tier"],
                       "evidence": EV_EN.get(m["malicious_use_evidence"], "not-found"), "active": a["active"] if a else None,
                       "ref": m["tool_id"], "dossier": m["slug"]})
    for x in eco:
        if x.get("agentic_offensive"):
            r = eco_row(x)
            agents.append({"name": r["name"], "url": r["url"], "license": r["license"], "last_activity": r["last_commit"], "tier": "",
                           "evidence": "", "active": None, "ref": r["ref"], "dossier": ""})
    agents.sort(key=lambda r: (TIER_ORDER.get(r["tier"], 9), -(r["active"] or 0), r["name"].lower()))
    evals = [eco_row(x) for x in eco if x["section"] in EVAL_SECTIONS and not x.get("agentic_offensive")]
    evals.sort(key=lambda r: r["name"].lower())
    dates = [x.get("verification", {}).get("checked", "") for x in eco] + [d["meta"]["as_of"] for d in dossiers]
    return {
        "as_of": max(d for d in dates if d),
        "counts": {"labs": len(labs), "agents": len(agents), "agents_with_dossier": sum(1 for r in agents if r["dossier"]),
                   "agents_misuse_confirmed": sum(1 for r in agents if r["evidence"] == "confirmed"),
                   "agents_exposed": sum(1 for r in agents if r["active"]), "evals": len(evals),
                   "no_public_repo": sum(1 for r in agents if not r["url"])},
        "labs": labs, "agents": agents, "evals": evals,
    }


def _link(r: dict) -> str:
    if not r["url"]:
        return "sem repositório público" if r.get("lang") == "pt" else "no public repository"
    return f"[{r['url'].removeprefix('https://github.com/')}]({r['url']})"


def _cell(s) -> str:
    return str(s if s not in (None, "") else "–").replace("|", "/")


EV_PT = {"confirmed": "confirmado", "single-source": "fonte única", "not-found": "não encontrado", "": "sem dossiê"}
EV_LABEL_EN = {"confirmed": "confirmed", "single-source": "single source", "not-found": "not found", "": "no dossier"}


def markdown(data: dict, lang: str) -> str:
    pt = lang == "pt"
    c = data["counts"]

    def tr(a, b):
        return a if pt else b

    def nf(n: int) -> str:
        return f"{n:,}".replace(",", ".") if pt else f"{n:,}"

    out = [
        tr("# Labs e repositórios de terceiros", "# Labs and third-party repositories"), "",
        tr(f"> Gerado por `scripts/build_third_party.py` a partir de `data/ecosystem.json`, `data/tool-dossiers/` e do rastreador de exposição. "
           f"Dados de {data['as_of']}. TLP:CLEAR. Nada aqui foi executado por este repositório.",
           f"> Generated by `scripts/build_third_party.py` from `data/ecosystem.json`, `data/tool-dossiers/` and the exposure tracker. "
           f"Data as of {data['as_of']}. TLP:CLEAR. This repository ran none of these tools."), "",
        tr(f"Todo repositório de terceiros que alguém pode querer rodar num laboratório, num só lugar: {c['labs']} labs para praticar, "
           f"{c['agents']} frameworks de pentest e red team agêntico ({c['agents_with_dossier']} com dossiê) e {c['evals']} ferramentas de "
           f"red team e avaliação de LLM. Em {c['agents_misuse_confirmed']} frameworks o uso em intrusão real está confirmado, e "
           f"{c['agents_exposed']} têm consoles expostos na internet segundo o rastreador.",
           f"Every third-party repository a reader may want to run in a lab, in one place: {c['labs']} practice labs, "
           f"{c['agents']} agentic pentest and red-team frameworks ({c['agents_with_dossier']} with a dossier) and {c['evals']} LLM "
           f"red-team and evaluation tools. For {c['agents_misuse_confirmed']} frameworks use in real intrusions is confirmed, and "
           f"{c['agents_exposed']} have consoles exposed on the internet according to the tracker."), "",
        tr("## Antes de rodar no laboratório", "## Before you run one in a lab"), "",
        *tr([
            "- Leia [GUARDRAILS-AGENTIC-SELF-TEST.md](../GUARDRAILS-AGENTIC-SELF-TEST.md) e passe o preflight. Alvo só seu, com autorização escrita; nunca terceiros.",
            "- Rede isolada, sem rota para produção. O console do framework também é superfície de ataque: não o publique na internet; a coluna de IPs expostos mostra quem já fez isso.",
            "- Chaves de modelo com limite de gasto e escopo mínimo, nunca as de produção. Use canários para ver se o agente vaza o que lê.",
            "- Fixe o commit que você revisou. Há cópias comunitárias, forks e homônimos (ARTEX, CyberStrikeAI, CyberStrike): confira o dono do repositório no dossiê antes de clonar.",
            "- Trate a saída como não confiável: o agente lê conteúdo hostil do alvo e pode ser induzido por injeção de prompt.",
        ], [
            "- Read [GUARDRAILS-AGENTIC-SELF-TEST.md](GUARDRAILS-AGENTIC-SELF-TEST.md) and pass the preflight. Your own target, with written authorisation; never third parties.",
            "- Isolated network, no route to production. The framework's console is attack surface too: do not publish it; the exposed-hosts column shows who already did.",
            "- Model keys with a spending cap and minimal scope, never production keys. Use canaries to see whether the agent leaks what it reads.",
            "- Pin the commit you reviewed. Community copies, forks and namesakes exist (ARTEX, CyberStrikeAI, CyberStrike): check the repository owner in the dossier before cloning.",
            "- Treat output as untrusted: the agent reads hostile target content and can be steered by prompt injection.",
        ]), "",
        tr("## Labs para praticar", "## Practice labs"), "",
        tr("| Lab | Repositório | Licença | Último commit | Técnicas | Registro |", "| Lab | Repository | Licence | Last commit | Techniques | Record |"),
        "|---|---|---|---|---|---|",
    ]
    for r in data["labs"]:
        out.append(f"| {_cell(r['name'])} | {_link({**r, 'lang': lang})} | {_cell(r['license'])} | {_cell(r['last_commit'])} | "
                   f"{_cell(', '.join(f'`{t}`' for t in r['techniques']))} | `{r['ref']}` |")
    out += ["", tr("## Frameworks de pentest e red team agêntico", "## Agentic pentest and red-team frameworks"), "",
            tr("Ordem: nível de ameaça do dossiê (A, B, C), depois hosts expostos. **Uso malicioso** vem do dossiê: confirmado, fonte única ou não encontrado. "
               "Sem dossiê quer dizer que o repositório foi lido, mas a ferramenta ainda não foi avaliada.",
               "Order: dossier threat tier (A, B, C), then exposed hosts. **Malicious use** comes from the dossier: confirmed, single source or not found. "
               "No dossier means the repository was read but the tool has not been assessed yet."), "",
            tr("| Ferramenta | Repositório | Licença | Atividade | Nível | Uso malicioso | IPs expostos | Registro |",
               "| Tool | Repository | Licence | Activity | Tier | Malicious use | Exposed hosts | Record |"),
            "|---|---|---|---|---|---|--:|---|"]
    for r in data["agents"]:
        ev = (EV_PT if pt else EV_LABEL_EN)[r["evidence"]]
        rec = f"`{r['ref']}`" + (f" · {tr('dossiê', 'dossier')} `{r['dossier']}`" if r["dossier"] else "")
        out.append(f"| {_cell(r['name'])} | {_link({**r, 'lang': lang})} | {_cell(_short(r['license'], 24))} | {_cell(r['last_activity'])} | "
                   f"{_cell(r['tier'])} | {ev} | {nf(r['active']) if r['active'] else '–'} | {rec} |")
    out += ["", tr("## Ferramentas de red team e avaliação de LLM", "## LLM red-team and evaluation tools"), "",
            tr("| Ferramenta | Repositório | Licença | Último commit | Registro |", "| Tool | Repository | Licence | Last commit | Record |"),
            "|---|---|---|---|---|"]
    for r in data["evals"]:
        out.append(f"| {_cell(r['name'])} | {_link({**r, 'lang': lang})} | {_cell(r['license'])} | {_cell(r['last_commit'])} | `{r['ref']}` |")
    out += ["", tr("## Onde este inventário alimenta o repositório", "## Where this inventory feeds the repository"), "",
            *tr([
                "- **Dossiês de ferramenta** (`data/tool-dossiers/`): um framework sem dossiê nesta página é candidato a dossiê; a linhagem de forks entra no dossiê do original.",
                "- **Exposição** (`data/exposure/offensive-agency.json`): consoles expostos por ferramenta; um framework novo com console web vira pedido de impressão digital ao rastreador.",
                "- **Detecções** (`detections/`): o que o framework embrulha (ferramentas de AD, varredores, servidor MCP) define o que caçar no host que o roda.",
                "- **Ecossistema** (`docs/ECOSYSTEM.md`): cada linha sem dossiê é uma entrada `ECO-` com licença e último commit verificados.",
                "- **Whitepaper das eras** (`docs/pt-BR/ERAS-AMEACAS-IA.md`): a contagem de kits abertos sustenta a leitura da era do kit.",
            ], [
                "- **Tool dossiers** (`data/tool-dossiers/`): a framework with no dossier on this page is a dossier candidate; fork lineage goes into the original's dossier.",
                "- **Exposure** (`data/exposure/offensive-agency.json`): exposed consoles per tool; a new framework with a web console becomes a fingerprint request to the tracker.",
                "- **Detections** (`detections/`): what a framework wraps (AD tooling, scanners, an MCP server) decides what to hunt on the host that runs it.",
                "- **Ecosystem** (`docs/ECOSYSTEM.md`): every row without a dossier is an `ECO-` entry with a verified licence and last commit.",
                "- **Eras whitepaper** (`docs/pt-BR/ERAS-AMEACAS-IA.md`): the count of open kits supports the kit-era reading.",
            ]), "",
            tr("## Método", "## Method"), "",
            tr(f"Nas entradas do ecossistema, licença e último commit vêm de clone raso do repositório (README e LICENSE lidos, nada executado). Nos frameworks com dossiê, "
               f"licença, nível, uso malicioso e atividade vêm do dossiê; IPs expostos, do rastreador público na data do dossiê. {c['no_public_repo']} ferramentas com dossiê não têm repositório público.",
               f"For ecosystem entries, licence and last commit come from a shallow clone of the repository (README and LICENSE read, nothing run). For frameworks with a dossier, "
               f"licence, tier, malicious use and activity come from the dossier; exposed hosts from the public tracker as of the dossier. {c['no_public_repo']} tools with a dossier have no public repository."),
            ""]
    return "\n".join(out)


def outputs() -> dict[Path, str]:
    data = collect()
    return {DOC_PT: markdown(data, "pt"), DOC_EN: markdown(data, "en"),
            SITE: json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="fail when a generated file is stale")
    args = ap.parse_args()
    stale = []
    for path, text in outputs().items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.write_text(text, encoding="utf-8")
    if stale:
        print("third-party repos page is stale: " + ", ".join(stale) + " (run python3 scripts/build_third_party.py)", file=sys.stderr)
        return 1
    print("third-party repos page: " + ("current" if args.check else "written"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
