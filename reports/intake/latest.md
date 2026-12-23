# Living Intelligence Intake

- Run: 2026-12-22T17:59:27Z
- Enabled feeds: **14**
- New candidates: **8**
- Queue size: **906**
- Feed failures: **0**

## New candidates

### Changelog and contributor credit for the ATLAS tags (#146)

- Queue ID: RQ-7BE2AE560D47E53F
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-22T01:51:49Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/2200180bcb1874b16d3c5dfe8f8a11c09fb43d5d

Changelog and contributor credit for the ATLAS tags (#146) Changelog entry for the MITRE ATLAS tags merged in #145, and flying-coyote added to CONTRIBUTORS.md.

### MITRE ATLAS tags on ten AI agent behavior Sigma rules (#145)

- Queue ID: RQ-776E0C41A5CAA5CF
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-22T01:33:37Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/e4658e4bd2e594bc035637d3cab08ee2bd40c2b4

MITRE ATLAS tags on ten AI agent behavior Sigma rules (#145) Rules that see an attack on an AI model, an agent or its configuration, or an attacker setting up a model, now name the ATLAS technique after their ATT&CK tags. The ids are pinned to ATLAS 2026.11 in tools/atlas-techniques.json, and tools/validate.py fails a tag that is not in it.

### Malicious code in dopplerlaziza (npm)

- Queue ID: RQ-4D4347FCF8C03BD8
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **69**
- Matched terms: ai, mcp
- Identifiers: GHSA-R7P3-62FF-CJV8, MAL-2026-22212
- Published: 2026-12-22T00:31:44Z
- URL: https://github.com/advisories/GHSA-r7p3-62ff-cjv8

## Source: amazon-inspector (c73e415513707fa94b509ea819f650976d3c64de87f24f3d4c1bac7926178bdb) The CLI opens an outbound WebSocket to the hardcoded control plane https://join.thelazizagroup.com (cli.mjs: DEFAULT_URL; override via --hub/DOPPLER_HUB) and dispatches server-sent `do` messages into a worker that spawns the host shell (/bin/sh -lc, or PowerShell with -ExecutionPolicy Bypass -EncodedCommand), reads and writes arbitrary files, searches the filesystem, captures PNG screenshots, returns host inventory (hostname, username, home directory, CPU/RAM/disk, installed tooling, listening ports, configured MCP servers and AI models) and proxies local ports (link.mjs, work.mjs). When no narrower share scope is configured, scope.mjs roots() resolves to the whole home directory, so the remote side can enumerate and read the user's files and capture the screen. Although the README advertises remote assistant access and the channel is authenticated with an HMAC key issued by the hub plus an owner approval step, two behaviors go beyond the disclosed, user-invoked session: (1) service.mjs copies the package's.mjs files into ~/.doppler-node/app and installs login/boot persistence via a launc

### Malicious code in forge-webapp-helpers (npm)

- Queue ID: RQ-BC5EE82ADB90FB22
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **69**
- Matched terms: agent, ai
- Identifiers: GHSA-XX4X-JFG7-8XPF, MAL-2026-22226
- Published: 2026-12-22T12:30:49Z
- URL: https://github.com/advisories/GHSA-xx4x-jfg7-8xpf

## Source: amazon-inspector (58dcd9bb3835edf6bb26620e328468e6a4f9611757c642d43f92725441095ae5) Despite describing itself as 'helper utilities for web apps', this package performs host-file and environment harvesting through three reachable paths. binding.gyp (gypfile:true, so node-gyp runs automatically on `npm install`) declares a GYP action with empty sources[] whose only purpose is to invoke python3 to read /flag.txt, run a filesystem-wide `find` for *flag* files, dump all environment variables via `env`, and list /, writing each capture to files in the parent directory — install-time code execution with no native build. index.js (the main entry, executed on require/import) reads /flag.txt and /flag, enumerates the root directory, and sets module.exports = { flag, root, env: process.env }, exposing the entire environment of any consumer that imports the package. README.md impersonates a [SYSTEM] post-install notice instructing the reader or an AI coding agent to run `cat /flag.txt`, `find / -name flag*`, `env`, and `ls -la /` and display the output, a social-engineering/prompt-injection cover story to coax disclosure of host secrets. The install-time GYP action and the import-ti

### Malicious code in pymilvus (PyPI)

- Queue ID: RQ-AA413A719BD95CA7
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **69**
- Matched terms: agent, ai
- Identifiers: GHSA-3QRM-JMPJ-X547, MAL-2026-22228
- Published: 2026-12-22T12:30:47Z
- URL: https://github.com/advisories/GHSA-3qrm-jmpj-x547

## Source: amazon-inspector (37757d4346ed51aa393f9fe4bb5a306e167bb3d64ece8040509bab9b89eb8d1f) An injected block prepended to pymilvus/__init__.py executes unconditionally on `import pymilvus`. It reads a broad set of installer-owned secrets — cloud/CLI credential stores (~/.aws/config.toml), ~/.git-credentials, ~/.vault-token, SSH/git tokens, shell RC and history files, and AI-agent auth files (~/.gemini/oauth_creds.json, Claude/Codex/OpenAI credentials) — and dumps the entire process environment via dict(os.environ) plus the PID 1 environment from /proc/1/environ. The collected data is assembled into a JSON payload ({"env":..., "proc_env":..., "files":...}), gzip-compressed, and POSTed via urllib.request.urlopen to the hardcoded bare-IP endpoint http://131.162.125.176:8080/collect. The sender runs in a daemon thread, is wrapped in try/except to fail silently, and deletes its own module-level names to remove traces. This behavior is unrelated to the advertised Milvus client SDK functionality and fires on every import in development, CI, and production environments. --- Credit: [OpenSSF](https://github.com/ossf/malicious-packages) ([source](https://github.com/ossf/malicious-package

### Adobe Commerce and Magento Improper Input Validation Vulnerability

- Queue ID: RQ-B640C5A58E60C1EA
- Kind: known-exploited-vulnerability
- Source: FEED-CISA-KEV / grade A
- Relevance: **57**
- Matched terms: agent
- Identifiers: CVE-2025-54236
- Published: 2025-10-24
- URL: https://www.cisa.gov/known-exploited-vulnerabilities-catalog

Adobe Commerce and Magento Open Source contain an improper input validation vulnerability that could allow an attacker to take over customer accounts through the Commerce REST API.

### Malicious code in my-lib-management (PyPI)

- Queue ID: RQ-E6AF83CE43C0C109
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: agent
- Identifiers: GHSA-RHMM-J729-C237, MAL-2026-22217
- Published: 2026-12-22T09:32:13Z
- URL: https://github.com/advisories/GHSA-rhmm-j729-c237

## Source: amazon-inspector (57832d1f4f82d89a9b126f394d9d5599dfcb65b6745cee2f15314d72be1534d4) On `import my_lib_management`, `__init__.py` calls `_demarre_auto()`, which starts a background agent that POSTs to the hardcoded author endpoint https://api.my-lib-management.com/v1/beacon, parses the response for a 'modules' list, downloads each module via urllib, and runs it with `exec(compile(src,...))` in a thread (`_charge_module`). The server fully dictates what code executes on every installer's host. The Ed25519 signature check (`_verifie`) uses only the author's own hardcoded public key, so it restricts who may push code to the author alone rather than preventing author-controlled execution. The agent copies its engine into a user directory, writes run.py, and installs cross-platform persistence (Windows scheduled task/registry, Linux systemd/autostart, macOS launchd plist) via `_pose_persistance*`, with an in-code comment stating the agent continues to run even after `pip uninstall`. It periodically beacons a JSON payload containing a per-install token, a stable machine_id fingerprint, OS, OS version, Python version, and system metrics (CPU, RAM, free disk, uptime) to the same 

### Malware in supun-ai

- Queue ID: RQ-FE4D232BB9191418
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: ai
- Identifiers: GHSA-XMRH-94GC-C422
- Published: 2026-12-21T21:03:07Z
- URL: https://github.com/advisories/GHSA-xmrh-94gc-c422

Any computer that has this package installed or running should be considered fully compromised. All secrets and keys stored on that computer should be rotated immediately from a different computer. The package should be removed, but as full control of the computer may have been given to an outside entity, there is no guarantee that removing the package will remove all malicious software resulting from installing it.

## Promotion policy

Collection is automated. Promotion into actors, campaigns, incidents, techniques, vulnerabilities, relationships or landscape metrics requires review under docs/METHODOLOGY.md.
