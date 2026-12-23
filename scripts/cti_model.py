#!/usr/bin/env python3
"""CTI analytic layer: Diamond Model, ACH, PIRs, hunts, IOC lifecycle and IOAs.

Reads data/diamond-model.json, data/ach.json, data/pirs.json, data/hunts.json,
data/intel-hub.json and detections/iocs/*.csv, then:

  --check   validates references, ICD 203 terms, Admiralty values, ACH ratings
            and that every top-3 tool and campaign by the formula has a Diamond, ranked as the formula ranks it
  --svg     writes the diamond figures and the attack-path map to assets/reports
  --report  rewrites the generated blocks (<!-- BEGIN cti:NAME --> ... <!-- END cti:NAME -->)
            in the report and in docs/pt-BR/MODELO-ANALITICO-CTI.md

With no flag it does all three. Stdlib only.
"""

from __future__ import annotations

import argparse
import calendar
import csv
import re
import sys
from datetime import date, timedelta
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import regions  # noqa: E402
from common import ROOT, load_data  # noqa: E402

REPORT = ROOT / "reports/intel/2026-11-20-vulnerabilidades-e-incidentes-ia.md"
DOC = ROOT / "docs/pt-BR/MODELO-ANALITICO-CTI.md"
ASSETS = ROOT / "assets/reports"
IOC_DIR = ROOT / "detections/iocs"

ICD_TERMS = ["quase sem chance", "muito improvável", "improvável", "chance equilibrada", "provável", "muito provável", "quase certo"]
ICD_RANGES = {"quase sem chance": "01-05%", "muito improvável": "05-20%", "improvável": "20-45%", "chance equilibrada": "45-55%",
              "provável": "55-80%", "muito provável": "80-95%", "quase certo": "95-99%"}
CONFIDENCE = ["baixa", "moderada", "alta"]
CREDIBILITY = {1: "confirmada", 2: "provavelmente verdadeira", 3: "possivelmente verdadeira", 4: "duvidosa", 5: "improvável", 6: "não avaliável"}
RELIABILITY = {"A": "confiável", "B": "geralmente confiável", "C": "razoavelmente confiável", "D": "nem sempre confiável", "E": "não confiável", "F": "não avaliável"}
ACH_SCALE = {"CC": 1.0, "C": 0.5, "N": 0.0, "I": -1.0, "II": -2.0}
GRADE_WEIGHT = {"A": 1.0, "B": 0.8, "C": 0.5, "D": 0.3}
CONF_WEIGHT = {"high": 2, "moderate": 1, "low": 0}  # ICD 203 confidence; +1 more when the evidence is observed first-hand
IOC_TTL = {"ipv4": 90, "ipv6": 90, "domain": 180, "url": 90, "sha256": None, "sha1": None, "md5": None}

PHASES = ["recon", "initial-access", "execution", "persistence", "privilege-escalation", "defense-evasion",
          "credential-access", "discovery", "lateral-movement", "collection", "command-and-control", "exfiltration", "impact"]
PHASE_PT = {"recon": "Reconhecimento", "initial-access": "Acesso inicial", "execution": "Execução", "persistence": "Persistência",
            "privilege-escalation": "Escalada", "defense-evasion": "Evasão", "credential-access": "Credenciais",
            "discovery": "Descoberta", "lateral-movement": "Mov. lateral", "collection": "Coleta",
            "command-and-control": "C2", "exfiltration": "Exfiltração", "impact": "Impacto"}
VERTICES = [("adversary", "Adversário"), ("capability", "Capacidade"), ("infrastructure", "Infraestrutura"), ("victim", "Vítima")]


# ---------------------------------------------------------------- loading

def _list(name: str, key: str | None = None) -> list[dict]:
    d = load_data(name)
    if isinstance(d, dict):
        d = d[key] if key else next(v for v in d.values() if isinstance(v, list))
    return d


class Intel:
    def __init__(self) -> None:
        self.diamonds = load_data("diamond-model")["diamonds"]
        self.ach = load_data("ach")["analyses"]
        self.pirs = load_data("pirs")["pirs"]
        self.hunts = load_data("hunts")["hunts"]
        self.hub = {f["id"]: f for f in load_data("intel-hub")["families"]}
        self.sources = {s["id"]: s for s in _list("sources")}
        self.actors = {a["id"]: a for a in _list("actors")}
        self.campaigns = {c["id"]: c for c in _list("campaigns")}
        self.incidents = {c["id"]: c for c in _list("incidents")}
        self.tools = {t["id"]: t for t in _list("tools")}
        self.detections = {d["id"]: d for d in _list("detections")}
        self.techniques = {t["id"]: t for t in _list("techniques")}
        self.feeds = {f["id"]: f for f in load_data("source-feeds")["feeds"]}
        self.rels = _list("relationships")
        self.iocs = load_iocs()

    def known(self, ref: str) -> bool:
        return any(ref in m for m in (self.actors, self.campaigns, self.incidents, self.tools, self.detections,
                                      self.techniques, self.sources))

    def grade(self, src: str) -> str:
        return self.sources.get(src, {}).get("grade", "F")

    def reliability(self, src: str) -> str:
        """Source reliability A-F (docs/TRADECRAFT.md section 4); the legacy grade only when reliability is missing."""
        s = self.sources.get(src, {})
        return s.get("reliability") or s.get("grade", "F")

    def admiralty(self, ev: dict) -> str:
        return f"{self.reliability(ev['source'])}{ev['credibility']}"


