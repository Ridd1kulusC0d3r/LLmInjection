#!/usr/bin/env python3
"""Victimology: victims by sector and region from incidents, campaigns and the Diamond Model (stdlib only).

    python3 scripts/build_victimology.py          # write data/victimology.json and its doc block
    python3 scripts/build_victimology.py --check  # fail if either is stale

Regions use the vocabulary of scripts/regions.py (ISO 3166-1 alpha-2 or a region code). Diamond victim regions are
still Portuguese names while another change migrates them to codes, so every value goes through regions.normalise
(NAME_TO_CODE) first and then through the Portuguese aliases below; a value neither maps is kept in ``unmapped`` and
counted as "não informado". Campaign and incident records carry no sector field, so their sector is "não informado"
unless a campaign diamond lists sectors. Nothing is inferred from summaries.

Pairing: a record with several sectors and several regions does not say which sector sits in which region, so it is
not crossed: each sector goes against "não informado" and each region against "não informado" (``pairing:
marginal``). A record with one sector or one region is crossed (``pairing: cross``).
"""

from __future__ import annotations

import argparse
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cti_products as P  # noqa: E402
import regions as RG  # noqa: E402

OUT = P.DATA / "victimology.json"
NS = P.NOT_STATED
# Portuguese names used in data/diamond-model.json, until those values are migrated to codes.
PT_ALIASES = {
    "global": "GLOBAL", "global (14+ paises)": "GLOBAL", "america latina": "LATAM", "america do sul": "SOUTH-AMERICA",
    "america do norte": "NORTH-AMERICA", "europa": "EUROPE", "africa": "AFRICA", "africa ocidental": "WEST-AFRICA",
    "oriente medio": "MIDDLE-EAST", "asia-pacifico": "ASIA-PACIFIC", "sudeste asiatico": "SOUTHEAST-ASIA",
    "leste asiatico": "EAST-ASIA", "sul da asia": "SOUTH-ASIA", "asia central": "CENTRAL-ASIA",
    "estados unidos": "US", "brasil": "BR", "india": "IN", "japao": "JP", "australia": "AU", "coreia do sul": "KR",
    "china": "CN", "mexico": "MX", "argentina": "AR", "paraguai": "PY", "chile": "CL", "colombia": "CO", "peru": "PE",
    "reino unido": "GB", "alemanha": "DE", "franca": "FR", "taiwan": "TW", "tailandia": "TH",
}
NOT_STATED_SECTORS = {"não detalhado", "nao detalhado", "não informado", "nao informado", ""}
# Latin America and the Caribbean, UN M49 419: the Brazil/LATAM focus of the site view.
LATAM_ISO = ["AG", "AR", "BB", "BO", "BR", "BS", "BZ", "CL", "CO", "CR", "CU", "DM", "DO", "EC", "GD", "GT", "GY", "HN", "HT", "JM",
             "KN", "LC", "MX", "NI", "PA", "PE", "PR", "PY", "SR", "SV", "TT", "UY", "VC", "VE"]
LATAM_FOCUS = ["BR", "LATAM", "SOUTH-AMERICA"] + [c for c in LATAM_ISO if c != "BR"]


def _plain(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).lower().strip()


def region_code(value: str) -> str | None:
    v = RG.normalise(value)
    if RG.valid(v):
        return v
    return PT_ALIASES.get(_plain(value))


