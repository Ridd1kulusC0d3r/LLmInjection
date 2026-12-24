#!/usr/bin/env python3
"""Radar pipeline: collector → CTI evaluator → explainer, from the source radar to the site and the repository.

    data/radar.json ─► agent_collector ─► agent_cti_evaluator ─┬─ approved ─► agent_explainer ─► data/radar-pipeline.json
    data/feed-catalog.json                                       ├─ hold (analyst reads first)    reports/radar/explained/*.md
    data/ (techniques, detections, relationships, sources...)    └─ rejected                      site: static/radar-explained.html

The three agents are deterministic and stdlib-only. They read what the radar already collected and what data/
already holds; they never fetch, and they never write into data/ beyond data/radar-pipeline.json. The catalog of
consultation sources (data/feed-catalog.json) is curated by hand and documented in docs/FEED-CATALOG.md.

    python scripts/radar_pipeline.py                     # run the three agents and regenerate the Markdown
    python scripts/radar_pipeline.py --dry-run           # print the counts, write nothing
    python scripts/radar_pipeline.py --render            # only regenerate Markdown from the stored state
    python scripts/radar_pipeline.py --check             # validate the catalog and state; fail if Markdown is stale
    python scripts/radar_pipeline.py --publish _site     # site build: radar-pipeline.json for the Explorer
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import agent_collector  # noqa: E402
import agent_cti_evaluator  # noqa: E402
import agent_explainer  # noqa: E402
import offensive_watch  # noqa: E402
from source_radar import canonical_url, source_key  # noqa: E402

DEFAULT_STATE = ROOT / "data" / "radar-pipeline.json"
CATALOG = ROOT / "data" / "feed-catalog.json"
EXPLAINED_DIR = ROOT / "reports" / "radar" / "explained"
CATALOG_DOC = ROOT / "docs" / "FEED-CATALOG.md"
WATCH_DOC = ROOT / "reports" / "radar" / "offensive-agent-watch.md"
REPO = "https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/"
PATH_HOSTS = {"github.com", "medium.com", "dev.to", "huggingface.co", "gitlab.com"}
CATALOG_STATUSES = {"verified", "corrected", "archived", "duplicate", "ambiguous", "not-found", "unverified"}
CATALOG_KINDS = {"repository", "site", "paper", "dataset", "feed"}
CATALOG_METHODS = {"github-search", "reader", "repo-record", "search", "none"}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def iso(t: dt.datetime) -> str:
    return t.astimezone(dt.UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


# ---------------------------------------------------------------------------- shared context for the agents

class Context:
    """What the three agents may read: the radar config, the catalog and the structured datasets in data/."""

    def __init__(self, root: Path = ROOT, catalog: dict | None = None) -> None:
        d = root / "data"
        cfg = load(d / "radar-feeds.json")
        self.radar_feeds = {f["id"]: f for f in cfg["feeds"]}
        cat = catalog or load(d / "feed-catalog.json")
        self.catalog_doc = cat
        self.catalog = {e["id"]: e for e in cat["entries"]}
        self.ambiguous_names = sorted(cat.get("ambiguous_names", {}))
        self._caveats = cat.get("caveats", {})
        self._cat_keys: dict[str, list[str]] = {}
        for e in cat["entries"]:
            k = source_key(e["url"], PATH_HOSTS)
            if k:
                self._cat_keys.setdefault(k.lower(), []).append(e["id"])
        self.techniques = {t["id"]: t for t in load(d / "techniques.json")}
        names: dict[str, dict] = {}
        for f in ("detections", "incidents", "campaigns", "controls", "tools", "vulnerabilities"):
            for r in load(d / f"{f}.json"):
                names[r["id"]] = r
        self.records = names
        self.rels = load(d / "relationships.json")
        self.src_by_url: dict[str, str] = {}
        for s in load(d / "sources.json"):
            if s.get("url"):
                self.src_by_url.setdefault(canonical_url(s["url"]), s["id"])
        self.queue_by_url: dict[str, list[dict]] = {}
        rq = load(d / "research-queue.json")
        for it in rq.get("items", []):
            if it.get("url"):
                self.queue_by_url.setdefault(canonical_url(it["url"]), []).append(it)
        self.registry = load(d / "ai-source-registry.json").get("sources", []) if (d / "ai-source-registry.json").exists() else []
        self.watch = offensive_watch.load_watch(root)
        self.dossier_by_slug = {w["slug"]: w for w in self.watch}
        self.watched_hosts = {host_of(f.get("url", "")) for f in cfg["feeds"] if f.get("enabled")} - {""}
        self.watched_hosts |= {host_of(f.get("homepage", "")) for f in cfg["feeds"]} - {""}
        self.known_hosts = ({host_of(e.get("url", "")) for e in cat["entries"]} | {host_of(r.get("url", "")) for r in self.registry}) - {""}
        self.source_hosts = {host_of(s.get("url", "")) for s in load(d / "sources.json")} - {""}
        self.vuln_by_id: dict[str, list[str]] = {}
        for v in load(d / "vulnerabilities.json"):
            for i in [v["id"], *v.get("identifiers", [])]:
                self.vuln_by_id.setdefault(i.upper(), []).append(v["id"])

    def caveat_text(self, code: str) -> str:
        return self._caveats.get(code, code)

    def catalog_matches(self, urls: list[str]) -> list[dict]:
        out, seen = [], set()
        for u in urls:
            k = source_key(u, PATH_HOSTS)
            for cid in self._cat_keys.get((k or "").lower(), []):
                if cid in seen:
                    continue
                seen.add(cid)
                e = self.catalog[cid]
                out.append({"id": cid, "status": e["status"], "role": e.get("role", ""), "category": e["category"], "caveats": e.get("caveats", [])})
        return out

    def known_for(self, url: str, ids: list[str]) -> dict:
        curl = canonical_url(url)
        known: dict = {"sources": [], "records": [], "queued": [], "rejected_in_queue": []}
        if curl in self.src_by_url:
            known["sources"].append(self.src_by_url[curl])
        for q in self.queue_by_url.get(curl, []):
            (known["rejected_in_queue"] if q.get("status") == "rejected" else known["queued"]).append(q["id"])
        for i in ids:
            for rid in self.vuln_by_id.get(i.upper(), []):
                if rid not in known["records"]:
                    known["records"].append(rid)
        return {k: v for k, v in known.items() if v}

    def records_by_identifier(self, ids: list[str]) -> list[dict]:
        out = []
        for i in ids:
            for rid in self.vuln_by_id.get(i.upper(), []):
                if rid not in [r["id"] for r in out]:
                    out.append({"id": rid, "name": self.records[rid].get("name", rid)})
        return out[:4]

    def related(self, tids: list[str], rels, prefixes, limit: int = 5) -> list[dict]:
        """Records linked to the techniques in relationships.json, most links first, then most recent."""
        rels = {rels} if isinstance(rels, str) else set(rels)
        prefixes = (prefixes,) if isinstance(prefixes, str) else tuple(prefixes)
        hits: dict[str, set[str]] = {}
        for r in self.rels:
            if r["relationship"] not in rels:
                continue
            if r["target"] in tids and r["source"].startswith(prefixes):
                hits.setdefault(r["source"], set()).add(r["target"])
            elif r["source"] in tids and r["target"].startswith(prefixes):
                hits.setdefault(r["target"], set()).add(r["source"])

        def when(rid: str) -> str:
            rec = self.records.get(rid, {})
            return str(rec.get("date") or rec.get("last_seen") or rec.get("first_seen") or "")

        ranked = sorted(hits.items(), key=lambda kv: (-len(kv[1]), -self.detection_level(kv[0]), _neg(when(kv[0])), kv[0]))
        return [{"id": rid, "name": self.records.get(rid, {}).get("name", rid), "links": sorted(links)} for rid, links in ranked[:limit]]

    def detection_level(self, rid: str) -> int:
        lv = str(self.records.get(rid, {}).get("maturity_level", "N0"))
        return int(lv[1:]) if lv[1:].isdigit() else 0

    def detection_maturity(self, rid: str) -> str:
        return str(self.records.get(rid, {}).get("maturity_level", "N0"))


def host_of(url: str) -> str:
    import urllib.parse  # noqa: PLC0415

    try:
        h = urllib.parse.urlsplit(url or "").netloc.lower().split("@")[-1].split(":")[0]
    except ValueError:
        return ""
    return h[4:] if h.startswith("www.") else h


# hosts that carry everyone's content and never become a "source" by themselves
COMMON_HOSTS = {"github.com", "raw.githubusercontent.com", "x.com", "twitter.com", "linkedin.com", "youtube.com", "youtu.be", "t.co", "reddit.com",
                "medium.com", "en.wikipedia.org", "news.ycombinator.com", "arxiv.org", "doi.org", "web.archive.org", "nvd.nist.gov", "cve.org",
                "cveawg.mitre.org", "attack.mitre.org", "atlas.mitre.org", "docs.google.com", "drive.google.com", "storage.googleapis.com", "lnkd.in"}


def offensive_agent_watch(radar_state: dict, ctx: Context) -> dict:
    """Leads that name a framework with a dossier: which dossiers they make stale, and which hosts publish or cite them.

    A dossier alert means a radar lead naming the framework is newer than the dossier's as_of: an analyst should
    read it and update the dossier. A source candidate is a host that wrote about a watched framework and that the
    radar does not read every day; the daily discovery job (scripts/source_discovery.py) looks for its feed."""
    alerts: dict[str, dict] = {}
    cands: dict[str, dict] = {}
    read = set(ctx.watched_hosts)  # hosts an RSS feed already brings in, even when the feed lives elsewhere (cloudblog → cloud.google.com)
    for it in radar_state.get("items", []):
        if any(ctx.radar_feeds.get(s.get("feed_id"), {}).get("kind") == "rss" for s in it.get("sources", [])):
            read.add(host_of(it.get("url", "")))
    for it in radar_state.get("items", []):
        text = " ".join([it.get("title", ""), it.get("summary", ""), " ".join(it.get("matched_terms", []))])
        slugs = sorted(set(offensive_watch.hits(text, ctx.watch)) | {m[6:] for m in it.get("matched_terms", []) if m.startswith("watch:")})
        slugs = [s for s in slugs if s in ctx.dossier_by_slug]
        if not slugs:
            continue
        pub = str(it.get("published", ""))[:10]
        lead = {"title": it.get("title", ""), "url": it.get("url", ""), "published": pub, "feeds": [s.get("feed_id") for s in it.get("sources", [])]}
        for s in slugs:
            w = ctx.dossier_by_slug[s]
            if pub and pub > w.get("as_of", ""):
                a = alerts.setdefault(s, {"slug": s, "name": w["name"], "dossier": w["file"], "dossier_as_of": w["as_of"],
                                          "malicious_use_evidence": w["malicious_use_evidence"], "leads": []})
                a["leads"].append(lead)
        for url in [it.get("url", "")] + list(it.get("links", []))[:20]:
            h = host_of(url)
            if not h or h in COMMON_HOSTS or h in read or h.replace(".", "").isdigit():
                continue
            c = cands.setdefault(h, {"host": h, "mentions": 0, "frameworks": [], "example": lead, "in_catalog": h in ctx.known_hosts,
                                     "in_sources": h in ctx.source_hosts})
            c["mentions"] += 1
            c["frameworks"] = sorted(set(c["frameworks"]) | set(slugs))
            if pub > c["example"]["published"]:
                c["example"] = lead
    for a in alerts.values():
        a["leads"].sort(key=lambda x: x["published"], reverse=True)
        a["leads"] = a["leads"][:5]
    return {"watched_frameworks": len(ctx.watch),
            "dossier_alerts": sorted(alerts.values(), key=lambda a: a["leads"][0]["published"], reverse=True),
            "source_candidates": sorted(cands.values(), key=lambda c: (-c["mentions"], c["host"]))[:40]}


def md_watch(state: dict) -> str:
    w = state.get("watch") or {}
    m = state.get("meta", {})
    out = ["# Vigia de agentes ofensivos", "",
           f"Gerado por `scripts/radar_pipeline.py` a partir do radar de {m.get('radar_generated_at', '')[:10]}. Os nomes vêm dos "
           f"{w.get('watched_frameworks', 0)} dossiês em `data/tool-dossiers/`; um nome só conta quando o texto também traz uma palavra de ataque. "
           "Método: [docs/RADAR-AGENTS.md](../../docs/RADAR-AGENTS.md).", "",
           "> Pistas, não fatos: cada linha pede leitura da fonte antes de mudar um dossiê.", "",
           "## Dossiês com pista mais nova que o dossiê", "", "| Framework | Dossiê de | Uso malicioso no dossiê | Pista mais nova |", "|---|---|---|---|"]
    for a in w.get("dossier_alerts", []):
        ld = a["leads"][0]
        out.append(f"| {a['name']} | {a['dossier_as_of']} | {a['malicious_use_evidence']} | {ld['published']}: [{ld['title'][:90].replace('|', '/')}]({ld['url']}) |")
    if not w.get("dossier_alerts"):
        out.append("| – | – | – | nenhuma |")
    out += ["", "## Fontes que escreveram sobre esses frameworks e o radar não lê", "",
            "A busca diária de fontes (`scripts/source_discovery.py`, 12h de Brasília) procura feed para estas e propõe as que tiverem.", "",
            "| Fonte | Menções | Frameworks | No catálogo | Em sources.json |", "|---|---|---|---|---|"]
    for c in w.get("source_candidates", []):
        out.append(f"| [{c['host']}]({c['example']['url']}) | {c['mentions']} | {', '.join(c['frameworks'][:4])} | "
                   f"{'sim' if c['in_catalog'] else 'não'} | {'sim' if c['in_sources'] else 'não'} |")
    return "\n".join(out) + "\n"


def _neg(s: str) -> str:
    """Sort key that puts later ISO dates first."""
    return "".join(chr(0x10FFFF - ord(c)) for c in s)


# ---------------------------------------------------------------------------- run

def empty_state() -> dict:
    return {"meta": {"generated_at": "", "radar_generated_at": "", "counts": {}}, "cases": []}


def run(radar_state: dict, ctx: Context, state: dict, *, now: dt.datetime, min_score: int = 45, limit: int = 40, reevaluate: bool = False) -> dict:
    previous = {c["case_id"]: c for c in state.get("cases", [])}
    cases = agent_collector.collect(radar_state, ctx, {} if reevaluate else previous, now_iso=iso(now), min_score=min_score, limit=limit)
    out = []
    for case in cases:
        if "evaluation" not in case:
            case["evaluation"] = agent_cti_evaluator.evaluate(case, ctx, now=now)
        if case["evaluation"]["verdict"] == "approved" and "explanation" not in case:
            case["explanation"] = agent_explainer.explain(case, case["evaluation"], ctx)
        if case["evaluation"]["verdict"] != "approved":
            case.pop("explanation", None)
        case["in_radar"] = True
        out.append(case)
    current = {c["case_id"] for c in out}
    for cid, old in previous.items():  # explained cases stay in the repository after the lead leaves the radar window
        if cid not in current and old.get("explanation"):
            out.append({**old, "in_radar": False})
    out.sort(key=lambda c: ({"approved": 0, "hold": 1, "rejected": 2}[c["evaluation"]["verdict"]], -int(c.get("radar_score", 0)), c["case_id"]))
    counts = {v: sum(1 for c in out if c["evaluation"]["verdict"] == v) for v in ("approved", "hold", "rejected")}
    counts["explained"] = sum(1 for c in out if c.get("explanation"))
    counts["in_radar"] = sum(1 for c in out if c.get("in_radar"))
    meta = {"title": "LLMInjection · Radar explicado", "generated_at": iso(now), "radar_generated_at": radar_state.get("meta", {}).get("generated_at", ""),
            "min_score": min_score, "limit": limit, "catalog_as_of": ctx.catalog_doc.get("as_of", ""), "counts": counts,
            "policy": ("Pistas do radar avaliadas e explicadas por três agentes determinísticos. Aprovado quer dizer apto a ser explicado e publicado "
                       "como pista contextualizada, não promovido a registro. A fonte primária não foi lida por humano.")}
    return {"meta": meta, "cases": out, "watch": offensive_agent_watch(radar_state, ctx)}


# ---------------------------------------------------------------------------- Markdown in the repository

def md_case(c: dict) -> str:
    ev, ex = c["evaluation"], c["explanation"]
    rows = [("Pista do radar", f"`{c['lead_id']}` · {c['radar_score']} pontos"), ("Publicado / coletado", f"{str(c.get('published', ''))[:10]} / {str(c.get('first_seen', ''))[:10]}"),
            ("Publicadores", ", ".join(c["publishers"])), ("Tipo", c["kind"]), ("Admiralty", ev["admiralty"]["code"]),
            ("Status de evidência", ev["evidence_status"]), ("Confiança automática", ev["confidence"]),
            ("Técnicas (automático)", ", ".join(t["id"] for t in ex["techniques"]) or "–"), ("Ainda no radar", "sim" if c.get("in_radar") else "não")]
    out = [f"# {c['title']}", "",
           "> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte "
           "primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).", "",
           f"Fonte: <{c['url']}>", "", "| Campo | Valor |", "|---|---|"]
    out += [f"| {k} | {str(v).replace('|', '/')} |" for k, v in rows]
    out += ["", "## Grafo", "", "```mermaid", agent_explainer.mermaid(ex["graph"]), "```", ""]
    for s in ex["sections"]:
        out += [f"## {s['title']}", ""] + [f"- {b}" for b in s["body"]] + [""]
    out += ["## Checagens do avaliador", "", "| ID | Checagem | Resultado | Detalhe |", "|---|---|---|---|"]
    out += [f"| {k['id']} | {k['label']} | {k['result']} | {k['detail'].replace('|', '/')} |" for k in ev["checks"]]
    out += ["", "## Fontes do radar", ""] + [f"- {s['name']} ({s['publisher']}, grau {s['grade']}, {s['proximity']}): <{s['url']}>" for s in c["sources"]]
    if c.get("cited_links"):
        out += ["", "Links citados no resumo (candidatos a fonte primária):", ""] + [f"- <{u}>" for u in c["cited_links"]]
    return "\n".join(out) + "\n"


def md_index(state: dict) -> str:
    m = state["meta"]
    cases = state["cases"]
    n = m.get("counts", {})
    out = ["# Radar explicado", "",
           f"Gerado por `scripts/radar_pipeline.py` em {m.get('generated_at', '')[:16].replace('T', ' ')} UTC, a partir do radar de "
           f"{m.get('radar_generated_at', '')[:10]}. Pistas com {m.get('min_score', 45)}+ pontos passam pelo coletor, pelo avaliador de CTI e, "
           "se aprovadas, pelo explicador. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).", "",
           f"**{n.get('approved', 0)} aprovadas e explicadas · {n.get('hold', 0)} aguardam analista · {n.get('rejected', 0)} rejeitadas.**", "",
           "> Aprovado quer dizer apto a ser explicado e publicado como pista contextualizada. Nada aqui é registro validado.", "",
           "## Explicadas", "", "| Pista | Técnicas | Admiralty | Publicadores |", "|---|---|---|---|"]
    for c in cases:
        if c.get("explanation"):
            t = ", ".join(x["id"] for x in c["explanation"]["techniques"]) or "–"
            title = c["title"][:110].replace("|", "/")
            out.append(f"| [{title}]({c['case_id']}.md) | {t} | {c['evaluation']['admiralty']['code']} | {', '.join(c['publishers'])} |")
    out += ["", "## Aguardam analista", "", "| Pista | Motivo |", "|---|---|"]
    for c in cases:
        if c["evaluation"]["verdict"] == "hold":
            out.append(f"| [{c['title'][:110].replace('|', '/')}]({c['url']}) | {'; '.join(c['evaluation']['reasons'])} |")
    out += ["", "## Rejeitadas", "", "| Pista | Motivo |", "|---|---|"]
    for c in cases:
        if c["evaluation"]["verdict"] == "rejected":
            out.append(f"| [{c['title'][:110].replace('|', '/')}]({c['url']}) | {'; '.join(c['evaluation']['reasons'])} |")
    return "\n".join(out) + "\n"


def md_catalog(cat: dict) -> str:
    from collections import Counter  # noqa: PLC0415

    entries = cat["entries"]
    st = Counter(e["status"] for e in entries)
    out = [f"# {cat['title']}", "", cat["policy"], "",
           "Dados: [data/feed-catalog.json](../data/feed-catalog.json). Gerado por `scripts/radar_pipeline.py --render`; edite o JSON, não esta página.", "",
           f"**{len(entries)} entradas** em {cat['as_of']}: " + ", ".join(f"{st[k]} {k}" for k in sorted(st, key=lambda k: -st[k])) + ".", "",
           "| Status | Significado |", "|---|---|"]
    out += [f"| `{k}` | {v} |" for k, v in cat["statuses"].items()]
    out += ["", "## Documentos de origem", ""] + [f"- `{k}`: {v}" for k, v in cat["documents"].items()]
    fixes = [e for e in entries if e.get("correction")]
    out += ["", "## Correções em relação às planilhas e dossiês", "",
            "Entradas cujo endereço ou dado, como veio nos documentos, não se confirmou.", "",
            "| Entrada | Como veio | O que vale | Status |", "|---|---|---|---|"]
    for e in fixes:
        listed = "; ".join(f"{x['doc']}: `{x['url']}`" for x in e.get("listed_as", [])[:2])
        out.append(f"| {e['name']} | {listed} | {e['correction'].replace('|', '/')} | `{e['status']}` |")
    out += ["", "## Nomes ambíguos", ""] + [f"- **{k}**: {v}" for k, v in cat["ambiguous_names"].items()]
    for key, label in cat["categories"].items():
        rows = [e for e in entries if e["category"] == key]
        if not rows:
            continue
        out += ["", f"## {label}", "", "| Fonte | Status | Conferido | Feed | Ressalvas |", "|---|---|---|---|---|"]
        for e in rows:
            v = e["verification"]
            gh = e.get("github") or {}
            extra = f", {gh['stars']}★, push {gh['pushed_at']}" if gh else ""
            feed = e.get("feed", {})
            fs = f"{feed.get('status')}" + (f" (`{feed['radar_feed_id']}`)" if feed.get("radar_feed_id") else "") if feed else "–"
            cav = "; ".join(e.get("caveats", [])) or "–"
            out.append(f"| [{e['name']}]({e['url']}) | `{e['status']}` | {v['date']} · {v['method']}{extra} | {fs} | {cav} |")
    out += ["", "## Ressalvas", "", "| Código | Texto |", "|---|---|"] + [f"| `{k}` | {v} |" for k, v in cat["caveats"].items()]
    return "\n".join(out) + "\n"


def renders(state: dict, cat: dict) -> dict[Path, str]:
    files = {EXPLAINED_DIR / "README.md": md_index(state), CATALOG_DOC: md_catalog(cat), WATCH_DOC: md_watch(state)}
    for c in state["cases"]:
        if c.get("explanation"):
            files[EXPLAINED_DIR / f"{c['case_id']}.md"] = md_case(c)
    return files


def write_renders(state: dict, cat: dict) -> list[Path]:
    files = renders(state, cat)
    EXPLAINED_DIR.mkdir(parents=True, exist_ok=True)
    keep = {p.name for p in files if p.parent == EXPLAINED_DIR}
    for old in EXPLAINED_DIR.glob("RDX-*.md"):
        if old.name not in keep:
            old.unlink()
    for p, text in files.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return list(files)


# ---------------------------------------------------------------------------- site

def public_json(state: dict) -> dict:
    keep = ("case_id", "lead_id", "title", "url", "published", "first_seen", "radar_score", "kind", "publishers", "identifiers", "tags", "in_radar")
    rows = []
    for c in state["cases"]:
        r = {k: c.get(k) for k in keep}
        ev = c["evaluation"]
        r["evaluation"] = {k: ev[k] for k in ("verdict", "reasons", "evidence_status", "confidence", "admiralty", "checks")}
        if c.get("explanation"):
            ex = c["explanation"]
            r["explanation"] = {k: ex[k] for k in ("techniques", "sections", "graph", "tools", "detection_gaps")}
        rows.append(r)
    return {"meta": state["meta"], "cases": rows, "watch": state.get("watch", {})}


def html_body(state: dict, esc) -> str:
    m = state.get("meta", {})
    cases = state.get("cases", [])
    n = m.get("counts", {})
    out = ["<h1>Radar explicado</h1>"]
    if not cases:
        out.append('<p class="note">O pipeline de agentes ainda não rodou neste build.</p>')
        return "\n".join(out)
    out.append(f'<p class="note">{esc(m.get("policy", ""))}</p>')
    out.append(f'<p class="mut">Rodada {esc(m.get("generated_at", "")[:16].replace("T", " "))} UTC sobre o radar de {esc(m.get("radar_generated_at", "")[:10])}. '
               f'{n.get("approved", 0)} aprovadas e explicadas, {n.get("hold", 0)} aguardam analista, {n.get("rejected", 0)} rejeitadas. '
               f'Como funciona: <a href="{REPO}docs/RADAR-AGENTS.md">RADAR-AGENTS.md</a> · fontes de consulta: <a href="feed-catalog.html">catálogo</a> · '
               f'pistas brutas: <a href="radar.html">radar</a> · dados: <a href="../radar-pipeline.json">radar-pipeline.json</a>.</p>')
    for c in cases:
        if not c.get("explanation"):
            continue
        ev, ex = c["evaluation"], c["explanation"]
        techs = ", ".join(f"{t['id']} {t['name']}" for t in ex["techniques"]) or "–"
        out.append(f'<h2 id="{esc(c["case_id"])}"><a href="{esc(c["url"])}" rel="noopener noreferrer">{esc(c["title"])}</a></h2>')
        out.append(f'<p class="mut">{esc(", ".join(c["publishers"]))} · publicado {esc(str(c.get("published", ""))[:10])} · Admiralty '
                   f'<code>{esc(ev["admiralty"]["code"])}</code> · {esc(ev["evidence_status"])} · confiança {esc(ev["confidence"])} · {esc(techs)}</p>')
        out.append(f'<div class="wrap">{agent_explainer.svg(ex["graph"])}</div>')
        for s in ex["sections"]:
            out.append(f"<h3>{esc(s['title'])}</h3><ul>" + "".join(f"<li>{esc(b)}</li>" for b in s["body"]) + "</ul>")
        out.append(f'<p class="mut"><a href="{REPO}reports/radar/explained/{esc(c["case_id"])}.md">Versão no repositório</a></p>')
    hold = [c for c in cases if c["evaluation"]["verdict"] == "hold"]
    if hold:
        out.append("<h2>Aguardam analista</h2><div class=\"wrap\"><table><tr><th>Pista</th><th>Motivo</th></tr>" + "".join(
            f'<tr><td><a href="{esc(c["url"])}" rel="noopener noreferrer nofollow">{esc(c["title"])}</a></td><td>{esc("; ".join(c["evaluation"]["reasons"]))}</td></tr>'
            for c in hold) + "</table></div>")
    return "\n".join(out)


def catalog_html(cat: dict, esc) -> str:
    out = [f"<h1>{esc(cat['title'])}</h1>", f'<p class="note">{esc(cat["policy"])}</p>',
           f'<p class="mut">{len(cat["entries"])} entradas em {esc(cat["as_of"])}. Dados: <a href="{REPO}data/feed-catalog.json">feed-catalog.json</a>.</p>']
    for key, label in cat["categories"].items():
        rows = [e for e in cat["entries"] if e["category"] == key]
        if not rows:
            continue
        out.append(f"<h2>{esc(label)}</h2><div class=\"wrap\"><table><tr><th>Fonte</th><th>Status</th><th>Conferido</th><th>Nota</th></tr>")
        for e in rows:
            note = e.get("correction") or e["verification"].get("note") or "; ".join(cat["caveats"].get(c, c) for c in e.get("caveats", [])[:2])
            link = f'<a href="{esc(e["url"])}" rel="noopener noreferrer nofollow">{esc(e["name"])}</a>' if e["status"] not in {"not-found"} else esc(e["name"])
            out.append(f"<tr><td>{link}</td><td><code>{esc(e['status'])}</code></td><td>{esc(e['verification']['date'])} · {esc(e['verification']['method'])}</td><td>{esc(note)}</td></tr>")
        out.append("</table></div>")
    reg_path = ROOT / "data" / "ai-source-registry.json"
    reg = load(reg_path).get("sources", []) if reg_path.exists() else []
    cat_hosts = {host_of(e["url"]) for e in cat["entries"]}
    extra = [r for r in reg if host_of(r.get("url", "")) not in cat_hosts]
    if extra:
        out.append(f"<h2>Também no registro de fontes de IA ({len(extra)})</h2>"
                   f'<p class="mut">Fontes de <a href="{REPO}data/ai-source-registry.json">ai-source-registry.json</a> que não estão nas planilhas. '
                   "O registro é a fonte de verdade delas; esta lista só as junta à consulta.</p>")
        out.append('<div class="wrap"><table><tr><th>Fonte</th><th>Categoria</th><th>Grau</th><th>Coleta</th><th>Nota</th></tr>')
        for r in extra:
            mode = r.get("adapter", "") + (" (ligada)" if r.get("enabled") else "")
            out.append(f'<tr><td><a href="{esc(r["url"])}" rel="noopener noreferrer nofollow">{esc(r["name"])}</a></td><td>{esc(r.get("category", ""))}</td>'
                       f'<td>{esc(r.get("source_grade", ""))}</td><td>{esc(mode)}</td><td>{esc(str(r.get("notes", ""))[:220])}</td></tr>')
        out.append("</table></div>")
    return "\n".join(out)


def publish(out: Path, state: dict) -> Path:
    out.mkdir(parents=True, exist_ok=True)
    p = out / "radar-pipeline.json"
    p.write_text(json.dumps(public_json(state), ensure_ascii=False), encoding="utf-8")
    return p


# ---------------------------------------------------------------------------- checks

def validate_catalog(cat: dict, ctx: Context | None = None) -> list[str]:
    errs = []
    ids = [e["id"] for e in cat["entries"]]
    if len(ids) != len(set(ids)):
        errs.append("duplicate catalog ids")
    for e in cat["entries"]:
        where = e.get("id", "?")
        for k in ("id", "name", "kind", "url", "status", "category", "role", "verification", "listed_as"):
            if k not in e:
                errs.append(f"{where}: missing {k}")
        if e.get("status") not in CATALOG_STATUSES:
            errs.append(f"{where}: bad status {e.get('status')}")
        if e.get("kind") not in CATALOG_KINDS:
            errs.append(f"{where}: bad kind {e.get('kind')}")
        if e.get("category") not in cat["categories"]:
            errs.append(f"{where}: unknown category {e.get('category')}")
        if not str(e.get("url", "")).startswith("https://"):
            errs.append(f"{where}: url must be https")
        v = e.get("verification", {})
        if v.get("method") not in CATALOG_METHODS or not v.get("date") or not v.get("result"):
            errs.append(f"{where}: verification needs method, date and result")
        if e.get("status") in {"verified", "corrected"} and v.get("method") == "none":
            errs.append(f"{where}: {e['status']} without a verification method")
        if e.get("status") == "corrected" and not e.get("correction"):
            errs.append(f"{where}: corrected without a correction note")
        for c in e.get("caveats", []):
            if c not in cat["caveats"]:
                errs.append(f"{where}: unknown caveat {c}")
        if e.get("ambiguous_name") and e["ambiguous_name"] not in cat["ambiguous_names"]:
            errs.append(f"{where}: ambiguous_name not declared")
        ui = e.get("use_instead")
        if ui and ui not in ids and not (ctx and ui in ctx.records):
            errs.append(f"{where}: use_instead {ui} does not resolve")
        for x in e.get("listed_as", []):
            if x.get("doc") not in cat["documents"]:
                errs.append(f"{where}: listed_as doc {x.get('doc')} unknown")
        f = e.get("feed") or {}
        if f.get("radar_feed_id") and ctx and f["radar_feed_id"] not in ctx.radar_feeds:
            errs.append(f"{where}: radar feed {f['radar_feed_id']} unknown")
        sid = e.get("source_id")
        if sid and ctx and sid not in set(ctx.src_by_url.values()):
            errs.append(f"{where}: source_id {sid} not in data/sources.json")
    for tag, cids in agent_explainer.TAG_CATALOG.items():
        for cid in cids:
            if cid not in ids:
                errs.append(f"explainer TAG_CATALOG[{tag}] names unknown catalog id {cid}")
    return errs


def validate_state(state: dict) -> list[str]:
    errs = []
    for c in state.get("cases", []):
        ev = c.get("evaluation") or {}
        if ev.get("verdict") not in {"approved", "hold", "rejected"}:
            errs.append(f"{c.get('case_id')}: bad verdict")
        if c.get("explanation") and ev.get("verdict") != "approved":
            errs.append(f"{c['case_id']}: explanation without approval")
        if ev.get("confidence") == "high":
            errs.append(f"{c['case_id']}: automatic confidence cannot be high")
        if ev.get("verdict") in {"hold", "rejected"} and not ev.get("reasons"):
            errs.append(f"{c['case_id']}: {ev['verdict']} without reasons")
        for t in (c.get("explanation") or {}).get("techniques", []):
            if t.get("relation") != "related (automatic)":
                errs.append(f"{c['case_id']}: technique relation must stay automatic")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--radar", type=Path, default=ROOT / "data" / "radar.json")
    ap.add_argument("--state", type=Path, default=DEFAULT_STATE)
    ap.add_argument("--min-score", type=int, default=45)
    ap.add_argument("--limit", type=int, default=40)
    ap.add_argument("--now", help="ISO time for reproducible runs (tests, demos)")
    ap.add_argument("--reevaluate", action="store_true", help="evaluate every case again, even when its radar entry did not change")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--render", action="store_true", help="only regenerate the Markdown from the stored state")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--publish", type=Path, help="write radar-pipeline.json into a site folder")
    a = ap.parse_args()
    cat = load(CATALOG)
    state = load(a.state) if a.state.exists() else empty_state()
    if a.check:
        ctx = Context(catalog=cat)
        errs = validate_catalog(cat, ctx) + validate_state(state)
        for p, text in renders(state, cat).items():
            if not p.exists() or p.read_text(encoding="utf-8") != text:
                errs.append(f"{p.relative_to(ROOT)} is stale; run python scripts/radar_pipeline.py --render")
        stale = {p.name for p in EXPLAINED_DIR.glob("RDX-*.md")} - {f"{c['case_id']}.md" for c in state.get("cases", []) if c.get("explanation")}
        errs += [f"reports/radar/explained/{s} has no explained case" for s in sorted(stale)]
        for e in errs:
            print("radar_pipeline:", e, file=sys.stderr)
        print(f"radar pipeline: {len(cat['entries'])} catalog entries, {len(state.get('cases', []))} cases, {len(errs)} problems")
        return 1 if errs else 0
    if a.publish:
        print("published", publish(a.publish, state))
        return 0
    if a.render:
        print(f"rendered {len(write_renders(state, cat))} files")
        return 0
    now = dt.datetime.fromisoformat(a.now.replace("Z", "+00:00")) if a.now else dt.datetime.now(dt.UTC)
    ctx = Context(catalog=cat)
    errs = validate_catalog(cat, ctx)
    if errs:
        print("\n".join(errs), file=sys.stderr)
        return 1
    new = run(load(a.radar), ctx, state, now=now, min_score=a.min_score, limit=a.limit, reevaluate=a.reevaluate)
    print(json.dumps(new["meta"]["counts"]))
    if a.dry_run:
        return 0
    a.state.write_text(json.dumps(new, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if a.state == DEFAULT_STATE:
        write_renders(new, cat)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