def report_as_of() -> date:
    """The report's cut date ("Corte YYYY-MM-DD" in its header): IOC lifecycle in the report is computed at that date."""
    m = re.search(r"Corte (\d{4}-\d{2}-\d{2})", REPORT.read_text(encoding="utf-8"))
    return date.fromisoformat(m.group(1)) if m else date.fromisoformat(load_data("diamond-model")["meta"]["as_of"])


def load_iocs() -> list[dict]:
    rows: list[dict] = []
    for path in sorted(IOC_DIR.glob("*.csv")):
        with path.open(encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                r["file"] = path.name
                rows.append(r)
    return rows


# ---------------------------------------------------------------- ranking

def rank_tools(IX: Intel) -> list[tuple[str, int]]:
    """Tools ordered by graph degree: campaigns, incidents and actors linked to them."""
    score = {t: 0 for t in IX.tools}
    for r in IX.rels:
        for end in (r["source"], r["target"]):
            if end in score:
                score[end] += 1
    return sorted(score.items(), key=lambda kv: (-kv[1], kv[0]))


def rank_campaigns(IX: Intel, top_tools: list[str]) -> list[tuple[str, int]]:
    """3 per top-3 tool used + sources + evidence weight + 2 if an actor conducts it + graph degree.

    Evidence weight: ICD 203 confidence (high 2, moderate 1, low 0) plus 1 when evidence_status is observed."""
    out = []
    for cid, c in IX.campaigns.items():
        tools = {r["target"] for r in IX.rels if r["source"] == cid and r["relationship"] == "uses-tool"}
        actor = any(r["target"] == cid and r["source"].startswith("ACTOR-") for r in IX.rels)
        degree = sum(1 for r in IX.rels if cid in (r["source"], r["target"]))
        s = 3 * len(tools & set(top_tools)) + len(c.get("source_ids", [])) + CONF_WEIGHT.get(c.get("confidence"), 0)
        s += (c.get("evidence_status") == "observed") + 2 * actor + degree
        out.append((cid, s))
    return sorted(out, key=lambda kv: (-kv[1], kv[0]))


def top3(IX: Intel) -> tuple[list[str], list[str]]:
    tools = [t for t, _ in rank_tools(IX)[:3]]
    camps = [c for c, _ in rank_campaigns(IX, tools)[:3]]
    return tools, camps


# ---------------------------------------------------------------- IOC lifecycle

_DATE = re.compile(r"\b(20\d\d)-(\d\d)(?:-(\d\d))?\b")


def last_seen(window: str) -> date | None:
    best = None
    for y, m, d in _DATE.findall(window or ""):
        y, m = int(y), int(m)
        if not 1 <= m <= 12:
            continue
        day = int(d) if d else calendar.monthrange(y, m)[1]
        v = date(y, m, day)
        best = v if best is None or v > best else best
    return best


def ioc_lifecycle(row: dict, as_of: date) -> dict:
    if row.get("valid_until") or row.get("last_seen"):
        # Columns computed by scripts/ioc_lifecycle.py (proxy rule, month-end cap): use them, do not re-derive.
        seen = date.fromisoformat(row["last_seen"]) if row.get("last_seen") else None
        exp = date.fromisoformat(row["valid_until"]) if row.get("valid_until") else None
        if exp is None:
            return {"last_seen": seen, "expires": None, "status": "persistente" if seen else "sem data"}
        if as_of > exp:
            status = "expirado"
        elif seen and (as_of - seen).days > (exp - seen).days // 2:
            status = "envelhecendo"
        else:
            status = "ativo"
        return {"last_seen": seen, "expires": exp, "status": status}
    seen = last_seen(row.get("activity_window", ""))
    ttl = IOC_TTL.get(row["type"], 90)
    if ttl is None:
        return {"last_seen": seen, "expires": None, "status": "persistente"}
    if seen is None:
        return {"last_seen": None, "expires": None, "status": "sem data"}
    exp = seen + timedelta(days=ttl)
    if as_of > exp:
        status = "expirado"
    elif (as_of - seen).days > ttl // 2:
        status = "envelhecendo"
    else:
        status = "ativo"
    return {"last_seen": seen, "expires": exp, "status": status}


# ---------------------------------------------------------------- hunt packs to tools

def derived_hunt_tools(diamonds: list[dict], h: dict) -> list[str]:
    """Tools a hunt reaches through its Diamonds, only where that is unambiguous: a tool Diamond names one tool (its
    subject). A campaign Diamond is about the campaign's behaviour, not one of its tools, so it adds none."""
    by_id = {d["id"]: d for d in diamonds}
    out = [by_id[x]["subject"] for x in h.get("diamonds", []) if by_id.get(x, {}).get("kind") == "tool"]
    return list(dict.fromkeys(out))


def hunt_tools(diamonds: list[dict], h: dict) -> list[str]:
    """The hunt's direct `tools` link, falling back to the Diamond-derived tools for a pack written before it existed."""
    return list(h["tools"]) if "tools" in h else derived_hunt_tools(diamonds, h)


# ---------------------------------------------------------------- checks

def check(IX: Intel) -> list[str]:
    err: list[str] = []
    dm_ids = {d["id"] for d in IX.diamonds}
    hunt_ids = {h["id"] for h in IX.hunts}
    pir_ids = {p["id"] for p in IX.pirs}

    def need(ref: str, where: str) -> None:
        if not IX.known(ref):
            err.append(f"{where}: unknown reference {ref}")

    for d in IX.diamonds:
        w = d["id"]
        need(d["subject"], w)
        if d["kind"] == "tool" and d.get("hub") not in IX.hub:
            err.append(f"{w}: unknown hub {d.get('hub')}")
        # Every Portuguese text has an English counterpart (QA F-04); the Portuguese stays the record of reference.
        for k in ("title", "short", "bluf", "socio_political", "technological"):
            if str(d.get(k, "")).strip() and not str(d.get(k + "_en", "")).strip():
                err.append(f"{w}: {k} has no {k}_en")
        for key, _ in VERTICES:
            v = d[key]
            if str(v.get("text", "")).strip() and not str(v.get("text_en", "")).strip():
                err.append(f"{w}.{key}: text has no text_en")
            for ev in v.get("evidence", []):
                if ev["source"] not in IX.sources:
                    err.append(f"{w}.{key}: unknown source {ev['source']}")
                if ev.get("credibility") not in CREDIBILITY:
                    err.append(f"{w}.{key}: credibility must be 1-6")
            for ref in v.get("refs", []) + v.get("tools", []) + v.get("techniques", []):
                need(ref, f"{w}.{key}")
            for src in v.get("ioc_sources", []):
                if src not in IX.sources:
                    err.append(f"{w}.{key}: unknown ioc source {src}")
        for j in d.get("judgments", []):
            if j["likelihood"] not in ICD_TERMS:
                err.append(f"{w}: '{j['likelihood']}' is not an ICD 203 term")
            if j["confidence"] not in CONFIDENCE:
                err.append(f"{w}: confidence '{j['confidence']}' not in {CONFIDENCE}")
        for ref in d.get("detections", []):
            if ref not in IX.detections:
                err.append(f"{w}: unknown detection {ref}")
        for ref in d.get("hunts", []):
            if ref not in hunt_ids:
                err.append(f"{w}: unknown hunt {ref}")
        for ref in d.get("related", []):
            need(ref, w)
        for step in d.get("killchain", []):
            if step["phase"] not in PHASES:
                err.append(f"{w}: unknown phase {step['phase']}")

    for a in IX.ach:
        hyps = {h["id"] for h in a["hypotheses"]}
        for ev in a["evidence"]:
            if ev["source"] not in IX.sources:
                err.append(f"{a['id']}.{ev['id']}: unknown source {ev['source']}")
            if set(ev["ratings"]) != hyps:
                err.append(f"{a['id']}.{ev['id']}: ratings must cover {sorted(hyps)}")
            for r in ev["ratings"].values():
                if r not in ACH_SCALE:
                    err.append(f"{a['id']}.{ev['id']}: bad rating {r}")
        c = a["conclusion"]
        if c["preferred"] not in hyps:
            err.append(f"{a['id']}: preferred hypothesis not defined")
        if c["likelihood"] not in ICD_TERMS or c["confidence"] not in CONFIDENCE:
            err.append(f"{a['id']}: conclusion needs ICD 203 term and confidence")
        best = min(ach_scores(IX, a).items(), key=lambda kv: -kv[1])[0]
        if best != c["preferred"]:
            err.append(f"{a['id']}: matrix favours {best} but conclusion says {c['preferred']}")
        for ref in a.get("diamonds", []):
            if ref not in dm_ids:
                err.append(f"{a['id']}: unknown diamond {ref}")

    for p in IX.pirs:
        for f in p["feeds"]:
            if f not in IX.feeds:
                err.append(f"{p['id']}: unknown feed {f}")
        for t in p["techniques"]:
            need(t, p["id"])
        for ref in p["diamonds"]:
            if ref not in dm_ids:
                err.append(f"{p['id']}: unknown diamond {ref}")
        for ref in p["hunts"]:
            if ref not in hunt_ids:
                err.append(f"{p['id']}: unknown hunt {ref}")

    for h in IX.hunts:
        for ref in h["detections"]:
            if ref not in IX.detections:
                err.append(f"{h['id']}: unknown detection {ref}")
        for ref in h["diamonds"]:
            if ref not in dm_ids:
                err.append(f"{h['id']}: unknown diamond {ref}")
        if not isinstance(h.get("tools"), list):
            err.append(f"{h['id']}: tools must be a list of TOOL ids (may be empty)")
        else:
            err += [f"{h['id']}: unknown tool {t}" for t in h["tools"] if t not in IX.tools]
            err += [f"{h['id']}: tool Diamond names {t}, add it to tools" for t in derived_hunt_tools(IX.diamonds, h)
                    if t not in h["tools"]]
        if h["pir"] not in pir_ids:
            err.append(f"{h['id']}: unknown PIR {h['pir']}")

    for r in IX.iocs:
        if r["source_id"] not in IX.sources:
            err.append(f"IOC {r['indicator']}: unknown source {r['source_id']}")
        if r["type"] in ("ipv4", "domain", "url") and "[.]" not in r["indicator"]:
            err.append(f"IOC {r['indicator']}: not defanged")

    tools, camps = top3(IX)
    have_t = [d["subject"] for d in sorted((d for d in IX.diamonds if d["kind"] == "tool"), key=lambda d: d.get("rank", 9))]
    have_c = [d["subject"] for d in sorted((d for d in IX.diamonds if d["kind"] == "campaign"), key=lambda d: d.get("rank", 9))]
    if set(have_t) != set(tools):
        err.append(f"top-3 tools by formula are {tools}, diamonds cover {have_t}")
    # A campaign that leaves the top 3 keeps its Diamond (hunts, PIRs and gaps cite it); the top 3 must all be covered.
    if not set(camps) <= set(have_c):
        err.append(f"top-3 campaigns by formula are {camps}, diamonds cover {have_c}")
    ranked = [c for c, _ in rank_campaigns(IX, tools)]
    for d in IX.diamonds:
        if d["kind"] == "campaign" and d.get("rank") != ranked.index(d["subject"]) + 1:
            err.append(f"{d['id']}: rank {d.get('rank')} but the formula ranks it {ranked.index(d['subject']) + 1}")
    return err


def ach_scores(IX: Intel, a: dict) -> dict[str, float]:
    """Weighted inconsistency score per hypothesis (Heuer): only negative ratings count, closer to 0 is better."""
    out = {h["id"]: 0.0 for h in a["hypotheses"]}
    for ev in a["evidence"]:
        w = GRADE_WEIGHT.get(IX.reliability(ev["source"]), 0.3)
        for h, r in ev["ratings"].items():
            out[h] += min(ACH_SCALE[r], 0) * w
    return {h: round(v, 2) for h, v in out.items()}


def diagnosticity(ev: dict) -> str:
    vals = [ACH_SCALE[r] for r in ev["ratings"].values()]
    spread = max(vals) - min(vals)
    return "alta" if spread >= 2 else "média" if spread >= 1 else "baixa"


# ---------------------------------------------------------------- SVG helpers

def wrap(text: str, width: int, lines: int) -> list[str]:
    words, out, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width and cur:
            out.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        out.append(cur)
    if len(out) > lines:
        out = out[:lines]
        out[-1] = out[-1][: width - 1].rstrip() + "…"
    return out


def first_clause(text: str, n: int = 120) -> str:
    s = re.split(r"(?<=[.;])\s", text, maxsplit=1)[0].rstrip(".;")
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def vertex_label(IX: Intel, d: dict, key: str) -> str:
    v = d[key]
    if key == "adversary":
        names = [IX.actors[r]["name"] for r in v.get("refs", []) if r in IX.actors]
        return ", ".join(names) if names else first_clause(v["text"])
    if key == "capability":
        names = [IX.tools[t]["name"] for t in v.get("tools", []) if t in IX.tools]
        head = " + ".join(names)
        tech = ", ".join(v.get("techniques", [])[:3])
        return f"{head} · {tech} · " + first_clause(v["text"], 60)
    if key == "infrastructure":
        piv = v.get("pivots") or []
        return first_clause(piv[0], 110) if piv else first_clause(v["text"])
    return ", ".join(v.get("sectors", [])) + " · " + ", ".join(regions.label_pt(r) for r in v.get("regions", [])[:3])


def best_admiralty(IX: Intel, v: dict) -> str:
    codes = sorted((IX.admiralty(e) for e in v.get("evidence", [])), key=lambda c: (c[0], c[1:]))
    return codes[0] if codes else "—"


PALETTE = {"tool": "#1f4e79", "campaign": "#7a2e1f"}
LIGHT = {"tool": "#e3eaf3", "campaign": "#f4e6e2"}


def svg_diamond(IX: Intel, d: dict) -> str:
    W, H = 760, 548
    ink, muted, accent = "#1b1f24", "#5b6470", PALETTE[d["kind"]]
    boxes = {"adversary": (280, 16), "capability": (16, 200), "infrastructure": (544, 200), "victim": (280, 384)}
    bw, bh = 200, 120
    centers = {k: (x + bw / 2, y + bh / 2) for k, (x, y) in boxes.items()}
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" font-family="Inter, Helvetica, Arial, sans-serif">',
         f'<title>Modelo Diamond: {escape(d["title"])}</title>',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
    order = ["adversary", "infrastructure", "victim", "capability", "adversary"]
    pts = " ".join(f"{centers[k][0]:.0f},{centers[k][1]:.0f}" for k in order)
    p.append(f'<polyline points="{pts}" fill="#f3f6fa" stroke="{accent}" stroke-width="2.5"/>')
    ax, ay = centers["adversary"]
    vx, vy = centers["victim"]
    cx, cy = centers["capability"]
    ix, iy = centers["infrastructure"]
    p.append(f'<line x1="{ax}" y1="{ay + bh / 2}" x2="{vx}" y2="{vy - bh / 2}" stroke="{muted}" stroke-dasharray="6 5"/>')
    p.append(f'<line x1="{cx + bw / 2}" y1="{cy}" x2="{ix - bw / 2}" y2="{iy}" stroke="{muted}" stroke-dasharray="6 5"/>')
    p.append(f'<text x="{W / 2 + 8}" y="{H / 2 - 40}" font-size="11" fill="{muted}" transform="rotate(90 {W / 2 + 8} {H / 2 - 40})">eixo sociopolítico</text>')
    p.append(f'<text x="{W / 2 - 150}" y="{H / 2 - 8}" font-size="11" fill="{muted}">eixo tecnológico</text>')
    p.append(f'<text x="16" y="30" font-size="16" font-weight="700" fill="{accent}">{escape(d["short"])}</text>')
    p.append(f'<text x="16" y="48" font-size="11" fill="{muted}">{"ferramenta" if d["kind"] == "tool" else "campanha"} · top {d["rank"]}</text>')
    for key, label in VERTICES:
        x, y = boxes[key]
        v = d[key]
        empty = not v.get("evidence")
        p.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="10" fill="#ffffff" stroke="{accent if not empty else "#b0b7c0"}" '
                 f'stroke-width="2"{" stroke-dasharray=\"5 4\"" if empty else ""}/>')
        p.append(f'<text x="{x + 12}" y="{y + 22}" font-size="12" font-weight="700" letter-spacing="1" fill="{accent}">{label.upper()}</text>')
        code = best_admiralty(IX, v)
        p.append(f'<rect x="{x + bw - 46}" y="{y + 8}" width="36" height="20" rx="4" fill="{accent if not empty else "#b0b7c0"}"/>')
        p.append(f'<text x="{x + bw - 28}" y="{y + 22}" font-size="11" font-weight="700" fill="#fff" text-anchor="middle">{code}</text>')
        text = "lacuna de coleta: sem dado nas fontes lidas" if empty and key == "infrastructure" else vertex_label(IX, d, key)
        for i, line in enumerate(wrap(text, 31, 5)):
            p.append(f'<text x="{x + 12}" y="{y + 44 + i * 15}" font-size="11.5" fill="{ink}">{escape(line)}</text>')
    p.append(f'<text x="16" y="{H - 10}" font-size="10" fill="{muted}">Selo = melhor código Admiralty do vértice (fonte A-F, informação 1-6). Caixa tracejada = lacuna. LLMInjection · {d["id"]}</text>')
    p.append("</svg>")
    return "\n".join(p) + "\n"


