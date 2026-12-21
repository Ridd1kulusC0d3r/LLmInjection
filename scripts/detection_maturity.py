#!/usr/bin/env python3
"""Detection maturity and log-source coverage, generated from the repository itself.

Levels (no level is claimed without an artefact in the repo that proves it):
  N0  especificação  hypothesis and telemetry in data/detections.json only; no severity (validate_intel.py rejects one)
  N1  regra escrita  at least one rule file (Sigma, KQL, SPL, ESQL or YARA-L)
  N2  testada        Sigma rule with positive and negative fixtures passing in CI
  N3  validada       replayed against real telemetry (field "validation" in the record)
  N4  em produção    deployed with a measured false-positive rate (field "fp_rate")

Writes docs/pt-BR/MATURIDADE-DETECCAO.md and the derived `maturity_level` (N0-N4) and `status` of every record in
data/detections.json, so the declared status can never disagree with the computed level. --check exits 1 if either
the document or a detection's level/status is stale.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sigma_eval  # noqa: E402
from common import DATA, ROOT, load_data, write_json  # noqa: E402

OUT = ROOT / "docs/pt-BR/MATURIDADE-DETECCAO.md"
REPORT = ROOT / "reports/intel/2026-11-20-vulnerabilidades-e-incidentes-ia.md"
BLOCK = re.compile(r"(<!-- BEGIN cti:detection-maturity -->\n).*?(<!-- END cti:detection-maturity -->)", re.S)
FORMATS = {"sigma": "Sigma", "sentinel": "KQL", "splunk": "SPL", "elastic": "ESQL", "google-secops": "YARA-L"}
LOG_SOURCES = [
    ("Processos (EDR, Sysmon, auditd)", r"process|edr|auditd|sysmon|command line|powershell"),
    ("Arquivos", r"file|filesystem|\.pth|sitecustomize"),
    ("Rede, DNS e proxy", r"dns|proxy|netflow|network|egress|zeek|firewall|connection"),
    ("Web, WAF e CDN", r"web ?server|waf|cdn|http|reverse-proxy|user agent|access log"),
    ("Nuvem (CloudTrail, Azure Activity, GCP Audit)", r"cloudtrail|azureactivity|azure activity|gcp audit|storageblob|arm |cloud audit|imds|metadata"),
    ("Identidade (Entra ID, Okta, IdP)", r"sign-?in|entra|okta|oauth|service principal|idp|identity"),
    ("Gateway e logs de LLM", r"gateway|llm|prompt|completion|model provider|inference|token usage|litellm"),
    ("Agentes e MCP (tool calls)", r"mcp|tool call|tool_output|agent|copilot|assistant"),
    ("Código, CI e registros de pacote", r"ci\b|github|package|npm|pypi|registry|workflow|commit|repository"),
    ("E-mail e colaboração", r"email|e-mail|mail|teams|slack|calendar|workspace"),
]


def rule_files() -> dict[str, dict[str, list[Path]]]:
    out: dict[str, dict[str, list[Path]]] = defaultdict(lambda: defaultdict(list))
    for folder in FORMATS:
        for p in sorted((ROOT / "detections" / folder).glob("det-ai-*")):
            m = re.match(r"det-ai-(\d{3}|prov-\d{8}-\d{2})", p.name)  # provisional ids await assign_ids
            if m:
                out[f"DET-AI-{m.group(1).upper()}"][folder].append(p)
    return out


def sigma_meta(path: Path) -> dict:
    docs = [d for d in yaml.safe_load_all(path.read_text(encoding="utf-8")) if d]
    d = docs[0]
    return {"author": d.get("author", "—"), "version": str(d.get("modified") or d.get("date") or "—"),
            "status": d.get("status", "—"), "logsource": d.get("logsource", {})}


STATUS = {"N0": "specification", "N1": "rule-written", "N2": "tested", "N3": "validated", "N4": "production"}


def level(det: dict, files: dict, tested: bool) -> str:
    if det.get("fp_rate") is not None:
        return "N4"
    if det.get("validation"):
        return "N3"
    if tested:
        return "N2"
    if files:
        return "N1"
    return "N0"


def report_block(doc: str) -> str:
    """Levels and log-source tables from the doc, for the report's detection section."""
    levels = doc.split("## Níveis", 1)[1].split("## Cobertura", 1)[0].strip()
    sources = doc.split("## Cobertura por fonte de log", 1)[1].split("## Por regra", 1)[0].strip()
    return levels + "\n\n" + sources + "\n"


