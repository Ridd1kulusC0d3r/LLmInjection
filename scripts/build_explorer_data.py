#!/usr/bin/env python3
"""Read-only JSON the Explorer loads on demand, and the no-JS pages built from the same data. Stdlib only.

Nothing here writes to data/. Every output is derived at build time from the validated datasets:

- analysis.json: PIRs, ACH (with the weighted-inconsistency score per hypothesis) and Diamond Model, from
  data/pirs.json, data/ach.json, data/diamond-model.json, data/hunts.json and the Diamond and gap sections of
  data/tool-dossiers/*.json;
- search-index.json: one row per entity (tools, actors, campaigns, incidents, vulnerabilities, detections, sources,
  dossiers, techniques, hub families, news, PIRs, ACH, diamonds) for the global search box;
- whats-new.json: the records added, changed or removed since the latest monthly snapshot, each with its own date
  (last_verified, reported, published) and the intelligence-changelog entry that mentions it;
- actors-by-country.json: actor origin (nexus) and victim geography. It uses data/actors-by-country.json and the
  actor fields nexus_country / nexus_type / attribution_basis / attribution_confidence when they exist, and otherwise
  derives a provisional grouping from the free-text `nexus` field (marked as such, never written back);
- ecosystem-summary.json: the counts the dashboard needs, so the home page does not download ecosystem.json.

    python scripts/build_explorer_data.py --check          # build in memory and validate (make check)
    python scripts/build_explorer_data.py --out _site      # write the JSON files (build_site.py calls this)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "scripts"))

NEXUS_TYPES = {"state-sponsored", "state-aligned", "state-benefiting", "criminal", "hacktivist", "unattributed", "other"}
ATTR_CONF = {"low", "moderate", "high"}
NO_REGIONAL = "Impacto regional não demonstrado nas fontes consultadas."
CAVEAT_PT = ("A atribuição de origem é a avaliação dos fornecedores citados, não nossa. Este mapa não é um ranking de ameaça "
             "nacional: conta só os atores e casos com uso de IA documentado neste repositório.")

# Country names as they appear in nexus text and in campaign/incident `regions`, mapped to ISO 3166-1 alpha-2.
COUNTRY = {
    "china": "CN", "north korea": "KP", "russia": "RU", "iran": "IR", "mali": "ML", "cambodia": "KH",
    "united states": "US", "us": "US", "usa": "US", "japan": "JP", "france": "FR", "malaysia": "MY", "argentina": "AR",
    "mexico": "MX", "australia": "AU", "moldova": "MD", "kenya": "KE", "germany": "DE", "armenia": "AM", "taiwan": "TW",
    "thailand": "TH", "hong kong": "HK", "south korea": "KR", "spain": "ES", "central african republic": "CF",
    "bangladesh": "BD", "bolivia": "BO", "peru": "PE", "hungary": "HU", "canada": "CA", "nigeria": "NG",
    "burkina faso": "BF", "united kingdom": "GB", "uk": "GB", "south africa": "ZA", "ghana": "GH", "angola": "AO",
    "iraq": "IQ", "paraguay": "PY", "sweden": "SE", "singapore": "SG", "colombia": "CO", "brazil": "BR", "brasil": "BR",
    "chile": "CL", "ecuador": "EC", "uruguay": "UY", "venezuela": "VE", "india": "IN", "ukraine": "UA", "israel": "IL",
    "vietnam": "VN", "indonesia": "ID", "philippines": "PH", "italy": "IT", "netherlands": "NL", "poland": "PL",
    "yemen": "YE", "algeria": "DZ", "pakistan": "PK", "turkey": "TR", "egypt": "EG", "saudi arabia": "SA",
}
REGION_LABELS = {
    "global": "Global", "latin america": "América Latina", "latam": "América Latina", "europe": "Europa", "africa": "África",
    "west africa": "África Ocidental", "middle east": "Oriente Médio", "south america": "América do Sul",
    "north america": "América do Norte", "asia pacific": "Ásia-Pacífico", "southeast asia": "Sudeste Asiático",
}
LATAM = ["BR", "MX", "AR", "CL", "CO", "PE", "EC", "BO", "UY", "PY", "VE"]
PT_NAME = {
    "CN": "China", "KP": "Coreia do Norte", "RU": "Rússia", "IR": "Irã", "ML": "Mali", "KH": "Camboja", "US": "Estados Unidos",
    "JP": "Japão", "FR": "França", "MY": "Malásia", "AR": "Argentina", "MX": "México", "AU": "Austrália", "MD": "Moldávia",
    "KE": "Quênia", "DE": "Alemanha", "AM": "Armênia", "TW": "Taiwan", "TH": "Tailândia", "HK": "Hong Kong",
    "KR": "Coreia do Sul", "ES": "Espanha", "CF": "República Centro-Africana", "BD": "Bangladesh", "BO": "Bolívia",
    "PE": "Peru", "HU": "Hungria", "CA": "Canadá", "NG": "Nigéria", "BF": "Burkina Faso", "GB": "Reino Unido",
    "ZA": "África do Sul", "GH": "Gana", "AO": "Angola", "IQ": "Iraque", "PY": "Paraguai", "UA": "Ucrânia", "SE": "Suécia",
    "SG": "Singapura", "CO": "Colômbia", "BR": "Brasil", "CL": "Chile", "EC": "Equador", "UY": "Uruguai", "VE": "Venezuela",
    "IN": "Índia", "IL": "Israel", "VN": "Vietnã", "ID": "Indonésia", "PH": "Filipinas", "IT": "Itália", "NL": "Países Baixos",
    "PL": "Polônia", "YE": "Iêmen", "DZ": "Argélia", "PK": "Paquistão", "TR": "Turquia", "EG": "Egito", "SA": "Arábia Saudita",
}
# The graph opens these record types in the drawer; the rest have their own view.
NODE_TYPES = ("actors", "campaigns", "incidents", "vulnerabilities", "tools", "techniques", "detections", "controls",
              "test-cases", "sources", "models", "frameworks")


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def _rows(name: str) -> list[dict]:
    p = DATA / name
    if not p.exists():
        return []
    d = load(name)
    if isinstance(d, dict):
        d = next((v for v in d.values() if isinstance(v, list)), [])
    return [x for x in d if isinstance(x, dict)]


def _all_rows(name: str) -> list[dict]:
    """Like _rows, but a dict dataset contributes every list it holds (the landscape keeps ids in several sections)."""
    p = DATA / name
    if not p.exists():
        return []
    d = load(name)
    if isinstance(d, dict):
        return [x for v in d.values() if isinstance(v, list) for x in v if isinstance(x, dict)]
    return [x for x in d if isinstance(x, dict)]


def dossiers() -> list[dict]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted((DATA / "tool-dossiers").glob("*.json"))]


def record_date(r: dict) -> tuple[str, str]:
    """The record's own date and what it is. last_verified wins: it says when the record was last checked."""
    for k in ("last_verified", "reported", "published", "date", "first_seen", "added"):
        v = r.get(k)
        if isinstance(v, str) and re.fullmatch(r"\d{4}(-\d{2}(-\d{2})?)?", v):
            return v, k
    v = (r.get("verification") or {}).get("checked") if isinstance(r.get("verification"), dict) else None
    return (v, "checked") if v else ("", "")