def killchain(IX: Intel, d: dict) -> list[dict]:
    if d.get("killchain"):
        return d["killchain"]
    return [{"phase": s["phase"], "attack": s.get("attack", []), "pt": s["pt"], "sources": s.get("source_ids", [])}
            for s in IX.hub[d["hub"]]["attack_path"]]


def svg_attack_path(IX: Intel) -> str:
    lanes = sorted(IX.diamonds, key=lambda d: (d["kind"] != "tool", d.get("rank", 9)))
    used = {s["phase"] for d in lanes for s in killchain(IX, d)}
    cols = [p for p in PHASES if p in used]
    lw, cw, ch, rh, top = 190, 104, 58, 78, 70
    W = lw + cw * len(cols) + 16
    H = top + rh * len(lanes) + 50
    muted = "#5b6470"
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" font-family="Inter, Helvetica, Arial, sans-serif">',
         "<title>Mapa de attack path: ferramentas e campanhas prioritárias</title>",
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#8a929c"/></marker></defs>',
         '<text x="16" y="26" font-size="15" font-weight="700" fill="#1b1f24">Attack path observado por ferramenta e campanha</text>',
         f'<text x="16" y="44" font-size="11" fill="{muted}">Célula cheia = fase descrita em fonte primária (com técnicas ATT&amp;CK). Célula tracejada = fase não descrita: lacuna de coleta, não ausência.</text>']
    for i, c in enumerate(cols):
        x = lw + i * cw
        p.append(f'<text x="{x + cw / 2 - 2}" y="{top - 6}" font-size="10.5" font-weight="700" fill="{muted}" text-anchor="middle">{PHASE_PT[c]}</text>')
    for r, d in enumerate(lanes):
        y = top + r * rh
        accent = PALETTE[d["kind"]]
        steps = {s["phase"]: s for s in killchain(IX, d)}
        p.append(f'<rect x="8" y="{y + 4}" width="{lw - 20}" height="{ch}" rx="8" fill="{accent}"/>')
        for j, line in enumerate(wrap(d["short"], 22, 2)):
            p.append(f'<text x="18" y="{y + 26 + j * 15}" font-size="12.5" font-weight="700" fill="#fff">{escape(line)}</text>')
        p.append(f'<text x="18" y="{y + ch - 4}" font-size="9.5" fill="#dfe6ee">{"ferramenta" if d["kind"] == "tool" else "campanha"} · top {d["rank"]}</text>')
        idx = [i for i, c in enumerate(cols) if c in steps]
        if len(idx) > 1:
            x1, x2 = lw + idx[0] * cw + cw / 2, lw + idx[-1] * cw + cw / 2
            p.append(f'<line x1="{x1}" y1="{y + 4 + ch / 2}" x2="{x2}" y2="{y + 4 + ch / 2}" stroke="#8a929c" stroke-width="1.4"/>')
        prev = None
        for i, c in enumerate(cols):
            x = lw + i * cw
            if c in steps:
                p.append(f'<rect x="{x + 4}" y="{y + 4}" width="{cw - 12}" height="{ch}" rx="7" fill="{LIGHT[d["kind"]]}" stroke="{accent}" stroke-width="1.6"/>')
                att = steps[c].get("attack", [])[:3]
                for j, a in enumerate(att):
                    p.append(f'<text x="{x + cw / 2 - 2}" y="{y + 22 + j * 14}" font-size="10.5" fill="#1b1f24" text-anchor="middle">{a}</text>')
                if prev is not None and prev == i - 1:
                    p.append(f'<line x1="{x - 8}" y1="{y + 4 + ch / 2}" x2="{x + 3}" y2="{y + 4 + ch / 2}" stroke="#8a929c" stroke-width="1.4" marker-end="url(#ar)"/>')
                prev = i
            else:
                p.append(f'<rect x="{x + 4}" y="{y + 4}" width="{cw - 12}" height="{ch}" rx="7" fill="#ffffff" stroke="#c4cad2" stroke-dasharray="4 4"/>')
                p.append(f'<text x="{x + cw / 2 - 2}" y="{y + 38}" font-size="14" fill="#c4cad2" text-anchor="middle">?</text>')
    p.append(f'<text x="16" y="{H - 14}" font-size="10" fill="{muted}">Fontes: data/intel-hub.json (attack_path) e data/diamond-model.json (killchain). LLMInjection.</text>')
    p.append("</svg>")
    return "\n".join(p) + "\n"


