#!/usr/bin/env python3
"""Key Assumptions Check: validate data/key-assumptions.json and render its block in
docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md (stdlib only).

    python3 scripts/build_key_assumptions.py          # validate and write the block
    python3 scripts/build_key_assumptions.py --check  # validate; fail if the block is stale

Every key judgment of the main report needs at least one assumption; every assumption cites its basis (record or
source ids), a solidity (sólida, com ressalvas, frágil), what happens to the judgment if it fails, and a test.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cti_products as P  # noqa: E402


def render(doc: dict, kjs: list[dict]) -> str:
    rows = doc["assumptions"]
    n = {s: sum(r["solidity"] == s for r in rows) for s in P.KA_SOLIDITY}
    L = [f"{len(rows)} premissas para {len(kjs)} julgamentos em {doc['meta']['as_of']}: " + ", ".join(f"{v} {k}" for k, v in n.items()) + ".", "",
         "| KJ | Julgamento (prob. / conf.) | Premissa | Base | Solidez | Se falhar | Teste |", "| --- | --- | --- | --- | --- | --- | --- |"]
    by = {k["id"]: k for k in kjs}
    for r in rows:
        k = by[r["kj"]]
        L.append(f"| {r['kj']} | {P.cell(k['text'])} ({k['probability']} / {k['confidence']}) | **{r['id']}** {P.cell(r['assumption'])} | "
                 f"{', '.join(f'`{x}`' for x in r['basis'])} | {r['solidity']} | {P.cell(r['if_fails'])} | {P.cell(r['test'])} |")
    fragile = [r for r in rows if r["solidity"] == "frágil"]
    if fragile:
        L += ["", "**Julgamentos que dependem de premissa frágil:** " + ", ".join(sorted({r["kj"] for r in fragile}, key=lambda x: int(x[2:]))) + "."]
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    doc = P.load("key-assumptions")
    kjs = P.report_kjs()
    errs = P.validate_ka(doc, [k["id"] for k in kjs], P.ref_index())
    for e in errs:
        print("ERROR", e)
    if errs:
        return 1
    if not P.write_or_check_block("ka", render(doc, kjs), a.check):
        print("ERROR docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md block cti:ka is stale; run scripts/build_key_assumptions.py")
        return 1
    print(f"key-assumptions: {len(doc['assumptions'])} assumptions OK for {len(kjs)} KJs" + ("" if a.check else "; block written"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
