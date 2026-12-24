#!/usr/bin/env python3
"""Build the agentic offensive framework quadrant: breadth of public reporting against confirmed public hosts.

Both axes come from this repository's own records, so the quadrant cannot drift from them:

* reporting domains: the distinct web domains of every source tied to the framework (its tools.json entry, its
  dossier and the relationships that name it). Code hosting, package registries, social networks and the
  exposure tracker itself are left out, because they publish the tool rather than report on it;
* confirmed public hosts: the confirmed count of the framework's agent in data/exposure/offensive-agency.json
  (offensive.agency on ONYPHE data). Derivatives that the tracker follows only as a cluster (AntiFox, Pojun,
  ScopeWeaver, FORANG) take the cluster count and are flagged: those hosts are a subset of ARTEX's.

The universe is every offensive framework the exposure tracker covers; the quadrant keeps the 20 with the widest
reporting. Both axes use ranks, ties share a position, and the medians of the 20 split the quadrants (ties at the
median go to the upper or right half). data/aof-quadrant-validation.json holds two outside views, an independent
chart dated 2026-12-22 and a count over the OpenAttacks catalog, used only to measure agreement (Spearman's rho).

Writes docs/pt-BR/QUADRANTE-AOF.md, docs/AOF-QUADRANT.md, assets/aof-quadrant.svg and site/aof-quadrant.json.
--check fails when any of them is stale.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DOC_PT = ROOT / "docs" / "pt-BR" / "QUADRANTE-AOF.md"
DOC_EN = ROOT / "docs" / "AOF-QUADRANT.md"
SVG = ROOT / "assets" / "aof-quadrant.svg"
SITE = ROOT / "site" / "aof-quadrant.json"
TOP = 20
KINDS = {"agentic-offensive-framework", "offensive-mcp-harness", "ai-c2-platform"}
NOT_REPORTING = ("github.com", "githubusercontent.com", "gitee.com", "gitlab.com", "codeberg.org", "pypi.org",
                 "npmjs.com", "docker.com", "ghcr.io", "huggingface.co", "offensive.agency", "linkedin.com",
                 "x.com", "twitter.com", "t.me", "youtube.com", "reddit.com")
SUBDOMAIN = re.compile(r"^(www|blog|blogs|research|labs|cloud|securitylabs|security|news|unit42|go)\.")
QUAD = {
    "both": {"pt": "Muito reportados e muito expostos", "en": "Widely reported, widely exposed"},
    "exposed": {"pt": "Expostos além do que se reporta", "en": "Exposed beyond their reporting"},
    "reported": {"pt": "Reportados, pouco expostos", "en": "Reported, little exposed"},
    "neither": {"pt": "Pouco reportados e pouco expostos", "en": "Little of either"},
}


def _load(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def domain(url: str) -> str:
    h = urlparse(url).netloc.lower().split(":")[0]
    if h.count(".") > 1:
        h = SUBDOMAIN.sub("", h)
    parts = h.split(".")
    if len(parts) > 2:
        h = ".".join(parts[-3:]) if parts[-2] in ("co", "com", "gov", "ac", "org", "net") else ".".join(parts[-2:])
    return h


def reporting(url: str) -> bool:
    d = domain(url)
    return bool(d) and not any(d == x or d.endswith("." + x) for x in NOT_REPORTING)


def spearman(a: list[float], b: list[float]) -> float | None:
    if len(a) < 3:
        return None

    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(v):
            j = i
            while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2 + 1
            i = j + 1
        return r

    ra, rb = ranks(a), ranks(b)
    ma, mb = statistics.mean(ra), statistics.mean(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb, strict=True))
    den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5
    return round(num / den, 2) if den else None


def collect() -> dict:
    tools = {t["id"]: t for t in _load("tools.json")}
    raw = _load("sources.json")
    srcs = {s["id"]: s for s in (raw["sources"] if isinstance(raw, dict) else raw)}
    rels = _load("relationships.json")
    rels = rels["relationships"] if isinstance(rels, dict) else rels
    exp = _load("exposure/offensive-agency.json")
    val = _load("aof-quadrant-validation.json")

    ids = defaultdict(set)
    for tid, t in tools.items():
        ids[tid] |= set(t.get("source_ids", []))
        if t.get("dossier_slug"):
            p = ROOT / "data" / "tool-dossiers" / f"{t['dossier_slug']}.json"
            if p.exists():
                ids[tid] |= set(json.loads(p.read_text(encoding="utf-8"))["source_ids"])
    for r in rels:
        for end in (r["source"], r["target"]):
            if end in tools:
                ids[end] |= set(r.get("evidence_sources", []))

    agents = {a["tool_id"]: a for a in exp["agents"] if a.get("tool_id")}
    by_slug = {}
    for t in tools.values():
        for s in {t.get("exposure_slug"), t.get("dossier_slug")} - {None}:
            by_slug[s] = t["id"]
    clusters = {}
    for c in exp["clusters"]:
        tid = by_slug.get(c["slug"])
        if tid and tid not in agents:
            clusters[tid] = c

    rows = []
    for tid, t in tools.items():
        if t["kind"] not in KINDS or (tid not in agents and tid not in clusters):
            continue
        doms = sorted({domain(srcs[s]["url"]) for s in ids[tid] if s in srcs and srcs[s].get("url") and reporting(srcs[s]["url"])})
        if tid in agents:
            hosts, basis, subset = agents[tid]["confirmed"], "confirmed", None
        else:
            c = clusters[tid]
            hosts, basis = c["hosts"], "cluster"
            subset = c["tool_id"] if c.get("tool_id") and c["tool_id"] != tid else None
            subset = subset or ("TOOL-ARTEX" if tid in ("TOOL-ANTIFOX",) else None)
        first = t.get("first_seen")
        if not first and t.get("dossier_slug"):
            p = ROOT / "data" / "tool-dossiers" / f"{t['dossier_slug']}.json"
            if p.exists():
                first = json.loads(p.read_text(encoding="utf-8"))["identity"].get("first_seen")
        first = first if isinstance(first, str) else None
        rows.append({"tool_id": tid, "name": t["name"], "slug": t.get("dossier_slug"), "first_seen": first,
                     "domains": len(doms), "domain_list": doms, "hosts": hosts, "host_basis": basis, "subset_of": subset})
    universe = len(rows)
    rows.sort(key=lambda r: (-r["domains"], -r["hosts"], r["name"].lower()))
    rows = rows[:TOP]

    def dense(key):
        vals = sorted({r[key] for r in rows})
        return {v: i for i, v in enumerate(vals)}, len(vals)

    dx, nx = dense("domains")
    dy, ny = dense("hosts")
    mx = statistics.median(r["domains"] for r in rows)
    my = statistics.median(r["hosts"] for r in rows)
    for i, r in enumerate(rows, 1):
        r["rank"] = i
        r["x"] = round(dx[r["domains"]] / max(1, nx - 1), 4)
        r["y"] = round(dy[r["hosts"]] / max(1, ny - 1), 4)
        right, up = r["domains"] >= mx, r["hosts"] >= my
        r["quadrant"] = "both" if right and up else "exposed" if up else "reported" if right else "neither"

    ext = {x["tool_id"]: x for x in val["external_chart"]["rows"]}
    oa = {x["tool_id"]: x for x in val["openattacks"]["rows"]}
    for r in rows:
        e, o = ext.get(r["tool_id"]), oa.get(r["tool_id"])
        r["ext_domains"], r["ext_hosts"] = (e["domains"], e["hosts"]) if e else (None, None)
        r["oa_entries"], r["oa_domains"] = (o["entries"], o["domains"]) if o else (None, None)
    common = [r for r in rows if r["ext_domains"] is not None]
    oac = [r for r in rows if r["oa_domains"] is not None]
    ours = {r["tool_id"] for r in rows}
    agreement = {
        "external_overlap": len(common),
        "external_only": [x["name"] for x in val["external_chart"]["rows"] if x["tool_id"] not in ours],
        "ours_only": [r["name"] for r in rows if r["ext_domains"] is None],
        "rho_domains_external": spearman([r["domains"] for r in common], [r["ext_domains"] for r in common]),
        "rho_hosts_external": spearman([r["hosts"] for r in common], [r["ext_hosts"] for r in common]),
        "rho_domains_openattacks": spearman([r["domains"] for r in oac], [r["oa_domains"] for r in oac]),
        "openattacks_overlap": len(oac),
    }
    return {
        "meta": {"top": TOP, "universe": universe, "median_domains": mx, "median_hosts": my,
                 "hosts_snapshot": exp["meta"].get("fetched_at", "")[:10], "hosts_source": exp["meta"]["source_id"],
                 "external_label": val["external_chart"]["label"], "external_admiralty": val["external_chart"]["admiralty"],
                 "openattacks_commit": val["openattacks"]["commit"][:12], "openattacks_source": val["openattacks"]["source_id"]},
        "quadrants": QUAD, "agreement": agreement, "rows": rows,
    }


def _esc(s: str) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def svg(data: dict, lang: str) -> str:
    W, H, L, R, T, B = 960, 600, 70, 20, 40, 60
    pw, ph = W - L - R, H - T - B
    lab = {"pt": ("Domínios que reportam (posto)", "Hosts públicos confirmados (posto)",
                  "Quadrante dos frameworks ofensivos agênticos", "* hosts do cluster, subconjunto do ARTEX"),
           "en": ("Reporting domains (rank)", "Confirmed public hosts (rank)",
                  "Agentic offensive framework quadrant", "* cluster hosts, a subset of ARTEX's")}[lang]
    rows = data["rows"]
    mx = [r["x"] for r in rows if r["domains"] >= data["meta"]["median_domains"]]
    my = [r["y"] for r in rows if r["hosts"] >= data["meta"]["median_hosts"]]
    vx = L + pw * (min(mx) - 0.5 / max(2, len({r["x"] for r in rows})))
    vy = T + ph * (1 - min(my) + 0.5 / max(2, len({r["y"] for r in rows})))
    vx, vy = round(min(max(vx, L + 40), L + pw - 40)), round(min(max(vy, T + 40), T + ph - 40))
    fill = {"both": "#e3f2ec", "exposed": "#e8eef8", "reported": "#efe9f8", "neither": "#f1f2f4"}
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="aofq-t" font-family="system-ui,sans-serif">',
           f'<title id="aofq-t">{_esc(lab[2])}</title>',
           f'<rect x="{L}" y="{T}" width="{vx - L}" height="{vy - T}" fill="{fill["exposed"]}"/>',
           f'<rect x="{vx}" y="{T}" width="{L + pw - vx}" height="{vy - T}" fill="{fill["both"]}"/>',
           f'<rect x="{L}" y="{vy}" width="{vx - L}" height="{T + ph - vy}" fill="{fill["neither"]}"/>',
           f'<rect x="{vx}" y="{vy}" width="{L + pw - vx}" height="{T + ph - vy}" fill="{fill["reported"]}"/>',
           f'<line x1="{vx}" x2="{vx}" y1="{T}" y2="{T + ph}" stroke="#8a94a6"/><line x1="{L}" x2="{L + pw}" y1="{vy}" y2="{vy}" stroke="#8a94a6"/>']
    q = data["quadrants"]
    for key, x, y, anchor in (("exposed", L + 10, T + 20, "start"), ("both", L + pw - 10, T + 20, "end"),
                              ("neither", L + 10, T + ph - 10, "start"), ("reported", L + pw - 10, T + ph - 10, "end")):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="13" font-weight="700" fill="#44506a">{_esc(q[key][lang].upper())}</text>')
    seen = defaultdict(int)
    color = {"both": "#13795b", "exposed": "#2457a6", "reported": "#6b3fb0", "neither": "#5b6577"}
    pos = []
    for r in rows:
        cx = L + 30 + (pw - 60) * r["x"]
        cy = T + 34 + (ph - 68) * (1 - r["y"])
        k = (round(cx), round(cy))
        cy += 22 * seen[k]
        seen[k] += 1
        pos.append((r, cx, cy))
    for r, cx, cy in pos:
        right = cx > L + pw * 0.72
        crowded = any(0 < ox - cx < 120 and abs(oy - cy) < 12 for _, ox, oy in pos)
        dy = 18 if crowded and not right else 0
        name = r["name"] + ("*" if r["host_basis"] == "cluster" else "")
        out.append(f'<g><title>{_esc(r["name"])}: {r["domains"]} / {r["hosts"]}</title>'
                   f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="10" fill="{color[r["quadrant"]]}"/>'
                   f'<text x="{cx:.1f}" y="{cy + 4:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">{r["rank"]}</text>'
                   f'<text x="{cx + (-14 if right else (0 if dy else 14)):.1f}" y="{cy + 4 + dy:.1f}" text-anchor="{"end" if right else ("middle" if dy else "start")}" font-size="12" fill="#1d2433">{_esc(name)}</text></g>')
    out.append(f'<text x="{L + pw / 2}" y="{H - 22}" text-anchor="middle" font-size="13" fill="#1d2433">{_esc(lab[0])} →</text>')
    out.append(f'<text transform="translate(22 {T + ph / 2}) rotate(-90)" text-anchor="middle" font-size="13" fill="#1d2433">{_esc(lab[1])} →</text>')
    out.append(f'<text x="{L + pw}" y="{H - 6}" text-anchor="end" font-size="11" fill="#5b6577">{_esc(lab[3])}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def _fmt(v, lang: str = "pt") -> str:
    if v is None:
        return "–"
    if isinstance(v, float) and not v.is_integer():
        return f"{v:.1f}".replace(".", "," if lang == "pt" else ".")
    return f"{int(v):,}".replace(",", "." if lang == "pt" else ",")


def markdown(data: dict, lang: str) -> str:
    m, a, rows = data["meta"], data["agreement"], data["rows"]
    pt = lang == "pt"

    def rho(v):
        return "–" if v is None else f"{v:+.2f}".replace(".", "," if pt else ".")

    L = []
    if pt:
        L += ["# Quadrante dos frameworks ofensivos agênticos", "",
              "> Gerado por `scripts/build_aof_quadrant.py` a partir de `data/tools.json`, `data/tool-dossiers/`, `data/relationships.json`, `data/sources.json` e `data/exposure/offensive-agency.json`. Não edite à mão.", "",
              f"Os {m['top']} frameworks com reporte público mais amplo, entre os {m['universe']} que o rastreador de exposição acompanha. "
              "O eixo horizontal conta os domínios distintos das fontes ligadas a cada framework no repositório (repositórios de código, registros de pacotes, redes sociais e o próprio rastreador ficam de fora). "
              f"O vertical usa os hosts públicos confirmados do offensive.agency sobre dados ONYPHE (`{m['hosts_source']}`, recorte de {m['hosts_snapshot']}). "
              f"Os dois eixos usam postos; empates dividem a posição. As medianas são {_fmt(m['median_domains'])} domínios e {_fmt(m['median_hosts'])} hosts, e empates na mediana vão para a metade de cima ou da direita.", "",
              "![Quadrante](../../assets/aof-quadrant.svg)", "",
              "**Leitura.** O quadrante mede visibilidade pública, não ameaça nem participação de mercado. Host exposto não diz quem opera nem por quê, e um framework pouco reportado pode estar subnotificado. "
              "Os derivados marcados com * (AntiFox, Pojun, ScopeWeaver, FORANG) usam a contagem do cluster do rastreador, que é um subconjunto dos hosts do ARTEX: não some as linhas.", "",
              "| # | Framework | Primeiro registro | Domínios | Hosts | Quadrante | OpenAttacks (entradas / domínios) | Gráfico externo (domínios / hosts) |",
              "|---:|---|---|---:|---:|---|---|---|"]
    else:
        L += ["# Agentic offensive framework quadrant", "",
              "> Generated by `scripts/build_aof_quadrant.py` from `data/tools.json`, `data/tool-dossiers/`, `data/relationships.json`, `data/sources.json` and `data/exposure/offensive-agency.json`. Do not edit by hand.", "",
              f"The {m['top']} frameworks with the widest public reporting among the {m['universe']} the exposure tracker follows. "
              "The horizontal axis counts the distinct domains of the sources tied to each framework in this repository (code hosting, package registries, social networks and the tracker itself are left out). "
              f"The vertical axis uses confirmed public hosts from offensive.agency on ONYPHE data (`{m['hosts_source']}`, {m['hosts_snapshot']} snapshot). "
              f"Both axes use ranks and ties share a position. The medians are {_fmt(m['median_domains'], 'en')} domains and {_fmt(m['median_hosts'], 'en')} hosts; ties at the median go to the upper or right half.", "",
              "![Quadrant](../assets/aof-quadrant.svg)", "",
              "**Reading it.** The quadrant measures public visibility, not threat or market share. An exposed host says nothing about who runs it or why, and a little-reported framework may be under-reported. "
              "Derivatives marked * (AntiFox, Pojun, ScopeWeaver, FORANG) take the tracker's cluster count, a subset of ARTEX's hosts: do not add the rows.", "",
              "| # | Framework | First seen | Domains | Hosts | Quadrant | OpenAttacks (entries / domains) | External chart (domains / hosts) |",
              "|---:|---|---|---:|---:|---|---|---|"]
    for r in rows:
        link = f"[{r['name']}]({'../../' if pt else '../'}data/tool-dossiers/{r['slug']}.json)" if r["slug"] else r["name"]
        h = _fmt(r["hosts"], lang) + ("*" if r["host_basis"] == "cluster" else "")
        oa = "–" if r["oa_entries"] is None else f"{r['oa_entries']} / {r['oa_domains']}"
        ex = "–" if r["ext_domains"] is None else f"{r['ext_domains']} / {_fmt(r['ext_hosts'], lang)}"
        L.append(f"| {r['rank']} | {link} | {r['first_seen'] or '–'} | {r['domains']} | {h} | {data['quadrants'][r['quadrant']][lang]} | {oa} | {ex} |")
    L.append("")
    if pt:
        L += ["## Validação", "",
              "Duas visões de fora servem só para medir concordância; nenhuma entra como evidência (`data/aof-quadrant-validation.json`).", "",
              f"- **Gráfico independente de 22/12/2026** (Admiralty {m['external_admiralty']}; reporte de Sekoia, Unit 42 e OpenAttacks, hosts do mesmo rastreador): {a['external_overlap']} dos {m['top']} em comum. "
              f"Correlação de postos (Spearman) {rho(a['rho_domains_external'])} nos domínios e {rho(a['rho_hosts_external'])} nos hosts.",
              f"  - Só no gráfico externo: {', '.join(a['external_only']) or 'nenhum'}. Só aqui: {', '.join(a['ours_only']) or 'nenhum'}.",
              f"- **Catálogo OpenAttacks** (MagicSword, Apache-2.0, commit `{m['openattacks_commit']}`, `{m['openattacks_source']}`): {a['openattacks_overlap']} frameworks em comum, Spearman {rho(a['rho_domains_openattacks'])} nos domínios.",
              "- Diferenças esperadas: o gráfico externo usa só três fontes de reporte e um recorte de hosts de 20/12 com critério próprio de confirmação; aqui contam todas as fontes lidas no repositório e o recorte mais recente do rastreador. "
              "Para os derivados, o gráfico externo mostra menos hosts (AntiFox 955, Pojun 195, ScopeWeaver 51) que os clusters do rastreador, provavelmente por exigir confirmação por host.", ""]
    else:
        L += ["## Validation", "",
              "Two outside views are used only to measure agreement; neither is imported as evidence (`data/aof-quadrant-validation.json`).", "",
              f"- **Independent chart dated 2026-12-22** (Admiralty {m['external_admiralty']}; reporting from Sekoia, Unit 42 and OpenAttacks, hosts from the same tracker): {a['external_overlap']} of {m['top']} in common. "
              f"Rank correlation (Spearman) {rho(a['rho_domains_external'])} on domains and {rho(a['rho_hosts_external'])} on hosts.",
              f"  - Only in the external chart: {', '.join(a['external_only']) or 'none'}. Only here: {', '.join(a['ours_only']) or 'none'}.",
              f"- **OpenAttacks catalog** (MagicSword, Apache-2.0, commit `{m['openattacks_commit']}`, `{m['openattacks_source']}`): {a['openattacks_overlap']} frameworks in common, Spearman {rho(a['rho_domains_openattacks'])} on domains.",
              "- Expected differences: the external chart uses three reporting sources and a 20 December host snapshot with its own confirmation rule; here every source read into the repository counts, with the tracker's latest snapshot. "
              "For the derivatives the external chart shows fewer hosts (AntiFox 955, Pojun 195, ScopeWeaver 51) than the tracker's clusters, probably because it confirms each host.", ""]
    return "\n".join(L)


def outputs() -> dict:
    data = collect()
    site = dict(data, svg={"pt": svg(data, "pt"), "en": svg(data, "en")})
    site["rows"] = [{k: v for k, v in r.items() if k != "domain_list"} for r in data["rows"]]
    return {DOC_PT: markdown(data, "pt"), DOC_EN: markdown(data, "en"), SVG: svg(data, "pt"),
            SITE: json.dumps(site, ensure_ascii=False, separators=(",", ":")) + "\n"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="fail when a generated file is stale")
    args = ap.parse_args()
    stale = []
    for path, text in outputs().items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    if stale:
        print("AOF quadrant is stale: " + ", ".join(stale) + " (run python3 scripts/build_aof_quadrant.py)", file=sys.stderr)
        return 1
    print("AOF quadrant: " + ("current" if args.check else "written"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