def write_svgs(IX: Intel) -> list[Path]:
    out = []
    for d in IX.diamonds:
        path = ASSETS / f"diamond-{d['id'].lower()}.svg"
        path.write_text(svg_diamond(IX, d), encoding="utf-8")
        out.append(path)
    path = ASSETS / "attack-path-top3.svg"
    path.write_text(svg_attack_path(IX), encoding="utf-8")
    out.append(path)
    return out


# ---------------------------------------------------------------- markdown blocks

def cell(s: str) -> str:
    return str(s).replace("|", "/").replace("\n", " ")


def src_list(IX: Intel, evs: list[dict]) -> str:
    return "; ".join(f"`{e['source']}` ({IX.admiralty(e)})" for e in evs) or "—"


def md_diamond(IX: Intel, d: dict, img_prefix: str) -> str:
    L = [f"### {d['title']}", "", f"**BLUF.** {d['bluf']}", "",
         f"![Modelo Diamond: {d['title']}]({img_prefix}diamond-{d['id'].lower()}.svg)", "",
         "| Vértice | Leitura | Evidências (Admiralty) |", "| --- | --- | --- |"]
    for key, label in VERTICES:
        v = d[key]
        L.append(f"| **{label}** | {cell(v['text'])} | {cell(src_list(IX, v.get('evidence', [])))} |")
    L += ["", f"**Eixo sociopolítico.** {d['socio_political']}", "", f"**Eixo tecnológico.** {d['technological']}", ""]
    piv = d["infrastructure"].get("pivots") or []
    if piv:
        L += ["**Pivôs de infraestrutura.**", ""] + [f"- {x}" for x in piv] + [""]
    a = d["analysis"]
    L += ["**Análise.**", "", f"- *Inteligência:* {a['intelligence']}", f"- *Incidente:* {a['incident']}", f"- *Detecção:* {a['detection']}", ""]
    kc = killchain(IX, d)
    seen = {s["phase"] for s in kc}
    gaps = [PHASE_PT[p] for p in PHASES if p not in seen and p not in ("command-and-control",)]
    L += ["**Kill chain observada.** " + " → ".join(f"{PHASE_PT[s['phase']]} ({', '.join(s.get('attack', [])[:3])})" for s in kc) + ".",
          "", f"*Fases sem descrição nas fontes (lacunas de coleta):* {', '.join(gaps)}.", ""]
    L += ["| Julgamento | Probabilidade (ICD 203) | Confiança |", "| --- | --- | --- |"]
    for j in d["judgments"]:
        L.append(f"| {cell(j['text'])} | {j['likelihood']} ({ICD_RANGES[j['likelihood']]}) | {j['confidence']} |")
    L += ["", f"**Detecções:** {', '.join(d['detections']) or 'nenhuma'}. **Caçadas:** {', '.join(d['hunts']) or 'nenhuma'}.", ""]
    L += ["**Lacunas.**", ""] + [f"- {g}" for g in d["gaps"]] + [""]
    return "\n".join(L)