def build() -> dict:
    campaigns = P.load("campaigns")
    incidents = P.load("incidents")
    tools = {t["id"]: t for t in P.load("tools")}
    diamonds = P.load("diamond-model")["diamonds"]
    dm_by_subject = {d["subject"]: d for d in diamonds}
    entries = []

    def add(rid: str, kind: str, rec: dict, regions: list[str], sectors: list[str], diamond: str | None) -> None:
        codes, unmapped = [], []
        for r in regions:
            c = region_code(r)
            (codes.append(c) if c else unmapped.append(r))
        codes = list(dict.fromkeys(codes))
        secs = list(dict.fromkeys(s.strip() for s in sectors if s.strip().lower() not in NOT_STATED_SECTORS))
        S, R = secs or [NS], codes or [NS]
        if len(S) == 1 or len(R) == 1:
            pairs, pairing = [(s, r) for s in S for r in R], "cross"
        else:
            pairs, pairing = [(s, NS) for s in S] + [(NS, r) for r in R], "marginal"
        entries.append({"id": rid, "record": rid if kind != "tool" else rec["id"], "kind": kind, "name": rec.get("name") or rec.get("title"),
                        "date": rec.get("date") or rec.get("first_seen") or rec.get("reported") or "", "confidence": rec.get("confidence"),
                        "evidence_status": rec.get("evidence_status"), "sectors": secs, "regions": codes, "unmapped": unmapped,
                        "pairing": pairing, "diamond": diamond, "pairs": [{"sector": s, "region": r} for s, r in pairs]})

    for c in campaigns:
        d = dm_by_subject.get(c["id"])
        regs = list(c.get("regions") or []) + (list(d["victim"].get("regions", [])) if d else [])
        add(c["id"], "campaign", c, regs, d["victim"].get("sectors", []) if d else [], d["id"] if d else None)
    for i in incidents:
        add(i["id"], "incident", i, list(i.get("regions") or []), [], None)
    for d in diamonds:
        if d["kind"] == "tool":
            t = tools.get(d["subject"], {"id": d["subject"], "name": d["short"]})
            add(d["id"], "tool", {**t, "confidence": None, "evidence_status": None}, d["victim"].get("regions", []), d["victim"].get("sectors", []), d["id"])

    cells: dict[tuple[str, str], list[str]] = defaultdict(list)
    for e in entries:
        for p in e["pairs"]:
            if e["id"] not in cells[(p["sector"], p["region"])]:
                cells[(p["sector"], p["region"])].append(e["id"])
    sectors = sorted({s for s, _ in cells}, key=lambda s: (s == NS, s))
    regions = sorted({r for _, r in cells}, key=lambda r: (r == NS, r not in RG.REGION_CODES, r))
    known_both = sum(1 for e in entries if e["sectors"] and e["regions"])
    meta = {
        "schema_version": "1.0", "as_of": max([str(e["date"]) for e in entries if len(str(e["date"])) == 10] or [P.load("diamond-model")["meta"]["as_of"]]), "tlp": "CLEAR",
        "generated_by": "scripts/build_victimology.py",
        "method_pt": "Vítimas por setor e região a partir de data/campaigns.json, data/incidents.json e dos vértices de vítima de "
                     "data/diamond-model.json. Regiões no vocabulário de scripts/regions.py. Campanhas e incidentes não têm campo de setor: "
                     "o setor só aparece quando um diamante o lista. Registro com vários setores e várias regiões não é cruzado (pairing "
                     "marginal), porque a fonte não diz qual setor está em qual região. Setor ou região ausente é \"não informado\"; nada é deduzido do resumo.",
        "method_en": "Victims by sector and region from campaigns, incidents and the Diamond Model victim vertices. Campaign and incident records "
                     "carry no sector field, so a sector shows only when a diamond lists one. A record with several sectors and several regions "
                     "is not crossed. Missing sector or region is \"não informado\" (not stated); nothing is inferred from summaries.",
        "not_stated": NS, "no_regional_evidence": P.NO_REGIONAL, "latam_focus": LATAM_FOCUS,
        "counts": {"entries": len(entries), "with_sector_and_region": known_both,
                   "sector_not_stated": sum(1 for e in entries if not e["sectors"]), "region_not_stated": sum(1 for e in entries if not e["regions"]),
                   "latam": sum(1 for e in entries if set(e["regions"]) & set(LATAM_FOCUS)), "brazil": sum(1 for e in entries if "BR" in e["regions"])},
    }
    return {"meta": meta, "sectors": sectors, "regions": regions,
            "cells": [{"sector": s, "region": r, "count": len(ids), "records": ids} for (s, r), ids in sorted(cells.items())],
            "records": entries}


def render(doc: dict) -> str:
    c = doc["meta"]["counts"]
    known = [x for x in doc["cells"] if x["sector"] != NS and x["region"] != NS]
    top = sorted(known, key=lambda x: (-x["count"], x["sector"], x["region"]))[:12]
    regs = defaultdict(int)
    for x in doc["cells"]:
        regs[x["region"]] += x["count"]
    L = [f"{c['entries']} registros (campanhas, incidentes e diamantes de ferramenta). Setor e região conhecidos juntos: {c['with_sector_and_region']}; "
         f"setor não informado: {c['sector_not_stated']}; região não informada: {c['region_not_stated']}. Com região no Brasil: {c['brazil']}; "
         f"no foco Brasil e América Latina: {c['latam']}.", "",
         "**Células com setor e região conhecidos (as mais frequentes).**", "", "| Setor | Região | Registros |", "| --- | --- | --- |"]
    L += [f"| {P.cell(x['sector'])} | {x['region']} | {x['count']}: {', '.join(f'`{r}`' for r in x['records'][:6])}{' …' if x['count'] > 6 else ''} |" for x in top] or ["| — | — | — |"]
    L += ["", "**Registros por região (todas as células).**", "", "| Região | Registros |", "| --- | --- |"]
    L += [f"| {r} | {n} |" for r, n in sorted(regs.items(), key=lambda kv: (-kv[1], kv[0]))]
    if not c["latam"]:
        L += ["", P.NO_REGIONAL]
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    doc = build()
    errs = P.validate_victimology(doc, P.ref_index())
    for e in errs:
        print("ERROR", e)
    if errs:
        return 1
    text = P.dump(doc)
    if a.check:
        ok = OUT.exists() and OUT.read_text(encoding="utf-8") == text
        if not ok:
            print("ERROR data/victimology.json is stale; run scripts/build_victimology.py")
        if not P.write_or_check_block("victimology", render(doc), True):
            print("ERROR docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md block cti:victimology is stale; run scripts/build_victimology.py")
            ok = False
        if not ok:
            return 1
    else:
        OUT.write_text(text, encoding="utf-8")
        P.write_or_check_block("victimology", render(doc), False)
    print(f"victimology: {doc['meta']['counts']['entries']} records, {len(doc['cells'])} cells OK" + ("" if a.check else "; data and block written"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