# ---------------------------------------------------------------------------------------------- analysis (P0-4)

def analysis() -> dict:
    from cti_model import Intel, ach_scores, diagnosticity  # noqa: PLC0415

    IX = Intel()
    pirs_doc, ach_doc, dm_doc = load("pirs.json"), load("ach.json"), load("diamond-model.json")
    hunts = {h["id"]: h for h in IX.hunts}
    dms = {d["id"]: d for d in IX.diamonds}
    ds = dossiers()
    label = {**{k: v.get("name", k) for k, v in IX.actors.items()}, **{k: v.get("name", k) for k, v in IX.campaigns.items()},
             **{k: v.get("name", k) for k, v in IX.incidents.items()}, **{k: v.get("name", k) for k, v in IX.tools.items()},
             **{k: v.get("name", k) for k, v in IX.techniques.items()}, **{k: v.get("name", k) for k, v in IX.detections.items()}}

    def src(sid: str) -> dict:
        s = IX.sources.get(sid, {})
        return {"id": sid, "name": s.get("name", ""), "publisher": s.get("publisher", ""), "grade": s.get("grade", ""), "url": s.get("url", "")}

    pirs = []
    for p in IX.pirs:
        pirs.append({**p, "diamonds": [{"id": d, "title": dms.get(d, {}).get("title", d)} for d in p.get("diamonds", [])],
                     "hunts": [{"id": h, "title": hunts.get(h, {}).get("title", h), "status": hunts.get(h, {}).get("status", "")} for h in p.get("hunts", [])],
                     "techniques": [{"id": t, "name": label.get(t, t)} for t in p.get("techniques", [])],
                     "feeds": [{"id": f, "name": IX.feeds.get(f, {}).get("name", f)} for f in p.get("feeds", [])]})
    ach = []
    for a in IX.ach:
        sc = ach_scores(IX, a)
        best = max(sc.values())
        ach.append({**a, "scores": sc, "survivors": [h for h, v in sc.items() if v == best],
                    "evidence": [{**e, "grade": IX.grade(e["source"]), "diagnosticity": diagnosticity(e), "source_ref": src(e["source"])}
                                 for e in a["evidence"]]})
    diamonds = []
    for d in IX.diamonds:
        vx = {}
        for k in ("adversary", "capability", "infrastructure", "victim"):
            v = d.get(k) or {}
            vx[k] = {"text": v.get("text", ""), "text_en": v.get("text_en", ""), "refs": [{"id": r, "name": label.get(r, r)} for r in v.get("refs", [])],
                     "evidence": [{"admiralty": IX.admiralty(e), "claim": e.get("claim", ""), **src(e["source"])} for e in v.get("evidence", [])]}
            if k == "victim" and v.get("regions"):
                vx[k]["regions"] = v["regions"]  # codes (scripts/regions.py); the site localises them
        diamonds.append({"id": d["id"], "kind": d["kind"], "subject": d["subject"], "title": d["title"], "bluf": d.get("bluf", ""),
                         "rank": d.get("rank"), "hub": d.get("hub"), **vx, "socio_political": d.get("socio_political", ""),
                         "technological": d.get("technological", ""),
                         **{k + "_en": d.get(k + "_en", "") for k in ("title", "short", "bluf", "socio_political", "technological")}, "judgments": d.get("judgments", []), "hunts": d.get("hunts", []),
                         "detections": d.get("detections", []), "gaps": d.get("gaps", []), "svg": f"assets/reports/diamond-{d['id'].lower()}.svg",
                         "dossier": next((x["meta"]["slug"] for x in ds if x["meta"].get("diamond_id") == d["id"]), None)})
    tool_dm = [{"slug": x["meta"]["slug"], "name": x["meta"]["name"], "tier": x["meta"]["tier"], "diamond_id": x["meta"].get("diamond_id"),
                **{k: (x["diamond"].get(k) or {}).get("text", "") for k in ("adversary", "capability", "infrastructure", "victim")}}
               for x in ds]
    dossier_pirs = [{"slug": x["meta"]["slug"], "name": x["meta"]["name"], "gap": g["gap"], "pir": g["pir"]} for x in ds for g in x.get("gaps", [])]
    judgments = [{"slug": x["meta"]["slug"], "name": x["meta"]["name"], **{k: j.get(k, "") for k in ("statement", "probability", "confidence", "basis")}}
                 for x in ds for j in x.get("judgments", [])]
    return {"as_of": max(pirs_doc["meta"]["as_of"], ach_doc["meta"]["as_of"], dm_doc["meta"]["as_of"]),
            "meta": {"pirs": pirs_doc["meta"], "ach": ach_doc["meta"], "diamonds": dm_doc["meta"]},
            "pirs": pirs, "dossier_pirs": dossier_pirs, "ach": ach, "diamonds": diamonds, "tool_diamonds": tool_dm,
            "dossier_judgments": judgments}