def block_diamonds(IX: Intel, kind: str, img_prefix: str) -> str:
    ds = sorted((d for d in IX.diamonds if d["kind"] == kind), key=lambda d: d.get("rank", 9))
    if kind == "tool":
        ranks = dict(rank_tools(IX))
        head = "| # | Ferramenta | Arestas no grafo |\n| --- | --- | --- |\n" + "\n".join(
            f"| {i} | {IX.tools[d['subject']]['name']} | {ranks[d['subject']]} |" for i, d in enumerate(ds, 1))
    else:
        tools = [t for t, _ in rank_tools(IX)[:3]]
        ranks = dict(rank_campaigns(IX, tools))
        head = "| # | Campanha | Pontuação |\n| --- | --- | --- |\n" + "\n".join(
            f"| {i} | {cell(IX.campaigns[d['subject']]['name'])} | {ranks[d['subject']]} |" for i, d in enumerate(ds, 1))
    return head + "\n\n" + "\n".join(md_diamond(IX, d, img_prefix) for d in ds)


def block_profiles(IX: Intel, img_prefix: str) -> str:
    L = [f"![Mapa de attack path das ferramentas e campanhas prioritárias]({img_prefix}attack-path-top3.svg)", "",
         "| Perfil | Motivação | Vítimas típicas | Fases descritas | Detecções-chave | Melhor código Admiralty |",
         "| --- | --- | --- | --- | --- | --- |"]
    for d in sorted(IX.diamonds, key=lambda d: (d["kind"] != "tool", d.get("rank", 9))):
        L.append(f"| {d['title']} | {cell(first_clause(d['socio_political'], 90))} | {cell(', '.join(d['victim'].get('sectors', [])[:3]))} | "
                 f"{len(killchain(IX, d))} | {', '.join(d['detections'][:4]) or '—'} | {best_admiralty(IX, d['adversary'])} |")
    return "\n".join(L) + "\n"


