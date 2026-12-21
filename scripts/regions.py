#!/usr/bin/env python3
"""One region vocabulary for actors, campaigns and incidents (stdlib only).

A `regions` value is either an ISO 3166-1 alpha-2 country code (BR, MX, US ...) or one of the region codes below.
Before 2026-12-21 the field mixed ISO codes and free names ("United States", "US", "Latin America", "LATAM",
"Global"); `--migrate` rewrote them once with NAME_TO_CODE, keeping the order and dropping duplicates.

  GLOBAL          worldwide or many unnamed countries
  LATAM           Latin America and the Caribbean (UN M49 419)
  SOUTH-AMERICA   UN M49 005          NORTH-AMERICA   UN M49 021 (northern America)
  EUROPE          UN M49 150          AFRICA          UN M49 002          WEST-AFRICA   UN M49 011
  MIDDLE-EAST     western Asia and the Gulf as the sources use it (M49 145 plus Iran)
  ASIA-PACIFIC    Asia and Oceania    SOUTHEAST-ASIA  UN M49 035          EAST-ASIA     UN M49 030
  SOUTH-ASIA      UN M49 034          CENTRAL-ASIA    UN M49 143

The Diamond model (data/diamond-model.json, `victim.regions`) uses the same vocabulary. It stored Portuguese names
("Sudeste Asiático", "Estados Unidos", "global (14+ países)") until 2026-12-21; `--migrate` rewrites them with
PT_NAME_TO_CODE. Names are a display concern: label_pt() gives the Portuguese name for the report blocks and SVGs, and
the site localises the codes with its region.* strings and Intl.DisplayNames.

schemas/regions.schema.json documents the same list. scripts/validate_intel.py does not depend on jsonschema, so the
check is here, in plain Python:

    python3 scripts/regions.py --check     # exit 1 on any value outside the vocabulary
    python3 scripts/regions.py --migrate   # rewrite known free names to codes (idempotent)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA  # noqa: E402
from tradecraft import ISO_3166_ALPHA2  # noqa: E402

REGION_CODES = ["GLOBAL", "LATAM", "SOUTH-AMERICA", "NORTH-AMERICA", "EUROPE", "AFRICA", "WEST-AFRICA", "MIDDLE-EAST",
                "ASIA-PACIFIC", "SOUTHEAST-ASIA", "EAST-ASIA", "SOUTH-ASIA", "CENTRAL-ASIA"]
NAME_TO_CODE = {
    "global": "GLOBAL", "latam": "LATAM", "latin america": "LATAM", "south america": "SOUTH-AMERICA",
    "north america": "NORTH-AMERICA", "europe": "EUROPE", "africa": "AFRICA", "west africa": "WEST-AFRICA",
    "middle east": "MIDDLE-EAST", "asia pacific": "ASIA-PACIFIC", "asia-pacific": "ASIA-PACIFIC",
    "southeast asia": "SOUTHEAST-ASIA", "east asia": "EAST-ASIA", "south asia": "SOUTH-ASIA", "central asia": "CENTRAL-ASIA",
    "united states": "US", "usa": "US", "uk": "GB", "united kingdom": "GB", "france": "FR", "japan": "JP",
    "malaysia": "MY", "moldova": "MD", "iran": "IR", "kenya": "KE", "argentina": "AR", "germany": "DE", "armenia": "AM",
    "taiwan": "TW", "australia": "AU", "central african republic": "CF", "bangladesh": "BD", "bolivia": "BO",
    "peru": "PE", "hungary": "HU", "canada": "CA", "nigeria": "NG", "burkina faso": "BF", "south africa": "ZA",
    "ghana": "GH", "angola": "AO", "china": "CN", "south korea": "KR", "iraq": "IQ", "thailand": "TH",
    "hong kong": "HK", "paraguay": "PY", "sweden": "SE", "singapore": "SG", "mexico": "MX", "colombia": "CO",
    "spain": "ES", "brazil": "BR", "india": "IN", "russia": "RU", "ukraine": "UA", "north korea": "KP", "israel": "IL",
    "chile": "CL", "ecuador": "EC", "uruguay": "UY", "venezuela": "VE", "costa rica": "CR", "philippines": "PH",
    "indonesia": "ID", "vietnam": "VN", "pakistan": "PK", "turkey": "TR", "poland": "PL", "italy": "IT",
    "zimbabwe": "ZW", "democratic republic of the congo": "CD", "eswatini": "SZ", "botswana": "BW",
    "southern africa": "AFRICA",  # no sub-regional code; the countries are listed alongside
}
FILES = ("actors", "campaigns", "incidents")
# Portuguese display names (the site's pt strings for the region codes; countries as the reports write them).
REGION_PT = {"GLOBAL": "global", "LATAM": "América Latina", "SOUTH-AMERICA": "América do Sul", "NORTH-AMERICA": "América do Norte",
             "EUROPE": "Europa", "AFRICA": "África", "WEST-AFRICA": "África Ocidental", "MIDDLE-EAST": "Oriente Médio",
             "ASIA-PACIFIC": "Ásia-Pacífico", "SOUTHEAST-ASIA": "Sudeste Asiático", "EAST-ASIA": "Leste Asiático",
             "SOUTH-ASIA": "Sul da Ásia", "CENTRAL-ASIA": "Ásia Central"}
COUNTRY_PT = {"US": "Estados Unidos", "BR": "Brasil", "MX": "México", "AR": "Argentina", "CL": "Chile", "CO": "Colômbia",
              "PE": "Peru", "IN": "Índia", "JP": "Japão", "KR": "Coreia do Sul", "KP": "Coreia do Norte", "CN": "China",
              "TW": "Taiwan", "HK": "Hong Kong", "AU": "Austrália", "GB": "Reino Unido", "DE": "Alemanha", "FR": "França",
              "ES": "Espanha", "IT": "Itália", "RU": "Rússia", "UA": "Ucrânia", "IR": "Irã", "IL": "Israel", "SG": "Singapura",
              "CA": "Canadá"}
PT_NAME_TO_CODE = {v.lower(): k for k, v in {**REGION_PT, **COUNTRY_PT}.items()}


def valid(code: str) -> bool:
    return code in REGION_CODES or code in ISO_3166_ALPHA2


def normalise(value: str) -> str:
    v = value.strip()
    if valid(v):
        return v
    key = v.lower().split(" (", 1)[0].strip()  # "global (14+ países)": the count stays in the vertex text
    return NAME_TO_CODE.get(key) or PT_NAME_TO_CODE.get(key, v)


def label_pt(code: str) -> str:
    """Portuguese display name of a region or country code (the code itself when unknown)."""
    return REGION_PT.get(code) or COUNTRY_PT.get(code, code)


def diamond_victims(dm: dict) -> dict[str, list[dict]]:
    """The Diamond victim vertices, shaped like a dataset so problems() and migrate() apply to them."""
    return {"diamond-model victim": [{"id": d["id"], **({"regions": d["victim"]["regions"]} if "regions" in d.get("victim", {}) else {})}
                                     for d in dm.get("diamonds", [])]}


def problems(records: dict[str, list[dict]]) -> list[str]:
    out = []
    for name, rows in records.items():
        for r in rows:
            regs = r.get("regions")
            if regs is None:
                continue
            if not isinstance(regs, list) or not all(isinstance(x, str) for x in regs):
                out.append(f"{name} {r.get('id')}: regions must be a list of strings")
                continue
            bad = [x for x in regs if not valid(x)]
            if bad:
                out.append(f"{name} {r.get('id')}: {bad} not ISO 3166-1 alpha-2 or a region code")
            if len(set(regs)) != len(regs):
                out.append(f"{name} {r.get('id')}: duplicate region")
    return out


def migrate(rows: list[dict]) -> int:
    changed = 0
    for r in rows:
        if "regions" not in r:
            continue
        new = list(dict.fromkeys(normalise(x) for x in r["regions"]))
        if new != r["regions"]:
            r["regions"] = new
            changed += 1
    return changed


def load() -> dict[str, list[dict]]:
    return {n: json.loads((DATA / f"{n}.json").read_text(encoding="utf-8")) for n in FILES}


def load_diamonds() -> dict:
    return json.loads((DATA / "diamond-model.json").read_text(encoding="utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--check", action="store_true")
    g.add_argument("--migrate", action="store_true")
    a = ap.parse_args()
    recs = load()
    dm = load_diamonds()
    if a.migrate:
        for n, rows in recs.items():
            c = migrate(rows)
            if c:
                (DATA / f"{n}.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            print(f"{n}: {c} records rewritten")
        c = migrate([d["victim"] for d in dm["diamonds"] if "victim" in d])
        if c:
            (DATA / "diamond-model.json").write_text(json.dumps(dm, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"diamond-model: {c} victim vertices rewritten")
    errs = problems({**recs, **diamond_victims(dm)})
    for e in errs:
        print("ERROR", e)
    used = sorted({x for rows in recs.values() for r in rows for x in r.get("regions", [])})
    print(f"regions: {len(used)} distinct values in use, {len(errs)} errors")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