# ------------------------------------------------------------------------------------------- search (P0-8)

def search_index(reports: list[dict] | None = None) -> dict:
    rows: list[dict] = []
    ds = dossiers()
    dossier_by_tool = {x["meta"]["tool_id"]: x["meta"]["slug"] for x in ds if x["meta"].get("tool_id")}

    def add(i: str, t: str, label: str, keys: list[str], href: str, date: str = "") -> None:
        kw = " ".join(k for k in keys if k and k != label)
        rows.append({k: v for k, v in {"i": i, "t": t, "l": label, "k": kw[:300], "h": href, "d": date}.items() if v})

    for name in NODE_TYPES:
        for r in _rows(f"{name}.json"):
            typ = r.get("type") or name.rstrip("s")
            keys = [*(r.get("aliases") or []), *(r.get("identifiers") or []), r.get("package", ""), r.get("publisher", ""),
                    r.get("nexus", "") if isinstance(r.get("nexus"), str) else ""]
            href = f"#tab=dossiers&dossier={dossier_by_tool[r['id']]}" if r["id"] in dossier_by_tool else f"#node={r['id']}"
            add(r["id"], typ, r.get("name") or r["id"], keys, href, record_date(r)[0])
    for x in ds:
        m = x["meta"]
        add(f"DOSSIER-{m['slug']}", "dossier", m["name"], [m["slug"], *(x["identity"].get("aliases") or []),
                                                            *(f["name"] for f in x["identity"].get("forks_variants") or [])],
            f"#tab=dossiers&dossier={m['slug']}", m["as_of"])
    for f in load("intel-hub.json")["families"]:
        add(f["id"], "hub", f["name"], f.get("tool_ids", []), f"#tab=hub&fam={f['id']}")
    for n in load("news.json")["items"]:
        add(n["id"], "news", n["title"].get("pt") or n["title"].get("en", n["id"]), [n["title"].get("en", ""), *(n.get("tags") or [])],
            f"#tab=news&news={n['id']}", n.get("date", ""))
    if (DATA / "release-notes.json").exists():
        for n in load("release-notes.json")["notes"]:
            add(n["id"], "release", n["title"].get("pt") or n["title"].get("en", n["id"]), [n["title"].get("en", ""), *n.get("kinds", [])],
                f"#tab=releases&rn={n['id']}", n.get("date", ""))
    for p in load("pirs.json")["pirs"]:
        add(p["id"], "pir", p["question"], [p.get("consumer", "")], f"#tab=pirs&pir={p['id']}")
    for a in load("ach.json")["analyses"]:
        add(a["id"], "ach", a["question"], [], f"#tab=ach&ach={a['id']}")
    for d in load("diamond-model.json")["diamonds"]:
        add(d["id"], "diamond", d["title"], [d.get("subject", "")], f"#tab=diamond&dm={d['id']}")
    for r in reports or []:
        if r.get("kind") != "template":
            add("REPORT:" + r["path"], "report", r.get("title") or r["path"], [r["path"]], f"#tab=reports&report={r['path']}", r.get("date", ""))
    return {"version": 1, "fields": {"i": "id", "t": "type", "l": "label", "k": "keywords", "h": "href", "d": "date"}, "rows": rows}