def block_ach(IX: Intel) -> str:
    L = []
    for a in IX.ach:
        hy = a["hypotheses"]
        sc = ach_scores(IX, a)
        L += [f"### {a['id']}: {a['question']}", ""]
        L += [f"- **{h['id']}.** {h['text']}" for h in hy] + [""]
        L.append("| Evidência | Fonte | " + " | ".join(h["id"] for h in hy) + " | Diagnosticidade |")
        L.append("| --- | --- | " + " | ".join("---" for _ in hy) + " | --- |")
        for ev in a["evidence"]:
            L.append(f"| {cell(ev['text'])} | `{ev['source']}` ({IX.reliability(ev['source'])}) | " +
                     " | ".join(ev["ratings"][h["id"]] for h in hy) + f" | {diagnosticity(ev)} |")
        L.append("| **Inconsistência ponderada** | | " + " | ".join(f"**{sc[h['id']]}**" for h in hy) + " | |")
        c = a["conclusion"]
        L += ["", f"**Conclusão.** {c['preferred']} é {c['likelihood']} ({ICD_RANGES[c['likelihood']]}), confiança {c['confidence']}. {c['text']}", "",
              f"**Red team da hipótese.** {a['red_team']}", "",
              "**Indicadores que mudariam a avaliação:** " + "; ".join(a["indicators_of_change"]) + ".", ""]
    return "\n".join(L)


