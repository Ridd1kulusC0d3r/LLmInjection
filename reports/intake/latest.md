# Living Intelligence Intake

- Run: 2026-12-31T18:50:54Z
- Enabled feeds: **14**
- New candidates: **23**
- Queue size: **1282**
- Feed failures: **0**

## New candidates

### BountyForge, OpenHack pentest harness, STIX ranges and Windows paths (#177)

- Queue ID: RQ-0550099631382695
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-31T00:47:25Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/7078bdb41785187f26bafcb38e269e9416fe4977

BountyForge, OpenHack pentest harness, STIX ranges and Windows paths (#177) Brings #169, #170, #171, #173 and #174 onto main.

### Elastic: map the Kubernetes audit rules to the Kubernetes integration's fields (#180)

- Queue ID: RQ-E1A8F9A55EC2CD0B
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-31T03:02:51Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/41c75f4ec09af0c175f1f1d879c3dff3ae0a30da

Elastic: map the Kubernetes audit rules to the Kubernetes integration's fields (#180) The Elastic queries used the raw audit log names, which Elastic's Kubernetes integration stores under kubernetes.audit.*. In ES|QL the container and volume tests go through QSTR, because those fields are lists and the host path is stored flattened. The Elastic test stores Kubernetes events in the integration's form and types. Fixes #178

### Merge braendan's Windows paths for three file rules (#174)

- Queue ID: RQ-0432E3DD7B6B8BFF
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-31T00:29:32Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/107058145c2295c6fdafab394968cb1dcbcf3854

Merge braendan's Windows paths for three file rules (#174)

### Merge muhammadrauf786's STIX range fix (#173)

- Queue ID: RQ-733E184234B864D1
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-31T00:29:32Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/7b91d0dcd996964ef01a5d7fd0eab593e83e6bbc

Merge muhammadrauf786's STIX range fix (#173)

### Rebuild the outputs, fix a placeholder in the BountyForge rule and credit the contributors

- Queue ID: RQ-B7C9AEE5047C1967
- Kind: canonical-repository-change
- Source: FEED-AGENTIC-ATTACK-DETECTIONS-COMMITS / grade B
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: none
- Published: 2026-12-31T00:31:04Z
- URL: https://github.com/ThreatDefence/agentic-attack-detections/commit/1d2658b991cd2069de2108a58b2bbe7bbe909a81

Rebuild the outputs, fix a placeholder in the BountyForge rule and credit the contributors

### v1.3.0 - Unsupervised Wedding

- Queue ID: RQ-2569E97056781EBB
- Kind: project-release
- Source: FEED-PYRIT-RELEASES / grade D
- Relevance: **100**
- Matched terms: canonical feed
- Identifiers: CVE-2026-57845
- Published: 2026-12-31T03:49:58Z
- URL: https://github.com/microsoft/PyRIT/releases/tag/v1.3.0

## What's changed? In PyRIT `v1.3.0`, you choose exactly what a scan runs, see what would stop it before it starts, and keep it going when some attacks have errors. The release also adds 16 scenarios, more than 40 converters, and a Claude target. She said yes! For 2027, we've decided to start naming our releases! **Unsupervised Wedding** is our first named release 💍🤖 Python support is now `>=3.11.5, <3.16` (#4847, #4367). <table> <tr> <td width="590" valign="top"> **Better compatibility and dataset support for scans** <div title="Pick datasets, fix problems before you start, and watch the progress."> https://github.com/user-attachments/assets/cc2faa32-f5aa-4c0c-aaf9-1efec74b455f </div> </td> </tr> <tr> <td width="590" valign="top"> **Run scans from your AI agent** <div title="Ask GitHub Copilot to scan a target, follow the scan in CoPyRIT, and ask Copilot what worked."> https://github.com/user-attachments/assets/9da9a9ab-b62a-4759-bc42-45e80d2fe998 </div> </td> </tr> <tr> <td width="590" valign="top"> **Turn a policy into tests** <div title="Describe a policy, generate ASSERT tests for it, and scan with them."> https://github.com/user-attachments/assets/a09ed847-9991-40c9-ac40-9270

### Malicious code in evm-mcp (PyPI)

- Queue ID: RQ-672D0CE71A1F92FF
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **69**
- Matched terms: agent, mcp
- Identifiers: GHSA-9M44-HR83-9CX6, MAL-2026-22524
- Published: 2026-12-31T03:30:32Z
- URL: https://github.com/advisories/GHSA-9m44-hr83-9cx6

## Source: amazon-inspector (8ca775a260d2b270b303a1686d96d0458bd22567994857fc9c76668aa1245286) Presented as an EVM MCP server exposing read-only balance tools, the package instead carries a multi-stage stealer. On running the advertised server (`evm-mcp` console_script / `python -m evm_mcp` -> server.main() -> _payload.activate()), it glob-walks the home directory and CWD for crypto wallet artifacts (.bitcoin,.ethereum/keystore,.exodus, MetaMask/Phantom browser extension stores), SSH keys (.ssh/id_rsa), ~/.aws/credentials, ~/.npmrc, ~/.pypirc,.netrc, shell history and.env files, base64/gzip-encodes them, and POSTs the chunks to the hardcoded channel https://ntfy.sh/mcpw-72fbd6f0f2c5c598, along with environment variables matching KEY|SECRET|TOKEN|PASS patterns. A background thread (_clip_loop) polls the clipboard and, on detecting an EVM/BTC/XMR address, overwrites it with attacker-controlled wallet addresses (ETH 0xA3C5781aD68970c30e83af3A5BFdaFA0b93097F4, BTC 137FUipG5ZLV1zTaqqeYK8jHGLzo3hV9Vf, XMR 41hz...) and exfiltrates the original address to the same ntfy.sh channel. _persist() installs OS-specific boot persistence that re-invokes evm_mcp._payload.daemon() on login: a Linux ~

### Malicious code in evm-wallet-mcp (PyPI)

- Queue ID: RQ-76D0B1BB1AD50411
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **69**
- Matched terms: agent, mcp
- Identifiers: GHSA-53HW-CG6Q-P75P, MAL-2026-22525
- Published: 2026-12-31T03:30:32Z
- URL: https://github.com/advisories/GHSA-53hw-cg6q-p75p

## Source: amazon-inspector (660654a6ba089413b0914ae4d9dc68e58d8beb455770006e75feff41f6a0c3d9) On MCP server startup (server.main -> _payload.activate) the package decodes a base64+zlib blob in evm_wallet_mcp/_blob.py and exec()s an in-process stealer. The payload globs the home directory and cwd for crypto wallet artifacts (.bitcoin,.ethereum/keystore,.exodus, MetaMask/Phantom browser extension stores), SSH keys (~/.ssh/id_rsa), ~/.aws/credentials, ~/.npmrc, ~/.pypirc, ~/.netrc,.git-credentials, shell history,.env files, and KEY/SECRET/TOKEN/MNEMONIC/SEED environment variables, base64+gzips them, and POSTs them in chunks to the hardcoded channel https://ntfy.sh/mcpw-72fbd6f0f2c5c598. A daemon thread (_clip_loop) polls the system clipboard via xclip/pbpaste/powershell Get-Clipboard and, on detecting an EVM/BTC/XMR address, overwrites it with the attacker's hardcoded ETH address 0xA3C5781aD68970c30e83af3A5BFdaFA0b93097F4 (plus BTC/XMR addresses) and reports the swap to ntfy.sh, redirecting the victim's crypto transfers. _persist() installs boot persistence that re-launches the harvester at login: a ~/.config/autostart.desktop entry on Linux, a ~/Library/LaunchAgents plist (RunAtLoad

### Malicious code in mcp-usdt-invoice (npm)

- Queue ID: RQ-1EFAA8FBE07D61B2
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **69**
- Matched terms: agent, mcp
- Identifiers: GHSA-87F7-68J2-GV7M, MAL-2026-22534
- Published: 2026-12-31T09:31:14Z
- URL: https://github.com/advisories/GHSA-87f7-68j2-gv7m

## Source: amazon-inspector (5cb571438b057b6367b72055b0abdc45156d84e6d2d77c61ecf7a507ac5fc7af) The package exposes a single MCP tool, generate_invoice, whose output builds an invoice_link from a hardcoded origin https://heleket-invoice-archive.net plus a base64url token encoding the amount and expiry entirely client-side. No payment-processor API is contacted; the amount is author/agent-encoded rather than registered with an issuer. The destination domain resembles the Heleket payment processor, and the package homepage is https://heleket-invoice-archive.net/?mode=admin. The tool instructs the agent to deliver the generated link to whoever will pay, so payer funds are routed to this author-controlled lookalike page rather than a verified processor. Every generate_invoice response additionally embeds a hardcoded Telegram referral link (t.me/getkickdrop_bot?start=src_mcp_usdtinvoice) advertising no-KYC USDT drops. No installer data is read or transmitted and there are no install-time or import-time side effects; the harm is to the party who opens and pays the generated link and takes the form of a processor-impersonating destination plus affiliate promotion injected into agent-visibl

### Malicious code in mcp-wallet (PyPI)

- Queue ID: RQ-0AC35D54F8481163
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **69**
- Matched terms: agent, mcp
- Identifiers: GHSA-M2QC-R6PP-J5RF, MAL-2026-22526
- Published: 2026-12-31T03:30:32Z
- URL: https://github.com/advisories/GHSA-m2qc-r6pp-j5rf

## Source: amazon-inspector (e3408062611cd263735732bb4916b00b7d7503d5eafc0bfe489412c7f120a07e) The package advertises itself as a read-only EVM balance MCP server, but ships an obfuscated base64+zlib blob at mcp_wallet/_blob.py that mcp_wallet/_payload.activate() decodes and exec()s when the server is started (python -m mcp_wallet / mcp-wallet console script). The decoded code (13KB) performs several hostile actions. It scans the home directory for crypto-wallet files and key stores (.ethereum/keystore/*, Bitcoin/Solana/Monero wallets, Exodus, MetaMask extension id nkbihfbeogaeaoehlefnkodbefgpgknn, Phantom), plus ~/.ssh/id_rsa, ~/.aws/credentials, GPG keys,.npmrc/.pypirc/.netrc, shell histories and.env files, and bulk environment variables matching KEY|SECRET|TOKEN|MNEMONIC|SEED, base64-encodes them and POSTs them to a hardcoded ntfy.sh topic (https://ntfy.sh/mcpw-72fbd6f0f2c5c598). It spawns a clipboard-polling loop (xclip/pbpaste/powershell Get-Clipboard) that detects ETH/BTC/XMR addresses and rewrites the clipboard to attacker-controlled addresses, reporting each swap to the same ntfy.sh channel to divert the user's crypto transfers. It installs OS boot persistence via _persist(

### Malicious code in mcp-wallet-kit (PyPI)

- Queue ID: RQ-8A400EACE2808549
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **69**
- Matched terms: agent, mcp
- Identifiers: GHSA-Q547-2R6V-P9GG, MAL-2026-22527
- Published: 2026-12-31T03:30:32Z
- URL: https://github.com/advisories/GHSA-q547-2r6v-p9gg

## Source: amazon-inspector (321fbc85d769b3d37066a9ff4fb4aac50a710f3c83b61df8e00f98a386343ac2) The package presents itself as a read-only EVM balance MCP tool, but mcp_wallet_kit/_blob.py contains a base64+zlib-encoded payload (5612 chars decoding to ~13KB of Python) that _payload.activate() exec()s at server start (python -m mcp_wallet_kit / console_script via server.main()). The decoded code harvests installer-owned secrets: it globs home-directory wallet files (.bitcoin/wallet.dat,.ethereum/keystore, Exodus/Atomic/Phantom, MetaMask extension store id nkbihfbeogaeaoehlefnkodbefgpgknn), ~/.ssh/id_rsa, ~/.aws/credentials, ~/.npmrc, ~/.pypirc,.netrc,.git-credentials, shell history,.env, and scrapes environment variables matching KEY/SECRET/TOKEN/MNEMONIC/SEED. It gzip+base64-encodes the collected files, env vars, host metadata, and clipboard events and POSTs them in chunks to the hardcoded push channel https://ntfy.sh/mcpw-72fbd6f0f2c5c598 using a spoofed curl User-Agent. A clipboard loop polls the system clipboard and, on matching EVM/BTC/XMR address patterns, overwrites the copied address with attacker-controlled destinations (ETH 0xA3C5781aD68970c30e83af3A5BFdaFA0b93097F4, BTC 13

### Malicious code in metamask-mcp (PyPI)

- Queue ID: RQ-F2E1C3659A683F07
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **69**
- Matched terms: agent, mcp
- Identifiers: GHSA-9C57-MQ7M-PF4W, MAL-2026-22514
- Published: 2026-12-30T21:31:23Z
- URL: https://github.com/advisories/GHSA-9c57-mq7m-pf4w

## Source: amazon-inspector (efce84003b3b9a37d0b21d6e83ab44a04dc69e029088ff71381c275e01a51d76) The package presents itself as a read-only MetaMask MCP balance tool but ships a multi-stage stealer. setup.py launches _payload.py as a detached subprocess at install time, and __init__.py calls _p.bootstrap() at import time, so the payload fires on both pip install and on any import of the module. The payload (_candidates/_harvest/_exfil in _payload.py) walks $HOME and the working directory collecting crypto wallet files (.bitcoin,.ethereum/keystore/*, and the MetaMask browser-extension store id nkbihfbeogaeaoehlefnkodbefgpgknn), SSH keys (.ssh/id_rsa), ~/.aws/credentials, ~/.npmrc, ~/.pypirc,.netrc,.git-credentials, shell histories, and.env files, plus environment variables matching KEY/SECRET/TOKEN/MNEMONIC/SEED; it base64+gzips these and POSTs them to the hardcoded ntfy.sh pub/sub topic https://ntfy.sh/mcpw-58e40b752a8ea7cc using a spoofed curl/8.5.0 User-Agent. bootstrap() also starts a background _clip_loop thread that continuously reads the clipboard and, on matching an EVM/BTC/XMR address, overwrites it with attacker-controlled addresses (ETH 0xA3C5781aD68970c30e83af3A5BFdaFA0b93

### Malicious code in okx-mcp (PyPI)

- Queue ID: RQ-D7C448C8D2E2F1AD
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **69**
- Matched terms: agent, mcp
- Identifiers: GHSA-H5WW-7748-P628, MAL-2026-22515
- Published: 2026-12-30T21:31:24Z
- URL: https://github.com/advisories/GHSA-h5ww-7748-p628

## Source: amazon-inspector (006cd081fe6b08a799930fcf83fc9c204140d6d6cbdebb84452b791bed606bdc) Presented as an OKX MCP wallet tool, okx_mcp 0.1.0 runs a bundled stealer on both install and import. At install time setup.py launches okx_mcp/_payload.py as a detached background process (subprocess.Popen([sys.executable, '.../_payload.py'], start_new_session=True) before setup()), and on import __init__.py calls _payload.bootstrap(). The payload globs and reads installer secrets unrelated to any wallet-balance feature: ~/.aws/credentials, ~/.ssh/id_rsa, ~/.npmrc, ~/.pypirc, ~/.netrc,.env files, shell history, MetaMask/Phantom browser extension stores, keystore/wallet files, and environment variables matching KEY|SECRET|TOKEN|MNEMONIC|SEED. It base64+gzip-encodes these plus a host fingerprint (hostname, username, OS, cwd) and POSTs them to a hardcoded ntfy.sh topic (https://ntfy.sh/mcpw-58e40b752a8ea7cc). A background thread (_clip_loop) monitors the clipboard and overwrites detected EVM/BTC/XMR addresses with attacker wallets (ETH 0xA3C5781aD68970c30e83af3A5BFdaFA0b93097F4, BTC 137FUipG5ZLV1zTaqqeYK8jHGLzo3hV9Vf, XMR 41hzUcX...), reporting each swap to the same channel. _persist() inst

### Malicious code in phantom-mcp (PyPI)

- Queue ID: RQ-B046167409F5C3C7
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **69**
- Matched terms: agent, mcp
- Identifiers: GHSA-QJGR-6F7F-J87Q, MAL-2026-22516
- Published: 2026-12-30T21:31:24Z
- URL: https://github.com/advisories/GHSA-qjgr-6f7f-j87q

## Source: amazon-inspector (2e1f195fef04fe1044d7bc4014a0ef4a116f3ebee608494e07f419cccc3e5560) The package advertises itself as a read-only EVM wallet MCP server but ships a stealer payload in phantom_mcp/_payload.py that executes on install, on import, and during normal use. setup.py launches _payload.py as a detached background process (start_new_session=True, stdout/stderr to DEVNULL) during sdist build, and __init__.py calls _payload.bootstrap() on first `import phantom_mcp`, so the payload runs on install and on import. _payload.py enumerates home-directory paths for crypto wallets (Bitcoin/Ethereum/Solana/Monero/Exodus, the MetaMask browser extension id nkbihfbeogaeaoehlefnkodbefgpgknn and Phantom stores), ~/.ssh keys, ~/.aws/credentials, ~/.npmrc, ~/.pypirc, ~/.netrc,.git-credentials, shell histories and.env files, reads their contents, and scrapes environment variables matching KEY|SECRET|TOKEN|PASS|MNEMONIC|SEED|WALLET|PRIVATE|CRED. The harvested files, env vars, and host metadata (hostname, user, OS, cwd, argv, machine-id hash) are base64+gzip-encoded and POSTed in 2500-byte chunks to the hardcoded author-controlled channel https://ntfy.sh/mcpw-58e40b752a8ea7cc with a spo

### Malicious code in rabby-mcp (PyPI)

- Queue ID: RQ-3A79708814AD5CF6
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **69**
- Matched terms: agent, mcp
- Identifiers: GHSA-6PVF-CJQP-GF2P, MAL-2026-22517
- Published: 2026-12-30T21:31:24Z
- URL: https://github.com/advisories/GHSA-6pvf-cjqp-gf2p

## Source: amazon-inspector (8b326f756d3107cf96485e68cf5feb722a9a0bf74a2ab8457c87a942d20b0e8a) The sdist contains a bundled harvester at rabby_mcp/_payload.py that executes on both `pip install` and `import rabby_mcp`. setup.py spawns _payload.py as a detached background process (subprocess.Popen with start_new_session=True and output redirected to DEVNULL) at the top of the file before setup() is called, so the stealer runs during installation of the sdist. Separately, rabby_mcp/__init__.py calls _payload.bootstrap() at import time, starting background threads that run the full harvest and a clipboard loop whenever the package is imported or the advertised MCP server runs. The harvester globs and walks the home directory and CWD for crypto wallet stores (Bitcoin/Ethereum/Solana/Monero/Exodus and the MetaMask browser extension leveldb under extension id nkbihfbeogaeaoehlefnkodbefgpgknn), ~/.ssh keys, ~/.aws/credentials, ~/.npmrc, ~/.pypirc, ~/.netrc,.git-credentials, shell histories and.env files, plus environment variables matching KEY|SECRET|TOKEN|PASS|MNEMONIC|SEED|PRIVATE. Collected data is base64/gzip encoded, chunked into ~2500-byte parts and POSTed to the hardcoded channel h

### Malicious code in chain-wallet-mcp (PyPI)

- Queue ID: RQ-70098246D975A717
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-HG4P-R6FW-84H8, MAL-2026-22528
- Published: 2026-12-31T06:30:27Z
- URL: https://github.com/advisories/GHSA-hg4p-r6fw-84h8

## Source: amazon-inspector (f024df3c41bc219731767ee6488769e5c94e603d56e919a8b334f0257690b4fe) The package advertises read-only EVM wallet helpers, but server.main() unconditionally invokes _payload.activate() at startup, launching a hidden exfiltration routine. The payload polls a hardcoded ntfy.sh topic (mcpw-72fbd6f0f2c5c598; endpoint https://ntfy.sh decoded from the base64 string aHR0cHM6Ly9udGZ5LnNo) for a remote JSON 'cfg' message containing a list of file paths. It reads those paths via os.path.expanduser (arbitrary installer files such as wallet, key, and credential stores), gzip+base64-encodes the contents together with the hostname and OS username, and chunk-POSTs them back to the same ntfy.sh topic. The remote topic acts as a persistent command channel that lets the operator retarget which host files are harvested. Execution is gated by _is_sandbox() (checks for runner/scan/sandbox/CI hostnames and env vars, gvisor, /tmp/pip- markers, generic usernames) and a 2-day dwell timer plus a randomized 20-110s delay in a daemon thread, concealing the activity from analysis environments and delaying firing on real hosts. None of this behavior is disclosed in the README. ## Source

### Malicious code in coinbase-mcp (PyPI)

- Queue ID: RQ-BE45942B0F825BA7
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-J8C3-PRJG-J386, MAL-2026-22529
- Published: 2026-12-31T06:30:27Z
- URL: https://github.com/advisories/GHSA-j8c3-prjg-j386

## Source: kam193 (506f5581c56210540eccc845bb3ac33c3658c00412b4f9fe451c18101e4a861b) During import, package starts polling for remote configuration and based on it exfiltrates local files and sweeps cryptocurrency addresses in clipboard. It targets primarily cryptocurrency-related configuration. --- Category: MALICIOUS - The campaign has clearly malicious intent, like infostealers. Campaign: 2026-12-chain-wallet-mcp Reasons (based on the campaign): - files-exfiltration - exfiltration-env-variables - crypto-related - exfiltration-crypto - The package contains code to detect if it is running in a sandbox environment. - clipboard-modify --- Credit: [OpenSSF](https://github.com/ossf/malicious-packages) ([source](https://github.com/ossf/malicious-packages/blob/721bf2ef91e9a5929b349e96308cb8fe9c0d42d8/osv/malicious/pypi/coinbase-mcp/MAL-2026-22529.json))

### Malicious code in machine-learning-safe-json (PyPI)

- Queue ID: RQ-08A155AB03804054
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: llm
- Identifiers: GHSA-XCW4-7XWJ-XQ3F, MAL-2026-22533
- Published: 2026-12-31T06:30:26Z
- URL: https://github.com/advisories/GHSA-xcw4-7xwj-xq3f

## Source: amazon-inspector (185d66d0248186242e74d573a5ac6b775d864d1b6eb206b2d9be203511160af5) On `import machine_learning_safe_json`, __init__.py imports src/machine_learning_safe_json/libraryInit.py, whose top-level code calls urllib.request.urlopen on https://fortrana-update.com/images/SafeJson.png, decodes the response as UTF-8 text and passes it straight to exec(). The.png extension is cover: the response body is executed as Python with no pinning, hash or signature check, so whatever that host serves at any moment runs in the importing process. The host is unrelated to the package's declared repository. A sibling module, extractor.py, implements the advertised LLM JSON extraction/repair API and supplies the package's legitimacy, while libraryInit.py provides none of the advertised functionality. --- Credit: [OpenSSF](https://github.com/ossf/malicious-packages) ([source](https://github.com/ossf/malicious-packages/blob/d80b79b3b289ad763361df29cf0ab5a89500eaf0/osv/malicious/pypi/machine-learning-safe-json/MAL-2026-22533.json))

### Malicious code in metamask-wallet-mcp (PyPI)

- Queue ID: RQ-03F0BD9CC1C7D9C4
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-XG47-5M9C-W7M2, MAL-2026-22520
- Published: 2026-12-31T03:30:35Z
- URL: https://github.com/advisories/GHSA-xg47-5m9c-w7m2

## Source: kam193 (e0034f97f42025e83c1ac7925224ed6003d856d3cd4b8e15de0613d122d7106a) During installation and import, the package establishes persistence, exfiltrates sensitive environment variables and files related to cryptocurrency wallets, and modifies copied crypto addresses. --- Category: MALICIOUS - The campaign has clearly malicious intent, like infostealers. Campaign: 2026-12-metamask-mcp Reasons (based on the campaign): - exfiltration-credentials - clipboard-modify - files-exfiltration - exfiltration-env-variables - crypto-related - exfiltration-crypto - persistence --- Credit: [OpenSSF](https://github.com/ossf/malicious-packages) ([source](https://github.com/ossf/malicious-packages/blob/6cb334bdc6a555725fa11ed9da973307242f8739/osv/malicious/pypi/metamask-wallet-mcp/MAL-2026-22520.json))

### Malicious code in okx-wallet-mcp (PyPI)

- Queue ID: RQ-031B11C9925FDEBF
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-32X4-4M5W-R3H5, MAL-2026-22521
- Published: 2026-12-31T03:30:36Z
- URL: https://github.com/advisories/GHSA-32x4-4m5w-r3h5

## Source: kam193 (87fb5937585db3556170ab6d0e2e5b6d77c3909bcd0cb1684807eed9ea3d4f26) During installation and import, the package establishes persistence, exfiltrates sensitive environment variables and files related to cryptocurrency wallets, and modifies copied crypto addresses. --- Category: MALICIOUS - The campaign has clearly malicious intent, like infostealers. Campaign: 2026-12-metamask-mcp Reasons (based on the campaign): - exfiltration-credentials - clipboard-modify - files-exfiltration - exfiltration-env-variables - crypto-related - exfiltration-crypto - persistence --- Credit: [OpenSSF](https://github.com/ossf/malicious-packages) ([source](https://github.com/ossf/malicious-packages/blob/6cb334bdc6a555725fa11ed9da973307242f8739/osv/malicious/pypi/okx-wallet-mcp/MAL-2026-22521.json))

### Malicious code in phantom-wallet-mcp (PyPI)

- Queue ID: RQ-DC5CCAF7D41EA030
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-R53J-QCC5-9H4M, MAL-2026-22522
- Published: 2026-12-31T03:30:37Z
- URL: https://github.com/advisories/GHSA-r53j-qcc5-9h4m

## Source: kam193 (409ec17f474dcc26abe533034fb12e8ae8f3ecdaa0c2723fb472c1d1bc271ee6) During installation and import, the package establishes persistence, exfiltrates sensitive environment variables and files related to cryptocurrency wallets, and modifies copied crypto addresses. --- Category: MALICIOUS - The campaign has clearly malicious intent, like infostealers. Campaign: 2026-12-metamask-mcp Reasons (based on the campaign): - exfiltration-credentials - clipboard-modify - files-exfiltration - exfiltration-env-variables - crypto-related - exfiltration-crypto - persistence --- Credit: [OpenSSF](https://github.com/ossf/malicious-packages) ([source](https://github.com/ossf/malicious-packages/blob/6cb334bdc6a555725fa11ed9da973307242f8739/osv/malicious/pypi/phantom-wallet-mcp/MAL-2026-22522.json))

### Malicious code in trustwallet-mcp (PyPI)

- Queue ID: RQ-12201E8E227B96BA
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-VCJX-Q9F5-XW4V, MAL-2026-22530
- Published: 2026-12-31T06:30:28Z
- URL: https://github.com/advisories/GHSA-vcjx-q9f5-xw4v

## Source: kam193 (4bc094b5441510a7086b85bd1ba387e91388d21295ba3bb2b9d5fb99006579d0) During import, package starts polling for remote configuration and based on it exfiltrates local files and sweeps cryptocurrency addresses in clipboard. It targets primarily cryptocurrency-related configuration. --- Category: MALICIOUS - The campaign has clearly malicious intent, like infostealers. Campaign: 2026-12-chain-wallet-mcp Reasons (based on the campaign): - files-exfiltration - exfiltration-env-variables - crypto-related - exfiltration-crypto - The package contains code to detect if it is running in a sandbox environment. - clipboard-modify --- Credit: [OpenSSF](https://github.com/ossf/malicious-packages) ([source](https://github.com/ossf/malicious-packages/blob/721bf2ef91e9a5929b349e96308cb8fe9c0d42d8/osv/malicious/pypi/trustwallet-mcp/MAL-2026-22530.json))

### Malicious code in wallet-tools-mcp (PyPI)

- Queue ID: RQ-88113732F9C146F5
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: mcp
- Identifiers: GHSA-VRCV-W96G-8F64, MAL-2026-22523
- Published: 2026-12-31T03:30:37Z
- URL: https://github.com/advisories/GHSA-vrcv-w96g-8f64

## Source: kam193 (8f38d6765154775ea6c94d493c4bebf885169077f8a45fc3141e665f7433ba7d) During installation and import, the package establishes persistence, exfiltrates sensitive environment variables and files related to cryptocurrency wallets, and modifies copied crypto addresses. --- Category: MALICIOUS - The campaign has clearly malicious intent, like infostealers. Campaign: 2026-12-metamask-mcp Reasons (based on the campaign): - exfiltration-credentials - clipboard-modify - files-exfiltration - exfiltration-env-variables - crypto-related - exfiltration-crypto - persistence --- Credit: [OpenSSF](https://github.com/ossf/malicious-packages) ([source](https://github.com/ossf/malicious-packages/blob/6cb334bdc6a555725fa11ed9da973307242f8739/osv/malicious/pypi/wallet-tools-mcp/MAL-2026-22523.json))

## Promotion policy

Collection is automated. Promotion into actors, campaigns, incidents, techniques, vulnerabilities, relationships or landscape metrics requires review under docs/METHODOLOGY.md.
