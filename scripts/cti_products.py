#!/usr/bin/env python3
"""Shared layer for six CTI products (stdlib only, no jsonschema).

    data/indicators-warnings.json   IW-###  indicators and warnings per key judgment and PIR
    data/key-assumptions.json       KA-###  key assumptions check per key judgment
    data/collection-gaps.json       CG-###  collection gaps register (consolidated from diamonds, ACH, dossiers, cti_model)
    data/victimology.json                   victims by sector and region (built by scripts/build_victimology.py)
    data/attribution-history.json           attribution changes per actor (built by scripts/build_attribution_history.py)
    .github/ISSUE_TEMPLATE/feedback-inteligencia.yml   reader feedback form (built by scripts/build_feedback_form.py)

This module holds the plain-Python validators (called from scripts/validate_intel.py and from each builder's --check),
the key-judgment parser for the main report, the reference index and the generated Markdown blocks of
docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md. It never reads the web.
"""

from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REPORT = ROOT / "reports/intel/2026-11-20-vulnerabilidades-e-incidentes-ia.md"
DOC = ROOT / "docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md"
FORM = ROOT / ".github/ISSUE_TEMPLATE/feedback-inteligencia.yml"
REPO_URL = "https://github.com/Ridd1kulusC0d3r/LLmInjection"

CONFIDENCE = ("alta", "média", "baixa")
IW_STATUS = ("not-observed", "partially", "observed")
IW_DIRECTION = ("raises", "lowers")
KA_SOLIDITY = ("sólida", "com ressalvas", "frágil")
CG_STATUS = ("aberta", "parcial", "fechada")
CG_PRIORITY = ("alta", "média", "baixa")
CG_COLLECTION = ("feed", "parceiro", "telemetria", "fonte-primária", "varredura")
ATTR_FIELDS = ("attribution_confidence", "nexus_country", "nexus", "nexus_type", "aliases", "changelog")
NO_REGIONAL = "Impacto regional não demonstrado nas fontes consultadas."
NOT_STATED = "não informado"

ID_RE = {"IW": re.compile(r"^IW-\d{3}$"), "KA": re.compile(r"^KA-\d{3}$"), "CG": re.compile(r"^CG-\d{3}$")}
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")


def load(name: str, root: Path = ROOT):
    path = root / "data" / f"{name}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def _rows(doc, key: str | None = None) -> list[dict]:
    if doc is None:
        return []
    if isinstance(doc, list):
        return doc
    if key and key in doc:
        return doc[key]
    return next((v for v in doc.values() if isinstance(v, list)), [])


# ---------------------------------------------------------------- key judgments of the main report

_KJ_ROW = re.compile(r"^\| (KJ\d+) \| (.+?) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \| (.+?) \| (.+?) \|\s*$", re.M)
_NUM = re.compile(r"<!--n:[^>]*-->(.*?)<!--/n-->")


def report_kjs(text: str | None = None) -> list[dict]:
    """The key-judgment table of the main report: id, text, impact, probability, confidence and basis."""
    text = REPORT.read_text(encoding="utf-8") if text is None else text
    out = []
    for m in _KJ_ROW.finditer(text):
        clean = [_NUM.sub(r"\1", g).strip() for g in m.groups()]
        out.append({"id": clean[0], "text": clean[1], "impact": clean[2], "probability": clean[3], "confidence": clean[4], "basis": clean[5]})
    return out


# ---------------------------------------------------------------- reference index

def ref_index(root: Path = ROOT) -> set[str]:
    """Every id an entry may cite: records, sources, diamonds, ACH, PIRs, hunts, predictions, feeds, candidates, data files."""
    ids: set[str] = set()
    for name in ("actors", "campaigns", "incidents", "tools", "vulnerabilities", "detections", "techniques", "sources", "relationships"):
        ids |= {r.get("id") for r in _rows(load(name, root), name)}
    ids |= {d["id"] for d in _rows(load("diamond-model", root), "diamonds")}
    ids |= {a["id"] for a in _rows(load("ach", root), "analyses")}
    ids |= {p["id"] for p in _rows(load("pirs", root), "pirs")}
    ids |= {h["id"] for h in _rows(load("hunts", root), "hunts")}
    ids |= {p["id"] for p in _rows(load("predictions", root), "predictions")}
    ids |= {f["id"] for f in _rows(load("source-feeds", root), "feeds")}
    ids |= {c["id"] for c in _rows(load("technique-candidates", root), "items")}
    ids.discard(None)
    return ids


