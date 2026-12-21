#!/usr/bin/env python3
"""Agentic offensive framework intelligence hub.

Reads the hand-curated lines in data/intel-hub.json (IOAs, attack path, signals, host artefacts) and joins them with
what the graph already holds: IOCs from detections/iocs/agentic-frameworks-historical.csv (by source), and campaigns
and incidents linked to the framework's tools by `uses-tool` edges. Every claim carries source IDs that must exist.

  python3 scripts/build_intel_hub.py --check          validate only
  python3 scripts/build_intel_hub.py --doc            rewrite docs/pt-BR/CENTRAL-INTELIGENCIA-AGENTICA.md
  python3 scripts/build_intel_hub.py --json OUT.json  write the Explorer payload
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUB = ROOT / "data" / "intel-hub.json"
IOCS = ROOT / "detections" / "iocs" / "agentic-frameworks-historical.csv"
DOC = ROOT / "docs" / "pt-BR" / "CENTRAL-INTELIGENCIA-AGENTICA.md"
PHASES = ["recon", "initial-access", "execution", "persistence", "credential-access", "privilege-escalation",
          "discovery", "lateral-movement", "collection", "exfiltration", "impact", "command-and-control"]
PHASE_PT = {"recon": "Reconhecimento", "initial-access": "Acesso inicial", "execution": "Execução", "persistence": "Persistência",
            "credential-access": "Credenciais", "privilege-escalation": "Escalada de privilégio", "discovery": "Descoberta",
            "lateral-movement": "Movimento lateral", "collection": "Coleta", "exfiltration": "Exfiltração", "impact": "Impacto",
            "command-and-control": "Comando e controle"}
SIGNAL_KINDS = {"rule", "hunt", "alert", "exposure", "deception"}
ARTEFACT_KINDS = {"user-agent", "path", "file-name", "string", "header", "port", "page-title", "account-name", "verdict", "image"}


def load(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def ioc_rows() -> list[dict]:
    with IOCS.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def validate(hub: dict | None = None) -> list[str]:
    hub = hub or json.loads(HUB.read_text(encoding="utf-8"))
    sources = {s["id"] for s in load("sources.json")}
    tools = {t["id"] for t in load("tools.json")}
    dets = {d["id"] for d in load("detections.json")}
    ioc_sources = {r["source_id"] for r in ioc_rows()}
    errors: list[str] = []
    seen: set[str] = set()

    def srcs(where: str, item: dict) -> None:
        ids = item.get("source_ids") or []
        if not ids:
            errors.append(f"{where}: no source_ids")
        errors.extend(f"{where}: unknown source {s}" for s in ids if s not in sources)

    def text(where: str, item: dict) -> None:
        for lang in ("en", "pt"):
            if not str(item.get(lang, "")).strip():
                errors.append(f"{where}: missing {lang} text")

    for fam in hub.get("families", []):
        fid = fam.get("id", "?")
        if fid in seen:
            errors.append(f"{fid}: duplicate id")
        seen.add(fid)
        text(f"{fid}.summary", fam.get("summary", {}))
        errors.extend(f"{fid}: unknown tool {t}" for t in fam.get("tool_ids", []) if t not in tools)
        for s in fam.get("ioc_source_ids", []):
            if s not in sources:
                errors.append(f"{fid}: unknown IOC source {s}")
            elif s not in ioc_sources:
                errors.append(f"{fid}: IOC source {s} has no row in the IOC file")
        for s, rx in fam.get("ioc_match", {}).items():
            if s not in fam.get("ioc_source_ids", []):
                errors.append(f"{fid}: ioc_match for {s}, which is not in ioc_source_ids")
            try:
                re.compile(rx)
            except re.error:
                errors.append(f"{fid}: bad ioc_match regex for {s}")
        for i, a in enumerate(fam.get("artefacts", [])):
            w = f"{fid}.artefacts[{i}]"
            if a.get("kind") not in ARTEFACT_KINDS:
                errors.append(f"{w}: bad kind {a.get('kind')}")
            if not str(a.get("value", "")).strip():
                errors.append(f"{w}: empty value")
            srcs(w, a)
        for line in ("ioas", "attack_path", "signals"):
            if not fam.get(line):
                errors.append(f"{fid}: empty {line}")
            for i, item in enumerate(fam.get(line, [])):
                w = f"{fid}.{line}[{i}]"
                text(w, item)
                srcs(w, item)
                errors.extend(f"{w}: unknown detection {d}" for d in item.get("detections", []) if d not in dets)
                if line == "attack_path" and item.get("phase") not in PHASES:
                    errors.append(f"{w}: bad phase {item.get('phase')}")
                if line == "signals":
                    if item.get("kind") not in SIGNAL_KINDS:
                        errors.append(f"{w}: bad kind {item.get('kind')}")
                    for ref in item.get("refs", []):
                        if not (ref in dets or (ROOT / ref).exists()):
                            errors.append(f"{w}: ref {ref} is neither a detection nor a repository path")
    return errors


def linked_records(tool_ids: set[str]) -> list[dict]:
    rels = load("relationships.json")
    recs = {r["id"]: r for name in ("campaigns.json", "incidents.json") for r in load(name)}
    ids = {r["source"] for r in rels if r["relationship"] == "uses-tool" and r["target"] in tool_ids and r["source"] in recs}
    out = []
    for rid in ids:
        r = recs[rid]
        out.append({"id": rid, "type": r["type"], "name": r["name"], "date": r.get("first_seen") or r.get("date") or r.get("reported", ""),
                    "confidence": r.get("confidence", "")})
    return sorted(out, key=lambda x: (x["date"], x["id"]), reverse=True)


def payload() -> dict:
    hub = json.loads(HUB.read_text(encoding="utf-8"))
    rows = ioc_rows()
    fams = []
    for fam in hub["families"]:
        keep = set(fam.get("ioc_source_ids", []))
        match = {s: re.compile(rx, re.I) for s, rx in fam.get("ioc_match", {}).items()}
        iocs = [{k: r[k] for k in ("indicator", "type", "context", "activity_window", "reported_by", "source_id")} for r in rows
                if r["source_id"] in keep and (r["source_id"] not in match or match[r["source_id"]].search(r["context"]))]
        fams.append({**fam, "iocs": iocs, "records": linked_records(set(fam.get("tool_ids", [])))})
    return {"meta": {**hub["meta"], "curated_as_of": hub["meta"].get("as_of", ""), "as_of": computed_as_of(hub["meta"], fams)},
            "phases": PHASES, "families": fams}


def computed_as_of(meta: dict, fams: list[dict]) -> str:
    """The hub's cut is the latest dated thing it shows, never past the repository cut in data/stats.json.

    Before 2026-12-21 the date was hand-set and fell behind the IOC rows and records it already carried (QA C-10)."""
    stats = ROOT / "data" / "stats.json"
    cap = json.loads(stats.read_text(encoding="utf-8")).get("as_of", "") if stats.exists() else ""
    dates = [str(meta.get("as_of", ""))]
    last = {r["indicator"]: r.get("last_seen", "") for r in ioc_rows()}
    for fam in fams:
        dates += [last.get(i["indicator"], "") for i in fam["iocs"]]
        dates += [r["date"] for r in fam["records"]]
    dates = [d[:10] for d in dates if re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(d)[:10])]
    if cap:
        dates = [d for d in dates if d <= cap[:10]]
    return max(dates) if dates else str(meta.get("as_of", ""))


def cell(s: str) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ")


def doc() -> str:
    p = payload()
    m = p["meta"]
    out = [f"# {m['title_pt']}", "",
           f"> Gerado por `scripts/build_intel_hub.py` a partir de `data/intel-hub.json`, do CSV de IOCs e do grafo. Não edite à mão. Corte {m['as_of']}.",
           ">", f"> {m['caveat_pt']}", "",
           "No Explorer, a mesma central está na aba **Frameworks ofensivos** (página IOCs, TTPs e IOAs), com a matriz de famílias por fase e o caminho de ataque "
           "desenhado passo a passo. Cada família tem cinco linhas: **IOCs** (o que já foi visto), **TTPs** (técnicas ATT&CK do "
           "caminho), **IOAs** (o comportamento que denuncia o ataque mesmo sem indicador), **caminho de ataque** (a ordem das fases) "
           "e **sinais** (as regras, caças e alertas que o repositório já tem).", ""]
    out.append("| Família | IOCs | Artefatos | IOAs | Fases | Sinais | Campanhas e incidentes |")
    out.append("|---|---|---|---|---|---|---|")
    for f in p["families"]:
        out.append(f"| [{f['name']}](#{f['id'].lower()}) | {len(f['iocs'])} | {len(f.get('artefacts', []))} | {len(f['ioas'])} | "
                   f"{len(f['attack_path'])} | {len(f['signals'])} | {len(f['records'])} |")
    out.append("")
    for f in p["families"]:
        out += [f"## {f['name']}", "", f'<a id="{f["id"].lower()}"></a>', "", f["summary"]["pt"], ""]
        if f.get("tool_ids"):
            out += ["Ferramentas no grafo: " + " · ".join(f"`{t}`" for t in f["tool_ids"]), ""]
        out += ["### IOCs", ""]
        if f["iocs"]:
            out += ["| Indicador | Tipo | Contexto | Janela | Fonte |", "|---|---|---|---|---|"]
            out += [f"| `{cell(r['indicator'])}` | {r['type']} | {cell(r['context'])} | {cell(r['activity_window'])} | `{r['source_id']}` |" for r in f["iocs"]]
            out += ["", "Endereços e domínios defanged. Use para retro-hunt dentro da janela, nunca como bloqueio automático: IP de nuvem e VPN muda de dono.", ""]
        else:
            out += ["Nenhum IOC de rede publicado pelas fontes registradas.", ""]
        if f.get("artefacts"):
            out += ["**Artefatos do próprio framework** (rótulos que somem num fork):", "", "| Artefato | Tipo | Fonte |", "|---|---|---|"]
            out += [f"| `{cell(a['value'])}` | {a['kind']} | {', '.join(f'`{s}`' for s in a['source_ids'])} |" for a in f["artefacts"]]
            out.append("")
        ttps: dict[str, str] = {}
        for st in f["attack_path"]:
            for t in st.get("attack", []):
                ttps.setdefault(t, st["phase"])
        out += ["### TTPs (MITRE ATT&CK)", ""]
        out += [", ".join(f"[`{t}`](https://attack.mitre.org/techniques/{t.replace('.', '/')}/) ({PHASE_PT[ph]})" for t, ph in ttps.items())
                if ttps else "Nenhuma técnica ATT&CK mapeada pelas fontes.", ""]
        out += ["### IOAs", "", "| Comportamento | Telemetria | Detecção | Fonte |", "|---|---|---|---|"]
        out += [f"| {cell(i['pt'])} | {cell(i.get('telemetry', ''))} | {', '.join(i.get('detections', [])) or '–'} | {', '.join(f'`{s}`' for s in i['source_ids'])} |" for i in f["ioas"]]
        out += ["", "### Caminho de ataque", ""]
        for n, s in enumerate(f["attack_path"], 1):
            attack = f" ({', '.join(s.get('attack', []))})" if s.get("attack") else ""
            out.append(f"{n}. **{PHASE_PT[s['phase']]}**{attack}: {s['pt']} — {', '.join(f'`{x}`' for x in s['source_ids'])}")
        out += ["", "### Sinais", "", "| Sinal | Tipo | Onde | Fonte |", "|---|---|---|---|"]
        for s in f["signals"]:
            refs = ", ".join(f"`{r}`" if r.startswith("DET-") else f"[{Path(r).name}](../../{r})" for r in s.get("refs", [])) or "–"
            out.append(f"| {cell(s['pt'])} | {s['kind']} | {refs} | {', '.join(f'`{x}`' for x in s['source_ids'])} |")
        if f["records"]:
            out += ["", "### Campanhas e incidentes no grafo", ""]
            out += [f"- `{r['id']}` ({r['date'] or 's/d'}, {r['confidence']}): {r['name']}" for r in f["records"]]
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--doc", action="store_true")
    ap.add_argument("--json", type=Path)
    a = ap.parse_args()
    errors = validate()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    if a.doc:
        DOC.parent.mkdir(parents=True, exist_ok=True)
        DOC.write_text(doc(), encoding="utf-8")
    if a.json:
        a.json.write_text(json.dumps(payload(), ensure_ascii=False), encoding="utf-8")
    print(f"intel hub OK: {len(json.loads(HUB.read_text(encoding='utf-8'))['families'])} families")
    return 0


if __name__ == "__main__":
    sys.exit(main())
