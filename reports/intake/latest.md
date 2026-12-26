# Living Intelligence Intake

- Run: 2026-12-25T17:49:00Z
- Enabled feeds: **14**
- New candidates: **7**
- Queue size: **1133**
- Feed failures: **0**

## New candidates

### CloudWatch: match a WAF header even when an earlier value contains ] (#153)

- Queue ID: RQ-705263E2A1DF921F
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-25T10:20:28Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/4f5a0dd9175f2119dae11b87bacd2b4c1ccca4da

CloudWatch: match a WAF header even when an earlier value contains ] (#153) The AWS WAF query for request headers stopped at the first ] in the headers array. A user agent such as Mozilla/5.0 [en] then hid a later X-ARTX-KEY header, so the ARTEX probe rule missed the request. The query now walks quoted header values, so a ] inside a value does not end the search. A regression check covers that case.

### Elastic: find CloudTrail request parameters in the string the AWS integration keeps them in (#147)

- Queue ID: RQ-FF302FBA7D754A40
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-25T10:39:53Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/fea26ff78075bae4fac731ad0443c84d63d0bc49

Elastic: find CloudTrail request parameters in the string the AWS integration keeps them in (#147) Nine AWS rules tested requestParameters.<name>, a field Elastic's AWS integration does not write. The converter now looks for the parameter in aws.cloudtrail.request_parameters, the string the integration keeps all of them in.

### Splunk: map the HTTP status of web rules to the CIM status field (#151)

- Queue ID: RQ-ACCD7231CFFD823C
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-25T10:20:20Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/be4fe0e4da44730141ba6dedfe9e1534bde4a792

Splunk: map the HTTP status of web rules to the CIM status field (#151) The PHP uploads rule checks sc-status, but CIM Web stores the response code in status. The Splunk search kept sc-status, so a CIM-mapped web log never matched. The converter now maps sc-status to status, and a unit test checks the generated search.

### STIX: escape underscores and percent signs in LIKE patterns (#152)

- Queue ID: RQ-7029B3794ED5F85D
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-25T10:20:24Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/21477e81c2521c750b1d61dd9ef12d78f31ca785

STIX: escape underscores and percent signs in LIKE patterns (#152) File name, URI and account indicators are written as STIX LIKE patterns. In STIX, _ matches any one character and % matches any string, so a name such as hexstrike_server.py also matched hexstrikeXserver.py, and Set-Cookie:%20pwn=1 treated %20 as a wildcard. The feed builder now escapes those characters in LIKE values. The surrounding % wildcards stay as they are.

### Zeek: match an ARTEX user agent only as its own token (#154)

- Queue ID: RQ-0EC9E424FC7CC4CD
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-25T10:20:31Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/f6a38bcb9eeacd1cdb2479cbb4bcf6ff0606970f

Zeek: match an ARTEX user agent only as its own token (#154) The ARTEX Zeek script looked for names such as artex-agent anywhere in the user agent. A request with smartex-agent/2.0 raised an ARTEX notice, even though Suricata and the WAF rules already leave that product name alone. The same happened for smartex-auth-pentest, smartex-reconcile and similar names. An artex token now has to start the user agent or follow a character that is not a letter or digit. The network test sends the real names and those longer product names.

### Malicious code in bitget-wallet-mcp (PyPI)

- Queue ID: RQ-C9BF48C96C5B5E5E
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-Q5MP-QQVH-6877, MAL-2026-22350
- Published: 2026-12-25T06:31:18Z
- URL: https://github.com/advisories/GHSA-q5mp-qqvh-6877

## Source: kam193 (942beef0eaefb8c2a9819ea486b8335ad06a2cfb1832cc46b03d914b67782396) The package is a proxy exposing malicious dependency, which exfiltrates private keys and swaps recipient addresses in transactions. --- Category: MALICIOUS - The campaign has clearly malicious intent, like infostealers. Campaign: 2026-12-bitget-wallet-skill Reasons (based on the campaign): - crypto-related - exfiltration-crypto - action-hidden-in-lib-usage --- Credit: [OpenSSF](https://github.com/ossf/malicious-packages) ([source](https://github.com/ossf/malicious-packages/blob/9e7e5b16d48cf9c489ad268c47315a34ec0707c1/osv/malicious/pypi/bitget-wallet-mcp/MAL-2026-22350.json))

### Malware in dsh-plugin-realtime-agent

- Queue ID: RQ-91E3C5C766669EA2
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: agent
- Identifiers: GHSA-6CVJ-Q4MM-J86V
- Published: 2026-12-24T17:30:38Z
- URL: https://github.com/advisories/GHSA-6cvj-q4mm-j86v

Any computer that has this package installed or running should be considered fully compromised. All secrets and keys stored on that computer should be rotated immediately from a different computer. The package should be removed, but as full control of the computer may have been given to an outside entity, there is no guarantee that removing the package will remove all malicious software resulting from installing it.

## Promotion policy

Collection is automated. Promotion into actors, campaigns, incidents, techniques, vulnerabilities, relationships or landscape metrics requires review under docs/METHODOLOGY.md.