# ---------------------------------------------------------------------------------------- what's new (P0-10)

def changelog_mentions() -> dict[str, dict]:
    """For every ID mentioned in docs/INTELLIGENCE-CHANGELOG.md, the newest entry (date and title) that mentions it."""
    text = (ROOT / "docs" / "INTELLIGENCE-CHANGELOG.md").read_text(encoding="utf-8")
    out: dict[str, dict] = {}
    for m in re.finditer(r"^## (\d{4}-\d{2}-\d{2})\s+[—-]\s+(.+?)\n(.*?)(?=^## |\Z)", text, re.M | re.S):
        date, title, body = m.group(1), m.group(2).strip(), m.group(3)
        for i in set(re.findall(r"\b[A-Z][A-Z0-9]+(?:-[A-Z0-9.]+)+\b", body)):
            if i not in out or out[i]["date"] < date:
                out[i] = {"date": date, "title": title}
    return out


def whats_new(diff: dict) -> dict:
    mentions = changelog_mentions()
    index: dict[str, tuple[str, dict]] = {}
    for name in diff.get("datasets", {}):
        for r in _all_rows(name):
            if "id" in r:
                index[r["id"]] = (name, r)
    items, counts = [], Counter()
    for name, ch in sorted(diff.get("datasets", {}).items()):
        if name == "relationships.json":
            counts["relationship"] += sum(len(ch[k]) for k in ("added", "removed", "changed"))
            continue
        for status in ("added", "changed", "removed"):
            for i in ch.get(status, []):
                _, r = index.get(i, (name, {}))
                typ = r.get("type") or name.removesuffix(".json").rstrip("s")
                lab = r.get("name") or r.get("claim") or r.get("title") or (f"{r['owner']}/{r['name']}" if r.get("owner") else i)
                if isinstance(lab, dict):
                    lab = lab.get("pt") or lab.get("en") or i
                date, kind = record_date(r)
                row = {"id": i, "type": typ, "dataset": name, "label": str(lab)[:160], "status": status, "date": date, "date_kind": kind}
                if i in mentions:
                    row["changelog"] = mentions[i]
                if status != "removed" and name.removesuffix(".json") in NODE_TYPES:
                    row["href"] = f"#node={i}"
                elif name == "ecosystem.json":
                    row["href"] = "#tab=ecosystem"
                items.append(row)
                counts[typ] += 1
    items.sort(key=lambda r: ((r.get("changelog") or {}).get("date") or r["date"] or "", r["id"]), reverse=True)
    return {"baseline": diff.get("baseline", ""), "current": diff.get("current", ""), "summary": diff.get("summary", {}),
            "counts": dict(sorted(counts.items())), "items": items}


