# STIX 2.1 bundle: validation and import test for OpenCTI and MISP

There is one STIX 2.1 bundle: `exports/stix/llminjection-agentic-cti.json`, built by `scripts/export_stix.py`.
`scripts/build_graph.py` writes the same bundle, byte for byte, to `dist/llminjection-stix.json`, which the site
publishes as `llminjection-stix.json` and the API as `api/v1/llminjection-stix.json`.

## What is in it (2026-12-21)

| Type | Count | From |
|---|---|---|
| `indicator` (pattern_type `stix`) | 172 | `detections/iocs/*.csv`, with `valid_from` = first seen and `valid_until` from [IOC-LIFECYCLE.md](IOC-LIFECYCLE.md) |
| `indicator` (pattern_type `sigma`) | 24 | `detections/sigma/*.yml`, linked `based-on` to their detection record |
| `incident` | 150 | `data/incidents.json` (core SDO; it replaced the old custom `x-llminjection-incident`) |
| `threat-actor`, `campaign`, `tool`, `vulnerability`, `course-of-action` | 75, 151, tools, 214, 32 | the graph |
| `attack-pattern` | LLMI techniques plus the MITRE ATT&CK techniques of the kill chains | graph and `data/diamond-model.json` |
| `note`, `report` | Diamond notes and one report listing every object | `data/diamond-model.json` |
| `x-llminjection-*` | models, frameworks, test cases, detections, sources | custom objects declared by an `extension-definition` (new-sdo) |

Counts change with the data; `python3 scripts/export_stix.py` prints them.

## Validation that runs here

- `make check` runs `scripts/export_stix.py --check`, which validates the bundle with `scripts/stix_validate.py`:
  ids, timestamps, required properties per type, STIX pattern syntax, refanged patterns, `valid_until` after
  `valid_from`, custom objects declared by an extension, and every reference resolving inside the bundle. When the
  `stix2` library is installed it also parses the bundle with `stix2.parse(..., allow_custom=True)`. CI does not
  install it, so the structural checks are the contract.
- On 2026-12-21 the bundle was also run once through the OASIS `stix2-validator` 3.3.2 (installed for the test and
  removed afterwards): **0 errors**. Warnings were of three kinds: ids are UUIDv5 (deterministic, so re-imports update
  instead of duplicating; the spec says SHOULD be v4 for SDOs), relationship types outside the suggested vocabulary
  (`sourced-by`, `demonstrates`, `detects`, `validates`), and external references with a URL but no hash.

## Import test (not run here)

These steps could **not** be run from the build environment: there is no OpenCTI or MISP instance available. They
are the procedure for whoever has one; record the result in this file with the date and the platform version.

### OpenCTI (6.x)

1. Data › Import › Upload `llminjection-stix.json`; choose the "ImportFileStix" connector; validate the workbench.
2. Expected: 75 threat actors, 151 campaigns, 150 incidents, tools, 214 vulnerabilities, 172 + 24 indicators, the
   report and its relationships. `x-llminjection-*` objects are expected to be dropped or kept as unsupported,
   depending on the connector version; nothing else depends on them.
3. Check: open an indicator such as the ARTEX host `38.244.50[.]120`; it should show `valid_until` 2026-11-16,
   label `lifecycle:expired` and an `indicates` link to the ARTEX tool or campaign. Re-import the file: the object
   count must not change (deterministic ids).

### MISP (2.4 / 2.5)

1. Preferred: add the MISP feed (`/misp-feed/`, see [INTEGRATIONS.md](INTEGRATIONS.md)).
2. STIX route: Event Actions › Import from › STIX 2.x, upload the bundle.
3. Check: indicators become attributes; expired ones should not be enabled for IDS when imported from the feed
   (`to_ids: false`). From the STIX route MISP does not read `valid_until` into `to_ids`, so prefer the feed.

## Defang policy

Every human-readable field (indicator `name`, `description`, CSV, site, reports) stays defanged. Only the STIX
`pattern` and the MISP `value` are refanged, because a defanged pattern is not valid STIX.
