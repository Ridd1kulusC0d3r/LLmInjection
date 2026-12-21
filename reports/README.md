# Generated Intelligence Reports

LLMInjection produces review-oriented intelligence reports from the structured datasets.

## Intake

`reports/intake/latest.md` is created when the daily living-intelligence collector finds new review candidates.

## Monthly landscape

Monthly automation creates:

```text
YYYY-MM.md
YYYY-MM-diff.json
YYYY-MM-diff.md
```

The monthly report summarizes dataset state, entity-level change and unresolved research candidates. It does not convert queue candidates into confirmed intelligence.

## Product lines

`scripts/build_product_lines.py` renders three products from the data, each with a BLUF, consumer, decision
supported, PIRs answered, TLP:CLEAR and the ICD 203 legend. Estimative judgments are only those already published
in the repository (predictions registry, tool dossiers, Diamond Model, ACH), shown with term, band and confidence.

| Product | Command | Output |
|---|---|---|
| Flash alert (24 h) | `python scripts/build_product_lines.py flash VULN-… --date YYYY-MM-DD` | `reports/flash/YYYY-MM-DD-<record>.md` |
| Weekly brief | `python scripts/build_product_lines.py weekly --end YYYY-MM-DD` | `reports/weekly/YYYY-Www.md` |
| Quarterly key judgments | `python scripts/build_product_lines.py quarterly --quarter YYYY-Qn` | `reports/quarterly/YYYY-Qn.md` |

`python scripts/build_product_lines.py examples` regenerates the three example editions; `make check` runs
`--check`, which renders all three and checks the required blocks.

## Templates

[`reports/templates/`](templates/README.md) holds the product skeletons (intelligence report, monthly landscape, weekly trends, dossier, actor profile, flash alert, weekly brief, quarterly key judgments) in the site's analyst-desk style, with their mastheads in `assets/reports/` (`scripts/build_report_mastheads.py`).
