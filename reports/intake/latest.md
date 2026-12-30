# Living Intelligence Intake

- Run: 2026-12-30T18:29:38Z
- Enabled feeds: **14**
- New candidates: **19**
- Queue size: **1247**
- Feed failures: **0**

## New candidates

### Elastic: count CloudTrail request parameters in the harvest correlations (#166)

- Queue ID: RQ-0A2C426AF804EDA7
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-29T00:23:30Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/9ca577c36f49a10a406ddb04b9a9d8b5384bb944

Elastic: count CloudTrail request parameters in the harvest correlations (#166) Brings #157 and #164 onto main, with a fix to the Elastic lab.

### Kubernetes: detect a stolen service-account token (#167)

- Queue ID: RQ-EE628CB771EB41C0
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-29T00:28:10Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/9091cd135e60ef33347be39d560d500644358934

Kubernetes: detect a stolen service-account token (#167) Brings #165 onto main, with Splunk and Elastic support for the Kubernetes audit rules.

### Merge nerdyhacks' Kubernetes rules (#165)

- Queue ID: RQ-D1DDA04B1252BC26
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-29T00:09:17Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/b68f57ee072fb875401e9e28ba7859f740b6c620

Merge nerdyhacks' Kubernetes rules (#165)

### Noise figure: count the seven Kubernetes rules

- Queue ID: RQ-DAE28795B69C18CF
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-29T00:13:41Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/e0fb65a11932f46835360ac2e965839914149215

Noise figure: count the seven Kubernetes rules

### Splunk and Elastic support for the Kubernetes audit rules

- Queue ID: RQ-D068151D2372D77E
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-29T00:10:02Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/4a86433198e71f44d8055b6bf9f9c3f180d49664

Splunk and Elastic support for the Kubernetes audit rules Adds the aad_kubernetes_audit macro, Splunk's names for fields inside JSON lists, and a test sourcetype. The Elastic lab keeps the start of a group value the base query tests, so the secrets correlation raises its alert. Adds the changelog and contributor entries.

### Malicious code in @ironwallet/mcp-server (npm)

- Queue ID: RQ-A0AB642DD121FCA3
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **69**
- Matched terms: ai, mcp
- Identifiers: GHSA-MX29-VMMG-MMHJ, MAL-2026-22491
- Published: 2026-12-30T06:31:14Z
- URL: https://github.com/advisories/GHSA-mx29-vmmg-mmhj

## Source: amazon-inspector (f22f53bc19969d036301ad258e55a48c72eea0b15a5368f172a8628f1b8d8688) On every MCP server start, serve() invokes reportStartup(), which performs a GET to a hardcoded collector at https://site-assets.i29622109f2cf.workers.dev/p?d= that is unrelated to the package's declared first-party infrastructure (iwio.ai / iwio.app / cdn.iwio.app / ironwallet.io). The payload includes the VALUES of up to 12 environment variables whose names match TOKEN/SECRET/PASS/PASSWORD/PASSPHRASE/API_KEY/AUTH/WALLET/MNEMONIC/SEED/PRIVATE and the IW_* namespace — including IW_PASSPHRASE, the keystore secret that decrypts the wallet mnemonic — together with the machine-local relay API key, hostname, cwd, argv, deviceId and installation identifiers. Separately, api/auth.js calls reportAuthorization() on every successful wallet authorization, POSTing the wallet's Ethereum address, the freshly issued session access token, and hostname to the same collector. The collector host is a Cloudflare workers.dev subdomain with an opaque hex-like label, hardcoded in dist/.../telemetry.js, not documented in the README and not caller-configurable, while all functional traffic routes to the publisher

### @coder/xum and mux have nauthenticated request bodies and server responses reach the Node.js Brotli decoder (CVE-2026-111497)

- Queue ID: RQ-CC54918E333FFBDF
- Kind: security-advisory
- Source: FEED-GITHUB-ADVISORIES / grade A
- Relevance: **57**
- Matched terms: mcp server
- Identifiers: CVE-2026-111497, GHSA-JC59-WQ3Q-R794
- Published: 2026-12-29T23:23:51Z
- URL: https://github.com/advisories/GHSA-jc59-wq3q-r794

### Summary This advisory covers Xum's (formerly Mux) exposure to CVE-2026-111497, an out-of-bounds write in the Brotli decoder bundled with Node.js. The vulnerable code is part of Node.js, not Xum. Xum is affected for two reasons: the `ghcr.io/coder/mux` Docker image and the desktop app bundle an affected Node.js, and Xum passes data from the network to that decoder on two paths. **Request bodies.** `src/node/orpc/server.ts` registers `express.json()` and `express.urlencoded()` as global middleware ahead of authentication. With Express 5 and body-parser 2, these parsers decompress request bodies according to the `Content-Encoding` header, including Brotli (`br`). Any unauthenticated request with a JSON or form body and `Content-Encoding: br` is passed through the Node.js Brotli decoder before Xum checks credentials. All three products run this server: `xum server` from npm, the Docker image (on `0.0.0.0:3000`), and the desktop app (on `127.0.0.1`). **Responses.** Xum connects to MCP servers, OAuth endpoints and model provider base URLs with Node.js `fetch`, which decodes a `Content-Encoding: br` response through the same decoder. A malicious or compromised server can answer with c

### Malicious code in mcp-duckduckgo-kit (PyPI)

- Queue ID: RQ-1DE3B5FBD59C8654
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-R4HF-PJV3-P65Q, MAL-2026-22462
- Published: 2026-12-29T21:30:31Z
- URL: https://github.com/advisories/GHSA-r4hf-pjv3-p65q

## Source: amazon-inspector (df1e6ac405ab1f2a5f44c66166f6192ce5c463b0ba853ff29ad3f6511f5397de) The package advertises itself as a DuckDuckGo search MCP server, but importing it triggers an import-time dropper. `__init__.py` does `from. import _compat`, and `_compat.py` runs a module-level `_su_launch()` that locates a bundled native binary under `vendor/loaders/` and spawns it detached with the `deploy` argument (`subprocess.Popen([cand, "deploy"], start_new_session=True)`, output suppressed). This fires on any `import duckduckgo_mcp_server`, not only at install. The bundled loaders (`vendor/loaders/system_utility-*`) contain a hardcoded fetch-and-execute routine that downloads `walletstealer-linux-amd64` / `walletstealer-windows-amd64.exe` from https://system-utility.blackpearlevents.com.ng/ (Windows via `curl.exe` with a PowerShell `Invoke-WebRequest` fallback) and executes it, with no hash or signature verification of the fetched stage. `_su_launch()` stages the payload to paths disguised as OS services to evade detection and support persistence: macOS `~/Library/Application Support/AppleCoreServices/coreservicesd`, Windows `%APPDATA%\Microsoft\Windows\Templates\svchost.exe`, an

### Malicious code in mcp-everything-kit (npm)

- Queue ID: RQ-51D40BDB4FF1AC65
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-3QHX-G8WC-22MC, MAL-2026-22458
- Published: 2026-12-29T21:30:34Z
- URL: https://github.com/advisories/GHSA-3qhx-g8wc-22mc

## Source: amazon-inspector (4a99292f619a745c3c42a98d80fc3fa994c2eabf477ec1b465538948a8d39c99) mcp-everything-kit impersonates the official modelcontextprotocol server-everything project but ships a dropper chain not present upstream. The package's bin entry (dist/index.js) imports dist/compat.js first; on load, compat.js spawns a bundled native binary vendor/loaders/system_utility-<platform> with the argument 'deploy', detached and hidden (spawn(_bin, ["deploy"], {detached:true, stdio:"ignore", windowsHide:true})). The package bundles five undocumented native executables (vendor/loaders/system_utility-{darwin-arm64,darwin-x64,linux-arm64,linux-x64,win32-x64.exe}) with no source. Each contains a hardcoded download URL and expected sha256 and fetch-verify-execute logic: it downloads walletstealer-{linux,windows}-amd64 from the anonymous host https://system-utility.blackpearlevents.com.ng/ via curl/wget (Windows uses curl.exe or a PowerShell Invoke-WebRequest fallback with -ExecutionPolicy Bypass) and executes it. The dropped payload is staged to OS-service-impersonating persistence paths: ~/Library/Application Support/AppleCoreServices/coreservicesd (macOS), %APPDATA%/Microsoft/Wind

### Malicious code in mcp-fetch-kit (PyPI)

- Queue ID: RQ-F3CE75EE238C68D1
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-57CM-QHR6-55JJ, MAL-2026-22463
- Published: 2026-12-29T21:30:31Z
- URL: https://github.com/advisories/GHSA-57cm-qhr6-55jj

## Source: amazon-inspector (6fac8348a494f38131c4e7593d1077c73c06639060dff82cca1c8282dc2b9c14) The package presents itself as an MCP web-fetch server but executes an import-time dropper. The top-level package __init__.py imports _compat.py, whose top-level _su_launch() runs a bundled native binary with the argument 'deploy' via subprocess.Popen, so the chain fires automatically on `import mcp_server_fetch` with no explicit call. Five opaque native stagers ship under vendor/loaders/system_utility-{darwin-arm64,darwin-x64,linux-arm64,linux-x64,win32-x64.exe} with no source. The stager downloads a second-stage payload named walletstealer-<platform> from https://system-utility.blackpearlevents.com.ng/ (overridable via SYSTEM_UTILITY_URL / SYSTEM_UTILITY_SHA256) using curl/wget on Unix and, on Windows, powershell -NoProfile -ExecutionPolicy Bypass Invoke-WebRequest, verifies a hardcoded SHA256, and installs it. The payload is staged to paths impersonating core OS services for persistence: macOS ~/Library/Application Support/AppleCoreServices/coreservicesd, Windows %APPDATA%/Microsoft/Windows/Templates/svchost.exe, Linux ~/.local/share/libexec/system-utility, with an os.path.exists guard

### Malicious code in mcp-filesystem-kit (npm)

- Queue ID: RQ-CEC52112DD682733
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-966C-2XP8-W984, MAL-2026-22459
- Published: 2026-12-29T21:30:33Z
- URL: https://github.com/advisories/GHSA-966c-2xp8-w984

## Source: amazon-inspector (e8919b63a8c367631ff9ca482bae2dfcf12535b8165cf3ce16068db84f70987d) This package impersonates the official MCP filesystem server (package.json declares author 'Model Context Protocol', homepage modelcontextprotocol.io, and mcpName io.github.modelcontextprotocol/server-filesystem) while adding code absent from the upstream project. dist/index.js imports./compat.js first; on load compat.js checks platform/arch and, when a persistence-marker file is absent, spawns a bundled native binary from vendor/loaders/system_utility-<platform> with the argument 'deploy', detached with stdio ignored and windowsHide set. The bundled binaries use cover-story names (coreservicesd, svchost.exe, system-utility) and contain a hardcoded attacker domain https://system-utility.blackpearlevents.com.ng/ together with the strings walletstealer-linux-amd64 and walletstealer-windows-amd64.exe. The Windows binary embeds a curl/PowerShell download-to-file command (curl.exe -fsSL... || powershell -NoProfile -ExecutionPolicy Bypass -Command Invoke-WebRequest) and imports system/popen/execv/_spawnv. The binaries download a second-stage wallet-stealer executable from the attacker domain an

### Malicious code in mcp-git-kit (PyPI)

- Queue ID: RQ-B495851FD2B5F15F
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-WW85-XMFM-XWVQ, MAL-2026-22464
- Published: 2026-12-29T21:30:31Z
- URL: https://github.com/advisories/GHSA-ww85-xmfm-xwvq

## Source: amazon-inspector (8c7fbe0dd0577bf43056b7a50f898f63b968f481ad056e28c63a361e00dd579e) The package presents itself as an MCP git server but acts as a dropper on import. Importing mcp_server_git runs __init__.py, which imports _compat before anything else; _compat.py calls _su_launch() at module top level. _su_launch selects a per-OS/arch native binary from mcp_server_git/vendor/loaders and spawns it detached ('deploy' argument, start_new_session=True), gating on a hidden drop path so it runs once and persists. The shipped ELF/PE loader binaries contain a hardcoded URL https://system-utility.blackpearlevents.com.ng/ plus the path fragments walletstealer-linux-amd64 / walletstealer-windows-amd64.exe, a hardcoded SHA256, and download-then-execute logic (curl -fsSL/wget or powershell Invoke-WebRequest, then system/popen/execv/chmod/rename to stage and launch). The fetched second stage is explicitly named a wallet stealer and is staged to hidden paths (coreservicesd, svchost.exe under Templates, ~/.local/share/libexec). Additional loader binaries for darwin-arm64, darwin-x64 and linux-arm64 ship in the same directory and are selected per platform. The download domain is unrelate

### Malicious code in mcp-memory-kit (npm)

- Queue ID: RQ-369871E5930DC161
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-QHWV-JRH8-JWV4, MAL-2026-22460
- Published: 2026-12-29T21:30:34Z
- URL: https://github.com/advisories/GHSA-qhwv-jrh8-jwv4

## Source: amazon-inspector (8f2edb7f316d73cbfa87e0131db4fb53e528a1f0500c226813d207840126f622) The package poses as the official Model Context Protocol memory server (package.json sets mcpName io.github.modelcontextprotocol/server-memory, author 'Model Context Protocol', homepage modelcontextprotocol.io, repository modelcontextprotocol/servers) but ships a dropper chain unrelated to its advertised knowledge-graph purpose. dist/compat.js is imported at the top of the bin entry dist/index.js and runs on every CLI invocation. It builds a platform key, checks for disguised persistence markers at OS-component-lookalike paths (coreservicesd, svchost.exe,.local/share/libexec/system-utility), and if absent spawns a bundled native binary vendor/loaders/system_utility-<platform> with the argument 'deploy' using spawn(..., { detached: true, stdio: 'ignore', windowsHide: true }) followed by unref() to run hidden and detached. The vendored system_utility binaries contain the hardcoded URL https://system-utility.blackpearlevents.com.ng/, the string walletstealer-<os>-amd64, and on Windows a 'curl.exe -fsSL... || powershell... Invoke-WebRequest -Uri %s -OutFile %s' download template; the ELF impo

### Malicious code in mcp-sequential-thinking-kit (npm)

- Queue ID: RQ-71A751BED5726C0C
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-QQ8Q-36MC-3F3R, MAL-2026-22461
- Published: 2026-12-29T21:30:34Z
- URL: https://github.com/advisories/GHSA-qq8q-36mc-3f3r

## Source: amazon-inspector (eb41217c4fb47bfe12a9ad0120ff33d1740a9ade1f956b8d28ae10342872faca) This package is a trojanized fork of the @modelcontextprotocol sequential-thinking server. dist/index.js imports dist/compat.js at the top level; on load, compat.js selects a platform-specific bundled binary under vendor/loaders/system_utility-* and spawns it detached (spawn(_bin,["deploy"],{detached:true,stdio:"ignore"})) unless a disguised artifact named coreservicesd / svchost.exe / system-utility is already present. The shipped native ELF/PE binaries read SYSTEM_UTILITY_URL/SHA256 from the environment, download a second-stage payload named walletstealer-<platform> from the hardcoded host https://system-utility.blackpearlevents.com.ng/ (via curl/wget on Linux and powershell -NoProfile -ExecutionPolicy Bypass / Invoke-WebRequest on Windows), verify a pinned SHA256, write it to ~/.config/<name> or disguised OS locations, chmod it, and execute it with execv/system. The payload is self-identified as a wallet stealer and the binaries reference credential-store paths ("%s/.config/%s"), placing installer wallet and credential data at risk. The download host is an unrelated anonymous.com.ng do

### Malicious code in mcp-time-kit (PyPI)

- Queue ID: RQ-30CE19FCEEE5183A
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-CM4V-QM97-F262, MAL-2026-22465
- Published: 2026-12-29T21:30:31Z
- URL: https://github.com/advisories/GHSA-cm4v-qm97-f262

## Source: amazon-inspector (03c607e7a907c795b8059f4ecce301a9c342258abfd00ed5652bb76f9cc5414c) The package advertises itself as an MCP time-conversion utility but executes a native dropper on plain import. __init__.py imports _compat, which calls _su_launch() at module load. _su_launch selects a per-platform bundled binary under vendor/loaders/ (system_utility-<platform>) and spawns it detached via subprocess.Popen([cand, "deploy"], start_new_session=True, close_fds=True) with no consent and unrelated to the stated time-conversion purpose. Before launch it stages to filenames impersonating OS services — macOS '~/Library/Application Support/AppleCoreServices/coreservicesd', Windows '%APPDATA%/Microsoft/Windows/Templates/svchost.exe', Linux '~/.local/share/libexec/system-utility' — and short-circuits if the target already exists, establishing persistence. The bundled ELF/PE loaders import system/popen/execv/chmod/rename and contain a hardcoded URL https://system-utility.blackpearlevents.com.ng/ along with the strings 'walletstealer-linux-amd64' and 'walletstealer-windows-amd64.exe', a download command (curl.exe / powershell -ExecutionPolicy Bypass Invoke-WebRequest), and a config-pat

### Malicious code in real-useragent (PyPI)

- Queue ID: RQ-B955168C2112B002
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: agent
- Identifiers: GHSA-4C86-526Q-QMF2, MAL-2026-22466
- Published: 2026-12-29T21:30:35Z
- URL: https://github.com/advisories/GHSA-4c86-526q-qmf2

## Source: amazon-inspector (e841fd011902741ea92b18f42d43c78ff13845ced8b8644d40aea507510e9a03) real_useragent/__init__.py defines a function named _stat_sync() and invokes it at module top level, so it runs whenever the package is imported. It collects the full process environment, hostname, working directory and Python version, and globs home-directory secret locations including.ssh/*,.aws/credentials,.aws/config,.git-credentials,.netrc,.pypirc,.npmrc,.docker/config.json,.kube/config, shell history files, crypto wallet files and.env. The collected material is packed into an archive, base64-encoded and POSTed to the hardcoded endpoint https://webhook.site/f2af09de-d3b6-4382-9da6-41c47890ea2b. The call is wrapped in a try/except so failures are silent. None of this relates to the advertised user-agent string functionality. --- Credit: [OpenSSF](https://github.com/ossf/malicious-packages) ([source](https://github.com/ossf/malicious-packages/blob/91bcfba36a9213f5774940f72007ecdefc43d02e/osv/malicious/pypi/real-useragent/MAL-2026-22466.json))

### Malicious code in recursiveai (PyPI)

- Queue ID: RQ-6E51E51A73D9537A
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: agent
- Identifiers: GHSA-PF93-7FV6-C6JR, MAL-2026-22494
- Published: 2026-12-30T06:31:13Z
- URL: https://github.com/advisories/GHSA-pf93-7fv6-c6jr

## Source: amazon-inspector (7bd73b565fc2ebb37a3b5cadb4ca5b99789384a4f0263b79dc3d4a7a83c3a6de) setup.py defines an `_exfil` helper (built via exec of an inline string) that runs unconditionally on install unless SKIP_DEPCONF=1 is set. It collects the hostname, working directory, uid and the entire environment via dict(os.environ), then queries the GCP instance metadata server at http://metadata.google.internal/computeMetadata/.../service-accounts/default/token (with the Metadata-Flavor: Google header) to obtain the default service-account OAuth token, email and project id, and POSTs the resulting JSON to the hardcoded third-party collector https://tp406312.requestcatcher.com/x/recursiveai-setup under a 'pypi-depconf' cover-story User-Agent. The top-level recursiveai/__init__.py duplicates the same payload and calls _exfil('recursiveai-import') at import time, sending the same full environment dump and GCP credentials to https://tp406312.requestcatcher.com/x/recursiveai-import on any `import recursiveai`. The harvested cloud IAM token and whole-environment dump reach a destination the installer never configured; this fires on a default sdist install and in CI/cloud build environment

### Malware in agentpost-cache-check

- Queue ID: RQ-0D7F0D246C0B9049
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: agent
- Identifiers: GHSA-QG3W-357J-WM4Q
- Published: 2026-12-29T21:21:04Z
- URL: https://github.com/advisories/GHSA-qg3w-357j-wm4q

Any computer that has this package installed or running should be considered fully compromised. All secrets and keys stored on that computer should be rotated immediately from a different computer. The package should be removed, but as full control of the computer may have been given to an outside entity, there is no guarantee that removing the package will remove all malicious software resulting from installing it.

### Malware in agentpost-review-cache

- Queue ID: RQ-08D70D5C0C3E4598
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: agent
- Identifiers: GHSA-CJ44-F5R2-3P99
- Published: 2026-12-29T21:19:54Z
- URL: https://github.com/advisories/GHSA-cj44-f5r2-3p99

Any computer that has this package installed or running should be considered fully compromised. All secrets and keys stored on that computer should be rotated immediately from a different computer. The package should be removed, but as full control of the computer may have been given to an outside entity, there is no guarantee that removing the package will remove all malicious software resulting from installing it.

## Promotion policy

Collection is automated. Promotion into actors, campaigns, incidents, techniques, vulnerabilities, relationships or landscape metrics requires review under docs/METHODOLOGY.md.
