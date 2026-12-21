# Prediction registry and calibration

`data/predictions.json` lists the forward-looking judgments this repository has already published, so they can be
checked when their horizon ends. `scripts/calibration.py` validates the registry and writes `data/calibration.json`.
`make check` runs `python scripts/calibration.py --check`.

## What goes in

Only judgments that a published product already made, with a horizon that can be dated. Each entry cites where it
was made (`origin.file`, `origin.pointer`, `origin.text`); the check fails if that text disappears from the file.
When the same judgment appears in two places (a tool dossier and the Diamond Model), the second goes in `also_in` and
`made_on` is the earlier date.

The seed of 2026-12-21 has 16 predictions, all `open`:

| Origin | Predictions | Horizon |
| --- | --- | --- |
| Tool dossiers (`data/tool-dossiers/*.json`, `judgments`) | 11 (ARTEX ×3, ARTEX-CC, Cairn, CyberStrike, CyberStrikeAI ×2, Hermes Agent, HexStrike AI, PentAGI) | Q1 2027 to end of 2027 |
| Report LLMI-RI-2026-11-20, section 21 "Previsões verificáveis" | 5 | 90 days (2027-02-18) |

Judgments without a datable horizon (for example the Strix dossier, and Diamond Model judgments such as "VAPOR
PANDA mantém o uso de frameworks agênticos") are not registered: there is no date on which they could be scored.

## Fields

`probability` keeps the ICD 203 term and its band (`term`, `band`, `low`, `high`); the forecast used for scoring is
the band midpoint. `confidence` is `baixa`, `moderada` or `alta` (the dossiers' "média" is stored as `moderada`), or
`null` when the original gave none. `resolve_by` is the last day of the horizon ("1º trimestre de 2027" =
2027-03-31, "em 2027" = 2027-12-31, "90 dias" from the report date). `resolution_criteria` says what observation
settles it.

## Resolving

A prediction is never reworded. When its horizon ends, set `status` to `resolved-true`, `resolved-false` or `void`
(the question stopped making sense, for example the tool was renamed beyond recognition) and fill `resolution`
with `date`, `note` and `sources` (at least one source for a resolved entry). Then run
`python scripts/calibration.py`.

## Calibration output

`data/calibration.json` holds `counts` (by status, plus `overdue`), `brier` (null until something resolves),
`buckets` (per ICD 203 term: `made`, `resolved`, `came_true`, `observed_rate`, `within_band`), `by_confidence`,
`due` (open predictions per `resolve_by` date) and `overdue` (ids of open predictions past `resolve_by` on the
repository date in `data/stats.json`). A Brier score of 0 is perfect; answering 0.5 every time scores 0.25.
Buckets need many resolved predictions before they mean anything; with fewer than about ten per term, read them as
anecdotes.