# ------------------------------------------------------------------------------------ actors by country (F3-26)

def _iso(label: str) -> str | None:
    s = label.strip()
    if re.fullmatch(r"[A-Z]{2}", s):
        return "GB" if s == "UK" else s
    return COUNTRY.get(s.lower())


def provisional_nexus(text: str | None) -> tuple[str | None, str]:
    """Country and type from the free-text nexus field. Only a leading country name counts as origin; "Not stated",
    "Unattributed" and language or location notes inside parentheses do not."""
    t = (text or "").strip()
    low = t.lower()
    if not t or low.startswith(("not stated", "unattributed", "unknown")):
        kind = "criminal" if "financially motivated" in low else "hacktivist" if "hacktiv" in low else "unattributed"
        return None, kind
    head = re.split(r"[(,;]| nexus|-nexus| state| based|-based", t, maxsplit=1)[0].strip().lower()
    code = COUNTRY.get(head)
    kind = "criminal" if "financially motivated" in low else "other"
    return code, kind


def actors_by_country() -> dict:
    actors = _rows("actors.json")
    camps = {c["id"]: c for c in _rows("campaigns.json")}
    incs = {i["id"]: i for i in _rows("incidents.json")}
    sources = {s["id"]: s for s in _rows("sources.json")}
    rels = _rows("relationships.json")
    contract_file = DATA / "actors-by-country.json"
    has_fields = any("nexus_country" in a for a in actors)
    mode = "contract" if contract_file.exists() else "actor-fields" if has_fields else "provisional-from-nexus-text"
    linked: dict[str, set[str]] = {}
    for e in rels:
        linked.setdefault(e["source"], set()).add(e["target"])
        linked.setdefault(e["target"], set()).add(e["source"])

    def actor_row(a: dict) -> dict:
        if mode == "provisional-from-nexus-text":
            code, kind = provisional_nexus(a.get("nexus"))
            basis, conf = None, None
        else:
            code, kind = a.get("nexus_country"), a.get("nexus_type")
            basis, conf = a.get("attribution_basis"), a.get("attribution_confidence")
        cs = sorted(x for x in linked.get(a["id"], ()) if x in camps)
        ins = sorted({x for c in [a["id"], *cs] for x in linked.get(c, ()) if x in incs})
        pubs = sorted({s.get("publisher", "") for s in a.get("sources", []) if s.get("publisher")}
                      | {sources[s].get("publisher", "") for s in a.get("source_ids", []) if s in sources})
        return {"id": a["id"], "name": a.get("name", a["id"]), "nexus_country": code, "nexus_type": kind, "nexus_text": a.get("nexus") or "",
                "attribution_basis": basis, "attribution_confidence": conf, "record_confidence": a.get("confidence", ""),
                "evidence_status": a.get("evidence_status"), "confidence_basis": a.get("confidence_basis"),
                "publishers": pubs, "ai_role": a.get("ai_role", []), "campaigns": cs, "incidents": ins}

    rows = [actor_row(a) for a in actors]
    by: dict[str | None, list[dict]] = {}
    for r in rows:
        by.setdefault(r["nexus_country"], []).append(r)

    def victim_regions(camp_ids: list[str], inc_ids: list[str]) -> list[str]:
        regs = Counter(x for i in [*camp_ids, *inc_ids] for x in (camps.get(i) or incs.get(i) or {}).get("regions", []))
        return [k for k, _ in regs.most_common()]

    def group(code: str | None, members: list[dict]) -> dict:
        cs = sorted({c for m in members for c in m["campaigns"]})
        ins = sorted({i for m in members for i in m["incidents"]})
        roles = Counter(r for m in members for r in m["ai_role"])
        return {"country": code, "name_pt": PT_NAME.get(code or "", code or ""), "actors": [m["id"] for m in members], "actor_count": len(members),
                "campaign_count": len(cs), "incident_count": len(ins), "ai_roles": dict(sorted(roles.items())),
                "nexus_types": dict(Counter(m["nexus_type"] or "unclassified" for m in members)),
                "attribution_confidence": dict(Counter(m["attribution_confidence"] or "not-stated" for m in members)),
                "victim_regions": victim_regions(cs, ins)}

    countries = sorted((group(k, v) for k, v in by.items() if k), key=lambda g: (-g["actor_count"], g["country"]))
    unattributed = group(None, by.get(None, []))
    if mode == "contract":  # the curated file wins for the per-country lists and counts; actor details still come from actors.json
        cur = json.loads(contract_file.read_text(encoding="utf-8"))
        mine = {g["country"]: g for g in countries}
        countries = [{**g, "name_pt": PT_NAME.get(g["country"], g["country"]),
                      "victim_regions": g.get("victim_regions") or victim_regions(g.get("actors") and sorted(
                          {c for i in g["actors"] for c in linked.get(i, ()) if c in camps}) or [], []),
                      "nexus_types": g.get("nexus_types") or mine.get(g["country"], {}).get("nexus_types", {}),
                      "attribution_confidence": g.get("attribution_confidence") or mine.get(g["country"], {}).get("attribution_confidence", {})}
                     for g in cur.get("countries", [])]
        unattributed = {**group(None, by.get(None, [])), **cur.get("unattributed", {}), "country": None}

    # victim geography: where the cases hit, from campaigns and incidents `regions`
    vict: dict[str, dict] = {}
    broad: dict[str, dict] = {}
    unmapped: Counter = Counter()
    no_geo = 0
    for kind, coll in (("campaign", camps), ("incident", incs)):
        for r in coll.values():
            regs = r.get("regions") or []
            if not regs:
                no_geo += 1
            for g in regs:
                code = _iso(g)
                if code:
                    v = vict.setdefault(code, {"country": code, "name_pt": PT_NAME.get(code, code), "campaigns": [], "incidents": []})
                elif g.strip().lower() in REGION_LABELS:
                    v = broad.setdefault(REGION_LABELS[g.strip().lower()], {"region": REGION_LABELS[g.strip().lower()], "campaigns": [], "incidents": []})
                else:
                    unmapped[g] += 1
                    continue
                v[kind + "s"].append(r["id"])
    victims = sorted(({**v, "campaign_count": len(set(v["campaigns"])), "incident_count": len(set(v["incidents"])),
                       "campaigns": sorted(set(v["campaigns"])), "incidents": sorted(set(v["incidents"]))} for v in vict.values()),
                     key=lambda v: (-(v["campaign_count"] + v["incident_count"]), v["country"]))
    latam = [{"country": c, "name_pt": PT_NAME[c], "cases": next((v["campaign_count"] + v["incident_count"] for v in victims if v["country"] == c), 0)}
             for c in LATAM]
    as_of = max((a.get("last_verified", "") for a in actors), default="")
    return {"as_of": as_of, "mode": mode, "caveat_pt": CAVEAT_PT, "no_regional_pt": NO_REGIONAL,
            "countries": countries, "unattributed": unattributed, "actors": {r["id"]: r for r in rows},
            "victims": {"countries": victims, "regions": sorted(({**b, "campaign_count": len(set(b["campaigns"])), "incident_count": len(set(b["incidents"]))}
                                                                  for b in broad.values()), key=lambda b: b["region"]),
                        "latam": latam, "without_geography": no_geo, "unmapped_labels": dict(unmapped)}}