def known_ref(ref: str, ids: set[str], root: Path = ROOT) -> bool:
    if ref in ids:
        return True
    return ref.startswith(("data/", "docs/", "scripts/", "reports/")) and (root / ref.split("#")[0]).exists()


def _ids_ok(prefix: str, rows: list[dict], where: str) -> list[str]:
    err, seen = [], set()
    for r in rows:
        rid = r.get("id")
        if not isinstance(rid, str) or not ID_RE[prefix].match(rid):
            err.append(f"{where}: bad id {rid!r} (want {prefix}-###)")
        elif rid in seen:
            err.append(f"{where}: duplicate id {rid}")
        seen.add(rid)
    return err


def _text(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _date(value) -> bool:
    try:
        date.fromisoformat(value)
        return True
    except (TypeError, ValueError):
        return False


def _meta(doc: dict, where: str) -> list[str]:
    err = []
    m = doc.get("meta") if isinstance(doc, dict) else None
    if not isinstance(m, dict):
        return [f"{where}: meta missing"]
    if m.get("tlp") != "CLEAR":
        err.append(f"{where}: meta.tlp must be CLEAR")
    if not _date(m.get("as_of")):
        err.append(f"{where}: meta.as_of must be a date")
    return err


# ---------------------------------------------------------------- 1. indicators and warnings

def validate_iw(doc: dict, kjs: list[str], pirs: list[str], ids: set[str], root: Path = ROOT) -> list[str]:
    W = "indicators-warnings"
    if not isinstance(doc, dict) or not isinstance(doc.get("indicators"), list):
        return [f"{W}: needs meta and an indicators list"]
    err = _meta(doc, W) + _ids_ok("IW", doc["indicators"], W)
    cover: dict[str, set[str]] = {k: set() for k in kjs + pirs}
    for r in doc["indicators"]:
        w = f"{W} {r.get('id')}"
        for key in ("kj", "pir", "evidence", "baseline"):
            if not isinstance(r.get(key), list):
                err.append(f"{w}: {key} must be a list")
                r = {**r, key: []}
        if not r["kj"] and not r["pir"]:
            err.append(f"{w}: cite at least one KJ or PIR")
        for k in r["kj"]:
            if k not in kjs:
                err.append(f"{w}: unknown key judgment {k}")
        for p in r["pir"]:
            if p not in pirs:
                err.append(f"{w}: unknown PIR {p}")
        if r.get("direction") not in IW_DIRECTION:
            err.append(f"{w}: direction must be one of {IW_DIRECTION}")
        if r.get("status") not in IW_STATUS:
            err.append(f"{w}: status must be one of {IW_STATUS}")
        if r.get("confidence") not in CONFIDENCE:
            err.append(f"{w}: confidence must be one of {CONFIDENCE}")
        if not _text(r.get("signal")):
            err.append(f"{w}: signal is empty")
        if not _date(r.get("last_checked")):
            err.append(f"{w}: last_checked must be a date")
        obs = r.get("observe")
        if not isinstance(obs, dict) or not isinstance(obs.get("feeds"), list) or not (obs.get("feeds") or _text(obs.get("logs"))):
            err.append(f"{w}: observe needs feeds or logs")
        else:
            for f in obs["feeds"]:
                if f not in ids or not f.startswith("FEED-"):
                    err.append(f"{w}: unknown feed {f}")
        # the analytic rule: observed or partially only when a record in data/ already shows it
        if r.get("status") in ("observed", "partially") and not r["evidence"]:
            err.append(f"{w}: status {r.get('status')} needs evidence from records")
        if r.get("status") == "not-observed" and r["evidence"]:
            err.append(f"{w}: not-observed must not carry evidence (use baseline)")
        for ref in r["evidence"] + r["baseline"]:
            if not known_ref(ref, ids, root):
                err.append(f"{w}: unknown reference {ref}")
        if r.get("direction") in IW_DIRECTION:
            for k in r["kj"] + r["pir"]:
                cover.setdefault(k, set()).add(r["direction"])
    for k in kjs + pirs:
        missing = set(IW_DIRECTION) - cover.get(k, set())
        if missing:
            err.append(f"{W}: {k} has no signal that {'/'.join(sorted(missing))} it")
    return err


# ---------------------------------------------------------------- 2. key assumptions check

def validate_ka(doc: dict, kjs: list[str], ids: set[str], root: Path = ROOT) -> list[str]:
    W = "key-assumptions"
    if not isinstance(doc, dict) or not isinstance(doc.get("assumptions"), list):
        return [f"{W}: needs meta and an assumptions list"]
    err = _meta(doc, W) + _ids_ok("KA", doc["assumptions"], W)
    seen = set()
    for r in doc["assumptions"]:
        w = f"{W} {r.get('id')}"
        if r.get("kj") not in kjs:
            err.append(f"{w}: unknown key judgment {r.get('kj')}")
        seen.add(r.get("kj"))
        for key in ("assumption", "if_fails", "test"):
            if not _text(r.get(key)):
                err.append(f"{w}: {key} is empty")
        if r.get("solidity") not in KA_SOLIDITY:
            err.append(f"{w}: solidity must be one of {KA_SOLIDITY}")
        basis = r.get("basis")
        if not isinstance(basis, list) or not basis:
            err.append(f"{w}: basis must cite at least one record or source")
        else:
            for ref in basis:
                if not known_ref(ref, ids, root):
                    err.append(f"{w}: unknown reference {ref}")
    for k in kjs:
        if k not in seen:
            err.append(f"{W}: {k} has no assumption")
    return err


# ---------------------------------------------------------------- 3. collection gaps

def harvest_gaps(root: Path = ROOT) -> list[dict]:
    """Every gap the repository already states, with a stable origin: {file, pointer, text, context}.

    Authored gaps (diamonds, ACH, tool dossiers) are matched by file and text; gaps that scripts/cti_model.py renders
    (kill-chain phases without description, empty infrastructure vertex, hunts and IOAs without a detection) are
    matched by file and pointer, because their text is computed."""
    import sys
    sys.path.insert(0, str(root / "scripts"))
    out: list[dict] = []
    dm = load("diamond-model", root) or {"diamonds": []}
    for d in dm["diamonds"]:
        for g in d.get("gaps", []):
            out.append({"file": "data/diamond-model.json", "pointer": f"{d['id']}.gaps", "text": g, "context": d["title"], "subject": d["subject"]})
    for a in _rows(load("ach", root), "analyses"):
        for g in a.get("gaps", []):
            out.append({"file": "data/ach.json", "pointer": f"{a['id']}.gaps", "text": g, "context": a["question"], "subject": a["id"]})
    for path in sorted((root / "data" / "tool-dossiers").glob("*.json")):
        t = json.loads(path.read_text(encoding="utf-8"))
        for g in t.get("gaps", []) or []:
            text = g.get("gap") if isinstance(g, dict) else g
            q = g.get("pir", "") if isinstance(g, dict) else ""
            out.append({"file": f"data/tool-dossiers/{path.name}", "pointer": "gaps", "text": text, "context": q,
                        "subject": t["meta"].get("tool_id") or t["meta"].get("slug"), "name": t["meta"].get("name")})
    try:
        import cti_model as C  # noqa: PLC0415
    except Exception:  # noqa: BLE001 - a fixture tree without the CTI model has no computed gaps
        return out
    if root != C.ROOT:
        return out
    IX = C.Intel()
    for d in IX.diamonds:
        seen = {s["phase"] for s in C.killchain(IX, d)}
        miss = [C.PHASE_PT[p] for p in C.PHASES if p not in seen and p != "command-and-control"]
        if miss:
            out.append({"file": "scripts/cti_model.py", "pointer": f"killchain.{d['id']}", "subject": d["subject"], "context": d["title"],
                        "text": f"Fases da kill chain sem descrição nas fontes ({d['short']}): {', '.join(miss)}."})
        if not d["infrastructure"].get("evidence"):
            out.append({"file": "scripts/cti_model.py", "pointer": f"infrastructure.{d['id']}", "subject": d["subject"], "context": d["title"],
                        "text": f"Vértice de infraestrutura sem evidência ({d['short']}): lacuna de coleta, sem dado nas fontes lidas."})
    for h in IX.hunts:
        if not h["detections"]:
            out.append({"file": "scripts/cti_model.py", "pointer": f"hunt.{h['id']}", "subject": h["id"], "context": h["title"], "pir_hint": h["pir"],
                        "text": f"{h['id']} sem regra de partida no repositório: {h['title']}."})
    for f in IX.hub.values():
        for i, x in enumerate(f["ioas"]):
            if not x.get("detections"):
                out.append({"file": "scripts/cti_model.py", "pointer": f"ioa.{f['id']}.{i}", "subject": f["id"], "context": f["name"],
                            "text": f"IOA sem detecção no repositório ({f['name']}): {x['pt']}"})
    return out


def origin_key(o: dict) -> tuple[str, str, str]:
    """Computed gaps match by pointer; authored gaps by text (lists can be reordered without losing the mapping)."""
    if o["file"] == "scripts/cti_model.py":
        return (o["file"], o["pointer"], "")
    return (o["file"], o.get("pointer", ""), o["text"].strip())


def validate_cg(doc: dict, pirs: list[str], ids: set[str], harvested: list[dict] | None = None, root: Path = ROOT) -> list[str]:
    W = "collection-gaps"
    if not isinstance(doc, dict) or not isinstance(doc.get("gaps"), list):
        return [f"{W}: needs meta and a gaps list"]
    err = _meta(doc, W) + _ids_ok("CG", doc["gaps"], W)
    have: dict[tuple, str] = {}
    for r in doc["gaps"]:
        w = f"{W} {r.get('id')}"
        if r.get("pir") not in pirs:
            err.append(f"{w}: unknown PIR {r.get('pir')}")
        for key in ("unknown", "why", "collection_source"):
            if not _text(r.get(key)):
                err.append(f"{w}: {key} is empty")
        if r.get("collection_type") not in CG_COLLECTION:
            err.append(f"{w}: collection_type must be one of {CG_COLLECTION}")
        if r.get("priority") not in CG_PRIORITY:
            err.append(f"{w}: priority must be one of {CG_PRIORITY}")
        if r.get("status") not in CG_STATUS:
            err.append(f"{w}: status must be one of {CG_STATUS}")
        for f in r.get("feeds", []):
            if f not in ids:
                err.append(f"{w}: unknown feed {f}")
        for ref in r.get("refs", []):
            if not known_ref(ref, ids, root):
                err.append(f"{w}: unknown reference {ref}")
        origins = r.get("origin")
        if not isinstance(origins, list) or not origins:
            err.append(f"{w}: origin must list where the gap was found")
            continue
        for o in origins:
            if not isinstance(o, dict) or not {"file", "pointer", "text"} <= set(o):
                err.append(f"{w}: origin needs file, pointer and text")
                continue
            if not (root / o["file"]).exists():
                err.append(f"{w}: origin file {o['file']} does not exist")
            k = origin_key(o)
            if k in have:
                err.append(f"{w}: origin already mapped by {have[k]}: {o['text'][:60]}")
            have[k] = r.get("id")
    if harvested is not None:
        want = {origin_key(o): o for o in harvested}
        for k, o in want.items():
            if k not in have:
                err.append(f"{W}: gap not registered ({o['file']} {o['pointer']}): {o['text'][:80]}; run scripts/build_collection_gaps.py")
        analyst = {origin_key(o) for r in doc["gaps"] for o in r.get("origin", []) if isinstance(o, dict) and o.get("kind") == "analyst"}
        for k, rid in have.items():
            if k not in want and k not in analyst:
                err.append(f"{W}: {rid} cites an origin that no longer exists ({k[0]} {k[1]}): review the entry, then run the builder")
        # computed origins carry the current text
        for r in doc["gaps"]:
            for o in r.get("origin", []):
                if isinstance(o, dict) and o.get("file") == "scripts/cti_model.py":
                    cur = want.get(origin_key(o))
                    if cur and cur["text"] != o["text"]:
                        err.append(f"{W} {r.get('id')}: computed origin {o['pointer']} is stale; run scripts/build_collection_gaps.py")
    return err


# ---------------------------------------------------------------- 4. victimology

def validate_victimology(doc: dict, ids: set[str]) -> list[str]:
    W = "victimology"
    if not isinstance(doc, dict) or not isinstance(doc.get("records"), list) or not isinstance(doc.get("cells"), list):
        return [f"{W}: needs meta, records and cells"]
    err = _meta(doc, W)
    recs = {r["id"]: r for r in doc["records"] if isinstance(r, dict) and "id" in r}
    for r in doc["records"]:
        if r.get("record") not in ids:
            err.append(f"{W}: unknown record {r.get('record')}")
        for p in r.get("pairs", []):
            if not (_text(p.get("sector")) and _text(p.get("region"))):
                err.append(f"{W} {r.get('id')}: every pair needs a sector and a region ({NOT_STATED} when unknown)")
    for c in doc["cells"]:
        for rid in c.get("records", []):
            if rid not in recs:
                err.append(f"{W}: cell {c.get('sector')} x {c.get('region')} cites unknown entry {rid}")
        if c.get("count") != len(c.get("records", [])):
            err.append(f"{W}: cell {c.get('sector')} x {c.get('region')} count does not match its records")
    return err


# ---------------------------------------------------------------- 5. attribution history

def validate_attribution(doc: dict, actors: dict[str, dict]) -> list[str]:
    W = "attribution-history"
    if not isinstance(doc, dict) or not isinstance(doc.get("changes"), list):
        return [f"{W}: needs meta and a changes list"]
    err = _meta(doc, W)
    for i, c in enumerate(doc["changes"]):
        w = f"{W}[{i}]"
        if c.get("actor") not in actors:
            err.append(f"{w}: unknown actor {c.get('actor')}")
        if c.get("field") not in ATTR_FIELDS:
            err.append(f"{w}: field must be one of {ATTR_FIELDS}")
        if not _date(c.get("date")):
            err.append(f"{w}: date must be YYYY-MM-DD")
        if not _text(c.get("reason")):
            err.append(f"{w}: reason is empty")
        if c.get("commit") is not None and not re.fullmatch(r"[0-9a-f]{7,40}", str(c.get("commit"))):
            err.append(f"{w}: commit must be a hex sha or null")
        if c.get("origin") not in ("git", "changelog"):
            err.append(f"{w}: origin must be git or changelog")
    # the last git change of each tracked field must equal what actors.json holds now
    last: dict[tuple[str, str], object] = {}
    for c in doc["changes"]:
        if c.get("origin") == "git" and c.get("field") != "changelog":
            last[(c["actor"], c["field"])] = c.get("to")
    for (aid, field), value in last.items():
        if aid in actors and actors[aid].get(field) != value:
            err.append(f"{W}: {aid}.{field} is {actors[aid].get(field)!r} now but the history ends at {value!r}; run scripts/build_attribution_history.py")
    return err


# ---------------------------------------------------------------- 6. reader feedback form

def validate_feedback(text: str | None, pirs: list[str]) -> list[str]:
    W = "feedback-inteligencia.yml"
    if text is None:
        return [f"{W}: missing (run scripts/build_feedback_form.py)"]
    err = []
    if EMAIL_RE.search(text):
        err.append(f"{W}: must not contain an e-mail address")
    for fid in ("produto", "pir", "util", "decisao", "faltou"):
        if not re.search(rf"^\s+id: {fid}\s*$", text, re.M):
            err.append(f"{W}: field id {fid} missing")
    listed = re.findall(r"^\s+- \"?(PIR-\d{2})\b", text, re.M)
    if sorted(set(listed)) != sorted(pirs):
        err.append(f"{W}: PIR dropdown {sorted(set(listed))} differs from data/pirs.json {sorted(pirs)}; run scripts/build_feedback_form.py")
    return err


# ---------------------------------------------------------------- all of it, for validate_intel.py

def validate_all(root: Path = ROOT) -> list[str]:
    ids = ref_index(root)
    kjs = [k["id"] for k in report_kjs((root / REPORT.relative_to(ROOT)).read_text(encoding="utf-8"))]
    pirs = [p["id"] for p in _rows(load("pirs", root), "pirs")]
    err: list[str] = []
    if not kjs:
        err.append("cti_products: no key judgments parsed from the main report")
    doc = load("indicators-warnings", root)
    err += validate_iw(doc, kjs, pirs, ids, root) if doc is not None else ["indicators-warnings.json missing"]
    doc = load("key-assumptions", root)
    err += validate_ka(doc, kjs, ids, root) if doc is not None else ["key-assumptions.json missing"]
    doc = load("collection-gaps", root)
    err += validate_cg(doc, pirs, ids, None, root) if doc is not None else ["collection-gaps.json missing"]
    doc = load("victimology", root)
    err += validate_victimology(doc, ids) if doc is not None else ["victimology.json missing"]
    doc = load("attribution-history", root)
    actors = {a["id"]: a for a in _rows(load("actors", root), "actors")}
    err += validate_attribution(doc, actors) if doc is not None else ["attribution-history.json missing"]
    form = root / FORM.relative_to(ROOT)
    err += validate_feedback(form.read_text(encoding="utf-8") if form.exists() else None, pirs)
    return err


# ---------------------------------------------------------------- generated documentation blocks

def cell(s) -> str:
    return str(s if s is not None else "").replace("|", "/").replace("\n", " ")


def replace_block(text: str, name: str, body: str) -> str:
    pat = re.compile(rf"(<!-- BEGIN cti:{re.escape(name)} -->\n).*?(<!-- END cti:{re.escape(name)} -->)", re.S)
    if not pat.search(text):
        raise SystemExit(f"{DOC.relative_to(ROOT)}: block cti:{name} not found")
    return pat.sub(lambda m: m.group(1) + body.rstrip() + "\n" + m.group(2), text)


def doc_block(text: str, name: str) -> str | None:
    m = re.search(rf"<!-- BEGIN cti:{re.escape(name)} -->\n(.*?)<!-- END cti:{re.escape(name)} -->", text, re.S)
    return m.group(1) if m else None


def write_or_check_block(name: str, body: str, check: bool) -> bool:
    """Write the generated block, or (check) report whether the committed block matches."""
    text = DOC.read_text(encoding="utf-8")
    if check:
        return (doc_block(text, name) or "").rstrip() == body.rstrip()
    DOC.write_text(replace_block(text, name, body), encoding="utf-8")
    return True


def dump(value) -> str:
    return json.dumps(value, indent=2, ensure_ascii=False) + "\n"


# ---------------------------------------------------------------- site payload

def site_payload(root: Path = ROOT) -> dict:
    """What site/cti-*.js reads (cti-views.json): the key judgments and PIRs they hang from, plus the three registers.
    data/victimology.json and data/attribution-history.json are published as they are (see scripts/build_site.py)."""
    pirs = [{"id": p["id"], "question": p["question"], "priority": p["priority"]} for p in _rows(load("pirs", root), "pirs")]
    return {"kjs": [{k: v for k, v in kj.items() if k != "basis"} for kj in report_kjs((root / REPORT.relative_to(ROOT)).read_text(encoding="utf-8"))],
            "pirs": pirs, "iw": load("indicators-warnings", root), "ka": load("key-assumptions", root),
            "cg": load("collection-gaps", root), "repo": REPO_URL}