def with_block(report: str, doc: str) -> str:
    return BLOCK.sub(lambda m: m.group(1) + report_block(doc) + m.group(2), report)


def tested_ids() -> set[str]:
    tested_rules, _ = sigma_eval.coverage()
    return {f"DET-AI-{re.match(r'det-ai-(\d{3}|prov-\d{8}-\d{2})', r).group(1).upper()}" for r in tested_rules}  # provisional ids await assign_ids


def derived_levels() -> dict[str, str]:
    """Detection id -> computed level N0-N4."""
    files, tested = rule_files(), tested_ids()
    return {d["id"]: level(d, files.get(d["id"], {}), d["id"] in tested) for d in load_data("detections")}


def with_levels(dets: list[dict], levels: dict[str, str]) -> list[dict]:
    """Records with `status` and `maturity_level` set from the computed level (maturity_level sits right after status)."""
    out = []
    for det in dets:
        lv = levels[det["id"]]
        rec: dict = {}
        for k, v in det.items():
            if k == "maturity_level":
                continue
            rec[k] = STATUS[lv] if k == "status" else v
            if k == "status":
                rec["maturity_level"] = lv
        out.append(rec)
    return out


def build() -> str:
    dets = load_data("detections")
    files = rule_files()
    tested_ids_ = tested_ids()
    hunts = load_data("hunts")["hunts"]
    diamonds = load_data("diamond-model")["diamonds"]
    used_by = defaultdict(list)
    for h in hunts:
        for d in h["detections"]:
            used_by[d].append(h["id"])
    for dm in diamonds:
        for d in dm["detections"]:
            used_by[d].append(dm["id"])

    rows, levels = [], defaultdict(int)
    replay_pass = replay_run = 0
    ls_need, ls_rule, ls_test = defaultdict(int), defaultdict(int), defaultdict(int)
    for det in dets:
        did = det["id"]
        f = files.get(did, {})
        lv = level(det, f, did in tested_ids_)
        levels[lv] += 1
        fmts = ", ".join(FORMATS[k] for k in FORMATS if k in f) or "—"
        meta = sigma_meta(f["sigma"][0]) if "sigma" in f else {"author": "—", "version": "—"}
        tele = " ".join(det.get("telemetry", [])) + " " + det.get("category", "")
        for name, pat in LOG_SOURCES:
            if re.search(pat, tele, re.I):
                ls_need[name] += 1
                ls_rule[name] += bool(f)
                ls_test[name] += did in tested_ids_
        replay = {True: "passou", False: "falhou"}.get(det.get("replay_validated"), "—")
        replay_pass += det.get("replay_validated") is True
        replay_run += "replay_validated" in det
        rows.append(f"| {did} | {det['name'].replace('|', '/')} | {det['category']} | {det.get('severity') or '—'} | **{lv}** | {fmts} | "
                    f"{'sim' if did in tested_ids_ else 'não'} | {replay} | {meta['author']} | {meta['version']} | "
                    f"{', '.join(sorted(set(used_by[did]))) or '—'} |")

    total = len(dets)
    L = ["# Maturidade de detecção e cobertura por fonte de log", "",
         "Gerado por `scripts/detection_maturity.py` a partir de `data/detections.json`, `detections/` e `tests/sigma/`. "
         "Não edite à mão: rode `make maturity`.", "",
         "## Níveis", "",
         "| Nível | Significado | Prova exigida no repositório | Regras |", "| --- | --- | --- | --- |",
         f"| N0 | Especificação | hipótese e telemetria em `data/detections.json`, sem severidade (nada foi testado para ser classificado) | {levels['N0']} |",
         f"| N1 | Regra escrita | arquivo em `detections/<formato>/` | {levels['N1']} |",
         f"| N2 | Testada | fixtures positivas e negativas em `tests/sigma/` passando no CI | {levels['N2']} |",
         f"| N3 | Validada em telemetria real | campo `validation` com data, ambiente e resultado | {levels['N3']} |",
         f"| N4 | Em produção | campo `fp_rate` medido (alertas falsos por semana) | {levels['N4']} |", "",
         f"Total: {total} detecções. Nenhuma está em N3 ou N4: o repositório ainda não registra replay em telemetria real nem taxa de falso "
         "positivo. Essa é a principal lacuna de engenharia de detecção, e ela não se resolve escrevendo mais regras.", "",
         f"Replay sintético (`scripts/synthetic_replay.py`, campo `replay_validated`): {replay_pass} de {replay_run} regras testadas passam "
         "(positivos disparam, negativos de fronteira e atividade benigna da mesma fonte de log ficam quietos). É evidência, não nível: "
         "eventos montados a partir das strings da própria regra não substituem telemetria real e não sobem nenhuma detecção a N3. "
         "Detalhes em `lab-results/replay/synthetic-rules.json`.", "",
         "## Cobertura por fonte de log", "",
         "Quantas detecções dependem de cada fonte, quantas têm regra e quantas têm teste. Uma fonte com muita dependência e nenhuma regra "
         "é onde a coleta existe e a detecção não.", "",
         "| Fonte de log | Detecções que dependem dela | Com regra | Testadas |", "| --- | --- | --- | --- |"]
    for name, _ in LOG_SOURCES:
        L.append(f"| {name} | {ls_need[name]} | {ls_rule[name]} | {ls_test[name]} |")
    L += ["", "## Por regra", "",
          "| ID | Detecção | Categoria | Severidade | Nível | Formatos | Fixture | Replay sintético | Dono | Versão | Usada por |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"] + rows
    L += ["", "## Como subir de nível", "",
          "1. **N0 → N1.** Escreva a regra em Sigma em `detections/sigma/det-ai-NNN-*.yml` (os outros formatos podem vir do pySigma).",
          "2. **N1 → N2.** Crie `tests/sigma/det-ai-NNN-*.json` com pelo menos um evento positivo (o comportamento da hipótese) e um negativo "
          "(o falso positivo documentado). `make test` roda `scripts/sigma_eval.py`.",
          "3. **N2 → N3.** Rode a regra contra telemetria real ou contra um replay de laboratório e registre no item de `data/detections.json`: "
          "`\"validation\": {\"date\": ..., \"environment\": ..., \"result\": ...}`.",
          "4. **N3 → N4.** Depois de duas semanas em produção, registre `\"fp_rate\"` (alertas falsos por semana) e o dono da regra."]
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    text = build()
    report = REPORT.read_text(encoding="utf-8")
    dets = load_data("detections")
    derived = with_levels(dets, derived_levels())
    if args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text or with_block(report, text) != report:
            print("MATURIDADE-DETECCAO.md or the report block is stale: run python3 scripts/detection_maturity.py")
            return 1
        stale = [d["id"] for d, e in zip(dets, derived, strict=True) if list(d.items()) != list(e.items())]
        if stale:
            print(f"detections.json status/maturity_level disagree with the computed level for {', '.join(stale)}: "
                  "run python3 scripts/detection_maturity.py")
            return 1
        return 0
    if derived != dets or any(list(d) != list(e) for d, e in zip(dets, derived, strict=True)):
        write_json(DATA / "detections.json", derived)
    OUT.write_text(text, encoding="utf-8")
    REPORT.write_text(with_block(report, text), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