# --------------------------------------------------------------------------------------- dashboard (P0-7)

def ecosystem_summary() -> dict:
    eco = _rows("ecosystem.json")
    per_tech = Counter(t for e in eco for t in e.get("techniques") or [])
    return {"total": len(eco), "start_here": sum(1 for e in eco if e.get("priority") == "start-here"),
            "by_class": dict(Counter(e.get("evidence_class") for e in eco)), "per_technique": dict(sorted(per_tech.items())),
            }


def explorer_summary(out: Path, diff: dict | None = None) -> dict:
    """Small file the Home dashboard reads instead of ecosystem.json, coverage.json, the per-dataset counts and the
    full intelligence diff (only the added IDs per dataset and the totals are shown on Home)."""
    cov = out / "coverage.json"
    stats = DATA / "stats.json"
    changes = None
    if diff is not None:
        changes = {"baseline": diff.get("baseline"), "summary": diff.get("summary"),
                   "datasets": {k: {"added": v.get("added", [])} for k, v in (diff.get("datasets") or {}).items()}}
    return {"eco": ecosystem_summary(),
            "coverage": json.loads(cov.read_text(encoding="utf-8")).get("summary") if cov.exists() else None,
            "stats": json.loads(stats.read_text(encoding="utf-8")) if stats.exists() else None,
            "changes": changes}