def block_pirs(IX: Intel) -> str:
    L = ["| PIR | Pergunta | Consumidor | Prioridade | Feeds | Diamantes e caçadas | Situação |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for p in IX.pirs:
        L.append(f"| {p['id']} | {cell(p['question'])} | {cell(p['consumer'])} | {p['priority']} | {', '.join(p['feeds'])} | "
                 f"{', '.join(p['diamonds'] + p['hunts']) or '—'} | {cell(p['status_pt'])} |")
    L += ["", "**Elementos essenciais de informação (EEIs).**", ""]
    for p in IX.pirs:
        L.append(f"- **{p['id']}:** " + "; ".join(p["eeis"]) + ".")
    return "\n".join(L) + "\n"


def block_hunts(IX: Intel) -> str:
    L = ["| Caçada | Hipótese | Logs | Regras de partida | Ferramentas | Diamantes | Status |",
         "| --- | --- | --- | --- | --- | --- | --- |"]
    for h in IX.hunts:
        tools = ", ".join(IX.tools[t]["name"] if t in IX.tools else t for t in hunt_tools(IX.diamonds, h)) or "—"
        L.append(f"| {h['id']} {cell(h['title'])} | {cell(h['hypothesis'])} | {cell('; '.join(h['log_sources']))} | "
                 f"{', '.join(h['detections']) or 'nenhuma (lacuna)'} | {cell(tools)} | {', '.join(h['diamonds']) or '—'} | {h['status']} |")
    L += ["", "Esboços de consulta (pseudocódigo, adaptar ao SIEM):", ""]
    for h in IX.hunts:
        L += [f"**{h['id']}.** Falsos positivos: {'; '.join(h['false_positives'])}. Triagem: {'; '.join(h['triage'])}.", "",
              "```text", h["query_sketch"], "```", ""]
    return "\n".join(L)


def ioc_family(IX: Intel, row: dict) -> str:
    fams = [f["name"] for f in IX.hub.values() if row["source_id"] in f.get("ioc_source_ids", [])
            and re.search(f.get("ioc_match", {}).get(row["source_id"], "."), row["context"] + " " + row.get("use", ""), re.I)]
    return fams[0] if fams else "—"


def block_iocs(IX: Intel, as_of: date) -> str:
    rows = [(r, ioc_lifecycle(r, as_of)) for r in IX.iocs]
    from collections import Counter
    st = Counter(lc["status"] for _, lc in rows)
    ty = Counter(r["type"] for r, _ in rows)
    defanged = sum(1 for r, _ in rows if "[.]" in r["indicator"] or r["type"] in ("sha256", "sha1", "md5"))
    nsrc = len({r["source_id"] for r, _ in rows})
    L = [f"{len(rows)} indicadores, {defanged} desarmados (`[.]`) ou hashes, de {nsrc} fontes públicas. Tipos: " +
         ", ".join(f"{k} {v}" for k, v in ty.most_common()) + ". Ciclo de vida em " + as_of.isoformat() + ": " +
         ", ".join(f"{k} {v}" for k, v in st.most_common()) + ".", "",
         f"Regra de validade (calculada por `scripts/ioc_lifecycle.py`): IP e URL valem {IOC_TTL['ipv4']} dias depois da última atividade, domínio {IOC_TTL['domain']} dias, hash não expira; "
         "IP de proxy vale no máximo 90 dias desde a primeira observação, e IP de proxy residencial ou rotativo, 30. "
         "Indicador expirado continua útil para caça retroativa e não deve ir para bloqueio. TLP:CLEAR para todos (fontes públicas). "
         "Código Admiralty: confiabilidade da fonte e credibilidade 2 (observado pelo fornecedor, não confirmado por terceiro).", "",
         "| Indicador | Tipo | Contexto | Última atividade | Expira | Status | Fonte (Admiralty) |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for r, lc in rows:
        L.append(f"| `{r['indicator']}` | {r['type']} | {cell(r['context'])} | {lc['last_seen'] or '—'} | {lc['expires'] or '—'} | "
                 f"{lc['status']} | `{r['source_id']}` ({IX.reliability(r['source_id'])}2) |")
    return "\n".join(L) + "\n"


def block_ioas(IX: Intel) -> str:
    L = ["IOAs descrevem comportamento, não artefato: continuam valendo quando o operador troca IP, fork ou user agent. "
         "Cada linha diz onde olhar (telemetria) e qual regra do repositório cobre.", "",
         "| Família | Indicador de ataque | Telemetria | Detecções | Fontes |", "| --- | --- | --- | --- | --- |"]
    for f in IX.hub.values():
        for x in f["ioas"]:
            L.append(f"| {f['name']} | {cell(x['pt'])} | {cell(x.get('telemetry', '—'))} | {', '.join(x.get('detections', [])) or 'lacuna'} | "
                     f"{', '.join('`' + s + '` (' + IX.reliability(s) + ')' for s in x.get('source_ids', []))} |")
    L += ["", "**TTPs por família (attack path).**", "", "| Família | Fase | Comportamento | ATT&CK |", "| --- | --- | --- | --- |"]
    for f in IX.hub.values():
        for s in f["attack_path"]:
            L.append(f"| {f['name']} | {PHASE_PT.get(s['phase'], s['phase'])} | {cell(s['pt'])} | {', '.join(s.get('attack', []))} |")
    return "\n".join(L) + "\n"


def blocks(IX: Intel, img_prefix: str, as_of: date) -> dict[str, str]:
    return {"diamonds-tools": block_diamonds(IX, "tool", img_prefix),
            "diamonds-campaigns": block_diamonds(IX, "campaign", img_prefix),
            "attack-path": block_profiles(IX, img_prefix),
            "ach": block_ach(IX),
            "pirs": block_pirs(IX),
            "hunts": block_hunts(IX),
            "appendix-iocs": block_iocs(IX, as_of),
            "appendix-ioas": block_ioas(IX)}


def replace_blocks(text: str, generated: dict[str, str]) -> str:
    for name, body in generated.items():
        pat = re.compile(rf"(<!-- BEGIN cti:{re.escape(name)} -->\n).*?(<!-- END cti:{re.escape(name)} -->)", re.S)
        text = pat.sub(lambda m, b=body: m.group(1) + b.rstrip() + "\n" + m.group(2), text)
    return text


def write_doc(IX: Intel, as_of: date) -> None:
    g = blocks(IX, "../../assets/reports/", as_of)
    tools, camps = top3(IX)
    parts = ["# Modelo analítico de CTI: Diamond, ACH, PIRs, caça, IOCs e IOAs", "",
             f"Gerado por `scripts/cti_model.py` em {as_of.isoformat()} a partir de `data/diamond-model.json`, `data/ach.json`, "
             "`data/pirs.json`, `data/hunts.json`, `data/intel-hub.json` e `detections/iocs/`. Não edite à mão: edite os dados e rode `make cti`.", "",
             "## Método", "",
             "- **Diamond Model.** Quatro vértices por unidade de análise (ferramenta ou campanha) com evidências citadas e código Admiralty por evidência.",
             "- **Admiralty (NATO AJP-2.1).** Letra = confiabilidade da fonte (campo `reliability`, A a F por papel da fonte, regras em "
             "`docs/TRADECRAFT.md`; o grau legado só quando falta). "
             "Número = credibilidade da informação: 1 confirmada por outra fonte independente, 2 observada diretamente pela fonte, 3 inferida pela fonte, "
             "4 duvidosa, 6 não avaliável.",
             "- **ICD 203.** Julgamentos usam só os sete termos de probabilidade (" + ", ".join(f"{t} {ICD_RANGES[t]}" for t in ICD_TERMS) +
             ") e uma confiança separada (baixa, moderada, alta) que mede a qualidade da base, não a probabilidade.",
             "- **ACH.** Matriz de Heuer; vence a hipótese com menor inconsistência ponderada pela confiabilidade da fonte. O validador falha se a conclusão "
             "escrita divergir da matriz.",
             f"- **Seleção do top 3.** Ferramentas por grau no grafo ({', '.join(tools)}); campanhas por 3 × ferramentas do top 3 usadas + fontes + "
             f"peso de evidência (confiança ICD 203 alta 2, moderada 1, baixa 0, +1 se observada em primeira mão) + 2 se há ator atribuído + grau no grafo ({', '.join(camps)}). O validador falha se os diamantes deixarem de bater com a fórmula.", "",
             "## Diamantes: ferramentas", "", g["diamonds-tools"], "", "## Diamantes: campanhas", "", g["diamonds-campaigns"], "",
             "## Attack path e perfis", "", g["attack-path"], "", "## Hipóteses concorrentes", "", g["ach"], "",
             "## PIRs", "", g["pirs"], "", "## Pacotes de caça", "", g["hunts"], "", "## IOAs e TTPs", "", g["appendix-ioas"], "",
             "## IOCs com ciclo de vida", "", g["appendix-iocs"]]
    DOC.write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--svg", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--as-of", default=None, help="date for IOC lifecycle (default: diamond-model meta.as_of)")
    args = ap.parse_args()
    run_all = not (args.check or args.svg or args.report)
    IX = Intel()
    as_of = date.fromisoformat(args.as_of or load_data("diamond-model")["meta"]["as_of"])
    if args.check or run_all:
        errs = check(IX)
        for e in errs:
            print(f"ERROR {e}")
        if errs:
            return 1
        tools, camps = top3(IX)
        print(f"cti_model: {len(IX.diamonds)} diamonds, {len(IX.ach)} ACH, {len(IX.pirs)} PIRs, {len(IX.hunts)} hunts, {len(IX.iocs)} IOCs OK; "
              f"top tools {tools}; top campaigns {camps}")
    if args.svg or run_all:
        for p in write_svgs(IX):
            print(f"wrote {p.relative_to(ROOT)}")
    if args.report or run_all:
        rep_as_of = date.fromisoformat(args.as_of) if args.as_of else report_as_of()
        REPORT.write_text(replace_blocks(REPORT.read_text(encoding="utf-8"), blocks(IX, "../../assets/reports/", rep_as_of)), encoding="utf-8")
        write_doc(IX, as_of)
        print(f"wrote {REPORT.relative_to(ROOT)} blocks and {DOC.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
