#!/usr/bin/env python3
"""Counts and data tables of the 2026 AI threat report, generated from data/ so the report cannot drift.

The report (reports/intel/2026-11-20-vulnerabilidades-e-incidentes-ia.md) holds two kinds of generated content:

  inline numbers   <!--n:KEY-->75<!--/n-->            the markers never render (build_report_pages.front_matter strips them)
  tables           <!-- BEGIN cti:report-NAME --> ... <!-- END cti:report-NAME -->

KEY is one of
  s.<path>          a value of data/stats.json, e.g. s.counts.actors, s.confidence.campaigns.high, s.sources.reliability.A
  c.<ISO>           actors per country in data/actors-by-country.json (c.CN, c.KP ...), c.unattributed
  d.total, d.A ...  tool dossiers in data/tool-dossiers, in total and per tier
  l.lanes, l.cases, l.unique, l.runtime, l.new, l.<lane id>     case lanes in data/case-lanes.json
  v.<ai_relation>, v.kev2026   vulnerabilities by relation to AI; AI-software entries added to CISA KEV in 2026
  i.total           indicators in detections/iocs
  sum(K,K,...)      a sum;  pct(K,K)  K1 as a rounded percentage of K2

    python3 scripts/build_report_numbers.py           # rewrite numbers and tables in the report
    python3 scripts/build_report_numbers.py --check   # fail on drift, on an unknown key or on a bare count in prose

The prose lint fails when a digit is followed by a repository noun (atores, campanhas, incidentes, detecções, dossiês,
registros, relações, IOCs, indicadores, fontes) in sections 1 to 5 (BLUF, judgments, method, December, tools, countries)
outside a marker, a generated block or a code block. Later sections quote source figures ("7.714 incidentes" from OWASP), so
they are not linted; their repository counts are markers too.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402

REPORT = ROOT / "reports/intel/2026-11-20-vulnerabilidades-e-incidentes-ia.md"
SITE = "https://ridd1kulusc0d3r.github.io/LLmInjection/"
# lanes added after report v3.1 (2026-12-07): skill-supply-chain (first December batch) and the eight lanes of batch 2
NEW_LANES = ("skill-supply-chain", "agent-config-supply-chain", "influence-ops", "model-access-hijack", "ai-infrastructure-compromise",
             "agent-operational-failure", "ot-ai-capability", "biometric-kyc-bypass", "asia-scam-compounds")
MARK = re.compile(r"<!--n:([^>]+?)-->(.*?)<!--/n-->", re.S)
BLOCK = re.compile(r"(<!-- BEGIN cti:(report-[\w-]+) -->\n)(.*?)(<!-- END cti:\2 -->)", re.S)
NOUN = re.compile(r"(?<![\w.,/>-])\d[\d.]*\s+(?:atores|campanhas|incidentes|detecções|dossiês|registros|relações|IOCs|indicadores|fontes)\b")
COUNTRY_PT = {"CN": "China", "KP": "Coreia do Norte", "RU": "Rússia", "IR": "Irã", "KH": "Camboja", "ML": "Mali", "PK": "Paquistão"}
NEXUS_PT = {"state-sponsored": "patrocinado pelo Estado", "state-aligned": "alinhado ao Estado", "state-benefiting": "em benefício de um Estado", "criminal": "criminoso", "hacktivist": "hacktivista",
            "other": "outro", "unattributed": "não atribuído"}
ROLE_PT = {"tooling-development": "desenvolvimento de ferramentas", "offensive-enabler": "apoio ofensivo", "autonomous-operator": "operador autônomo",
           "runtime-enabler": "apoio em execução", "ai-infrastructure-targeting": "alvo: infraestrutura de IA",
           "ai-supply-chain-targeting": "alvo: cadeia de IA", "coding-agent-targeting": "alvo: agentes de código", "local-analysis": "análise local",
           "supply-chain": "cadeia de suprimentos"}
REL_PT = {"exploited-by-ai-agent": "usada por agente de IA", "ai-discovered": "encontrada por IA", "targets-ai-agents": "payload mira agentes de IA"}
CONF_PT = {"high": "alta", "moderate": "moderada", "low": "baixa", "alta": "alta", "média": "moderada", "media": "moderada", "moderada": "moderada", "baixa": "baixa"}


def _json(rel: str):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def _split_args(s: str) -> list[str]:
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch == "," and depth == 0:
            out.append(cur)
            cur = ""
            continue
        depth += (ch == "(") - (ch == ")")
        cur += ch
    return out + [cur]


class Facts:
    def __init__(self) -> None:
        self.stats = _json("data/stats.json")
        self.by_country = _json("data/actors-by-country.json")
        self.lanes = _json("data/case-lanes.json")["lanes"]
        self.vulns = _json("data/vulnerabilities.json")
        self.actors = _json("data/actors.json")
        self.dossiers = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "data/tool-dossiers").glob("*.json"))]
        self.iocs = []
        for p in sorted((ROOT / "detections/iocs").glob("*.csv")):
            with p.open(encoding="utf-8", newline="") as fh:
                self.iocs += list(csv.DictReader(fh))

    def value(self, key: str) -> int | float | str:
        key = key.strip()
        m = re.fullmatch(r"(sum|pct)\((.+)\)", key)
        if m:
            args = [self.value(a) for a in _split_args(m.group(2))]
            if m.group(1) == "sum":
                return sum(args)
            return round(100 * args[0] / args[1])
        ns, _, rest = key.partition(".")
        if ns == "s":
            cur = self.stats
            for part in rest.split("."):
                cur = cur[part]
            return cur
        if ns == "c":
            if rest == "unattributed":
                return self.by_country["unattributed"]["actor_count"]
            return next((c["actor_count"] for c in self.by_country["countries"] if c["country"] == rest), 0)
        if ns == "d":
            return len(self.dossiers) if rest == "total" else sum(1 for d in self.dossiers if d["meta"].get("tier") == rest)
        if ns == "l":
            cases = [c for lane in self.lanes for c in lane["cases"]]
            if rest == "lanes":
                return len(self.lanes)
            if rest == "cases":
                return len(cases)
            if rest == "unique":
                return len({c["id"] for c in cases})
            if rest == "runtime":
                return len({c["id"] for c in cases if c.get("runtime_ai_confirmed")})
            if rest == "new":
                return sum(1 for lane in self.lanes if lane["id"] in NEW_LANES)
            return next(len(lane["cases"]) for lane in self.lanes if lane["id"] == rest)
        if ns == "v":
            if rest == "kev2026":
                return sum(1 for v in self.vulns if str(v.get("kev_added", "")).startswith("2026") and v.get("ai_relation", "ai-software") == "ai-software")
            return sum(1 for v in self.vulns if v.get("ai_relation", "ai-software") == rest)
        if ns == "i" and rest == "total":
            return len(self.iocs)
        raise KeyError(key)

    def text(self, key: str) -> str:
        v = self.value(key)
        if key.strip().startswith("pct("):
            return f"{v}%"
        if isinstance(v, int) and v >= 1000:
            return f"{v:,}".replace(",", ".")
        return str(v)


# ---------------------------------------------------------------- tables

def block_base(F: Facts) -> str:
    st = F.stats
    rows = [("Atores", "actors"), ("Campanhas", "campaigns"), ("Incidentes", "incidents"), ("Relações no grafo", "relationships")]
    L = [f"Contagens de `data/stats.json` em {st['as_of']}. Confiança na escala ICD 203; \"observada\" é o status de evidência "
         "(uma fonte relata a atividade em primeira mão); \"um só publicador\" conta registros cujas fontes vêm todas de um único publicador.", "",
         "| Registro | Total | Confiança alta | Moderada | Baixa | Evidência observada | Um só publicador |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for label, k in rows:
        c = st["confidence"][k]
        L.append(f"| {label} | {st['counts'][k]} | {c.get('high', 0)} | {c.get('moderate', 0)} | {c.get('low', 0)} | "
                 f"{st['evidence_status'][k].get('observed', 0)} | {st['single_publisher'][k]} |")
    rel, cred, mat = st["sources"]["reliability"], st["sources"]["credibility"], st["detections"]["maturity_level"]
    L += ["", f"**Fontes:** {st['counts']['sources']}. Confiabilidade A {rel.get('A', 0)}, B {rel.get('B', 0)}, C {rel.get('C', 0)}, D {rel.get('D', 0)}; "
          f"credibilidade 1 {cred.get('1', 0)}, 2 {cred.get('2', 0)}, 3 {cred.get('3', 0)}, 4 {cred.get('4', 0)}, 6 {cred.get('6', 0)}. "
          f"**Vulnerabilidades:** {st['counts']['vulnerabilities']}. **Detecções:** {st['counts']['detections']} "
          f"(N0 {mat.get('N0', 0)}, N1 {mat.get('N1', 0)}, N2 {mat.get('N2', 0)}, N3 {mat.get('N3', 0)}, N4 {mat.get('N4', 0)}). "
          f"**Faixas de casos:** {F.value('l.lanes')}, com {F.value('l.unique')} casos distintos. **Dossiês de ferramenta:** {F.value('d.total')}. "
          f"**IOCs:** {F.value('i.total')}."]
    return "\n".join(L) + "\n"


def block_lanes(F: Facts) -> str:
    L = ["| Faixa | Casos | IA em execução mostrada pela fonte | Nova desde a v3.1 |", "| --- | --- | --- | --- |"]
    for lane in F.lanes:
        rt = sum(1 for c in lane["cases"] if c.get("runtime_ai_confirmed"))
        L.append(f"| {lane['title']['pt']} | {len(lane['cases'])} | {rt} | {'sim' if lane['id'] in NEW_LANES else ''} |")
    L += ["", "Um caso pode estar em mais de uma faixa. \"IA em execução\" é o campo `runtime_ai_confirmed`: só conta quando uma fonte citada "
          "mostra um modelo ou agente acionado durante a operação; uso em desenvolvimento, inferência por estilo e alegação de vendedor ficam fora."]
    return "\n".join(L) + "\n"


def block_countries(F: Facts) -> str:
    per: dict[str | None, list[dict]] = defaultdict(list)
    for a in F.actors:
        per[a.get("nexus_country")].append(a)
    L = ["| País do nexo | Atores | Tipo de nexo | Confiança da atribuição | Papéis da IA mais citados |", "| --- | --- | --- | --- | --- |"]
    groups = [(c["country"], c) for c in F.by_country["countries"]] + [(None, F.by_country["unattributed"])]
    for code, g in groups:
        acts = per.get(code, [])
        types = Counter(a.get("nexus_type") for a in acts)
        conf = Counter(a.get("attribution_confidence") for a in acts)
        roles = sorted(g["ai_roles"].items(), key=lambda kv: (-kv[1], kv[0]))[:2]
        name = f"{COUNTRY_PT.get(code, code)} ({code})" if code else "Sem país declarado"
        L.append(f"| {name} | {g['actor_count']} | {', '.join(f'{NEXUS_PT.get(t, t)} {n}' for t, n in types.most_common())} | "
                 f"{', '.join(f'{CONF_PT.get(c, c)} {n}' for c, n in conf.most_common())} | {', '.join(f'{ROLE_PT.get(r, r)} ({n})' for r, n in roles)} |")
    L += ["", "Fonte: `data/actors-by-country.json` e os campos `nexus_country`, `nexus_type` e `attribution_confidence` de `data/actors.json`. "
          "A atribuição é a do fornecedor citado, não deste repositório. Ainda não há relação direta entre ator e incidente, por isso a tabela não conta incidentes por país."]
    return "\n".join(L) + "\n"


def block_dossiers(F: Facts) -> str:
    tiers = Counter(d["meta"].get("tier") for d in F.dossiers)
    L = [f"{len(F.dossiers)} dossiês, um por ferramenta acompanhada na aba de exposição: tier A {tiers.get('A', 0)}, B {tiers.get('B', 0)}, C {tiers.get('C', 0)}. "
         "Tier A quer dizer uso malicioso descrito em fonte primária; B e C não têm esse registro, e o dossiê diz isso em vez de inferir. "
         "As confianças abaixo são as do dossiê; \"média\" na escala antiga aparece como moderada.", "",
         "| Ferramenta | Classe | Julgamento principal do dossiê | Probabilidade | Confiança | Dossiê |", "| --- | --- | --- | --- | --- | --- |"]
    for d in sorted((d for d in F.dossiers if d["meta"].get("tier") == "A"), key=lambda d: d["meta"]["name"].lower()):
        m = d["meta"]
        j = (d.get("judgments") or [{}])[0]
        L.append(f"| {m['name']} | {m.get('classification', '').replace('|', '/')} | {j.get('statement', '—').replace('|', '/')} | {j.get('probability', '—')} | "
                 f"{CONF_PT.get(j.get('confidence', ''), j.get('confidence', '—'))} | [dossiê]({SITE}static/dossier-{m['slug']}.html) |")
    return "\n".join(L) + "\n"


def block_ai_cves(F: Facts) -> str:
    order = {"exploited-by-ai-agent": 0, "ai-discovered": 1, "targets-ai-agents": 2}
    rows = sorted((v for v in F.vulns if v.get("ai_relation") in REL_PT),
                  key=lambda v: (order[v["ai_relation"]], -int((v.get("kev_added") or "0000").replace("-", "")[:8] or 0), v["identifiers"][0]))
    L = ["| CVE | Produto | Relação com IA | KEV | Registro |", "| --- | --- | --- | --- | --- |"]
    for v in rows:
        cves = ", ".join(i for i in v["identifiers"] if i.startswith("CVE-")) or v["identifiers"][0]
        L.append(f"| {cves} | {v['package'].replace('|', '/')} | {REL_PT[v['ai_relation']]} | {v.get('kev_added') or '—'} | {v['name'].replace('|', '/')} |")
    return "\n".join(L) + "\n"


BLOCKS = {"report-base": block_base, "report-lanes": block_lanes, "report-countries": block_countries,
          "report-dossiers": block_dossiers, "report-ai-cves": block_ai_cves}


# ---------------------------------------------------------------- rewrite and check

def render(text: str, F: Facts) -> str:
    text = MARK.sub(lambda m: f"<!--n:{m.group(1)}-->{F.text(m.group(1))}<!--/n-->", text)
    return BLOCK.sub(lambda m: m.group(1) + BLOCKS[m.group(2)](F).rstrip() + "\n" + m.group(4), text)


def lint(text: str) -> list[str]:
    """Bare repository counts in the decision part of the report (sections 1 to 5), outside markers, generated blocks and code."""
    body = text.split("\n## 6. ", 1)[0]
    body = re.sub(r"<!-- BEGIN cti:([\w-]+) -->.*?<!-- END cti:\1 -->", "", body, flags=re.S)
    body = re.sub(r"```.*?```", "", body, flags=re.S)
    body = MARK.sub("", body)
    out = []
    for line in body.split("\n"):
        for m in NOUN.finditer(line):
            out.append(f"bare count '{m.group(0)}': wrap it in <!--n:KEY-->…<!--/n--> or rephrase ({line.strip()[:90]}…)")
    return out


def check(text: str, F: Facts) -> list[str]:
    err = []
    for m in MARK.finditer(text):
        try:
            want = F.text(m.group(1))
        except (KeyError, StopIteration, ZeroDivisionError, TypeError) as e:
            err.append(f"unknown key {m.group(1)!r} ({e})")
            continue
        if m.group(2) != want:
            err.append(f"{m.group(1)}: report says {m.group(2)!r}, data says {want!r}")
    for m in BLOCK.finditer(text):
        if m.group(2) not in BLOCKS:
            err.append(f"unknown block {m.group(2)}")
        elif m.group(3) != BLOCKS[m.group(2)](F).rstrip() + "\n":
            err.append(f"block {m.group(2)} is out of date")
    return err + lint(text)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    F = Facts()
    text = REPORT.read_text(encoding="utf-8")
    if a.check:
        errs = check(text, F)
        for e in errs:
            print(f"ERROR {e}")
        if errs:
            print("report numbers drifted from data/: run python3 scripts/build_report_numbers.py, then reread the sentences around changed numbers")
            return 1
        print(f"report numbers OK: {len(MARK.findall(text))} inline numbers and {len(BLOCK.findall(text))} tables match data/ (stats as_of {F.stats['as_of']})")
        return 0
    REPORT.write_text(render(text, F), encoding="utf-8")
    errs = check(REPORT.read_text(encoding="utf-8"), F)
    for e in errs:
        print(f"ERROR {e}")
    print(f"wrote {REPORT.relative_to(ROOT)}")
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main())