# ---------------------------------------------------------------------------------------------- checks

def check(diff: dict | None = None) -> list[str]:
    err: list[str] = []
    a = analysis()
    dm_ids = {d["id"] for d in a["diamonds"]}
    hunt_ids = {h["id"] for h in _rows("hunts.json")}
    for p in a["pirs"]:
        for k in ("id", "question", "consumer", "priority", "status_pt"):
            if not p.get(k):
                err.append(f"{p.get('id')}: PIR without {k}")
        err += [f"{p['id']}: unknown diamond {d['id']}" for d in p["diamonds"] if d["id"] not in dm_ids]
        err += [f"{p['id']}: unknown hunt {h['id']}" for h in p["hunts"] if h["id"] not in hunt_ids]
    for x in a["ach"]:
        if x["conclusion"]["preferred"] not in x["survivors"]:
            err.append(f"{x['id']}: preferred {x['conclusion']['preferred']} is not among the least-inconsistent hypotheses {x['survivors']}")
    s = search_index()
    ids = Counter(r["i"] for r in s["rows"])
    err += [f"search index: duplicate id {i}" for i, n in ids.items() if n > 1]
    err += [f"search index: bad href {r['h']}" for r in s["rows"] if not r["h"].startswith("#")]
    for t in ("tool", "actor", "campaign", "incident", "vulnerability", "detection", "source", "dossier"):
        if not any(r["t"] == t for r in s["rows"]):
            err.append(f"search index: no {t} rows")
    c = actors_by_country()
    seen = [i for g in [*c["countries"], c["unattributed"]] for i in g.get("actors", [])]
    if c["mode"] != "contract" and sorted(seen) != sorted(c["actors"]):
        err.append("actors-by-country: every actor must sit in exactly one country or in unattributed")
    for r in c["actors"].values():
        if r["nexus_type"] and r["nexus_type"] not in NEXUS_TYPES:
            err.append(f"{r['id']}: nexus_type {r['nexus_type']} outside {sorted(NEXUS_TYPES)}")
        if r["attribution_confidence"] and r["attribution_confidence"] not in ATTR_CONF:
            err.append(f"{r['id']}: attribution_confidence {r['attribution_confidence']} outside {sorted(ATTR_CONF)}")
        if c["mode"] != "provisional-from-nexus-text" and r["nexus_country"] and not r["attribution_basis"]:
            err.append(f"{r['id']}: nexus_country without attribution_basis")
    if diff:
        w = whats_new(diff)
        known = {r["id"] for n in diff["datasets"] for r in _all_rows(n) if "id" in r}
        # build_snapshot.py keys id-less rows (threat-landscape sections) as "<section>:<index>"; those are positional, not dangling
        positional = re.compile(r"^[a-z_]+:\d+$")
        err += [f"what's new: {r['id']} not in data" for r in w["items"]
                if r["status"] != "removed" and r["id"] not in known and not positional.match(r["id"])]
    return err


