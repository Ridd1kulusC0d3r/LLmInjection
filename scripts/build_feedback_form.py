#!/usr/bin/env python3
"""Reader feedback form: .github/ISSUE_TEMPLATE/feedback-inteligencia.yml from data/pirs.json (stdlib only).

    python3 scripts/build_feedback_form.py          # write the issue form
    python3 scripts/build_feedback_form.py --check  # fail if the form is stale or breaks the rules

The PIR dropdown is a static list (GitHub issue forms cannot read files), so it is regenerated from data/pirs.json
and --check fails when the two drift. The form asks for no e-mail address and no personal data, and the site link
that opens it ("Isto foi útil?") only prefills the page in the ``produto`` field: no tracking parameter is added.
How the answers feed the PIR review is in docs/pt-BR/FEEDBACK-DE-LEITORES.md.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cti_products as P  # noqa: E402

NONE_OPTION = "Nenhuma PIR específica / não sei"


def q(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def render(pirs: list[dict]) -> str:
    opts = "\n".join(f"        - {q(p['id'] + ' — ' + p['question'])}" for p in pirs)
    return f"""# Gerado por scripts/build_feedback_form.py a partir de data/pirs.json. Não edite à mão.
name: Feedback de inteligência
description: Diga se um relatório, dossiê ou página ajudou numa decisão e o que faltou. Alimenta a revisão das PIRs.
title: "[feedback] "
labels: [feedback, pir-review]
body:
  - type: markdown
    attributes:
      value: |
        Obrigado por ler. Este formulário é público (TLP:CLEAR): não inclua nome de pessoa, e-mail, credencial, dado de cliente nem indicador que não esteja desarmado. Não pedimos contato; se quiser resposta, acompanhe a própria issue.
  - type: input
    id: produto
    attributes:
      label: Produto ou página
      description: Relatório, dossiê, página do Explorer ou registro (o link "Isto foi útil?" preenche este campo).
      placeholder: "reports/intel/2026-11-20-vulnerabilidades-e-incidentes-ia.md ou #tab=entity&entity=ACTOR-..."
    validations:
      required: true
  - type: dropdown
    id: pir
    attributes:
      label: Qual PIR essa leitura ajudou a responder?
      description: Requisitos prioritários de inteligência em data/pirs.json.
      options:
{opts}
        - {q(NONE_OPTION)}
    validations:
      required: true
  - type: dropdown
    id: util
    attributes:
      label: Isto foi útil?
      options:
        - "Sim"
        - "Em parte"
        - "Não"
    validations:
      required: true
  - type: textarea
    id: decisao
    attributes:
      label: Que decisão isto informou?
      description: Por exemplo, priorizar um patch, criar uma regra, abrir uma caçada, avisar um setor. Sem dados internos.
    validations:
      required: false
  - type: textarea
    id: faltou
    attributes:
      label: O que faltou?
      description: Pergunta sem resposta, fonte que não foi lida, setor ou região ausente, formato que não serviu.
    validations:
      required: false
  - type: checkboxes
    id: tlp
    attributes:
      label: Publicação
      options:
        - label: Este texto pode ser público (TLP:CLEAR) e não traz nome de pessoa, credencial nem dado interno.
          required: true
"""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    pirs = P.load("pirs")["pirs"]
    text = render(pirs)
    if a.check:
        cur = P.FORM.read_text(encoding="utf-8") if P.FORM.exists() else None
        errs = P.validate_feedback(cur, [p["id"] for p in pirs])
        if cur != text:
            errs.append(f"{P.FORM.relative_to(P.ROOT)} is stale; run scripts/build_feedback_form.py")
    else:
        P.FORM.write_text(text, encoding="utf-8")
        errs = P.validate_feedback(text, [p["id"] for p in pirs])
    for e in errs:
        print("ERROR", e)
    if errs:
        return 1
    print(f"feedback form: {len(pirs)} PIRs listed OK" + ("" if a.check else "; written"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
