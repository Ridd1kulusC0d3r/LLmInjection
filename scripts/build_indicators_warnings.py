#!/usr/bin/env python3
"""Indicators and warnings (I&W): validate data/indicators-warnings.json and render its block in
docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md (stdlib only).

    python3 scripts/build_indicators_warnings.py          # validate and write the block
    python3 scripts/build_indicators_warnings.py --check  # validate; fail if the block is stale

Rules (scripts/cti_products.py validate_iw): every key judgment of the main report and every PIR has at least one
signal that raises and one that lowers it; a signal is observed or partially only with evidence from records
already in data/; not-observed signals carry no evidence, only a baseline.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cti_products as P  # noqa: E402

STATUS_PT = {"observed": "observado", "partially": "parcial", "not-observed": "não observado"}
DIR_PT = {"raises": "aumenta", "lowers": "diminui"}


def render(doc: dict, kjs: list[dict], pirs: list[dict]) -> str:
    rows = doc["indicators"]
    n = {s: sum(r["status"] == s for r in rows) for s in P.IW_STATUS}
    low = sum(r["confidence"] == "baixa" for r in rows)
    L = [f"{len(rows)} sinais em {doc['meta']['as_of']}: {n['observed']} observados, {n['partially']} parciais, "
         f"{n['not-observed']} não observados; {low} com confiança baixa. Revisão: {doc['meta'].get('review', '—')}.", ""]
    groups = [(k["id"], k["text"], [r for r in rows if k["id"] in r["kj"]]) for k in kjs]
    groups += [(p["id"], p["question"], [r for r in rows if p["id"] in r["pir"] and not r["kj"]]) for p in pirs]
    for gid, title, rs in groups:
        if not rs:
            continue
        L += [f"### {gid}: {P.cell(title)}", "", "| Sinal | Efeito | Situação | Onde observar | Evidência | Confiança |", "| --- | --- | --- | --- | --- | --- |"]
        for r in rs:
            where = ", ".join(r["observe"]["feeds"]) + ("; " if r["observe"]["feeds"] and r["observe"].get("logs") else "") + r["observe"].get("logs", "")
            ev = ", ".join(f"`{x}`" for x in r["evidence"]) or (("base: " + ", ".join(f"`{x}`" for x in r["baseline"])) if r["baseline"] else "—")
            extra = f" PIR: {', '.join(r['pir'])}." if r["pir"] and r["kj"] else ""
            note = f" {r['note']}" if r.get("note") else ""
            L.append(f"| **{r['id']}** {P.cell(r['signal'])}{P.cell(extra)}{P.cell(note)} | {DIR_PT[r['direction']]} | {STATUS_PT[r['status']]} ({r['last_checked']}) | "
                     f"{P.cell(where)} | {ev} | {r['confidence']} |")
        L.append("")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    doc = P.load("indicators-warnings")
    kjs = P.report_kjs()
    pirs = P.load("pirs")["pirs"]
    errs = P.validate_iw(doc, [k["id"] for k in kjs], [p["id"] for p in pirs], P.ref_index())
    for e in errs:
        print("ERROR", e)
    if errs:
        return 1
    body = render(doc, kjs, pirs)
    if not P.write_or_check_block("iw", body, a.check):
        print("ERROR docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md block cti:iw is stale; run scripts/build_indicators_warnings.py")
        return 1
    print(f"indicators-warnings: {len(doc['indicators'])} signals OK for {len(kjs)} KJs and {len(pirs)} PIRs" + ("" if a.check else "; block written"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
