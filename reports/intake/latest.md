# Living Intelligence Intake

- Run: 2026-12-26T16:52:30Z
- Enabled feeds: **14**
- New candidates: **3**
- Queue size: **1159**
- Feed failures: **0**

## New candidates

### CLPZ: Lua relay routes and new indicators (#155)

- Queue ID: RQ-412FEA8C0820F087
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-25T20:57:45Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/19e7f5e98dc23261f237b7686ea1fdb6b0b34855

CLPZ: Lua relay routes and new indicators (#155) Brings atcasanova's CLPZ update from #148 onto main, without two Tor exit addresses and with a tighter breq= match.

### CLPZ: Lua relay routes and new indicators, on current main

- Queue ID: RQ-486782D7F66024E9
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-25T10:26:06Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/7b0eaeb48c77f055c35fbfe83c2664ea0549df19

CLPZ: Lua relay routes and new indicators, on current main Merges atcasanova's update from #148. Leaves out 171.25.193.36 and 185.246.188.74, which are Tor exits, and matches breq= only with the relay's h and p parameters. Keeps the clpzcode probe markers added on main.

### Merge main into clpz-lua-relay

- Queue ID: RQ-AD893C72F3714E83
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-25T10:40:18Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/d2786a0ad55454f274b336ca0d03c8e58047c990

Merge main into clpz-lua-relay

## Promotion policy

Collection is automated. Promotion into actors, campaigns, incidents, techniques, vulnerabilities, relationships or landscape metrics requires review under docs/METHODOLOGY.md.
