# Integrations: consume LLMInjection and pivot indicators

Everything here is TLP:CLEAR and is regenerated on every site build. Explorer page: [Offensive frameworks › Integrations](https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=integrations). The same content without JavaScript is at [static/integrations.html](https://ridd1kulusc0d3r.github.io/LLmInjection/static/integrations.html).

## MISP feed

URL: `https://ridd1kulusc0d3r.github.io/LLmInjection/misp-feed/`

In MISP, go to **Sync Actions › List Feeds › Add Feed** and set:
- Source format: **MISP Feed**.
- Input source: **Network**.
- URL: the one above.

Enable the feed, then fetch and store all feed data.

| Event | Attributes | Notes |
|---|---|---|
| IOCs of offensive agentic AI frameworks (ARTEX, Cairn, CyberStrikeAI) and their campaigns | `ip-dst`, `domain`, `sha256` | Same values as `exports/misp/llminjection-agentic-cti.json`. `to_ids` is true only for active indicators; an expired one stays in the event with `to_ids` false, so it can still be hunted but is not blocked. Each attribute carries `first_seen`, `last_seen`, a lifecycle tag (`active` or `expired`, rules in [IOC-LIFECYCLE.md](IOC-LIFECYCLE.md)) and its source ID. |
| Vulnerabilities in AI software, exploited by AI agents or discovered by AI | `vulnerability` (one per CVE / GHSA / MAL id) | Each comment holds the record name, package, severity, AI relation and record ID. |

Files: `manifest.json` (one entry per event), `hashes.csv` (MD5 of each attribute value, then the event UUID) and one `<uuid>.json` per event. They are built by `scripts/build_misp_feed.py`; `make check` fails if they are stale. UUIDs are deterministic, so updates replace events instead of duplicating them.

## Other platforms

| Platform | How |
|---|---|
| OpenCTI | Import `llminjection-stix.json` (the single STIX 2.1 bundle: records, relationships and indicators) through Data › Import, or point the MISP feed connector at the URL above. Test procedure: [STIX-IMPORT-TEST.md](STIX-IMPORT-TEST.md). |
| TheHive / Cortex | Use MISP as the bridge. |
| SIEM / EDR | Sigma in `detections/sigma/`, Wazuh in `detections/wazuh/`, and the IOC CSV in `detections/iocs/` for watchlists. |
| ATT&CK / ATLAS Navigator | `navigator/atlas-coverage.layer.json`. |
| Scripts | Static JSON under `api/v1/`. `index.json` lists the endpoints and no key is needed. |

## IOC pivots

`data/intel-integrations.json` lists 21 lookup services (VirusTotal, MalwareBazaar, ThreatFox, URLhaus, Hybrid Analysis, Triage, OTX, Pulsedive, Shodan, Censys, FOFA, ZoomEye, ONYPHE, GreyNoise, AbuseIPDB, urlscan.io, DNSDumpster, crt.sh, SecurityTrails, IPinfo, HE BGP). For each one the file gives:
- the URL template per indicator type;
- access and authentication;
- the mode: deep link, feed, or manual query;
- the link status.

The page builds the links for every IOC.

- Indicators stay defanged on screen. The value is refanged only inside the link, which opens the lookup service and never the indicator itself.
- `link_status`:
  - `verified-in-docs`: the format was read in the service's own documentation on `meta.as_of`.
  - `known-pattern`: a widely used format that could not be re-read that day, because the service blocks automated reading.
- Services without a documented deep link (DNSDumpster, ZoomEye, ONYPHE) are listed with their query syntax only.
- Some services need an account to show results.
- FOFA queries are base64-encoded, and a wildcard domain (`*.example.com`) pivots on its base domain.

To add a service, add an entry to `data/intel-integrations.json` and run `python3 scripts/build_integrations.py --check`.
