#!/usr/bin/env python3
"""Build the OsintIA page: tracking malicious agentic architectures through three independent lenses.

For every agentic offensive framework we know of, the page puts side by side:

1. target-side attribution: does the framework's own traffic leave a framework-exclusive trace on the target?
   (data/agent-signatures.json, a snapshot of Raven-Gt/ai-agent-attack-signatures read in the original);
2. internet exposure: how many of its consoles are online now (data/exposure/offensive-agency.json);
3. malicious use: is its use in intrusions confirmed by the records (data/tools.json)?

A fourth view, from data/framework-stages.json, records who supplies each attack stage in 19 builds of 18
frameworks (the framework's code, a wrapped tool, the model through a shell, or nobody), so a defender can see which
stages leave framework strings to detect and which depend on the model.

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
MARK = {"code": "●", "wrapped": "◐", "model": "○", "absent": "·"}
GROUPS = ("built-for-intrusion", "used-for-intrusion", "harness-or-web-tool")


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
    eco = {e["id"]: e for e in _load(ROOT / "data" / "ecosystem.json")}
    by_id = {t["id"]: t for t in tools}
    by_name = {norm(t["name"]): t for t in tools}
    active = {a["tool_id"]: a["active"] for a in exp["agents"]}
    aliases = {}
    for p in (ROOT / "data" / "tool-dossiers").glob("*.json"):
        d = _load(p)
        aliases[p.stem] = [a for a in (d.get("identity") or {}).get("aliases", []) if not a.startswith(("ghcr.io/", "docker.io/"))]

    rows, seen = [], set()

    def row(name: str, tool: dict | None, audit: dict | None, eco_rec: dict | None = None) -> dict:
        tid = tool["id"] if tool else (eco_rec["id"] if eco_rec else "")
        act = active.get(tid) if tool else None
        att = audit["attribution"] if audit else "not-audited"
        study = (audit or {}).get("framework", "")
        dossier = (tool or {}).get("dossier_slug") or ""
        aka = [a for a in aliases.get(dossier, []) if norm(a) not in (norm(name), norm(study))]
        return {
            "name": name,
            "study_name": study if study and norm(study) != norm(name) else "",
            "aka": aka,
            "ref": tid,
            "dossier": dossier,
            "repo": (eco_rec or {}).get("url", ""),
            "tier": (tool or {}).get("tier") or "",
            "evidence": (tool or {}).get("malicious_use_evidence") or "",
            "active": act,
            "attribution": att,
            "own_fingerprint": (audit or {}).get("own_fingerprint", ""),
            "validation": (audit or {}).get("validation", ""),
            "stack": (audit or {}).get("stack", ""),
            "note": (audit or {}).get("note", ""),
            "match": (audit or {}).get("match", ""),
            "lens": lens(att, act),
        }

    for f in sig["frameworks"]:
        ref = f.get("catalogue_ref")
        tool = by_id.get(ref) if ref else by_name.get(norm(f["framework"]))
        eco_rec = eco.get(ref) if ref else None
        name = tool["name"] if tool else (eco_rec["name"] if eco_rec else f["framework"])
        rows.append(row(name, tool, f, eco_rec))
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
        "audited_named_differently": sum(1 for r in audited if r["study_name"]),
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
    stages = collect_stages(by_id, eco)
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
        "stages": stages,
    }


def collect_stages(by_id: dict, eco: dict) -> dict:
    """Who supplies each attack stage, from data/framework-stages.json; fails loudly on a bad value or reference."""
    fs = _load(ROOT / "data" / "framework-stages.json")
    names, vals = fs["stages"], set(fs["values"])
    rows = []
    for r in fs["frameworks"]:
        if set(r["stages"]) != set(names) or not set(r["stages"].values()) <= vals or r["group"] not in GROUPS:
            raise SystemExit(f"framework-stages.json: bad row {r['name']}")
        if not set(r["qualified"]) <= set(names):
            raise SystemExit(f"framework-stages.json: bad qualifier in {r['name']}")
        tool, rec = by_id.get(r["ref"]), eco.get(r["ref"])
        if not (tool or rec):
            raise SystemExit(f"framework-stages.json: unknown ref {r['ref']} ({r['name']})")
        rows.append(
            {
                **r,
                "dossier": (tool or {}).get("dossier_slug") or "",
                "repo": (rec or {}).get("url", ""),
                "evidence": (tool or {}).get("malicious_use_evidence") or "",
            }
        )
    totals = {s: sum(1 for r in rows if r["stages"][s] in ("code", "wrapped")) for s in names}
    if totals != fs["expected_totals"]:
        raise SystemExit(f"framework-stages.json: totals {totals} differ from the source's {fs['expected_totals']}")
    return {
        "source_ids": fs["source_ids"],
        "indicator_pack": fs["indicator_pack"],
        "as_of": fs["as_of"],
        "read_on": fs["read_on"],
        "stages": names,
        "takeaway": fs["takeaway"],
        "totals": totals,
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
        "stg": "Quem fornece cada etapa do ataque",
        "stg_note": "Leitura estática de 22 repositórios (18 frameworks, 19 builds), sem executar código, feita pela procyon.sh em dezembro de 2026. ● código do próprio framework, ◐ ferramenta embrulhada, ○ fornecido pelo modelo via shell, · ausente; * marca uma nota que a fonte qualificou como estreita, parcial ou limitada. Uma linha só de ○ é base de código pequena, não framework inofensivo: a etapa melhora a cada modelo novo sem nenhum commit.",
        "stg_cols": ["Framework", "Recon", "Web", "Rede", "Pós-exploração", "Credenciais e AD", "Movimento lateral", "C2", "Uso relatado (fonte)"],
        "stg_groups": {
            "built-for-intrusion": "Feitos para ir além do primeiro acesso",
            "used-for-intrusion": "Usados em intrusões",
            "harness-or-web-tool": "Harnesses e ferramentas web",
        },
        "stg_totals": "Linhas com ● ou ◐, de {n}",
        "stg_take": "Leitura: a capacidade de código se concentra em recon e web e quase some depois do primeiro acesso; vários frameworks com menos código de ataque têm o histórico de incidentes mais pesado, então o modelo e o operador cobrem a diferença. Assinaturas pegam o que é código; o que é ○ só aparece como comportamento.",
        "stg_src": "Fonte: série da procyon.sh, Partes 1 a 4, e o pacote de indicadores dela ({pack}; nenhuma regra ou literal copiado aqui), lidos no original em {date}.",
        "limits": "Limites",
        "limit_items": [
            "Atribuível no alvo vem de um estudo único, ainda não replicado; os próprios mantenedores de vários frameworks corrigiram entradas.",
            "Hosts ativos vêm do rastreador de exposição e medem implantação, não abuso.",
            'Frameworks não auditados pelo estudo aparecem com "não auditado": não confundir com "não atribuível".',
            "Nenhuma regra, literal de assinatura ou User-Agent é copiado aqui; use o repositório do estudo e meça os falsos positivos no seu tráfego antes de implantar.",
        ],
        "incons": "Divergências na própria fonte",
        "dossier": "dossiê",
        "study_as": "no estudo",
        "aka": "também",
        "names": "Nomes diferentes: {n} frameworks aparecem no estudo com um nome e no nosso catálogo com outro. A tabela mostra os dois, mais os apelidos dos dossiês, e a busca da página encontra qualquer um deles.",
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
        "stg": "Who supplies each attack stage",
        "stg_note": "Static read of 22 repositories (18 frameworks, 19 builds), with no code run, by procyon.sh in December 2026. ● the framework's own code, ◐ a wrapped tool, ○ supplied by the model through a shell, · absent; * marks a rating the source qualified as narrow, partial or limited. A row of ○ means a small codebase, not a harmless framework: the stage improves with each new model and needs no commit.",
        "stg_cols": ["Framework", "Recon", "Web", "Network", "Post-exploitation", "Credentials and AD", "Lateral movement", "C2", "Reported use (source)"],
        "stg_groups": {
            "built-for-intrusion": "Built to go past first access",
            "used-for-intrusion": "Used in intrusions",
            "harness-or-web-tool": "Harnesses and web tools",
        },
        "stg_totals": "Rows with ● or ◐, of {n}",
        "stg_take": "Reading: code sits in recon and web and nearly vanishes after first access; several frameworks with the least attack code have the heaviest incident record, so the model and the operator make up the difference. Signatures catch what is code; what is ○ shows only as behaviour.",
        "stg_src": "Source: the procyon.sh series, Parts 1 to 4, and its indicator pack ({pack}; no rule or literal copied here), read in the original on {date}.",
        "limits": "Limits",
        "limit_items": [
            "Attributable on target comes from a single study, not yet replicated; maintainers of several frameworks corrected entries.",
            "Active hosts come from the exposure tracker and measure deployment, not abuse.",
            'Frameworks the study did not audit show "not audited": do not read it as "not attributable".',
            "No rule, signature literal or user agent is copied here; use the study's repository and measure false positives on your own traffic before deploying.",
        ],
        "incons": "Inconsistencies in the source itself",
        "dossier": "dossier",
        "study_as": "in the study",
        "aka": "also",
        "names": "Different names: {n} frameworks appear in the study under one name and in our catalogue under another. The table shows both, plus the dossier aliases, and the page search finds any of them.",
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
    out += [
        "",
        f"## {L['table']} ({c['rows']})",
        "",
        L["names"].format(n=c["audited_named_differently"]),
        "",
        "| " + " | ".join(L["cols"]) + " |",
        "|---|---|---|---:|---|---|---|",
    ]
    for r in d["rows"]:
        alt = []
        if r.get("study_name"):
            alt.append(f"{L['study_as']}: {r['study_name']}")
        if r.get("aka"):
            alt.append(f"{L['aka']}: " + ", ".join(r["aka"][:4]))
        name = r["name"] + (f" <br><sub>{' · '.join(alt)}</sub>" if alt else "")
        rec = (f"`{r['ref']}`" if r["ref"] else "–") + (f" · {L['dossier']} `{r['dossier']}`" if r["dossier"] else "")
        out.append(
            f"| {name} | {rec} | {L['ev'].get(r['evidence'], '–')} | {nf(r['active']) if r['active'] else '–'} | "
            f"{L['att'][r['attribution']]} | {L['val'].get(r['validation'], '–')} | {L['lens'][r['lens']]} |"
        )
    out += stages_md(d["stages"], L)
    out += ["", f"## {L['limits']}", ""] + [f"- {x}" for x in L["limit_items"]]
    out += ["", f"### {L['incons']}", ""] + [f"- {x}" for x in d["inconsistencies"]]
    out += [
        "",
        f"{L['source']}: [{s['repository'].replace('https://github.com/', '')}]({s['repository']}) (`{s['source_id']}`, {s['license']}, "
        f"commit `{s['commit']}` {s['commit_date']}), {L['read']} {s['read_on']}.",
        "",
    ]
    return "\n".join(out)


def stages_md(st: dict, L: dict) -> list[str]:
    out = ["", f"## {L['stg']}", "", L["stg_note"], "", "| " + " | ".join(L["stg_cols"]) + " |", "|---|" + ":-:|" * len(st["stages"]) + "---|"]
    for g in GROUPS:
        out.append(f"| **{L['stg_groups'][g]}** |" + " |" * (len(st["stages"]) + 1))
        for r in (x for x in st["rows"] if x["group"] == g):
            cells = [MARK[r["stages"][s]] + ("*" if s in r["qualified"] else "") for s in st["stages"]]
            out.append(f"| {r['name']} <br><sub>`{r['ref']}`</sub> | " + " | ".join(cells) + f" | {r['reported_use']} |")
    out.append(f"| {L['stg_totals'].format(n=len(st['rows']))} | " + " | ".join(str(st["totals"][s]) for s in st["stages"]) + " | |")
    out += ["", L["stg_take"], "", L["stg_src"].format(pack=st["indicator_pack"], date=st["read_on"])]
    return out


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
