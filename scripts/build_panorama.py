#!/usr/bin/env python3
"""Generated blocks of docs/pt-BR/PANORAMA-BRASIL-LATAM.md, so the regional page cannot drift from the data (stdlib only).

The Panorama used to say "três conjuntos de atividade" above a five-row table, and listed as "not promoted" a case
the data had already promoted. The counts and the record table now come from data/campaigns.json,
data/incidents.json and data/actors.json:

  <!-- BEGIN data:latam-count --> ... <!-- END data:latam-count -->     one sentence with the counts
  <!-- BEGIN data:latam-records --> ... <!-- END data:latam-records --> every campaign and incident tagged with a
                                                                       Latin American region code

A record is regional when one of its `regions` is a Latin American ISO code, LATAM or SOUTH-AMERICA
(scripts/regions.py). `--check` also fails when a lead in the "Pistas não promovidas" table names a record id that
exists in the data, or when an item the landscape queue marks "promoted" names a record that does not exist.

    python3 scripts/build_panorama.py           # rewrite the blocks
    python3 scripts/build_panorama.py --check   # exit 1 if stale or inconsistent
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_data  # noqa: E402

DOC = ROOT / "docs" / "pt-BR" / "PANORAMA-BRASIL-LATAM.md"
LATAM = {"AR", "BO", "BR", "CL", "CO", "CR", "CU", "DO", "EC", "GT", "HN", "MX", "NI", "PA", "PE", "PY", "SV", "UY", "VE",
         "LATAM", "SOUTH-AMERICA"}
EVID = {"observed": "observado", "demonstrated": "demonstrado", "reported": "relatado", "claimed": "alegado",
        "assessed": "avaliado", "disputed": "contestado"}
CONF = {"high": "alta", "moderate": "moderada", "low": "baixa"}
AI = {"runtime-observed": "IA vista em operação", "source-stated": "IA afirmada pela fonte", "not-shown": "IA não demonstrada",
      "label-only": "só rótulo"}
ID = re.compile(r"\b(?:CAMPAIGN|INCIDENT|ACTOR)-[A-Z0-9-]+\b")


def regional(rows: list[dict]) -> list[dict]:
    return [r for r in rows if set(r.get("regions", [])) & LATAM]


def cell(s: str) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ")


def blocks() -> dict[str, str]:
    src = {s["id"]: s for s in load_data("sources")}
    camps, incs = regional(load_data("campaigns")), regional(load_data("incidents"))
    actors = regional(load_data("actors"))
    rows = sorted(camps + incs, key=lambda r: (r.get("reported") or r.get("date") or "", r["id"]), reverse=True)
    runtime = sum(1 for r in rows if r.get("ai_role_basis") == "runtime-observed")
    count = (f"Os dados têm **{len(camps)} campanhas e {len(incs)} incidentes** marcados com uma região da América Latina "
             f"(e {len(actors)} atores). Em {runtime} deles uma fonte mostra modelo ou agente em operação "
             "(`ai_role_basis: runtime-observed`); nos demais a IA é afirmada pela fonte, não demonstrada ou só um rótulo.")
    lines = ["| Registro | Região | Relatado em | Evidência | Confiança (ICD 203) | Papel da IA | Fonte |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        s = src.get((r.get("source_ids") or [""])[0], {})
        link = f"[{cell(s.get('publisher', ''))}]({s['url']})" if s.get("url") else cell(s.get("publisher", "–"))
        lines.append(f"| {cell(r['name'])} (`{r['id']}`) | {', '.join(r.get('regions', []))} | {r.get('reported') or r.get('date') or '–'} | "
                     f"{EVID.get(r.get('evidence_status'), '–')} | {CONF.get(r.get('confidence'), '–')} | "
                     f"{AI.get(r.get('ai_role_basis'), '–')} | {link} |")
    return {"latam-count": count, "latam-records": "\n".join(lines)}


def replace(text: str, gen: dict[str, str]) -> str:
    for name, body in gen.items():
        pat = re.compile(rf"(<!-- BEGIN data:{re.escape(name)} -->\n).*?(<!-- END data:{re.escape(name)} -->)", re.S)
        if not pat.search(text):
            raise SystemExit(f"{DOC.relative_to(ROOT)}: missing block data:{name}")
        text = pat.sub(lambda m, b=body: m.group(1) + b + "\n" + m.group(2), text)
    return text


def consistency(text: str) -> list[str]:
    ids = {r["id"] for k in ("campaigns", "incidents", "actors") for r in load_data(k)}
    err = []
    leads = text.split("## Pistas não promovidas", 1)[-1].split("\n## ", 1)[0] if "## Pistas não promovidas" in text else ""
    err += [f"lead names {x}, which is a record in the data: move it to the table" for x in ID.findall(leads) if x in ids]
    for q in load_data("threat-landscape-2026")["research_queue"]:
        if q.get("status") == "promoted":
            named = ID.findall(q.get("reason", ""))
            if not named or not all(x in ids for x in named):
                err.append(f"landscape queue item marked promoted names no existing record: {q['claim'][:60]}")
    return err


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    text = DOC.read_text(encoding="utf-8")
    new = replace(text, blocks())
    errs = consistency(new)
    for e in errs:
        print("ERROR", e)
    if a.check:
        if new != text:
            print(f"stale: {DOC.relative_to(ROOT)} (run python3 scripts/build_panorama.py)")
            return 1
        return 1 if errs else 0
    DOC.write_text(new, encoding="utf-8")
    print(f"wrote {DOC.relative_to(ROOT)} blocks")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
