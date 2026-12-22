#!/usr/bin/env python3
"""Per-tool intelligence dossiers for the agentic offensive frameworks on the Exposure tab.

Each data/tool-dossiers/<slug>.json dissects one tool. The sections are:

- identity and OSINT;
- architecture;
- artefacts;
- threat profile;
- Diamond Model;
- TTPs;
- threat model;
- hunting hypotheses;
- ICD 203 judgments;
- gaps.

<slug> matches agents[].slug in data/exposure/offensive-agency.json, and the exposure counts are joined from that file
at build time. A framework the tracker does not follow has exposure_slug null in data/tools.json and no counts. The dossier never copies them.

    python scripts/build_tool_dossiers.py --check        # validate every dossier (make check)
    python scripts/build_tool_dossiers.py --out _site    # write static/dossier-<slug>.html, static/dossiers.html and dossiers.json
"""

from __future__ import annotations

import argparse
import ipaddress
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "data" / "tool-dossiers"
TOP = ["meta", "bluf_pt", "bluf_en", "identity", "osint", "architecture", "artefacts", "exposure_notes", "threat_profile",
       "diamond", "ttps", "threat_model", "hunting", "judgments", "gaps", "source_ids"]
TIERS = {"A", "B", "C"}
ICD = ["quase certo", "muito provável", "provável", "chance equilibrada", "improvável", "muito improvável", "remoto"]
CONF = {"alta", "média", "baixa"}
PHASES = ["recon", "initial-access", "execution", "persistence", "privilege-escalation", "credential-access", "discovery",
          "lateral-movement", "collection", "exfiltration", "c2", "impact"]
PHASE_PT = {"recon": "Reconhecimento", "initial-access": "Acesso inicial", "execution": "Execução", "persistence": "Persistência",
            "privilege-escalation": "Escalada de privilégio", "credential-access": "Credenciais", "discovery": "Descoberta",
            "lateral-movement": "Movimento lateral", "collection": "Coleta", "exfiltration": "Exfiltração", "c2": "Comando e controle",
            "impact": "Impacto"}
