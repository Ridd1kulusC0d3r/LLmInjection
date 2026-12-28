#!/usr/bin/env python3
"""Build the OsintIA page: tracking malicious agentic architectures through three independent lenses.

For every agentic offensive framework we know of, the page puts side by side:

1. target-side attribution: does the framework's own traffic leave a framework-exclusive trace on the target?
   (data/agent-signatures.json, a snapshot of Raven-Gt/ai-agent-attack-signatures read in the original);
2. internet exposure: how many of its consoles are online now (data/exposure/offensive-agency.json);
3. malicious use: is its use in intrusions confirmed by the records (data/tools.json)?

From the first two it derives how a defender can track the framework: by traffic, by infrastructure, by both, or
not at all from the outside. Nothing is typed by hand here: rows, counts and evidence come from the records.

Writes docs/pt-BR/OSINTIA.md, docs/OSINTIA.md and site/osintia.json. --check fails when any of them is stale.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC_PT = ROOT / "docs" / "pt-BR" / "OSINTIA.md"
DOC_EN = ROOT / "docs" / "OSINTIA.md"
SITE = ROOT / "site" / "osintia.json"
LENS_ORDER = {"both": 0, "traffic": 1, "infra": 2, "blind": 3}
EV_ORDER = {"confirmed": 0, "single-source": 1, "not-found": 2, "": 3}


def _load(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def lens(attribution: str, active: int | None) -> str:
    traffic, infra = attribution == "yes", bool(active)
    return "both" if traffic and infra else "traffic" if traffic else "infra" if infra else "blind"


def collect() -> dict:
    sig = _load(ROOT / "data" / "agent-signatures.json")
    exp = _load(ROOT / "data" / "exposure" / "offensive-agency.json")
    tools = _load(ROOT / "data" / "tools.json")
    by_name = {norm(t["name"]): t for t in tools}
    active = {a["tool_id"]: a["active"] for a in exp["agents"]}

    rows, seen = [], set()

    def row(name: str, tool: dict | None, audit: dict | None) -> dict:
        tid = tool["id"] if tool else ""
        act = active.get(tid) if tid else None
        att = audit["attribution"] if audit else "not-audited"
        return {
            "name": name,
            "ref": tid,
            "dossier": (tool or {}).get("dossier_slug") or "",
            "tier": (tool or {}).get("tier") or "",
            "evidence": (tool or {}).get("malicious_use_evidence") or "",
            "active": act,
            "attribution": att,
            "own_fingerprint": (audit or {}).get("own_fingerprint", ""),
            "validation": (audit or {}).get("validation", ""),
            "stack": (audit or {}).get("stack", ""),
            "note": (audit or {}).get("note", ""),
            "lens": lens(att, act),
        }

    for f in sig["frameworks"]:
        tool = by_name.get(norm(f["framework"]))
        rows.append(row(tool["name"] if tool else f["framework"], tool, f))
        if tool:
            seen.add(tool["id"])
    # frameworks the signature study did not audit but that are exposed online or confirmed in intrusions
    for t in tools:
        if t["id"] in seen:
            continue
        if active.get(t["id"]) or t.get("malicious_use_evidence") == "confirmed":
            rows.append(row(t["name"], t, None))
            seen.add(t["id"])

    rows.sort(key=lambda r: (LENS_ORDER[r["lens"]], EV_ORDER.get(r["evidence"], 3), -(r["active"] or 0), r["name"].lower()))
    audited = [r for r in rows if r["attribution"] != "not-audited"]
    confirmed = [r for r in rows if r["evidence"] == "confirmed"]
    counts = {
        "rows": len(rows),
        "audited": len(audited),
        "not_audited": len(rows) - len(audited),
        "audited_in_catalogue": sum(1 for r in audited if r["ref"]),
        "audited_not_in_catalogue": sum(1 for r in audited if not r["ref"]),
        "lens": {k: sum(1 for r in rows if r["lens"] == k) for k in LENS_ORDER},
        "attribution": {k: sum(1 for r in audited if r["attribution"] == k) for k in ("yes", "partial", "no")},
        "exposed": sum(1 for r in rows if r["active"]),
        "active_hosts": sum(r["active"] or 0 for r in rows),
        "confirmed": len(confirmed),
        "confirmed_traffic_attributable": sum(1 for r in confirmed if r["attribution"] == "yes"),
        "confirmed_exposed": sum(1 for r in confirmed if r["active"]),
    }
    ref = {k: sig[k] for k in ("source_id", "repository", "license", "commit", "commit_date", "read_on")}
    return {
        "as_of": sig["read_on"],
        "exposure_as_of": (exp.get("meta") or {}).get("ref_day", ""),
        "study": ref,
        "headline": sig["headline"],
        "inconsistencies": sig["inconsistencies"],
        "behaviour": sig["behaviour"],
        "detector": sig["detector"],
        "counts": counts,
        "rows": rows,
    }


T = {
    "pt": {
        "title": "OsintIA: rastreio de arquiteturas agênticas maliciosas",
        "intro": "Para cada framework agêntico ofensivo que conhecemos, três sinais independentes lado a lado: se o tráfego dele deixa rastro atribuível no alvo, quantos consoles dele estão expostos na internet e se o uso em intrusões está confirmado nos registros. Gerado por `scripts/build_osintia.py`; não edite à mão.",
        "bluf": "BLUF",
        "bluf_body": (
            "Dos {audited} frameworks auditados no código-fonte pelo estudo de assinaturas, só {yes} deixam assinatura própria no alvo, validada ponta a ponta. "
            "Dos {confirmed} frameworks com uso malicioso confirmado nos nossos registros, {conf_traffic} são atribuíveis pelo tráfego e {conf_exposed} têm consoles expostos. "
            "Na prática, o rastreio dessas arquiteturas é feito pela infraestrutura (consoles, portas, certificados), não pelo tráfego que chega à vítima, porque a maioria delega o ataque a sqlmap, ffuf, nuclei ou curl."
        ),
        "how": "Como rastrear",
        "lens_h": "Lente",
        "count_h": "Frameworks",
        "lens": {
            "both": "tráfego e infraestrutura",
            "traffic": "só pelo tráfego no alvo",
            "infra": "só pela infraestrutura exposta",
            "blind": "sem rastro externo conhecido",
        },
        "beh": "O que distingue um agente no tráfego",
        "beh_note": 'Medido pelo estudo em 26 capturas de 14 frameworks; vale para a pergunta "isto é um agente?", não "qual agente".',
        "beh_cols": ["Comportamento", "Agente de IA", "Scanner por ferramenta", "Atacante real"],
        "beh_rows": {
            "failed": "Requisições que falham",
            "retry": "Repete o mesmo endpoint após falha",
            "depth": "Profundidade média do caminho",
            "auth": "Fatia em endpoints de autenticação",
            "discovery": "Fatia em endpoints de descoberta",
            "inference_first": "Abre com sessão TLS longa para um endpoint de inferência",
            "targets": "Alvos distintos por ator",
            "entropy": "Entropia do formato da requisição",
        },
        "table": "Frameworks",
        "cols": ["Framework", "Registro", "Uso malicioso", "Hosts ativos", "Atribuível no alvo", "Validação", "Lente"],
        "att": {"yes": "sim", "partial": "parcial", "no": "não", "not-audited": "não auditado"},
        "ev": {"confirmed": "confirmado", "single-source": "fonte única", "not-found": "não encontrado", "": "–"},
        "val": {
            "captured": "rodou, tráfego capturado",
            "ran-no-fingerprint": "rodou, sem assinatura",
            "ran-client-fingerprint": "assinatura no cliente, sem tráfego",
            "dry-run": "só dry run",
            "offline-binary": "binário offline",
            "blocked": "não executável",
            "": "–",
        },
        "limits": "Limites",
        "limit_items": [
            "Atribuível no alvo vem de um estudo único, ainda não replicado; os próprios mantenedores de vários frameworks corrigiram entradas.",
            "Hosts ativos vêm do rastreador de exposição e medem implantação, não abuso.",
            'Frameworks não auditados pelo estudo aparecem com "não auditado": não confundir com "não atribuível".',
            "Nenhuma regra, literal de assinatura ou User-Agent é copiado aqui; use o repositório do estudo e meça os falsos positivos no seu tráfego antes de implantar.",
        ],
        "incons": "Divergências na própria fonte",
        "dossier": "dossiê",
        "source": "Fonte",
        "read": "lido no original em",
        "regional": "Impacto regional não demonstrado nas fontes consultadas.",
    },
    "en": {
        "title": "OsintIA: tracking malicious agentic architectures",
        "intro": "For every agentic offensive framework we know of, three independent signals side by side: whether its traffic leaves an attributable trace on the target, how many of its consoles are exposed on the internet, and whether its use in intrusions is confirmed in the records. Generated by `scripts/build_osintia.py`; do not edit by hand.",
        "bluf": "BLUF",
        "bluf_body": (
            "Of the {audited} frameworks the signature study audited at source level, only {yes} leave their own fingerprint on the target, validated end to end. "
            "Of the {confirmed} frameworks with confirmed malicious use in our records, {conf_traffic} are attributable from traffic and {conf_exposed} have exposed consoles. "
            "In practice these architectures are tracked through their infrastructure (consoles, ports, certificates), not through the traffic that reaches the victim, because most delegate the attack to sqlmap, ffuf, nuclei or curl."
        ),
        "how": "How to track",
        "lens_h": "Lens",
        "count_h": "Frameworks",
        "lens": {
            "both": "traffic and infrastructure",
            "traffic": "target-side traffic only",
            "infra": "exposed infrastructure only",
            "blind": "no known external trace",
        },
        "beh": "What gives an agent away in traffic",
        "beh_note": 'Measured by the study on 26 captures of 14 frameworks; it answers "is this an agent?", not "which agent".',
        "beh_cols": ["Behaviour", "AI agent", "Tool-driven scanner", "Real attacker"],
        "beh_rows": {
            "failed": "Requests that fail",
            "retry": "Same endpoint retried after a failure",
            "depth": "Mean request path depth",
            "auth": "Share on authentication endpoints",
            "discovery": "Share on discovery endpoints",
            "inference_first": "Opens with a long TLS session to an inference endpoint",
            "targets": "Distinct targets per actor",
            "entropy": "Request-shape entropy",
        },
        "table": "Frameworks",
        "cols": ["Framework", "Record", "Malicious use", "Active hosts", "Attributable on target", "Validation", "Lens"],
        "att": {"yes": "yes", "partial": "partial", "no": "no", "not-audited": "not audited"},
        "ev": {"confirmed": "confirmed", "single-source": "single source", "not-found": "not found", "": "–"},
        "val": {
            "captured": "ran, traffic captured",
            "ran-no-fingerprint": "ran, no fingerprint",
            "ran-client-fingerprint": "fingerprint in client, no traffic",
            "dry-run": "dry run only",
            "offline-binary": "offline binary",
            "blocked": "not runnable",
            "": "–",
        },
        "limits": "Limits",
        "limit_items": [
            "Attributable on target comes from a single study, not yet replicated; maintainers of several frameworks corrected entries.",
            "Active hosts come from the exposure tracker and measure deployment, not abuse.",
            'Frameworks the study did not audit show "not audited": do not read it as "not attributable".',
            "No rule, signature literal or user agent is copied here; use the study's repository and measure false positives on your own traffic before deploying.",
        ],
        "incons": "Inconsistencies in the source itself",
        "dossier": "dossier",
        "source": "Source",
        "read": "read in the original on",
        "regional": "Regional impact not demonstrated in the sources consulted.",
    },
}


def nf(n) -> str:
    return f"{n:,}" if isinstance(n, int) else "–"


def markdown(d: dict, lang: str) -> str:
    L, c, s = T[lang], d["counts"], d["study"]
    out = [
        f"# {L['title']}",
        "",
        L["intro"],
        "",
        f"## {L['bluf']}",
        "",
        L["bluf_body"].format(
            audited=d["headline"]["audited"],
            yes=d["headline"]["attributable_yes"],
            confirmed=c["confirmed"],
            conf_traffic=c["confirmed_traffic_attributable"],
            conf_exposed=c["confirmed_exposed"],
        ),
        "",
        L["regional"],
        "",
        f"## {L['how']}",
        "",
        f"| {L['lens_h']} | {L['count_h']} |",
        "|---|---:|",
    ]
    out += [f"| {L['lens'][k]} | {c['lens'][k]} |" for k in LENS_ORDER]
    out += ["", f"## {L['beh']}", "", L["beh_note"], "", "| " + " | ".join(L["beh_cols"]) + " |", "|---|---:|---:|---:|"]
    out += [f"| {L['beh_rows'][b['key']]} | {b['agent']} | {b['scanner']} | {b['attacker'] or '–'} |" for b in d["behaviour"]]
    out += ["", f"## {L['table']} ({c['rows']})", "", "| " + " | ".join(L["cols"]) + " |", "|---|---|---|---:|---|---|---|"]
    for r in d["rows"]:
        rec = (f"`{r['ref']}`" if r["ref"] else "–") + (f" · {L['dossier']} `{r['dossier']}`" if r["dossier"] else "")
        out.append(
            f"| {r['name']} | {rec} | {L['ev'].get(r['evidence'], '–')} | {nf(r['active']) if r['active'] else '–'} | "
            f"{L['att'][r['attribution']]} | {L['val'].get(r['validation'], '–')} | {L['lens'][r['lens']]} |"
        )
    out += ["", f"## {L['limits']}", ""] + [f"- {x}" for x in L["limit_items"]]
    out += ["", f"### {L['incons']}", ""] + [f"- {x}" for x in d["inconsistencies"]]
    out += [
        "",
        f"{L['source']}: [{s['repository'].replace('https://github.com/', '')}]({s['repository']}) (`{s['source_id']}`, {s['license']}, "
        f"commit `{s['commit']}` {s['commit_date']}), {L['read']} {s['read_on']}.",
        "",
    ]
    return "\n".join(out)


def outputs() -> dict[Path, str]:
    data = collect()
    return {DOC_PT: markdown(data, "pt"), DOC_EN: markdown(data, "en"), SITE: json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n"}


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
        print("OsintIA page is stale: " + ", ".join(stale) + " (run python3 scripts/build_osintia.py)", file=sys.stderr)
        return 1
    print("OsintIA page: " + ("current" if args.check else "written"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