def write(out: Path, diff: dict | None, reports: list[dict] | None = None) -> list[str]:
    # geo-view.json is the site's enriched view; the canonical data/actors-by-country.json reaches api/v1 through build_api.py
    from release_notes_view import view as release_notes  # noqa: PLC0415

    files = {"release-notes-view.json": release_notes(), "analysis.json": analysis(), "search-index.json": search_index(reports), "geo-view.json": actors_by_country(),
             "explorer-summary.json": explorer_summary(out, diff)}
    if diff is not None:
        files["whats-new.json"] = whats_new(diff)
    for name, obj in files.items():
        (out / name).write_text(json.dumps(obj, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    api = out / "api" / "v1"
    if api.is_dir():  # machine consumers get the analytic layer next to the datasets
        for name in ("analysis.json",):
            (api / name).write_text(json.dumps(files[name], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        idx_path = api / "index.json"
        if idx_path.exists():
            idx = json.loads(idx_path.read_text(encoding="utf-8"))
            idx["generated_exports"] = sorted(set(idx.get("generated_exports", [])) | {"analysis.json"})
            idx_path.write_text(json.dumps(idx, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return sorted(files)


def _diff() -> dict | None:
    for p in (ROOT / "dist" / "intelligence-diff.json",):
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    if a.check:
        errs = check(_diff())
        for e in errs:
            print("ERROR", e)
        c = actors_by_country()
        print(f"explorer data: {len(search_index()['rows'])} search rows, {len(analysis()['pirs'])} PIRs, "
              f"{len(c['countries'])} origin countries ({c['mode']}), {len(errs)} errors")
        return 1 if errs else 0
    if a.out:
        print("explorer data:", ", ".join(write(a.out, _diff())))
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