# Refanged indicators and secrets have no place in a TLP:CLEAR dossier.
BAD = [(re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"), "undefanged IPv4"),
       (re.compile(r"(?i)\b(?:password|senha)\s*[:=]\s*\S+"), "credential-looking text"),
       (re.compile(r"\b(?:sk|ssk)_[A-Za-z0-9]{16,}"), "key-looking string")]


def _public_ip(s: str) -> bool:
    """Loopback, private, link-local and unspecified addresses are configuration, not indicators."""
    try:
        ip = ipaddress.ip_address(s)
    except ValueError:
        return False  # version strings such as 1.2.3.400
    return not (ip.is_private or ip.is_loopback or ip.is_unspecified or ip.is_link_local or ip.is_reserved)


def _load(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def exposure() -> dict:
    return {a["slug"]: a for a in _load(ROOT / "data" / "exposure" / "offensive-agency.json")["agents"]}


def dossiers() -> list[dict]:
    return [_load(p) for p in sorted(DIR.glob("*.json"))] if DIR.exists() else []


def _walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from _walk(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from _walk(v, f"{path}[{i}]")
    elif isinstance(o, str):
        yield path, o


def _ids(o, key: str):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key and isinstance(v, list):
                yield from v
            elif k == "source_id" and key == "source_ids" and isinstance(v, str):
                yield v
            else:
                yield from _ids(v, key)
    elif isinstance(o, list):
        for v in o:
            yield from _ids(v, key)


def check() -> list[str]:
    errs: list[str] = []
    exp = exposure()
    srcs = {s["id"] for s in _load(ROOT / "data" / "sources.json")}
    dets = {d["id"] for d in _load(ROOT / "data" / "detections.json")}
    tools = {t["id"]: t for t in _load(ROOT / "data" / "tools.json")}
    for p in sorted(DIR.glob("*.json")) if DIR.exists() else []:
        n = p.name
        try:
            d = _load(p)
        except json.JSONDecodeError as e:
            errs.append(f"{n}: invalid JSON ({e})")
            continue
        missing = [k for k in TOP if k not in d]
        if missing:
            errs.append(f"{n}: missing keys {missing}")
            continue
        m = d["meta"]
        if m.get("slug") != p.stem:
            errs.append(f"{n}: meta.slug {m.get('slug')!r} != file name")
        if p.stem not in exp and (tools.get(m.get("tool_id")) or {}).get("exposure_slug", p.stem) is not None:
            # a framework the exposure tracker does not follow declares exposure_slug null in data/tools.json
            errs.append(f"{n}: slug not in data/exposure/offensive-agency.json (set exposure_slug null in data/tools.json if it is not tracked)")
        if m.get("tier") not in TIERS:
            errs.append(f"{n}: tier must be A, B or C")
        if m.get("tlp") != "CLEAR":
            errs.append(f"{n}: tlp must be CLEAR")
        if m.get("tool_id") and m["tool_id"] not in tools:
            errs.append(f"{n}: tool_id {m['tool_id']} not in data/tools.json")
        for j in d["judgments"]:
            if j.get("probability") not in ICD:
                errs.append(f"{n}: judgment probability {j.get('probability')!r} is not an ICD 203 term")
            if j.get("confidence") not in CONF:
                errs.append(f"{n}: judgment confidence {j.get('confidence')!r}")
        for t in d["ttps"]:
            if t.get("phase") not in PHASES:
                errs.append(f"{n}: unknown TTP phase {t.get('phase')!r}")
        for sid in set(_ids(d, "source_ids")) | set(d["source_ids"]):
            if sid not in srcs:
                errs.append(f"{n}: source {sid} not in data/sources.json")
        for det in {x for h in d["hunting"] for x in h.get("existing_detections", [])}:
            if det not in dets:
                errs.append(f"{n}: detection {det} not in data/detections.json")
        for path, s in _walk(d):
            if path.endswith(".url"):
                continue
            for rx, why in BAD:
                hits = rx.findall(s)
                if why == "undefanged IPv4":
                    hits = [h for h in hits if _public_ip(h)]
                if hits:
                    errs.append(f"{n}{path}: {why}")
    return errs


# ---------- rendering (no-JS static pages, same layout as build_static_pages.py)

def _bp():
    sys.path.insert(0, str(ROOT / "scripts"))
    import build_static_pages as bp  # noqa: PLC0415
    return bp


def _li(items) -> str:
    items = [i for i in items if i]
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>" if items else "<p class='mut'>–</p>"


def _attack(ids) -> str:
    bp = _bp()
    return " ".join(f'<a href="https://attack.mitre.org/techniques/{bp.esc(i.replace(".", "/"))}/"><code>{bp.esc(i)}</code></a>' for i in ids or [])


def _atlas(ids) -> str:
    bp = _bp()
    return " ".join(f'<a href="https://atlas.mitre.org/techniques/{bp.esc(i)}"><code>{bp.esc(i)}</code></a>' for i in ids or [])



def upstream_ref(u: dict) -> str:
    """A link when the upstream reference is a URL; an image or package name without a scheme (ghcr.io/x/y) is shown as
    code, since as an href it would resolve as a broken local path (scripts/check_site.py)."""
    bp = _bp()
    if re.match(r"https?://", u["url"]):
        return f'<a href="{bp.esc(u["url"])}">{bp.esc(u["kind"])}</a>'
    return f'{bp.esc(u["kind"])}: <code>{bp.esc(u["url"])}</code>'


def render(d: dict, e: dict | None, p, lin: dict | None = None, names: dict | None = None, slugs: dict | None = None) -> str:
    bp = _bp()
    esc, tbl = bp.esc, bp.table
    m, i, o, a = d["meta"], d["identity"], d["osint"], d["architecture"]
    out = [f"<h1>Dossiê: {esc(m['name'])}</h1>",
           f"<p class='mut'>Corte {esc(m['as_of'])} · nível {esc(m['tier'])} · {esc(m['classification'])} · "
           f"{'uso dual' if m.get('dual_use') else 'uso não dual'} · evidência de uso malicioso: <b>{esc(m['malicious_use_evidence'])}</b> · TLP:{esc(m['tlp'])}</p>",
           "<p>" + " · ".join(x for x in [
               f'<a href="../#tab=hub&fam={esc(m["hub_id"])}">Central {esc(m["hub_id"])}</a>' if m.get("hub_id") else "",
               f"Registro <code>{esc(m['tool_id'])}</code>" if m.get("tool_id") else "",
               f"Diamond <code>{esc(m['diamond_id'])}</code>" if m.get("diamond_id") else "",
               f'<a href="{esc(e["tracker_url"])}">offensive.agency</a>' if e else "", '<a href="dossiers.html">Todos os dossiês</a>'] if x) + "</p>",
           "<h2>BLUF</h2>", f"<p class='note'>{esc(d['bluf_pt'])}</p>", f"<p class='mut' lang='en'>{esc(d['bluf_en'])}</p>"]
    if m.get("analyst_note"):
        out.append(f"<p class='mut'>Nota do analista: {esc(m['analyst_note'])}</p>")
    out += ["<h2>Identidade</h2>", tbl(["Campo", "Valor"], [
        ["Nomes alternativos", esc(", ".join(i["aliases"]) or "–")], ["Mantenedor", esc(i["maintainer"] or "–")],
        ["Situação", esc(i["status"] or "–")], ["Licença", esc(i["license"] or "–")], ["Linguagem", esc(", ".join(i["language"]) or "–")],
        ["Primeiro sinal", esc(i["first_seen"] or "–")], ["Última atividade", esc(i["last_activity"] or "–")],
        ["Fontes do projeto", " ".join(upstream_ref(u) for u in i["upstream"]) or "–"]])]
    if lin and (lin["parent"] or lin["children"]):
        names, slugs = names or {}, slugs or {}
        ref = lambda t: (f'<a href="dossier-{esc(slugs[t])}.html">{esc(names.get(t, t))}</a>' if t in slugs else esc(names.get(t, t)))  # noqa: E731
        rows = []
        if lin["parent"]:
            rows.append(["Derivado de", ref(lin["parent"]) + (f" ({esc(lin['parent_status'])})" if lin["parent_status"] else "")])
        if lin["root"] != d["meta"].get("tool_id"):
            rows.append(["Família (raiz)", ref(lin["root"])])
        if lin["children"]:
            rows.append(["Derivados", ", ".join(ref(c) for c in lin["children"])])
        out += ["<h3>Linhagem</h3>", tbl(["Campo", "Valor"], rows)]
    if i["forks_variants"]:
        out += ["<h3>Forks, rebrands e homônimos</h3>",
                tbl(["Nome", "Relação", "Fontes"], [[esc(f["name"]), esc(f["relation"]), p.srcs(f.get("source_ids", []))] for f in i["forks_variants"]])]
    rm = o["repo_metrics"]
    out += ["<h2>OSINT</h2>",
            f"<p class='mut'>Repositório: {esc(rm.get('stars') if rm.get('stars') is not None else '–')} estrelas, "
            f"{esc(rm.get('forks') if rm.get('forks') is not None else '–')} forks ({esc(rm.get('as_of') or 's/d')}). {esc(rm.get('note', ''))}</p>"]
    if o["timeline"]:
        out.append(tbl(["Data", "Evento", "Fontes"], [[esc(t["date"]), esc(t["event"]), p.srcs(t.get("source_ids", []))] for t in o["timeline"]]))
    if o["ecosystem"]:
        out += ["<h3>Ecossistema</h3>", tbl(["Tipo", "Nome", "Nota"], [[esc(x["kind"]), f"<code>{esc(x['name'])}</code>", esc(x["note"])] for x in o["ecosystem"]])]
    if o["community_signals"]:
        out += ["<h3>Sinais da comunidade</h3>",
                tbl(["Sinal", "Onde", "Peso", "Fontes"], [[esc(x["signal"]), esc(x["where"]), esc(x["weight"]), p.srcs(x.get("source_ids", []))] for x in o["community_signals"]])]
    out += ["<h2>Arquitetura</h2>", tbl(["Aspecto", "Descrição"], [
        ["Componentes", esc(", ".join(a["components"]) or "–")], ["Modelos e provedores", esc(", ".join(a["models_providers"]) or "–")],
        ["Desenho do agente", esc(a["agent_design"] or "–")], ["Ferramentas", esc(", ".join(a["tool_surface"]) or "–")],
        ["Portas padrão", esc(", ".join(map(str, a["default_ports"])) or "–")], ["Autenticação", esc(a["auth_model"] or "–")],
        ["Implantação", esc(", ".join(a["deployment"]) or "–")]])]
    if a.get("notes"):
        out.append(f"<p class='mut'>{esc(a['notes'])}</p>")
    if e:
        out += ["<h2>Exposição (offensive.agency, dado vivo)</h2>",
                tbl(["Ativos", "Confirmados", "Prováveis", "Novos", "Histórico", "Porta principal", "Países (top 5)"],
                    [[esc(e["active"]), esc(e["confirmed"]), esc(e["probable"]), esc(e["new"]), esc(e["all_time"]), esc(e.get("main_port", "")),
                      esc(", ".join(f"{c} {n}" for c, n in e.get("countries", [])[:5]))]])]
    out.append(f"<p class='note'>{esc(d['exposure_notes'] or 'IP exposto indica instância acessível, não quem a opera nem por quê.')}</p>")
    if e and e.get("fingerprints"):
        out.append("<details><summary>Impressões digitais usadas pelo rastreador</summary>" + _li(f"<code>{esc(f)}</code>" for f in e["fingerprints"]) + "</details>")
    if d["artefacts"]:
        out += ["<h2>Análise de artefatos</h2>",
                tbl(["Tipo", "Valor", "Onde", "Uso", "Risco de FP", "Fontes"],
                    [[esc(x["kind"]), f"<code>{esc(x['value'])}</code>", esc(x["where"]), esc(x["use"]), esc(x["fp_risk"]), p.srcs(x.get("source_ids", []))]
                     for x in d["artefacts"]])]
    tp = d["threat_profile"]
    out += ["<h2>Perfil de ameaça</h2>", f"<p>{esc(tp['summary'])}</p>",
            tbl(["Classe de evidência", "Motivações", "Setores", "Geografia"],
                [[esc(tp["evidence_class"]), esc(", ".join(tp["motivations"]) or "–"), esc(", ".join(tp["sectors"]) or "–"), esc(tp["geography"] or "–")]])]
    if tp["observed_users"]:
        out.append(tbl(["Usuário observado", "Relação", "Fontes"], [[f"<code>{esc(u['ref'])}</code>", esc(u["relation"]), p.srcs(u.get("source_ids", []))]
                                                                    for u in tp["observed_users"]]))
    dm = d["diamond"]

    def vert(k: str, label: str) -> str:
        v = dm[k]
        ev = ", ".join(f"{p.src(x['source_id'])} <span class='mut'>{esc(x.get('admiralty', ''))}</span>" for x in v.get("evidence", []))
        refs = " ".join(f"<code>{esc(r)}</code>" for r in v.get("refs", []))
        return f"<div class='dv'><h3>{esc(label)}</h3><p>{esc(v['text'] or '–')}</p><p class='mut'>{refs}</p><p class='mut'>{ev}</p></div>"
    out += ["<h2>Modelo Diamond</h2>",
            "<style>.dg{display:grid;grid-template-columns:1fr 1fr;gap:10px}.dv{border:1px solid var(--line);padding:8px 12px;border-radius:6px}"
            ".dv h3{margin:.2em 0}@media(max-width:700px){.dg{grid-template-columns:1fr}}</style>",
            "<div class='dg'>" + vert("adversary", "Adversário") + vert("capability", "Capacidade") + vert("infrastructure", "Infraestrutura")
            + vert("victim", "Vítima") + "</div>",
            f"<p><b>Eixo sociopolítico:</b> {esc(dm['socio_political'] or '–')}</p><p><b>Eixo tecnológico:</b> {esc(dm['technological'] or '–')}</p>"]
    if d["ttps"]:
        tt = sorted(d["ttps"], key=lambda t: PHASES.index(t["phase"]) if t["phase"] in PHASES else 99)
        out += ["<h2>TTPs e caminho de ataque</h2>",
                tbl(["Fase", "Comportamento", "ATT&CK", "ATLAS", "Observado", "Fontes"],
                    [[esc(PHASE_PT.get(t["phase"], t["phase"])), esc(t["text"]), _attack(t.get("attack")), _atlas(t.get("atlas")),
                      "sim" if t.get("observed") else "não (capacidade)", p.srcs(t.get("source_ids", []))] for t in tt])]
    tm = d["threat_model"]
    out.append("<h2>Modelagem de ameaças</h2>")
    if tm["as_attacker_capability"]:
        out += ["<h3>Como capacidade do atacante</h3>",
                tbl(["Cenário", "Pré-condições", "Impacto", "Probabilidade", "Mitigações"],
                    [[esc(s["scenario"]), esc(s["preconditions"]), esc(s["impact"]), f"{esc(s['likelihood'])} <span class='mut'>({esc(s['confidence'])})</span>",
                      esc("; ".join(s["mitigations"]))] for s in tm["as_attacker_capability"]])]
    if tm["if_deployed_internally"]:
        out += ["<h3>Se implantado na sua rede (STRIDE)</h3>",
                tbl(["Risco", "STRIDE", "Mitigação"], [[esc(r["risk"]), esc(r["stride"]), esc(r["mitigation"])] for r in tm["if_deployed_internally"]])]
    if tm["abuse_of_the_agent"]:
        out += ["<h3>Abuso do próprio agente</h3>",
                tbl(["Risco", "Mitigação"], [[esc(r["risk"]), esc(r["mitigation"])] for r in tm["abuse_of_the_agent"]])]
    if d["hunting"]:
        out += ["<h2>Hunting</h2>",
                tbl(["Hipótese", "Fontes de dados", "Lógica", "Detecções existentes", "Falsos positivos"],
                    [[esc(h["hypothesis"]) + (" <b>(regra nova)</b>" if h.get("new_rule_needed") else ""), esc(", ".join(h["data_sources"])), esc(h["logic"]),
                      " ".join(f'<a href="../#id={esc(x)}"><code>{esc(x)}</code></a>' for x in h.get("existing_detections", [])) or "–", esc(h["fp_notes"])]
                     for h in d["hunting"]])]
    if d["judgments"]:
        out += ["<h2>Julgamentos (ICD 203)</h2>",
                tbl(["Julgamento", "Probabilidade", "Confiança", "Base", "Fontes"],
                    [[esc(j["statement"]), esc(j["probability"]), esc(j["confidence"]), esc(j["basis"]), p.srcs(j.get("source_ids", []))] for j in d["judgments"]])]
    if d["gaps"]:
        out += ["<h2>Lacunas e PIRs</h2>", tbl(["Lacuna", "Pergunta de inteligência"], [[esc(g["gap"]), esc(g["pir"])] for g in d["gaps"]])]
    out += ["<h2>Fontes</h2>", _li(p.src(s) for s in sorted(set(d["source_ids"])))]
    return "\n".join(out)


def index_body(ds: list[dict], exp: dict) -> str:
    bp = _bp()
    esc = bp.esc
    order = sorted(ds, key=lambda d: (-(exp.get(d["meta"]["slug"], {}).get("active", 0)), d["meta"]["name"].lower()))
    rows = [[f'<a href="dossier-{esc(d["meta"]["slug"])}.html"><b>{esc(d["meta"]["name"])}</b></a>', esc(d["meta"]["tier"]),
             esc(d["meta"]["classification"]), esc(d["meta"]["malicious_use_evidence"]), esc(exp.get(d["meta"]["slug"], {}).get("active", "–")),
             esc(d["bluf_pt"][:220] + ("…" if len(d["bluf_pt"]) > 220 else ""))] for d in order]
    return ("<h1>Dossiês por ferramenta</h1>"
            "<p>Um dossiê de inteligência para cada framework ofensivo agêntico da aba Exposição. Cada um traz:</p><ul>"
            "<li>identidade e OSINT;</li><li>arquitetura;</li><li>análise de artefatos;</li><li>perfil de ameaça;</li>"
            "<li>Modelo Diamond;</li><li>TTPs;</li><li>modelagem de ameaças;</li><li>hipóteses de hunting;</li>"
            "<li>julgamentos ICD 203;</li><li>lacunas.</li></ul>"
            "<p class='note'>Nível A: há relatos públicos de uso. Nível B: projeto documentado, sem relato de uso malicioso. "
            "Nível C: pouco documentado. Ferramenta de uso dual não é malware. IP exposto não diz quem opera.</p>"
            + bp.table(["Ferramenta", "Nível", "Classificação", "Uso malicioso", "IPs ativos", "BLUF"], rows))


def lineage(ds: list[dict]) -> dict:
    """Derivation lineage between tools, read only from `derived-from` relationships in data/relationships.json
    (tool -> tool). For each tool id: parent (its direct upstream), root (the top of the chain), children (direct
    derivatives), and the evidence status of the parent edge. A dossier slug is attached where the tool has one."""
    rels = [r for r in _load(ROOT / "data" / "relationships.json")
            if r.get("relationship") == "derived-from" and str(r.get("source", "")).startswith("TOOL-") and str(r.get("target", "")).startswith("TOOL-")]
    parent = {r["source"]: r for r in rels}
    slug = {x["meta"]["tool_id"]: x["meta"]["slug"] for x in ds if x["meta"].get("tool_id")}
    out: dict = {}
    for tid in {*parent, *(r["target"] for r in rels)}:
        root, seen = tid, {tid}
        while root in parent and parent[root]["target"] not in seen:
            root = parent[root]["target"]
            seen.add(root)
        out[tid] = {"parent": parent[tid]["target"] if tid in parent else None, "parent_slug": slug.get(parent[tid]["target"]) if tid in parent else None,
                    "parent_status": parent[tid].get("evidence_status") if tid in parent else None,
                    "root": root, "root_slug": slug.get(root), "children": sorted(r["source"] for r in rels if r["target"] == tid)}
    return out


def _conf(raw: str) -> str:
    sys.path.insert(0, str(ROOT / "scripts"))
    from report_structure import confidence  # noqa: PLC0415
    return confidence(raw)


def index_extra(d: dict, tool: dict, lin: dict | None = None) -> dict:
    """What the Offensive tools page shows on each card besides the meta fields: the tool's kind and exposure slug from
    data/tools.json, and the first key judgment (its confidence is the card's confidence)."""
    j = (d.get("judgments") or [{}])[0]
    return {"kind": tool.get("kind"), "evidence": tool.get("malicious_use_evidence"), "exposure_slug": tool.get("exposure_slug"), "kj_first": j.get("statement"),
            "kj_prob": j.get("probability"), "confidence_raw": j.get("confidence"), "confidence": _conf(j.get("confidence") or "") or None, "judgments": len(d.get("judgments") or []),
            **({"derived_from": lin["parent"], "derived_from_slug": lin["parent_slug"], "derived_status": lin["parent_status"], "lineage_root": lin["root"],
                "lineage_root_slug": lin["root_slug"], "derivatives": len(lin["children"])} if lin else {})}


def build(out: Path) -> list[str]:
    bp = _bp()
    p, exp, ds = bp.Pages(), exposure(), dossiers()
    lin = lineage(ds)
    names_by_tool = {t["id"]: t.get("name", t["id"]) for t in _load(ROOT / "data" / "tools.json")}
    d = out / "static"
    d.mkdir(parents=True, exist_ok=True)
    names = []
    for x in ds:
        s = x["meta"]["slug"]
        name = f"dossier-{s}.html"
        (d / name).write_text(bp.page(f"Dossiê: {x['meta']['name']}", render(x, exp.get(s), p, lin.get(x["meta"].get("tool_id")), names_by_tool, {y["meta"]["tool_id"]: y["meta"]["slug"] for y in ds}), name, x["bluf_pt"][:200]), encoding="utf-8")
        names.append(name)
    (d / "dossiers.html").write_text(bp.page("Dossiês por ferramenta", index_body(ds, exp), "dossiers.html",
                                             "Dossiês de inteligência por framework ofensivo agêntico."), encoding="utf-8")
    (out / "dossiers.json").write_text(json.dumps({"as_of": max((x["meta"]["as_of"] for x in ds), default=""),
                                                   "index": [{"slug": x["meta"]["slug"], "name": x["meta"]["name"], "tier": x["meta"]["tier"],
                                                              "tool_id": x["meta"]["tool_id"], "page": f"static/dossier-{x['meta']['slug']}.html"}
                                                             for x in ds], "dossiers": ds}, ensure_ascii=False), encoding="utf-8")
    tools = {t["id"]: t for t in _load(ROOT / "data" / "tools.json")}
    # The Explorer loads the small index at start and one dossier at a time, never the 0.5 MB bundle above.
    keep = ("slug", "name", "tier", "classification", "dual_use", "malicious_use_evidence", "tool_id", "hub_id", "diamond_id", "as_of")
    (out / "dossiers-index.json").write_text(json.dumps({"as_of": max((x["meta"]["as_of"] for x in ds), default=""), "index": [
        {**{k: x["meta"].get(k) for k in keep}, "bluf_pt": x["bluf_pt"], "bluf_en": x["bluf_en"], "active": exp.get(x["meta"]["slug"], {}).get("active"),
         "page": f"static/dossier-{x['meta']['slug']}.html", **index_extra(x, tools.get(x["meta"]["tool_id"]) or {}, lin.get(x["meta"]["tool_id"]))} for x in ds],
        "no_dossier": sorted(t["id"] for t in tools.values() if t["id"] not in {x["meta"]["tool_id"] for x in ds})},
        ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (out / "dossiers").mkdir(exist_ok=True)
    for x in ds:
        (out / "dossiers" / f"{x['meta']['slug']}.json").write_text(json.dumps({**x, "exposure": exp.get(x["meta"]["slug"])}, ensure_ascii=False,
                                                                                separators=(",", ":")), encoding="utf-8")
    return ["dossiers.html", *names]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    if a.check:
        errs = check()
        for e in errs:
            print("ERROR", e)
        print(f"tool dossiers: {len(dossiers())} checked, {len(errs)} errors")
        return 1 if errs else 0
    if a.out:
        print(f"tool dossiers: {len(build(a.out))} pages written")
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
