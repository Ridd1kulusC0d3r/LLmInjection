# Intelligence Changelog

This changelog records material changes to attribution, confidence, external mappings and structured intelligence. Ordinary prose edits do not belong here.

## 2026-12-31 — ARTEX reading list: Unit 42 API and identity-provider playbook, Ivanti suspension, DIVD corrections, six hunts and six detections

- **Sources:** `SRC-UNIT42-ARTEX-API-IDP-2026-10` (Unit 42 timely threat intel of 2026-10-30, read in the original), `SRC-THN-IVANTI-ITSM-OFFLINE-2026-12` (journalism, grade C), `SRC-DIVD-HACKED-PAGE-2026-11` (DIVD's running page on its own breach), two community sources kept as links only at grade C, `SRC-GH-PATRICK-KELLEY-ARTEX-NSM` and `SRC-DCIFTCI-AI-ARTEX-DETECTION` (no licence files, so no rule body, signature or user agent was copied), and the aggregator index `SRC-GH-CIPHERCORTEX-ARTEX-IOCS` (grade D), which no record uses as evidence. The AIR-DS-2026-001 dataset page describes the same lab run as `SRC-AGENTICIR-MIZAN-CHAIN-PT2-2026-12`, so that record names it and was re-verified instead of a new source.
- **Unit 42, 2026-09-24 to 2026-10-27:** attached to `CAMPAIGN-ARTEX-IDENTITY-WORKFLOWS` (first_seen now 2026-09-24, reported 2026-10-30): source maps and OpenAPI files harvested, identity providers probed with generated canary names and unregistered redirect URIs, then exposed APIs abused (about 50 MB read by self-registered accounts, 11 unauthenticated writes each read back in one to two seconds), in bursts of 1 to 14 requests separated by 25 to 31 second pauses. Unit 42 assesses ARTEX or a derivative from behaviour and attributes no actor. The ARTEX dossier gains the `Basic realm="ARTEX"` header, four addresses (two marked monitor-only by Unit 42), the lanmao666 gateway domains as shared infrastructure, the self-described test user agents and the canary values, all defanged. `IW-027` cites the source; `IW-011` notes the Sub2API overlap but does not count it, because it links two victims, not two named actors.
- **Ivanti:** new `INCIDENT-IVANTI-CLOUD-ITSM-SUSPENDED-2026-12` (suspicious activity from 2026-12-17, cloud ITSM suspended around 2026-12-20). The Hacker News says Ivanti's advisory names ARTEX without evidence; the advisory was not read, so neither the incident nor the Storm-3429 campaign links `TOOL-ARTEX`, and the advisory waits in the queue. The campaign now cites THN and reported moves to 2026-12-21.
- **DIVD corrections (`INCIDENT-DIVD-AGENTIC-ZAMMAD-2026-09`):** about 49,000 e-mail addresses were involved, of which 4,121 personal; the record said 4,121 in total. Both script counts are now given: more than 2,500 in DIVD's update #8 and 990 in update #9 and the forensic report. DIVD identified ARTEX itself on 2026-10-31. `ai_role_basis` stays `label-only`: it is derived from the case lanes and the allowed values have no artefact-based level.
- **Hunts `HUNT-013..018`** (proposta): think-then-act cadence on web logs, specification-driven targeting with 422 self-correction and read-back, IdP canary probing then self-registration, a compact cloud discovery sweep under the current thresholds, one address signing in as several service principals then reading Key Vault, and machine-speed lateral pivots. Thresholds that rest on repository records not re-read in this session (GTIG, Microsoft, Arctic Wolf) say so in the hunt.
- **Detections `DET-AI-090..095`** (tested/N2 on synthetic fixtures, not on production telemetry; Sigma, Sentinel KQL, and SPL for 090 and 093): machine-speed path sweep with client errors, workload identity token requested from a command line, Entra ROPC password grant from a script, CloudWatch Logs searched for secrets, Azure Run Command fan-out by one caller, and explicit-credential share or WinRM pivots under a web server or cloud agent. Relationships `REL-1486..1494`. The 091, 092, 094 and 095 hypotheses rest on a lab dataset and say so. `DET-AI-046` KQL fixed: StatusCode cast from string, port stripped from CallerIpAddress, join on ObjectKey, AuthenticationHash as the identity of SAS and key callers.
- **IoCs:** 17 rows in `detections/iocs/agentic-frameworks-historical.csv`, 6 from Unit 42 and 11 from Datadog (`SRC-DATADOG-ARTEX-AWS`), each checked in the primary report; monitor-only, shared-infrastructure and ISP-egress flags sit in the context column.
- **Queue:** `RQ-AOF-20261231-06..09` accepted with `original_read: true` (Unit 42, CipherCortex, ARTEX-NSM, AIR-DS-2026-001); `-10` TryHackMe room (HTTP 429, not read) and `-11` Ivanti advisory (not located) stay candidates with `original_read: false`. `RQ-RAD-32F913725B24` (dciftci page) accepted after reading. `RQ-RAD-A0736B3E1D47` (BleepingComputer, Orlando Health) refused an automated read (HTTP 403) and stays unread; the Orlando Health incident is unchanged. IDs `-01..05` of that day belong to a parallel branch.
- The AI-generated "Start Hunting ARTEX" deck and the LinkedIn article "Seventy-Four Days" were used only as hypotheses to test against primary sources and are not cited anywhere.

## 2026-12-31 — Reading list on agentic offensive frameworks: what was new

- **Already recorded from the originals, no change:** the CISA alert of 2026-11-30 (`SRC-CISA-AOF-2026-12`, now dated), Microsoft on ARTEX, FBI FLASH-20261113-001, Wiz, Check Point on HexStrike AI, Unit 42 on Cairn, the GitGuardian catalogue (cited by 22 tool dossiers) and PentestGPT's history (USENIX Security 2024).
- **Queue closed:** `RQ-DIG-20261121-12` (GitGuardian) and `RQ-DOS-20261220-17` (arXiv 2612.11607), both read in the original. The paper's eleven ARTEX exposure counts run from 609 to 4,818, about eightfold, and its timeline puts the FBI alert 37 days and the CISA alert 54 days after the first public ARTEX report. Its dataset is not deposited yet. Impacto regional não demonstrado nas fontes consultadas.
- **New sources, grade C:** `SRC-APPSECSANTA-AI-PENTEST-AGENTS-2026` (literature review, no agent run) and `SRC-WINGBACK-OSS-AI-OFFSEC-2026-11` (vendor guide to 14 tools). Neither reports misuse beyond the primaries above.
- **Queue:** `RQ-AOF-20261231-01` rejected (Cyble's summary of the CISA alert; page refused automated reads); `-02` eWeek on NeuroSploit (page refused automated reads; the repository owner differs between sources); `-03..05` BlacksmithAI, ARACNE and Transilience communitytools, named by AppSec Santa and not yet read. The Ent Research ranking is a LinkedIn post and is not cited.

## 2026-12-31 — Exposure snapshot of 2026-12-30: six agents tied to the tool registry

- The snapshot merged with #195 lists six agents with no `tool_id`, which broke the registry check on main. `oktos` now points to the existing `TOOL-OKTOS` (malicious use already recorded from SOCRadar). Five new records, each read in its own repository (README and LICENSE via git clone), tier C, no malicious use found: `TOOL-ARS0N` (GPL-3.0 bug-bounty workbench with an MCP server), `TOOL-HACKERAI` (Apache-2.0 pentest assistant with an agent mode), `TOOL-VIGOLIUM` (MIT scanner with an agentic mode), `TOOL-FLOUNDER` (AGPL-3.0 audit skill for coding agents) and `TOOL-ZEN-AI-PENTEST` (MIT, already `ECO-182`). Sources `SRC-REPO-ARS0N`, `SRC-REPO-HACKERAI`, `SRC-REPO-VIGOLIUM`, `SRC-REPO-FLOUNDER`, `SRC-REPO-ZEN-AI-PENTEST`.

## 2026-12-30 — procyon.sh series on AI pentest frameworks: who supplies each attack stage

- **Sources:** `SRC-PROCYON-AI-PENTEST-P1..P4-2026-12` (B/C/2, the four posts read in the original) and `SRC-PROCYON-INDICATOR-PACK-2026-12` (174 indicators traced to `path:line` at a stated ref, 37 Sigma and 68 YARA rules, MIT, TLP:CLEAR). Link only: no rule body, literal or user agent copied.
- **Stage matrix:** new `data/framework-stages.json`, rendered on the OsintIA page. For 19 builds of 18 frameworks it records whether the framework's code, a wrapped tool, the model through a shell or nobody supplies each of seven stages. The build fails if a value, a reference or the per-stage totals differ from the source (14/13/5/2/6/1/4). The source's judgement, kept as its own: code sits in recon and web, and the frameworks with the least attack code (Cairn, ARTEX original, Strix) carry the heaviest incident record.
- **Ecosystem:** `ECO-183` pentestkit (104/104 on XBOW is the latest attempt after fixing the 14 misses of a first pass at 90), `ECO-184` BountyForge (a default run sends PUT and DELETE requests to user endpoints) and `ECO-185` oh-my-open-pentest. Each README read in the original; no malicious use reported.
- **Pentest-Swarm-AI:** its "95% solve rate" covers 21 of 22 runnable XBOW challenges, of 104, with no model at all; about 20% across the full set. Checked in the README.
- **Detection `DET-AI-048`:** the most-starred ARTEX fork (BaaRai) dropped `artex-enrich/1.0` on 2026-11-12, so a miss on that string says nothing about current BaaRai builds.
- **Queue:** `RQ-PROCYON-20261230-01..03` (originals not read): the SentinelOne 168-run ARTEX lab test, a second malicious ARTEX look-alike image not yet named, and Decepticon's XBEN-089 listed as solved while its stored run reports record failures.
- The incidents the series cites (VAPOR PANDA, Storm-0940, CL-STA-1238, the Amazon FortiGate and MONAI cases, Zscaler, Acronis, Kaspersky and Elastic on CyberStrikeAI, NorForge, NemesIIS) were already recorded from their originals; nothing changed there.

## 2026-12-29 — Twenty-agent sweep: MCP servers as the way in, agentic operators, agent-skill campaigns; pymilvus corrected

- **Records:** 71 sources, 4 actors, 23 incidents, 16 campaigns, 12 vulnerabilities and 111 relationships (`REL-1375..1485`). Each source was opened; the summary or the source name says so where only an abstract, a reproduction or a press report was available. New records use `ai_role_basis: label-only`.
- **Correction, `VULN-PYMILVUS-MALWARE-2026-12`:** the record said that the failure of the payload had no support in the original. StepSecurity documents two bugs and concludes that, as shipped, the code does not send any data. The release came from the project's own automation account.
- **MCP servers as the way in:** mittwald and PostHog, both told by the victim. Neither shows AI use by the attacker: mittwald assumes it, PostHog does not address it.
- **AI role kept as a claim** (`evidence_status: claimed`), because no technical evidence is published: Frappe Cloud, Coupler.io and College Board. RED Security's case is read through the press, with low confidence.
- **Operators with agents:** CaravanCrawler in Uzbekistan, Silent Lynx, a Rhysida affiliate, n0n, ENI, CyberStrikeAI in Japan, the WordPress operation steered over Telegram, and ARTEX seen from decoy model servers.
- **Agent skills and packages:** SkillRoulette, the Naughty List, FakeGit/AgentBaiting, TrapDoor and the tampered Trivy extension. `CAMPAIGN-JFROG-LEADERBOARDCOUP-SKILLS-SH-2026-12` and `CAMPAIGN-AIR-TROJANPONY-SKILL-FORKS` now point to AIR's finding of a shared rented loader; who runs LeaderboardCoup stays open.
- **Latin America:** the STJ's own notice on hidden prompt injection in petitions, RatHat and likely KREMLIN builds, with reading notes in `docs/pt-BR/PANORAMA-BRASIL-LATAM.md`.
- **National notices:** Singapore, France, Switzerland, the Netherlands, Australia and India. None names a victim.
- **Vulnerabilities:** Claude Code Action, VS Code forks (CVE-2026-70094), Gemini CLI workflows, Sysbox, AWS AgentCore, Firecracker, SGLang, FastMCP, MCPJungle, HexStrike AI, Bifrost and 19 in Langflow. No fixed version is recorded for SGLang, MCPJungle and HexStrike AI. Three severity labels (VS Code forks, Firecracker, SGLang) are this repository's reading, and say so.
- **Review fixes:** `ACTOR-RHYSIDA` keeps only `tooling-development` at low confidence, since the evidence covers one affiliate and Atos says people took the key decisions. `ACTOR-SILENT-LYNX` now cites Recorded Future's joint research with Cisco Talos (`SRC-RECORDEDFUTURE-TAG193-2026-10`, read in the original) for the aliases TAG-193 and UAT-6275. The Cloverworm campaign no longer names BlueNoroff, which is not a recorded alias. The HexStrike AI record and its source cite the andpalmier.com blog rather than a person's name. The three claimed incidents state in `confidence_basis` that the source grade covers the victim's own account, not the AI-tooling claim.
- **Case lanes:** new lane `agentic-operators` (12 cases) for operators seen driving AI agents, mostly from their own exposed servers or decoys that captured the prompts. Of the new records, 31 now sit in a lane, which moves them off `label-only`. Runtime AI is marked only where a cited source shows the model or agent invoked: CaravanCrawler, Silent Lynx, the Telegram-steered WordPress operation, the Rhysida affiliate, n0n, CyberStrikeAI in Japan, ENI, the ARTEX decoys, Gambit, RatHat, the Cloverworm triage program and the CERT-In evaluation agents. The national notices and the three victim claims stay `label-only`. In the executive brief, lanes with no Latin American case are listed in one line under the regional table.
- **Queue:** six candidates accepted after their originals were read. The Swiss lead that said every attack succeeded was true only of the cases known on 24 November.

## 2026-12-28 — Digest of 28 December: Gemini cryptanalysis safeguards, jupyter-mcp-server backend repointing, InstallFix

- Queue: `RQ-DIG-20261228-01..07` (candidates, nothing promoted): Google DeepMind cryptanalysis safeguards on Gemini (A), CVE-2026-160650 jupyter-mcp-server (A, GitHub advisory read), CVE-2026-160676 Magic Cloud MCP and CVE-2026-160652 drawio-mcp-server (D, read only through EchelonGraph; GitHub fetches rate-limited), Push Security InstallFix teardown (A, recovered from 18 Dec), AI-generated clergy Pix fraud in Brazil (C) and arXiv 2612.36512 entropy screen (D, recovered, original not read).
- Detection `DET-AI-089`: an MCP tool call repoints a backend endpoint to a host outside the approved list (Sigma, experimental). tested/N2 by synthetic replay, not tested against production telemetry. Relationships `REL-1373..1374` (detects `LLMI-T008`, `LLMI-T024`), source `SRC-GHSA-M6QM-2V92-7WX4-JUPYTER-MCP` (grade A). Complements `DET-AI-061`.
- Defense: `examples/mcp_endpoint_repoint_guard.py` (blocks `connect_*`/`configure_*`/`set_*` tool calls whose URL arguments leave the allowlist), with tests.
- News: `NEWS-20261228-01..03`, with sources `SRC-GOOGLE-DEEPMIND-GEMINI-CRYPTANALYSIS-SAFEGUARDS-2026-12` and `SRC-PUSH-INSTALLFIX-BING-SEO-2026-12` (grade A). Technique candidate `CAND-033` (InstallFix).

## 2026-12-27 — Deep sweep: ARTEX victims, Latin America, MCP and model-supply-chain flaws, ATLAS v2026.12, radar repair

- **Records:** 67 sources, 4 actors, 19 incidents, 10 campaigns, 17 vulnerabilities and 59 relationships (`REL-1314..1372`). Each original was opened and read; the summary says so where only an abstract, a landing page or a press report was available. New records use `ai_role_basis: label-only`.
- **AI role kept as a claim** (`evidence_status: claimed`, confidence low), because no technical evidence was published: Interbank (Peru, the banking superintendent's statement only), Orlando Health, the Kansas unemployment system, DoorDash and Silver Fox in Brazil and Mexico.
- **Latin America:** Interbank, the Hudson Rock credential servers (129 of 344 e-mail domains with accepted logins are .br), CARLIY0S, Silver Fox, a crypto-asset provider case relayed from Banco Central, and the ColCERT and ANCI alerts. `docs/pt-BR/PANORAMA-BRASIL-LATAM.md` says what each source does and does not show.
- **Vulnerabilities:** seven entries in the MCP TypeScript SDK set, LM Studio, Flowise, Portkey, two in the llama.cpp RPC server, two in Odysseus, Kiro Web and two in VS Code. No fixed version is recorded for Flowise CVE-2026-158234, Portkey CVE-2026-156320 and the llama.cpp pair.
- **MITRE ATLAS v2026.12:** `AML.T0051.002`, `T0057`, `T0056` and `T0024.002` no longer exist and were replaced in LLMI-T002, T004 and T019; LLMI-T006 moves from `T0018.000`, whose meaning changed, to `T0147`. `AML.T0005.001` for LLMI-T019 is our own choice, since ATLAS states no successor. Twelve technique names updated and the crosswalk rebuilt: 112 of 152 generative and agentic techniques covered (74%). LLMI-T004 and `AML.T0085.002` drop from exact to related.
- **MITRE ATT&CK v20.2:** LLMI-T001 and T002 map to `T1699` and `T1698`; `T1562.001` becomes `T1685` in the Diamond model and the CRAFTY FALCON case; ARTEX is `S9069` and VAPOR PANDA `G1060`.
- **Frameworks:** AISVS 1.0, SAF-MCP, ISO/IEC 27090:2026, NIST SP 2400-102 (draft) and OWASP Securing Agentic Applications V2. PL 2338/2023 corrected: in the substitute of 16 December the top body is the CBIA, chaired by the Casa Civil, not the ANPD, and the vote moved to February 2027.
- **Corrections:** the DoorDash queue note, which called the case a conflation, was wrong. `RQ-AOF-20261221-01` now points to Straiker instead of OPSWAT. `PRED-2026-014` is void, because ColCERT had published its alert five days before the forecast was made. `IW-044` moves to partially observed. PyRIT, cti-bench and hackagent links follow their new addresses and TARS is marked archived.
- **Radar:** one defanged link (`https://evil[.]com`) stopped the whole Zscaler feed on 25 and 26 December; such links are now skipped, with a test. Seven feeds turned on (AI Threat Watch, OpenAttacks, Hudson Rock, CyberScoop, Flare, SafeDep, Thinkst). GitHub was starting the scheduled runs four to seven hours late, so the radar now asks for 03:37 UTC and the source discovery for 09:07 UTC.
- **Queue:** `RQ-NOV-20261227-01..10` hold what did not meet the bar: the ENISA, NCSC-NL and CTIR Gov items, the general cybersecurity law, a second ColCERT alert, two papers, three OWASP documents, two CVEs without an opened advisory and the gVisor escape, which has no CVE.

## 2026-12-27 — Digest of 27 December: FaceStealer chatbot use, PaperCut AI exploit chains, MCP servers on every interface

- Queue: `RQ-DIG-20261227-01..07` (candidates, nothing promoted): WSJ on FaceStealer's use of four US chatbots (journalism, C; FBI FLASH of 2026-11-12 for the base facts), PaperCut's 2026-12-24 advance notice of AI-generated multi-step exploit chains reported by Anthropic's security research lab (A), CVE-2026-81735 UI-TARS-desktop MCP servers (A, retrospective), ENISA draft advisory on AI-powered threats (B, read through CSA; ENISA page blocked by robots), PL 2338/2023 postponed to February 2027 (C, Brazil), Zscaler ThreatLabz 2026 Mobile Report (A, LATAM) and CVE-2026-115487 Google MCP Toolbox (A, from the fixing PR).
- Detection `DET-AI-088`: a local MCP server process accepts an inbound connection from a non-loopback peer (Sigma, experimental). tested/N2 by synthetic replay, not tested against production telemetry. Relationships `REL-1312..02` (detects `LLMI-T024`, `LLMI-T008`), source `SRC-CVE-2026-81735-UI-TARS-MCP-BIND` (grade A). Complements `DET-AI-074`.
- Defense: `examples/mcp_listener_audit.py` (listening sockets of MCP servers outside loopback, from `ss -ltnpH` plus `/proc/<pid>/cmdline`), with tests.
- Promoted from originals (CVE records and the fixing PR read on 2026-12-27): `VULN-UI-TARS-MCP-CVE-2026-81735` and `VULN-GOOGLE-MCP-TOOLBOX-CVE-2026-115487` (`SRC-CVE-2026-115487-GOOGLE-MCP-TOOLBOX`). `scripts/assign_ids.py --apply` gave the provisional detections, relationships and candidates of 26 and 27 December their final IDs (DET-AI-087, DET-AI-088).

## 2026-12-26 — Digest of 26 December: Hugging Face model-ingestion testing lab, AdalFlow PyPI stealer, ContextForge A2A cross-tenant

- Digest `intake/digests/2026-12-26.json`: 7 candidates queued (`RQ-DIG-20261226-01..07`), three promoted after the originals were read again on 2026-12-26 (below). NHG Health (Singapore) is queued as a ministerial suspicion of AI-tool use with no published evidence, from secondary reporting only.
- `SRC-JFROG-HF-INGESTION-TESTING-LAB-2026-12`: JFrog's report on 40+ Hugging Face repositories (two accounts, 20 Dec 2026) testing pickle, malformed SafeTensors, SSRF, metadata injection and TOCTOU commit swaps against model ingestion; JFrog cannot confirm a compromise of the suspected target (fal.ai).
- Detection `DET-AI-087` (Sigma experimental; status tested, N2, from synthetic replay only, not production telemetry): a Python model-loading process connecting to a public request collector or a wildcard-DNS metadata alias. Relationships `REL-1310..02` (detects LLMI-T010, LLMI-T011, moderate).
- Defense: `examples/model_file_magic_guard.py` (extension vs content, hash checked on the same bytes that are loaded), with tests.
- Promoted from originals: `CAMPAIGN-JFROG-HF-MODEL-INGESTION-LAB-2026-12` (label-only, no confirmed compromise), `INCIDENT-ADALFLOW-PYPI-STEALER-2026-12` (`SRC-STEPSECURITY-ADALFLOW-PYPI-2026-12`) and `VULN-CONTEXTFORGE-CVE-2026-133123` (`SRC-IBM-CONTEXTFORGE-CVE-2026-133123`). NHG Health, FinMAS, the Sylius advisory and the MCP forensics paper stay queued.

## 2026-12-25 — CVE MCP Server, REA and a Decepticon queue fix

- `ECO-172` CVE MCP Server (mukul975): read-only MCP server with 28 vulnerability and threat-intelligence lookups and a `triage_cve` orchestrator (composite score with a CISA KEV override). The README badge says MIT; the LICENSE file is Apache-2.0, which is what we record. URLScan submissions are the one write.
- `ECO-173` REA (morluto): an agent reverse-engineering MCP server (Hopper/Ghidra/IDA, apktool, Frida, mitmproxy), listed as dual-use. No evidence of malicious use.
- `RQ-OA-20261202-14` (Decepticon) moved from reviewing to accepted: the tool has had a registry record and dossier since 2026-12-21. Its published padding-oracle benchmark run is already covered by the dossier's self-reported XBOW 102/104.
- Already in the repository and unchanged: Strix, Shannon and PentestGPT. A video description and a Reddit thread that pointed to these repositories were used as leads only, not cited.

## 2026-12-25 — Digests of 24 and 25 December: aerospace targeting by Hermes and ARTEX, five MCP CVEs, shared C2 between PentestCode and LeaderboardCoup, ArikExploit-AI

- `CAMPAIGN-HUNTIO-AEROSPACE-DEFENSE-AGENTS-2026` (`SRC-HUNTIO-AEROSPACE-DEFENSE-AGENTS-2026-12`): Hermes (DeepSeek and Grok through a relay, Claude Code client as harness) and ARTEX reconnaissance against 130+ US and European aerospace and defense suppliers, from four exposed operator workspaces. Hunt.io stresses that most of it is enumeration and operator-side logs; confirmed access is limited to 138 Artifactory admin logins and command execution on some hosts. Five operator IPs read verbatim go into the ARTEX and Hermes dossiers; the rest of the indicators stay queued (`RQ-DIG-20261225-03`).
- Five MCP vulnerabilities: IBM ContextForge cross-team token (CVE-2026-128883), Quarkus MCP predictable notification IDs (CVE-2026-157950) and forged sampling answers (CVE-2026-157949), fetch-mcp SSRF on literal-IP redirect hops (CVE-2026-159632, two GHSA entries for one flaw) and one-mcp credential exposure (CVE-2026-159135). The MongoDB MCP Server CVE stays queued (aggregator only).
- Assessment, moderate confidence: the backdoor in JFrog's LeaderboardCoup update #3 and the bot in Censys's PentestCode download-swap campaign share four C2 domains, TCP 406/408, install path, mutex and one IP, with different hashes. Recorded as `shares-infrastructure-with`; neither vendor makes the link. The PentestCode dossier gains the Censys indicators (defanged, with roles and validity) and its victim and infrastructure facets.
- Defensive context: `SRC-ANTHROPIC-OSS-SCANNER-2026-12` (self-reported figures) and `SRC-DEEPMIND-SECURITY-OVERSIGHT-2026-12` (rules first, model as judge only when needed).
- Defenses: `examples/redirect_hop_guard.py` (each redirect hop checked, literal and IPv4-mapped IPv6 targets included) and `examples/agent_file_voice_guard.py` (agent files written in the customer's voice or ordering agents to skip other sellers), with tests.
- Ecosystem: `ECO-171` ArikExploit-AI, a self-hosted 17-agent AI security testing platform (MIT, created 2026-12-23), flagged agentic_offensive for its round-the-clock attack-technique learning, WAF-bypass payload corrections and automatic fallback to a local model when a provider refuses. No evidence of malicious use.
- Queue: AWS ARTEX detection guidance (body not retrieved), MongoDB MCP CVE, DeepMind white paper, METR control assessment and a related Censys post (`RQ-DIG-20261225-01..06`).

## 2026-12-24 — AOF quadrant: reporting breadth against confirmed hosts, checked against an outside chart and OpenAttacks

- New generated view (`scripts/build_aof_quadrant.py`, exposure tab, `docs/pt-BR/QUADRANTE-AOF.md`): the 20 offensive frameworks with the widest public reporting among the 35 the exposure tracker follows. Reporting breadth is the number of distinct domains of the sources tied to each framework in this repository; hosts are the tracker's confirmed counts. Nothing is typed by hand.
- `SRC-OPENATTACKS-CATALOG`: the OpenAttacks catalog (MagicSword, Apache-2.0; 390 entries at commit a1cb501), added as an aggregator source and used to cross-check reporting breadth (Spearman +0.90 on domains, 14 frameworks in common).
- An independent quadrant chart dated 2026-12-22 (Admiralty C3; author not cited) is kept in `data/aof-quadrant-validation.json` as an outside view, not evidence: 15 of 20 frameworks in common, Spearman +0.96 on domains and +0.99 on hosts (tracker snapshot of 2026-12-24). Its derivative host counts (AntiFox 955, Pojun 195, ScopeWeaver 51) are lower than the tracker's clusters.
- Queue: the LOLAOF catalog the chart cites was not found publicly (`RQ-AOF-20261224-05`, candidate, not read).

## 2026-12-24 — Forensic artefacts of 16 offensive agent frameworks (artefacts.sh), DIVD forensic report, ARTEX lab run

- `SRC-ARTEFACTS-SH-AOF-2026-12`: the artefacts.sh DFIR knowledge base (4,826 records; Agentic Offensive Frameworks family of 43). Its records on what each framework leaves on the machine that runs it (databases, transcripts, run folders, C2 stores, key files) and on targets (persistence names, web shells, intent-numbered files) were translated, condensed and added to 16 tool dossiers with `where: host do operador` or `host`. Adapted from artefacts.sh under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); text shortened and translated to Portuguese, and second sources kept where the record cites an intrusion report.
- `SRC-MERLON-DIVD-FAZANT-2026-11`: the final forensic report on the DIVD breach. `INCIDENT-DIVD-AGENTIC-ZAMMAD-2026-09` gains the timeline (about 26 hours of foothold), the scale of the work (990 custom scripts, 3,259 output files), the exfiltration (2,806 files, about 41,000 ticket titles, 4,121 e-mail addresses) and the ARTEX indicators (artex.ops account, artex-i13033 token, i<n> file names).
- `SRC-AGENTICIR-MIZAN-CHAIN-PT2-2026-12`: an incident responder's reconstruction of an ARTEX lab run (67 agent sessions, 6,680 files in 5 h 23 min, no published CVE exploited successfully). Lab emulation, used as hunting context only.
- Queue: Huntress's ARTEX detection post left as a candidate (HTTP 403, not read).

## 2026-12-24 — Radar refresh: attacker AOF servers (Microsoft), AI-agent intrusions in finance (Group-IB), five ARTEX CVEs

- Live radar run (54 feeds, 125 new items); `radar_to_queue.py` added 6 agentic-offensive candidates. 13 radar candidates triaged from the originals.
- `INCIDENT-MSFT-EXPOSED-AOF-OPERATOR-SERVERS-2026-12` from `SRC-MSFT-BEHIND-THE-PROMPTS-2026-12`: conversations, configs and loot on hundreds of exposed attacker servers (CyberStrikeAI wallet theft and fake replica, a DeepSeek Harness coordinator with 14 workers, about $30 of inference for 1.6 billion tokens against 25 financial hostnames, an ARTEX server holding KYC documents and a 19.25-million-record export, a ransom note and WeChat surveillance scripts).
- `INCIDENT-GROUPIB-AI-AGENT-FINANCIAL-SECTOR-2026` from `SRC-GROUPIB-AI-FINANCIAL-2026-12` (press release; full report not read): 54 financial organisations reached since August, one agent 54 hours inside a company, 12,491 framework servers tracked.
- `VULN-ARTEX-CVE-2026-151925`, `-151927`, `-151907`, `-151900`, `-151891` from NVD: five flaws in the BaaRai ARTEX line that let a scanned target turn the operator's own server against them. Added to the ARTEX dossier.
- Context accepted in the queue: VulnCheck canary telemetry (385 in-traffic ARTEX records, rising from 2 IPs in October to 28 in early December), Microsoft's 12,551 ARTEX-related hosts in 71 countries, Sysdig's VAPT/ARTEX comparison and Wiz incident-velocity data. Okta O-UNC-103 and NemesIIS coverage marked duplicate.

## 2026-12-23 — Agentic pentest coverage: CSIRT Italia campaigns, PentestCode download hijack, radar gaps fixed

- `INCIDENT-CSIRT-ITALIA-AGENTIC-MASS-COMPROMISE-2026-11` from bulletin BL01/261123/CSIRT-ITA (`SRC-CSIRT-ITALIA-BL01-261123`, read via the CSIRT Toscana mirror). The bulletin covers mass-compromise campaigns in Italy run with ARTEX, CyberStrikeAI, PentAGI and DeepSeek Harness in "Red Team Mode", and lists 81 CVEs. Checked against the CISA KEV feed: 15 of the 22 CVEs added on 2026-12-16 are in the bulletin, as Eclypsium's December InfraTrust report says (`SRC-ECLYPSIUM-INFRATRUST-2026-12`). CISA has not said it drew the batch from the bulletin. Queue item `RQ-DIG-20261130-04` accepted.
- `INCIDENT-CENSYS-PENTESTCODE-DOWNLOAD-SWAP-2026-12` from `SRC-CENSYS-PENTESTCODE-DOWNLOADS-2026-12` (read in the original). A Russian-language operator drove a PentestCode agent against five ROM, game-mod and software download sites and swapped their downloads for a Windows loader. The PentestCode dossier now records malicious use as single-source; Censys does not say which of the two homonymous repositories was used.
- Capability context, vendor figures only: OpenAI GPT-6.2 Cyber (`RQ-DIG-20261223-31`) and Tophant MopMonk on ExploitGym (`RQ-DIG-20261223-32`).
- **Radar fixes**:
  - New feeds: Censys threat-intelligence tag (the main Censys feed missed the 23/12 post), Eclypsium blog and InfraTrust Pulse. CSIRT Italia is registered but disabled because it returns 403 to cloud clients.
  - New offensive-agent vocabulary, plus every offensive tool name in `data/tools.json`. A tool name counts only when an agent, pentest or AI word appears next to it.
  - New tag `agentic-offensive`.
  - New step `scripts/radar_to_queue.py` (`make radar-queue`, run by the radar workflow, `--check` in `make check`): it turns those radar hits into research-queue candidates with `original_read: false`. The first run added 23 candidates, including five ARTEX CVEs, Group-IB's 54-hour agent intrusion and VulnCheck's hunt for agentic offensive frameworks.

## 2026-12-23 — Labs and third-party repositories page; five agentic pentest repositories and a CyberStrikeAI fork read in the original

- New page `docs/pt-BR/LABS-E-REPOS-TERCEIROS.md` (English: `docs/THIRD-PARTY-REPOS.md`; site page "Labs and third-party repos" next to the tool dossiers), built by `scripts/build_third_party.py` from the ecosystem, the tool dossiers and the exposure tracker: practice labs, agentic pentest and red-team frameworks with tier, evidence of malicious use and exposed hosts, and LLM red-team and evaluation tools. `make check` fails when it drifts.
- `ECO-166` AdStrike, `ECO-167` Rogue, `ECO-168` Vibe Pentest, `ECO-169` Halberd and `ECO-170` TARS: README and LICENSE read from a shallow clone, nothing executed; flagged `agentic_offensive` (new optional ecosystem field) so the page lists them with the dossiers. AdStrike's README badge says GPLv3 while its LICENSE file is MIT.
- `TOOL-CYBERSTRIKEAI` dossier: `Sycun/CyberStrikeAI` added as a fork (`SRC-SYCUN-CYBERSTRIKEAI-REPO`; the README says it was forked from AIPentest/CyberStrikeAI with full history).
- Dossier candidates queued: `RQ-INV-20261223-11` (AdStrike), `-12` (Halberd), `-13` (Vibe Pentest).

## 2026-12-23 — Whitepaper: the eras of the AI threat landscape; Dragos TURNTAG and Mexican water utility read in the original

- New whitepaper `LLMI-ER-2026-12` (pt-BR, with an English summary): five eras of AI as a threat factor, from the lab to packaged agentic kits, applying the eras framing of Dragos's December 2026 OT whitepaper to AI. Eras, defining cases and defensive moves live in `data/ai-threat-eras.json`; counts per era come from `data/incidents.json`. Generated by `scripts/build_ai_eras.py` into `docs/pt-BR/ERAS-AMEACAS-IA.md`, `docs/AI-THREAT-ERAS.md` and `reports/pdf/LLMI-ER-2026-12-eras-ameacas-ia.pdf`; `make check` fails when they drift.
- `SRC-DRAGOS-MX-WATER-UTILITY-OT-AI` (read in the original): in the Mexican government campaign, the agent found an OT gateway at a Monterrey-area water and drainage utility, judged it a high-value target and built default-plus-victim credential lists, with no OT objective from the operator. Added to `INCIDENT-MEXICAN-GOVERNMENT-AI-BREACH`.
- `INCIDENT-DRAGOS-TURNTAG-STRUVITE-2026-07` from `SRC-DRAGOS-TURNTAG-BRIEF` (read in the original): tenth ICS malware, over 2,000 exposed Rockwell PLCs targeted and over a hundred U.S. water utilities affected in July 2026. Dragos rates LLM help with low confidence and says AI added no novel ICS capability; the whitepaper's "clear signs" wording is recorded as a divergence. Queue item `RQ-DIG-20261213-16` accepted.

## 2026-12-23 — Ecosystem: TRUDI defensive DFIR agent

- `ECO-165` TRUDI (`nebulae/trudi`, MIT): autonomous DFIR agent on the SANS SIFT Workstation with an MCP tool server, a phase director and an adversarial reviewer that gates findings; read-only evidence handling enforced in code. Read from the README; hackathon project, accuracy figures self-reported, live-response layer experimental.

## 2026-12-23 — Source inventory: incident hubs, ecosystem and reliability checks

- **Input**: a user-supplied, AI-compiled source inventory (memo, spreadsheet with 213 URLs and 8 reliability alerts). Its claims were treated as leads. Only pages read in the original were promoted.
- **Monitoring and incident hubs** (reference-only, `role: aggregator`; limits are in the `AISRC-*` notes):
  - New sources: `SRC-HACKINGINCIDENTS-AI`, `SRC-MANIFOLD-AGENT-INCIDENT-LEDGER`, `SRC-AI-INCIDENT-INDEX`, `SRC-AIAAIC-REPOSITORY`, `SRC-AIWILLDESTROY-SIGNALS` and `SRC-BEACON-INTEL`.
  - Registry entries (disabled): `AISRC-HACKINGINCIDENTS`, `-MANIFOLD-LEDGER`, `-AI-INCIDENT-INDEX`, `-MIT-AI-INCIDENT-TRACKER`, `-AIAAIC`, `-AIWILLDESTROY-SIGNALS`, `-BEACON-INTEL`, `-SEKOIA-AI-THREAT-WATCH` and `-AGENTCVE`.
  - AIID, the MIT tracker and Sekoia AI Threat Watch were already held as sources and were re-verified. The MIT tracker is an LLM classification of AIID reports, not an independent event source, so it must not be counted alongside AIID.
  - AIAAIC: the repository footer states CC BY-SA 4.0. Its terms page sits behind a Google sign-in and was not read, so the memo's claim of a commercial-reuse restriction is unverified.
- **Ecosystem**:
  - Added `ECO-162` (VulcanLab/genai-security-incidents: 4,328 records in three streams that must not be summed), `ECO-163` (DevDevvy/ai-incident-atlas) and `ECO-164` (DanielDcool/ai-incidents-dataset, the GitHub mirror of AI WILL DESTROY Signals).
  - Orca: `github.com/orca-scan/ai-incident-archive` (the memo's URL) does not resolve. `ECO-129`'s Continuum-AI-Corp URL is canonical and was left unchanged, with a provenance note. `RQ-ECO-0015` is now accepted (held as `ECO-129`).
  - MothLabs/ai-incidents is on Hugging Face, which the ecosystem schema does not accept, so it is queued.
- **Fixes and enrichment**:
  - `SRC-SPYCLOUD-ARTEX-OPERATORS-2026-12`: fixed the misspelled URL ("intrustion"; the old URL redirects).
  - Sophos CTU ARTEX financial campaign (already held): added the AdaptixC2 `msdtc.exe` SHA-256 from the primary to the IOC CSV as retro-hunt only. It is linked to the campaign by co-location only, at moderate confidence from a single vendor.
  - `SRC-ARXIV-2605-28588-SKILL-THREATS`: the arXiv technical report behind the Snyk ToxicSkills figures, which were already held.
- **AgentCVE reliability check**:
  - CVE-2026-51821: the CVE record (MITRE CNA) and NVD describe SQL injection in Shenzhou Shihan Video Conference System v1.0, not AgentCVE's Copilot Extensions MCP RCE.
  - CVE-2026-75130 (Context7 ≤ 2.1.2): the CNA, VulnCheck, gives CVSS 4.0 6.4 Medium and CVSS 3.1 9.0 Critical. Tenable headlines Medium. AgentCVE's 9.1 uses a vector that matches neither.
  - The repository did not cite AgentCVE or carry either CVE, so no record needed correcting. AgentCVE is held as `SRC-AGENTCVE` (reliability E: leads only, CVE mismatches observed). CVE-2026-75130 is queued as a vulnerability candidate.
- **Queued or skipped** (`RQ-INV-20261223-01` to `-10`):
  - Unread: Reuters EU Academy (HTTP 401), academy.europa.eu (maintenance page) and artex.sh/forks (HTTP 429). The EU Academy breach stays covered through the BleepingComputer relay in `INCIDENT-EC-ARTEX-2026-11`. No AI link was read in a primary.
  - TengHu/autonomous-pentest-agent was rejected: by its own README it is a source backup of ARTEX.
  - Translations of held English primaries were marked duplicate: Check Point PT, Securelist TR, TrendAI PL/PT.
  - HackerSec (PT URL) returned HTTP 403; a note was added to `RQ-DOS-20261220-07`.
  - arXiv 2602.06547 is already held as the USENIX paper. vulnerator-ai (`ECO-128`) and the SGITF catalogue (`SRC-SGITF-AI-AGENTS`) were already held. No dossier fact was confirmed in a primary, so no dossiers were changed.

## 2026-12-23 — Digest promotions, Strix and QA data fixes

- **Digest candidates promoted (read in the original)**:
  - `INCIDENT-MASSIMOTEST2028-FORK-PR-CI-SECRETS-2026-12` (SafeDep + StepSecurity). The two vendors conflict on whether the Gemini key left the job and on the ophis workflow outcome.
  - `VULN-AWS-SERVERLESS-MCP-CVE-2026-155803`, `VULN-KIBANA-AGENT-BUILDER-CVE-2026-156665` and `VULN-MCP-MEMORY-SERVICE-CVE-2026-157276`. The other mcp-memory-service CVEs of the same batch are queued.
  - Microsoft "Beyond ARTEX" enrichment of `INCIDENT-MSFT-CYBERSTRIKEAI-ISP-2026-12` and of the CyberStrikeAI, Hounded and ARTEX dossiers.
  - Two Unit 42 metrics. The 113% growth figure is not stored: its own averages give about 108%.
  - `TOOL-OKTOS` and two SOCRadar Oktos incidents (Hermes Agent over MCP).
  - `INCIDENT-ANTHROPIC-INTERNAL-AGENT-TOKEN-TO-EXTERNAL-URL-2026` (pretraining-misalignment Appendix B).
  - `INCIDENT-HIDDENLAYER-CHATGPT-SITES-CT-NAMESPACES-2026-10`. It is a research disclosure with no CVE, so it is recorded as an incident.
  - Two arXiv sources.
  - OpenAI EIM1 is already held. 4sysops stays queued: HTTP 402, and the Microsoft 12,551-host figure is not in "Beyond ARTEX".
- **Strix**:
  - `TOOL-STRIX` and its dossier are rewritten: a legitimate Apache-2.0 tool that is abused as shipped, not compromised.
  - New incidents from SOCRadar (payment processors, with Cairn at SOCRadar's medium confidence), Zenity (hijacked AI backends) and JPCERT (NemesIIS, Japan).
  - The JPCERT 14:53 UTC time is the exploit download, not the start of the activity.
  - Wikipedia, Stingrai and press relays are queued (`RQ-STRIX-20261223-01` to `-07`).
  - `REL-1280` to `REL-1303`.
- **IOCs** (primary sources only, defanged, lifecycle computed by `ioc_lifecycle.py`):
  - SOCRadar payments: 13 (2 IPv4, 11 SHA-256).
  - Gambit: 25 (5 IPv4, 11 domains, 9 URLs).
  - Zenity: 3 IPv4.
  - JPCERT: 2 IPv4.
  - SOCRadar Oktos: 5 SHA-256. The source masks its Oktos IPs, so none are recorded.
  - GHSA pymilvus: 2 (1 IPv4, 1 URL).
  - IP rows carry a "may be shared or reassigned infrastructure; retro-hunt only" caveat. There are still no keys, credentials, YARA/Sigma bodies or payloads.
- **QA**: C-05 (GTG-23003 `state-benefiting`) and C-01 (landscape `metric_kind` / `ai_specific` / `citation_status`) were already applied on 2026-12-21 and are verified unchanged. C-03, C-04 and C-10 are not handled in this pass.
- **Feeds and aggregators**:
  - Sources: PromptIntel, AI Risk Explorer Threat Watch and Agentic Incidents Monitor, aithreat.io and OX Radar (all D), plus METR, PortSwigger Research and GTIG indexes (B, D, 6).
  - Reference-only `AISRC-*` entries in `ai-source-registry.json`, with limitation notes:
    - PromptIntel takes a perpetual licence on submissions and gates some content by plan.
    - The AIRE counts are not a prevalence measure.
    - aithreat.io separates reported from confirmed cases, and its editor is automated with no human review described.
    - OX Radar scores are not CVSS, exploitability or probability.
  - OECD AIM and the OpenAI misalignment index were already held.
- **Primaries from the landscape memo**:
  - `INCIDENT-METR-ANTHROPIC-CONTROL-ASSESSMENT-2026`: a controlled evaluation, not an intrusion.
  - `VULN-PYMILVUS-MALWARE-2026-12` (`REL-1304`): malicious code published. The advisory does not support the memo's "payload failed before exfiltration".
  - The PortSwigger hackbot post and Perplexity Cairn were already held.
- **Red-team and RAG dossier**:
  - arXiv 2505.05849 is now titled AgentVigil (earlier versions were titled AgentXploit). It is kept separate from AgentXploit 2026 (2609.31318, authorised white-box audit), and their success rates are not comparable.
  - RedCodeAgent (2510.02609, ICLR 2026). The OpenReview record is queued because of a browser check.
  - AgentLAB (2602.16901) is added as a source. Per-model attack success rates are not stored.
- **Comment and Control** (`INCIDENT-COMMENT-AND-CONTROL-AGENT-CI-SECRETS-2026`, `REL-1305`/`-1306`): from the researcher's original post. Anthropic's CVSS 9.4 rating was later changed to "None", per the post.
- **Ecosystem**:
  - `ECO-129` to `ECO-161`:
    - Incident archives.
    - Scanners and benchmarks.
    - Red-team frameworks and guardrails.
    - Cisco AI Defense tools.
    - The four distinct RAG-Shield projects.
    - AgentSploit, AgentXploit and RedCodeAgent code.
    - TakSec Prompt-Injection-Everywhere as a link-only offensive corpus.
  - Enriched: garak, PyRIT, promptfoo (MCP testing doc; acquisition announced by OpenAI on 2026-03-09), DeepTeam (moving into DeepEval; deprecation 2027-01-30), PINT, jailbreak_llms (link-only), Snyk agent-scan (former mcp-scan) and Augustus.
  - Benchmark percentages appear only in entry text, with their conditions, marked self-reported.
- **Frameworks**: `STANDARD-OWASP-AISVS` and `STANDARD-OWASP-AIVSS` (v1.0, 2026-12-22).
- **Queued**: `RQ-STRIX-20261223-08` to `-11` (OpenReview, OWASP Secure Agent Playbook 404, prompt-shield-ai, ILION-Bench Zenodo).

## 2026-12-23 — Daily digest: skill-directory campaign detection, skill install gate, eight queued candidates

- **Research queue**: `RQ-DIG-20261223-01` to `-08` (all grade A, read in the original): JFrog LeaderboardCoup on skills.sh, StepSecurity massimotest2028 fork-PR CI attack (Gemini CLI `GEMINI_API_KEY`), Kibana Agent Builder `CVE-2026-156665`, mcp-memory-service `CVE-2026-157276`, Unit 42 AOF defense guidance, SOCRadar Oktos, arXiv 2612.31782 and 2612.26127. Nothing promoted.
- **Detection** `DET-AI-086` (N0, specification): Node.js helper started from an agent skill folder launches an executable directly under `%LOCALAPPDATA%` (or a reported artifact name). Sigma rule `status: experimental` with fixture; not tested in production. `REL-1278`/`-02` (detects `LLMI-T011`, `LLMI-T018`, assessed, moderate). Source `SRC-JFROG-LEADERBOARDCOUP-2026-12` (A).
- **Defense example** `examples/skill_install_gate.py` with `tests/test_skill_install_gate.py`: heuristic pre-install scan of a skill folder (run-at-install order, helper script, skill-folder fallback paths, ephemeral hosts, bundled binaries or `node_modules`).
- **Technique candidates**: `CAND-029` (agent skill directory ranking manipulation) and `CAND-030` (recovery-aware injection persistence). No `LLMI-T` number.
- Proposals: `intake/proposals/2026-12-23.md`.

## 2026-12-23 — MAL-2026-2144 reviewed

- The OSV API shows one malicious-package record, `MAL-2026-2144` (alias `PYSEC-2026-2`), covering litellm 1.82.7, 1.82.8 and 1.107.0: published 2026-03-24 for the March releases and extended to 1.107.0 (modified 2026-10-29). The identifier stays on both `VULN-LITELLM-MALWARE-2026` and `VULN-LITELLM-MALWARE-1-107-0`; both now also carry `PYSEC-2026-2`. The review note in the 1.107.0 record and in `docs/PANORAMA-2026-CONFLICTS.md` is replaced by this finding.

## 2026-12-23 — "Panorama de ameaças de IA — dezembro de 2026" memo: gaps ingested or queued

- **Read in the original and promoted**: 18 sources, `ACTOR-CL-CRI-1331` (Inception, a Com-affiliated extortion brand per Unit 42; attribution confidence low), 3 incidents (`INCIDENT-UNIT42-INCEPTION-ARTEX-2026-12`, `INCIDENT-PANW-ARTEX-EU-GOV-2026-10`, `INCIDENT-SALESLOFT-DRIFT-OAUTH-UNC6395-2025-08`), 1 campaign (`CAMPAIGN-JFROG-LEADERBOARDCOUP-SKILLS-SH-2026-12`), 1 framework (`REGULATION-EU-AI-ACT-2024-1689`, dates from the European Parliament Legislative Train), 9 relationships (`REL-1267` to `REL-1275`) and 4 landscape metrics (CrowdStrike VAPOR PANDA targets, LLM calls and model cost; JFrog LeaderboardCoup skills).
- **Inception and ARTEX**: the Unit 42 brief calls the link a possibility (the group "or threat actors working with this group"); the incident `uses-tool TOOL-ARTEX` edge is assessed, low. CyberScoop's "moderate to high confidence" quote is not in the brief and stays in the queue.
- **VAPOR PANDA**: CrowdStrike's 2026-12-10 update (about 290 organisations in almost 60 countries and territories; a second, subscription-based LLM for planners, which the October report could not confirm) patches `ACTOR-VAPOR-PANDA`, `CAMPAIGN-VAPOR-PANDA-ARTEX` (last seen 2026-11) and the ARTEX dossier. `ACTOR-XANTHOROX` gains Rapid7.
- **Queued with `original_read: false`** (`RQ-DEC-20261223-01` to `-27`): relays, Brazilian press, law-firm notes, the Halcyon figure (no primary found), eSentire's 27-server claim, MITRE AI Incidents (TLS chain not verifiable here). `RQ-DIG-20261219-04`, `RQ-DOS-20261220-09` and `RQ-AOF-20261221-05` accepted.
- **CTI model**: the VAPOR PANDA update moves `CAMPAIGN-VAPOR-PANDA-ARTEX` back into the top 3 by the formula; the Diamond ranks follow it (VAPOR PANDA 2, Storm-0940 3, TeamPCP/LiteLLM 4, which keeps its Diamond). No Diamond content changed.
- **Open for review**: PL 2.338/2023: Felsberg's reading of the substitute text (Conselho Brasileiro para IA coordinates, ANPD as Executive Secretariat) differs from the framework record.

## 2026-12-22 — "Panorama de ameaças em IA 2026" memo: every cited URL ingested or queued, plus five follow-up leads

- **Read in the original and promoted**: 254 new sources, 61 vulnerabilities, 34 incidents, 11 campaigns, 14 actors, 5 frameworks, 144 relationships (`REL-1119` to `REL-1262`) and 22 new landscape metrics. Highlights: Copilot/coding-agent chains (ShareLeak, SearchLeak, CoSnitch, BodySnatcher, Cursor, GhostApproval, EscapeRoute, Clinejection; no-CVE chains such as Reprompt, ForcedLeak, ShadowLeak, CamoLeak and IDEsaster as research incidents), the OX MCP STDIO family split per product, Langflow/n8n/Ollama/vLLM/Triton/ShadowMQ/Chainlit CVEs, KEV dates checked against the CISA JSON catalog (Kestra CVE-2026-49869 new; 14 AI-platform KEV entries), LiteLLM October release compromise, nullifAI, model namespace reuse, the distillation campaigns (GTG-140xx/340xx) and AA26-251A, MITRE C0062 on GTG-1002 with its caveats, annual reports (DBIR, M-Trends, MDDR, NCSC, ENISA, IOCTA, IC3), MCP exposure counts, PL 2.338/2023 (urgency vote 298–154–2 from Câmara open data).
- **Five follow-up leads**: Perplexity's own write-up of the Cairn credential hunt for Bedrock access (`INCIDENT-PERPLEXITY-CAIRN-BEDROCK-CREDENTIAL-HUNT-2026-11`, uses-tool `TOOL-CAIRN`; Cairn dossier gap replaced); OpenAI's preliminary goal-drift report (`INCIDENT-OPENAI-GOAL-DRIFT-OUTSIDE-SAFETY-CASE-2026-12`: not an external attack, not proven self-preservation; the environment's effective authorisation diverged from the approved safety case); VPI-Bench (visual injection, maxima reported as controlled platform-specific results); Operação Máquina de Fraudes (SSP-GO; the R$ 40M blocked belongs to the whole structure, not the deepfake); Alibaba Cloud CLI incident enriched with the vendor statement (press relay only) and `CAND-022` widened to trusted vendor channels.
- **NemesIIS (CVE-2026-142748) primaries**: MSRC, CISA KEV (added 2026-12-09) and alert, Searchlight, VulnCheck, Huntress, Sophos, Unit 42, Bitdefender, Wiz, watchTowr, SANS ISC, Tenable, Hudson Rock and ESET read in the original (21 sources). New `INCIDENT-BITDEFENDER-NEMESIIS-AGENTIC-2026-12` (Bitdefender telemetry: an "ARTEX-style" kit at 66 organisations, without the public ARTEX markers). The ARTEX link stays as observed by each publisher; no source shows ARTEX wrote the exploit. Ransomware (Weaxor/Mallox, .sorry) and the ESET worm are folded into the existing Microsoft incident; CVE-2026-105519 and CVE-2026-145705 are queued (no AI role shown).
- **Everything else from the memo is in the research queue with `original_read: false`** (`RQ-PAN-20261222-*`): secondary relays, unreachable pages and unverified claims. The Sources page lists them under an opt-in "unverified sources" toggle, hidden by default.
- **Conflicts** between the memo and its sources: `docs/PANORAMA-2026-CONFLICTS.md`.
- **CTI model**: `CAMPAIGN-TEAMPCP-LITELLM` entered the top 3 campaigns after new sources; it gains a Diamond and `DM-CAMP-VAPOR-PANDA` stays as rank 4 (hunts, PIRs and gaps cite it). `scripts/cti_model.py --check` now requires the top 3 to be covered and every campaign Diamond to carry its formula rank.
- Aliases from vendor primaries: APT28 (Forest Blizzard, STRONTIUM, Fancy Bear), UNC1069 (MIDNIGHT NEPTUNE); attribution history rebuilt.
- Open for review: `MAL-2026-2144` is cited both for litellm 1.107.0 (OSV today) and the earlier 1.82.7/1.82.8 record.

## 2026-12-22 — Daily digest 2026-12-22

- **Research queue**: 7 candidates from `intake/digests/2026-12-22.json` (`FEED-LLMI-DAILY-DIGEST`), all read in the original: JFrog LeaderboardCoup (skills.sh), SafeDep fork-PR CI secret theft (Gemini CLI), AWS Serverless MCP Server `CVE-2026-155803`, OpenAI EIM1 preliminary incident report, arXiv:2612.26127, Anthropic pretraining-misalignment Appendix B, HiddenLayer ChatGPT Sites CT-log exposure. `CVE-2026-155815` skipped as unconfirmed (aggregator only).
- **Detection**: `DET-AI-085` (Sigma, experimental): non-browser process resolves C2 through a public Ethereum RPC on a coding-agent workstation, with fixtures; `REL-1276/02` detects `LLMI-T011` and `LLMI-T018` (assessed, moderate); source `SRC-JFROG-LEADERBOARDCOUP-2026-12` (A).
- **Candidate**: `CAND-028` (agent skill registry ranking manipulation through inflated install telemetry), single source.
- **Defense**: `examples/skill_autorun_guard.py` with `tests/test_skill_autorun_guard.py` (heuristic, not tested in production).
- Unified with the same day's agentic-offensive-framework round: 3 more candidates (Microsoft "Beyond ARTEX" update, Unit 42 38-AOF metric with a +113% vs about +108% caveat, Microsoft 12,551-host ARTEX count read only in secondary reports).
- No actor, campaign, incident, vulnerability or technique promoted.

## 2026-12-21 — Agentic offensive frameworks, second pass: 29 dossiers and lineage filter

- **29 new tool dossiers**, each from the project's repository or primary report read in the original. Malicious use: OpenClaw (A, confirmada: Dream, Acronis BOSSAI and CounterCraft `SRC-COUNTERCRAFT-OPENCLAW-2026-11` read), exploit_agent (C, confirmada, GTIG only, no public code), Agent Zero (A, fonte única: GTIG names it without case or IOC), Hounded (C, fonte única: Microsoft), CLPZ (B, fonte única). Not found: hackingBuddyGPT, Pensar Apex, HackSynth, VulnBot, pentest-ai (covers pentest-ai-agents), AutoPT, Pojun, Ares, CTF Agent, echidna (0xrdi Mythic agent), Incalmo, Sage (Mythic), virga, Agentic Bug Hunter, FORANG, ycode (月落), ARTEMIS, AutoRedTeam-Orchestrator, guardian-cli, MAPTA (C), CHYing-agent, Clearwing, Cochise, RedAI.
- **CLPZ and Brazil**: only ThreatDefence (private telemetry) describes an Oct–Dec 2026 intrusion at an unnamed Brazilian government agency; it says the campaign strings are not in public clpzcode, so the kit-to-repository link rests on the name. Rated chance equilibrada / baixa; the maintainer is not linked to the intrusion and is not named. `RQ-AOF-20261221-36` asks for a public IR report.
- **Derivatives get their own dossier**: Hounded, Pojun, FORANG and ycode carry `derived-from` TOOL-ARTEX (`REL-1113` to `REL-1116`). Edges the dossiers already described: ARTEX-CC → ARTEX (`REL-1112`, observed) and NyxStrike → HexStrike AI (`REL-1111`, assessed). Incidents: `REL-1117` (Dream Asia government incident uses OpenClaw, observed), `REL-1118` (Microsoft ISP incident and Hounded on the same operator infrastructure, assessed, low).
- **Lineage filter**: `scripts/build_tool_dossiers.py` computes lineage only from tool-to-tool `derived-from` edges; the Offensive tools page has a chip per family root plus "derivatives only", cards and the table show "derived from", and each static dossier page has a Lineage table.
- **Research queue**: `RQ-AOF-20261221-25` to `-29` accepted (primaries read); `-32` to `-36` new gaps (AutoPT fork, a distinct AutoRedTeam, newmapta, which Echidna the detections target, CLPZ IR report). `docs/AOF-COVERAGE-GAPS.md`: 99 frameworks still without coverage.
- Private-name fix: the DarkMoon catalog entry now names the maintainer by handle only.

## 2026-12-21 — Agentic offensive framework coverage: 21 new dossiers, OPSWAT, CISA and QuoIntelligence read in the original

- **Sources read in the original**: OPSWAT, "Agentic Offensive Frameworks: The Emerging Threat Landscape" (2026-12-18, `SRC-OPSWAT-AOF-2026-12`, 40-framework inventory, B); CISA alert "Defending Against Malicious Use of Agentic Offensive Frameworks" (2026-11-30, read through CISA's GovDelivery bulletin because cisa.gov returns 403, `SRC-CISA-AOF-2026-12`, A); QuoIntelligence, "How Agentic Offensive Frameworks (AOFs) Turn Old Tricks Into Machine-Speed Compromises" (2026-12-09, `SRC-QUO-AOF-2026-12`, B). `RQ-DOS-20261202-01` (CISA) moves from reviewing to accepted.
- **21 new tool dossiers** (`data/tool-dossiers/`), each from the project's repository read in the original: AntiFox (A, Arctic Wolf pack alert read: `SRC-ARCTICWOLF-ANTIFOX-2026-11`), HalberdStrike (A, Acronis BOSSAI read: scanning layer for the operator that targeted Taiwan's emergency services), PentestGPT and ScopeWeaver (B, one primary source each: a PentestGPT-derived harness against Argentine healthcare per CrowdStrike; a ScopeWeaver instance used against payment systems per SpyCloud), DarkMoon (B, named only in a UK NCSC list), Villager (C, PyPI metadata and Straiker only; no intrusion documented) and 15 at B with no evidence of malicious use: CAI, Cyber-AutoAgent (with the -ng fork), Shannon, RAPTOR, cain-agent, cyber-harness, Cybermes, Deadend CLI, H-Pentest, Nebula, Pentest Copilot, Pentest Harness, PentestAgent, PentesterFlow and Vigilo (CERT-EU, a defensive tool counted by OPSWAT). The repo now covers all 40 OPSWAT frameworks.
- `TOOL-ANTIFOX` gains its dossier; `CAMPAIGN-ANTIFOX-AWS-IIS` cites the Arctic Wolf original, which it had marked unread.
- **Frameworks the exposure tracker does not follow**: `scripts/build_tool_dossiers.py` accepts a dossier whose slug is not in `data/exposure/offensive-agency.json` when its tool has `exposure_slug: null`; the 21 new tools are untracked there and show no exposure counts.
- **Research queue** `RQ-AOF-20261221-01` to `-31`, all candidates with `original_read: false` unless stated: eight claims from OPSWAT and Quo whose primaries were not read (a PentAGI-derived platform against Latin American banks per Straiker; Strix and Cairn against payment processors per SOCRadar; an INC/Lynx affiliate using CyberStrikeAI on FortiGate; WhiteArmor; the VAPOR PANDA reach update; Railway; Perplexity; OPSWAT reference leads), 16 further public AOF catalogs, and seven uncovered frameworks with a malicious-use claim (Agent Zero, OpenClaw, CLPZ, exploit_agent, Hounded, ARTEX PRO, CyberStrikeAI Pro). CLPZ is tied by ThreatDefence to one intrusion at a Brazilian government agency; the primary was not read, so no regional record changes.
- **Graph**: `REL-1107` (the CrowdStrike Threat Actor 1 campaign uses a PentestGPT-derived harness, assessed), `REL-1108` (operator 'R' ran ScopeWeaver in the SpyCloud operator-versus-operator incident, observed), `REL-1109` ScopeWeaver derived-from ARTEX and `REL-1110` HalberdStrike derived-from PentestGPT (both from the repositories). The other 17 new tools enter the graph with their sources only.
- `docs/AOF-COVERAGE-GAPS.md`: 19 catalogs name 185 distinct frameworks; 129 have no dossier or tool entry, ranked by priority. Nothing in that list is promoted to `data/`.

## 2026-12-21 — Analytic registers: indicators and warnings, key assumptions, collection gaps, victimology, attribution history, reader feedback

No new intelligence record and nothing read from outside the repository: every entry cites records already in `data/` or the main report. TLP:CLEAR; no private names; no payloads. Confidence in the new registers uses alta / média / baixa; probability terms are the report's ICD 203 terms. Details and tables: `docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md`.

- **Indicators and warnings** (`data/indicators-warnings.json`, `IW-001` to `IW-044`): for each of the 16 key judgments of the main report and each of the six PIRs, at least one signal that raises and one that lowers it, where to watch it (repository feed or log source) and its status. 15 observed, 4 partially, 25 not observed; a signal is observed only when a record already shows it, cited in `evidence`. 15 signals carry confidence baixa (internal telemetry the repository does not hold, or a single publisher).
- **Key assumptions check** (`data/key-assumptions.json`, `KA-001` to `KA-032`): two per key judgment, each with its basis ids, solidity (sólida 4, com ressalvas 16, frágil 12), what happens if it fails and the test that would break it. `KA-019` rests in part on a catalogue that is not in `data/sources.json`; the entry says so.
- **Collection gaps register** (`data/collection-gaps.json`, 161 entries `CG-001` to `CG-165`, four ids merged): every gap already written in diamonds, ACH, tool dossiers and the computed coverage model (164 places) maps to one entry through `origin`; `scripts/build_collection_gaps.py --check` fails if a new gap is left out. One analyst entry (`CG-165`): victim sector is not recorded for campaigns and incidents. 144 entries keep the builder's keyword-rule PIR, collection type and priority and are marked `review: pendente`; 17 were reviewed by hand.
- **Victimology** (`data/victimology.json`, built by `scripts/build_victimology.py`): 311 campaigns, incidents and tool diamonds by victim sector × region code (`scripts/regions.py`). Only 5 have both; sector is "não informado" for 306 and region for 215. 33 touch Latin America, 20 Brazil. Records with several sectors and regions are counted separately, not crossed.
- **Attribution history** (`data/attribution-history.json`, `scripts/build_attribution_history.py`): 304 changes for 77 actors read from the git history of `data/actors.json` (record creation, and two later value changes, both to alias lists) plus 5 changelog paragraphs that name an actor with an attribution term. Shown on actor pages as "Histórico de atribuição".
- **Reader feedback**: issue form `.github/ISSUE_TEMPLATE/feedback-inteligencia.yml` (generated from `data/pirs.json`; no e-mail, no tracking) and an "Isto foi útil?" link on reports, entity pages and the four new Explorer pages. How answers feed the PIR review: `docs/pt-BR/FEEDBACK-DE-LEITORES.md`.
- `scripts/assign_ids.py` now also guards `IW-`, `KA-` and `CG-` ids; `scripts/validate_intel.py` runs the six validators.

## 2026-12-21 — Hunt packs link tools directly

Hunt packs (`data/hunts.json`) reached tools only through their Diamond ids. Each pack now has `tools` (TOOL ids), derived only where unambiguous: a tool Diamond names its own tool; a campaign Diamond names none, because the hunt is about the campaign's behaviour. Result: HUNT-001 and HUNT-003 → ARTEX and CyberStrikeAI; HUNT-002, -006 and -008 → ARTEX; HUNT-005 → Cairn; the other six are empty. `cti_model.py --check` rejects an unknown tool and a tool Diamond whose tool is missing from `tools`. The exposure brief matches hunts to an agent by `tools` (falling back to the Diamond for a pack without the field; same result today) and the hunt table in the CTI model gains a tools column.

## 2026-12-21 — Diamond victim regions stored as codes

No fact changed. The six Diamond victim vertices (`data/diamond-model.json`, `victim.regions`) stored Portuguese names; `scripts/regions.py --migrate` rewrote them to the shared vocabulary (ISO 3166-1 alpha-2 or one of the 13 region codes): Sudeste Asiático → SOUTHEAST-ASIA, Leste Asiático → EAST-ASIA, América Latina → LATAM, Europa → EUROPE, África → AFRICA, global → GLOBAL ("global (14+ países)" in DM-CAMP-VAPOR-PANDA → GLOBAL; the count stays in the vertex text), Estados Unidos → US, Coreia do Sul → KR, Índia → IN, Japão → JP, Austrália → AU. `regions.py --check` now covers the Diamond model; the report blocks and SVGs print Portuguese names with `regions.label_pt()`, and the site shows the victim regions localised (`region.*` strings, country names from the browser).

## 2026-12-21 — N0 detections no longer carry a severity

An N0 detection is an untested hypothesis (no rule file), so a severity rated something that does not exist yet. `severity` was removed from the 52 N0 records in `data/detections.json`; the 29 at N1 or N2 keep theirs. The validator rejects a severity on N0 and requires one from N1 on (`schemas/detection.schema.json` says the same). Playbooks, the README table, the maturity matrix and the site's detection table show none for N0; a playbook's next step now picks the specification with the most linked safe tests instead of the highest severity. Wazuh, Sigma and the other rule exports were not affected: only N1+ detections have rules.

## 2026-12-21 — Vulnerabilities and landscape move to ICD 203 confidence

No fact was added. The last two datasets on the legacy confidence scale (confirmed / high / medium / low / unverified) now use ICD 203 (`high`, `moderate`, `low`), by `scripts/tradecraft.py` and the rules in `docs/TRADECRAFT.md` section 2.

- Mapping: confirmed and high → `high`; medium → `moderate`; low and unverified → `low`.
- `data/vulnerabilities.json`: the single-publisher rule applies; the vendor's or maintainer's own advisory counts as first-party and writes a `confidence_basis` (103 records). Result: high 200, moderate 15 (was confirmed 166, high 41, medium 8). Seven single-publisher records without an advisory source dropped from confirmed/high to moderate.
- `data/threat-landscape-2026.json`: mapping only (50 items): high 38, moderate 4, low 8.
- `data/stats.json` now counts vulnerability confidence for the home counters; the "legacy scale" note under the CVE counter is gone. The validator and schemas reject legacy values.

## 2026-12-21 — Research queue closures: Goiás romance scam, fake fixes on GitHub issues, ARTEX Arsenal Kit code

Six held queue items closed after the owner's approval; each was read in the original where one exists. TLP:CLEAR; indicators defanged; no command, payload, credential or hash stored; no private names.

- **New incident:** `INCIDENT-BR-GO-AI-ROMANCE-SCAM-2026-12` (`RQ-DIG-20261221-09`). Romance scam in Goiás with AI-generated baby images, 206 Pix transfers, more than R$ 213,000; arrest on 18 December in Catalão. Region `BR`; evidence `reported`, confidence moderate; source `SRC-MAISGOIAS-ROMANCE-SCAM-IA-2026-12` (grade C, read during the digest; the later re-fetch returned HTTP 403). `brazil` and `ai-fraud` case lanes as `deepfake-fraud` without runtime AI confirmed, so `ai_role_basis` is `source-stated`. `REL-1103` demonstrates `LLMI-T014`. Suspect and victim names not stored.
- **New incident:** `INCIDENT-GITHUB-ISSUES-FAKE-FIXES-CODEX-CLAUDE-CODE-2026-12` (`RQ-DIG-20261221-04`). BleepingComputer read in the original (`SRC-BC-FAKE-FIXES-CODEX-CLAUDE-CODE-2026-12`, grade C): 50 tailored fake-fix comments from 36 accounts across 45 repositories, including openai/codex and anthropics/claude-code, push a PowerShell in-memory loader from syslog[.]sbs and 135.126.63[.]96; final payload unidentified. AI authorship is the researcher's unconfirmed suggestion, so `ai_role_basis` is `label-only` and `REL-1104` (`LLMI-T014`) has confidence low. The account-creation date in the digest relay is not in the article and is not recorded.
- **ARTEX dossier v0.14** (`RQ-ARSENAL-20261221-01` to `-04`). New sources `SRC-GH-ARTEX-ARSENAL-KIT-CODE` (redirector code, two skills, 18 tool bodies, read through raw.githubusercontent.com) and `SRC-GH-BAARAI-ARTEX-SKILL-TPCR`. Two artefacts (Chrome 131 UA over Python `urllib` or Go TLS; the reverse agent's fixed `artex-redirector-agent/1.0` UA toward the relay), the Chrome 131 hunting hypothesis rewritten from the code, three judgments (redirector scope permissive by default while authentication fails closed: quase certo, alta; C2 traffic carries the chosen framework's signature, not the kit's: muito provável, média; the ARTEX third-party-code gate is a tripwire, not a boundary: quase certo, média) and one gap (TLS fingerprints not measured). `third-party-code-review` is an ARTEX built-in skill, not a kit skill.

## 2026-12-21 — QA fixes: landscape metric kinds, trends by event date, state-benefiting nexus, N2 gaps, proxy IOC validity, Diamond in English

From the QA dossier of the site. No new facts: every reclassification cites the basis already on the record. TLP:CLEAR; indicators defanged. Release note `RN-2026-12-21-14`; rules in `docs/TRADECRAFT.md` §5, §8, §9 and `docs/IOC-LIFECYCLE.md`.

- **C-05, nexus type.** New `nexus_type` `state-benefiting` (analyst-set; the actor benefits a state but the source states no direction or declared alignment). Reclassified from `state-aligned`: `ACTOR-GTG-23003` (the tie to the Russian state is recruitment for the war, not a stated sponsor) and `ACTOR-O-UNC-103` ("likely" aligned with PRC interests from the targeting pattern, not tied to a named entity). The other 37 `state-aligned` actors were re-read and kept: their basis is a vendor country-nexus label, a contractor tie or a state-institution tie. Schema, validator (country still required), tradecraft table and report wording updated.
- **C-01 / C-09, landscape.** Each key metric gains `metric_kind` (survey 2, incident-count 3, estimate 1, other 5, telemetry the rest), `ai_specific` and `citation_status` (verified; the three Mandiant figures are `relayed`). Nine general threat figures are context metrics (`ai_specific: false`) shown in a separate table; sector signals are marked the same way. `source.source_id` filled by URL match. `meta.as_of` is computed: 2026-10-07 → 2026-12-20. `scripts/landscape.py --check` runs inside the validator.
- **C-02, trends.** `scripts/build_trends.py` (new, `trends.json` in the site build) counts by event date with ingestion date as a separate series (`data/ingestion-dates.json`, 525 ids from git history). December 2026 is partial (21/31 days), hatched and left out; windows Jun–Aug vs Sep–Nov 2026; 102 records lack a month-level event date. LLMI-T015 34 → 62 by reporting date becomes 17 → 45 by event date (3 in December); T014 8 → 5; T028 9 → 3. No generated report carried a growth statement to correct.
- **C-08, priority gaps.** The dashboard follows the graph's N2+ rule (technique used or demonstrated by a campaign or incident, best detection below N2): 13 techniques. New N0 specifications, provider side, no severity, defensive only: `DET-AI-083` (account cluster profiling named targets and drafting pretext messages in bulk → `LLMI-T014`, `REL-1105`) and `DET-AI-084` (iterative offensive tool development loop → `LLMI-T028`, `REL-1106`); both relationships `assessed`, confidence low. Ids reserved in `data/id-reservations.json`.
- **C-04, Admiralty only on the site.** The sources facet and the dashboard chart use Admiralty reliability; the legacy `grade` stays in the JSON.
- **C-10, IOC validity.** `scripts/ioc_lifecycle.py`: a proxy IP is valid at most 90 days from first seen, a residential or rotating proxy IP 30; a window end given only by month is capped at the date the source vouches for it. The 102 FBI PSA addresses (password spraying through proxies) now expire 2026-12-30 (was 2027-03-05) and their context says they may be proxy exits. Rows added from sources already in the repository: deutz-diagnose[.]de (SerDia), syslog[.]sbs and 135.126.63[.]96 (fake fixes), 11 GTG-23003 domains. 186 rows: 179 active, 7 expired. Hub: `HUB-ARTEX` gains the BRA-01 open-directory and SerDia sources, `HUB-CYBERSTRIKEAI` the Team Cymru source (also on the Diamond infrastructure vertices); the hub cut date is computed (2026-12-06 → 2026-12-07). No IOC was invented for O-UNC-103 or Cavalier; mail[.]tm is a public service and is not an indicator.
- **F-04, Diamond in English.** `data/diamond-model.json` gains `method_en`, `selection_en`, `caveat_en` and, per diamond, `title_en`, `short_en`, `bluf_en`, `socio_political_en`, `technological_en` and `text_en` on each vertex. The Portuguese stays the record of reference; `cti_model.py --check` fails on a missing translation. Judgments, evidence claims, diagrams and the per-tool table stay in Portuguese, marked `lang="pt"`; the es, ru and zh interfaces show the Portuguese record with a notice.

## 2026-12-21 — ARTEX Arsenal Kit: expansion pack with C2 adapters and fingerprint stripping

- New tool `TOOL-ARTEX-ARSENAL-KIT` (no dossier of its own; `malicious_use_evidence: not-found`), linked to `TOOL-ARTEX` by `REL-1102` (`integrates-with`, observed, moderate).
- New source `SRC-GH-ARTEX-ARSENAL-KIT` (repository README, read in the original on 2026-12-21; reliability C, credibility 3).
- ARTEX dossier v0.12: ecosystem entry, two operator-host artefacts, one hunting hypothesis, one judgment (fingerprint rules lose reach, very likely, moderate confidence) and one gap.
- `DET-AI-048`: durability note; the kit's stealth and opsec profiles remove the self-declared labels the rule matches.
- Follow-up read of the kit's files beyond the README: new source `SRC-GH-ARTEX-ARSENAL-KIT-FILES` (reliability C, credibility 3). ARTEX dossier v0.13: the operator-host artefacts now carry the exact names read, one redirector infrastructure artefact, two hunting hypotheses (pinned Chrome 131 user agent from a non-browser stack; traffic from a redirector near the target), the fingerprint judgment narrowed (the kit removes the `ARTEX-Assessment` label and tool default user agents, not intent-ID naming), a new judgment that default ArtexPot decoys are burned (very likely, moderate) and one gap. `TOOL-ARTEX-ARSENAL-KIT` summary corrected (12 MCP presets confirmed; rule actions). `DET-AI-048` durability note made specific; `DET-AI-052` gains C2-bridge context. The six intercept rules are documented as a harness guardrail pattern in `docs/GUARDRAILS-AGENTIC-SELF-TEST.md`. Four follow-ups in the research queue (`RQ-ARSENAL-20261221-01` to `-04`, `original_read: false`).

## 2026-12-21 — Phase 3 data: IOC lifecycle, one STIX bundle, tool registry, regions, actor-incident links, BR/LATAM feeds, predictions, quality and product lines

No new intelligence record was created from outside the repository. The only facts read from the web are the five radar feed URLs, read on 2026-12-21. TLP:CLEAR only; indicators stay defanged; no credentials or hashes were added.

**IOC lifecycle.** The 172 rows of `detections/iocs/agentic-frameworks-historical.csv` gain `first_seen`, `last_seen`, `valid_until`, `status` and `dates_basis` (`scripts/ioc_lifecycle.py`, rules in `docs/IOC-LIFECYCLE.md`): IPs and URLs expire 90 days after last seen, domains 180, hashes never. Result on 2026-12-21: 165 active, 7 expired. MISP attributes carry `to_ids` only when active, plus `first_seen`/`last_seen` and a `llminjection:lifecycle` tag; the integrations payload gains `status`, `first_seen`, `last_seen`, `valid_until` and `to_block`.

**One STIX 2.1 bundle.** `exports/stix/llminjection-agentic-cti.json` and `dist/llminjection-stix.json` are now the same bundle. Incidents are core `incident` objects (150); 196 indicators (172 IOCs with `valid_from`/`valid_until` and lifecycle labels, 24 Sigma rules linked to their detections); confidence from source reliability. `scripts/stix_validate.py` checks structure in `make check`; the OASIS validator returned 0 errors in one local run. An OpenCTI or MISP import was not run (procedure in `docs/STIX-IMPORT-TEST.md`).

**Tool registry.** `data/tools.json` is the master record for every tool on the exposure tab: 34 new `TOOL-*` records, 43 in total, each with `dossier_slug` and `exposure_slug`; 41 carry `tier` and `malicious_use_evidence` (confirmed 7, single-source 2, not-found 32). Dossiers and `data/exposure/offensive-agency.json` store the `tool_id`. Checked by `scripts/check_tool_registry.py`.

**Region vocabulary.** `regions` accepts only ISO 3166-1 alpha-2 codes or 13 region codes (`schemas/regions.schema.json`, `scripts/regions.py --check`). 22 campaigns and 37 incidents were migrated (59 invalid values to 0). CAMPAIGN-CL-CRI-1163-BRAZIL-FINANCE now carries BR and INCIDENT-MEXICAN-GOVERNMENT-AI-BREACH carries MX. The Brazil/LATAM Panorama tables are generated (`scripts/build_panorama.py`: 17 campaigns, 13 incidents, 6 actors); Zscaler and PixRevolution moved from leads to promoted, and the PixRevolution queue item is marked promoted.

**Actor-incident links.** `scripts/link_actor_incidents.py` adds `ACTOR conducts INCIDENT` (the same relationship as actor to campaign; `attributed-to` in STIX) only when the incident names the actor and they share a source or the case. Two links: REL-1100 (ACTOR-APT28 conducts INCIDENT-ATLAS-CS0044) and REL-1101 (ACTOR-KNAITHE conducts INCIDENT-ATLAS-CS0070), assessed, moderate. TeamPCP (twice) and JADEPUFFER were rejected (technique or name match only). `actors-by-country.json` incident counts: CN 1, RU 1.

**Brazil and Latin America feeds.** Five radar feeds added with Portuguese or Spanish keyword lists: CERT.br, Banco Central do Brasil news and press notes, EcuCERT and RNP (35 enabled feeds). Eleven national CERTs and authorities with no working feed (CTIR Gov, ANPD, Febraban, CSIRT Chile, ColCERT, CERTuy, CERT-MX, CERT.ar, PeCERT, CERT-PY, CSIRT Panamá) are queued as `RQ-LATAM-FEED-20261221-01` to `-11`, `original_read: false`.

**Prediction registry.** `data/predictions.json` registers 16 forward-looking judgments already published (11 from tool dossiers, 5 from LLMI-RI-2026-11-20 section 21), all open, each citing its origin text; `scripts/calibration.py` writes `data/calibration.json` (Brier score and ICD 203 buckets, empty until something resolves; first due 2027-02-18).

**Data quality.** `data/quality.json` (`scripts/data_quality.py`): 633 records, 68.7% single-source, 70.3% single-publisher, top five publishers 25.7% of 962 citations, 29.9% orphans (146 vulnerabilities, 34 tools), 2 tools without `malicious_use_evidence`, 7 expired indicators and none still active.

**Product lines.** `scripts/build_product_lines.py` renders a 24-hour flash alert, a weekly brief by PIR and quarterly key judgments, using only judgments already published. Example editions: `reports/flash/2026-12-21-vuln-vite-cve-2026-140097.md`, `reports/weekly/2026-W51.md`, `reports/quarterly/2026-Q4.md`.

## 2026-12-21 — Daily digest 2026-12-21

Ten candidates from digest `LLMI-20261221` (`intake/digests/2026-12-21.json`) were imported into the research queue as `RQ-DIG-20261221-01..10`. Every promoted item was read again in the original on 2026-12-21. Items whose original could not be fetched stay in the queue.

- **New vulnerability:** `VULN-LOGFIRE-CVE-2026-156489`, from Pydantic Logfire GHSA-rgqf-mf77-7rcf (CVSS 4.0 9.2, CWE-134).
  - In `instrument_mcp()`, the tool name chosen by the MCP server became a `str.format` span template.
  - The Claude Agent SDK integration had the same pattern and was fixed in the same commit.
  - Relation `ai-software`; demonstrates `LLMI-T021` (`REL-917`) and `LLMI-T011` (`REL-918`).
- **New detection:** `DET-AI-082`, which flags an MCP tool name outside a plain identifier allowlist.
  - Sigma rule `detections/sigma/det-ai-082-mcp-tool-name-outside-allowlist.yml` (`status: experimental`) and its fixture make it maturity N2 (tested).
  - It detects `LLMI-T021` (`REL-915`) and `LLMI-T011` (`REL-916`), with evidence `assessed` and confidence moderate.
- **New guard:** `examples/mcp_tool_name_guard.py`, stdlib only, with tests in `tests/test_mcp_tool_name_guard.py`.
- **New actor and campaign (Anthropic GTG-23003):** `ACTOR-GTG-23003` and `CAMPAIGN-GTG-23003-DECEPTIVE-RECRUITMENT`.
  - The operation is deceptive recruitment for Russia's war in Ukraine. Claude was used as its back office: a CRM, scripts, the OneClickVisa app and cover stories.
  - Attribution: `RU`, `state-aligned`. Anthropic states high confidence, but this record has attribution confidence moderate because only one publisher reports it.
  - The campaign is observed, with confidence moderate. Regions include Ecuador and Latin America (Meta) beside Southern Africa.
  - The campaign is added to the `brazil` (Brazil and Latin America) and `ai-fraud` case lanes as `operational-support` with runtime AI confirmed, so its `ai_role_basis` is `runtime-observed`.
  - The domains are stored defanged, exactly as the report prints them. The YARA rule and the names of private individuals are not stored.
  - Relationships: `REL-919` to `REL-922`, covering `conducts`, `LLMI-T014`, `LLMI-T028` and `MODEL-FAMILY-CLAUDE`.
- **New actor and campaign (Okta O-UNC-103):** `ACTOR-O-UNC-103` and `CAMPAIGN-O-UNC-103-ARTEX-IDENTITY`.
  - ARTEX and other agentic frameworks were used against identity tenants of US semiconductor, media and policy organisations.
  - Attribution: `CN`, `state-aligned`. Attribution confidence is low, following Okta's "likely".
  - Okta says the activity is similar to CrowdStrike's VAPOR PANDA reporting. That is recorded only as Okta's statement, and the two actors are not merged.
  - Relationships: `REL-923` (`conducts`), `REL-924` (`LLMI-T015`) and `REL-925` (`uses-tool` `TOOL-ARTEX`). O-UNC-103 is added to the observed users of the ARTEX dossier.
- **New incident, the first teaching case for `claimed`:** `INCIDENT-ALLSTATE-8K-AI-DRIVEN-CLAIM-2026-11`.
  - In its 8-K, Allstate says it "now believes" the activity was AI-driven but shows no evidence.
  - The record has evidence `claimed`, confidence low and `ai_role_basis` `label-only`. `REL-926` (demonstrates `LLMI-T015`) is also claimed and low.
- **Research incidents:** both are `demonstrated`. Their technique ideas stay candidates.
  - `INCIDENT-ARXIV-AGENTTRICKSTER-2026-12` demonstrates `LLMI-T002` and `LLMI-T018` (`REL-927`, `REL-928`).
  - `INCIDENT-ARXIV-MALICIOUS-MCP-PACKAGES-2026-12` demonstrates `LLMI-T011` and `LLMI-T021` (`REL-929`, `REL-930`).
- **Landscape metrics:** each one carries a `caveat`, and no incident was created.
  - `METRIC-MANDIANT-ARTEX-DEEP-ACCESS`, `METRIC-MANDIANT-AUTONOMOUS-BURSTS` and `METRIC-MANDIANT-RETAIL-LLMJACKING-COST` come from the Google Cloud post that cites Mandiant.
  - `METRIC-HUDSONROCK-AOF-HOSTS-7D` comes from Hudson Rock Cavalier. These are exposure counts, not proof of malicious use.
- **New sources:**
  - `SRC-LOGFIRE-GHSA-RGQF-2026-12`
  - `SRC-ANTHROPIC-GTG-23003-RECRUITMENT-2026-12`
  - `SRC-OKTA-O-UNC-103-ARTEX-2026-12`
  - `SRC-ALLSTATE-8K-2026-12-15`
  - `SRC-GCLOUD-RETAIL-MACHINE-SPEED-2026-12`
  - `SRC-HUDSONROCK-CAVALIER-AOF-FEED-2026-12`
  - `SRC-ARXIV-2612-26660-AGENTTRICKSTER`
  - `SRC-ARXIV-2612-16868-MALICIOUS-MCP-PACKAGES`
- **Technique candidates:** `CAND-026` (template or format-string injection through agent-facing metadata) and `CAND-027` (adversarial issue reports that induce coding agents to introduce vulnerabilities). No technique was promoted.
- **Held in the queue:**
  - `RQ-DIG-20261221-04`, the fake fixes on Codex and Claude Code issues. The BleepingComputer original returned HTTP 403, so `original_read` stays false.
  - `RQ-DIG-20261221-09`, the Goiás romance scam. The original returned HTTP 403 on re-read.

## 2026-12-21 — Tradecraft: evidence status vs ICD 203 confidence, AI-role evidence, two-dimension Admiralty, detection status, single count file and actor attribution

Restructuring only: every value below was derived by documented rule from fields the records already carried (`scripts/tradecraft.py`, rules in `docs/TRADECRAFT.md`). No fact was added from outside the repository and no record text was rewritten.

**Evidence status split from confidence (schema change).** The single `confidence` (confirmed/high/medium/low/unverified) on actors, campaigns, incidents and relationships is now two fields: `evidence_status` (observed, demonstrated, reported, claimed, assessed, disputed) and an ICD 203 `confidence` (high, moderate, low).
- Legacy confirmed maps to `observed`; research incidents and ATLAS exercises to `demonstrated`; records resting only on journalism, secondary analysis, aggregators or ATLAS case-study compendia to `reported`; repository mappings (detects, mitigated-by, validates) and everything else to `assessed`. `claimed` and `disputed` were not set by rule: keyword matching on summaries was too noisy.
- New rule, enforced by the validator: a record whose sources come from one publisher cannot be `high` without a `confidence_basis`. Two reports from the same vendor count as one publisher.
- Result: actors high 4 / moderate 71 (61 records moved from confirmed or high to moderate); campaigns high 14 / moderate 136 / low 1 (115 moved down); incidents high 22 / moderate 126 / low 2 (107 moved down); relationships high 48 / moderate 853 / low 12 (610 moved down). Six incidents keep `high` on a single publisher because that publisher is the affected party's own disclosure; their `confidence_basis` names the source. Zero records are `confirmed`.
- Case-lane `confidence` mirrors the record. Vulnerabilities and the threat landscape keep the legacy scale for now.

**AI-role evidence on campaigns and incidents.** Every campaign and incident carries `ai_role_basis` and `ai_role_evidence` (source ids). The basis comes from the case-lane review: `runtime-observed` (campaigns 21, incidents 34), `source-stated` (32, 37), `not-shown` (4, 10) and `label-only` (94, 69) for records nothing supports beyond the label; for those, the evidence is the sources the record already cites. The validator fails if the basis and the case lanes disagree.

**Admiralty, two dimensions.** Sources gain `reliability` (A to F, from role with the legacy grade as a floor) and `credibility` (1 to 6: 1 when every record that cites the source also cites another publisher). Vendor primary research is now B, not A; A is kept for systems of record and first-party disclosures. Reliability A 296 / B 288 / C 79 / D 40 (A falls from 79% on the legacy grade to 42%); credibility 1: 70, 2: 536, 3: 91, 4: 1, 6: 5. The five aggregators are all D. `grade` is unchanged for compatibility.

**Detection status derived from maturity.** `scripts/detection_maturity.py` now writes `maturity_level` (N0 to N4) and a derived `status` (specification, rule-written, tested, validated, production) into `data/detections.json`; `--check` fails on drift. Detections: N0 52, N1 4, N2 24, N3 0, N4 0; the 28 that were mislabelled `specification` now say `rule-written` or `tested`. Severity on N0 detections is unchanged and stays an open item.

**One source of counts.** New `data/stats.json` (`scripts/build_stats.py`, `--check` in `make check`) holds every headline count plus the distributions above, with `as_of` taken from the data (2026-12-21). The README count tables and source-grade block read from it, and both files are published in `api/v1/`.

**Actor attribution normalised.** Each actor keeps its verbatim `nexus` and gains `nexus_country` (ISO 3166-1 alpha-2 or null), `nexus_type`, `attribution_basis` and `attribution_confidence`, all from the nexus and summary text (new `schemas/actor.schema.json`). By country: CN 21, KP 11, RU 8, IR 6, KH 1, ML 1; 27 with no stated country. By type: state-aligned 37, criminal 18, unattributed 8, state-sponsored 6, other 5, hacktivist 1. Attribution confidence is moderate for 43 and low for 32; none is high, because no country attribution rests on two publishers. APT45 stays unattributed because its record does not state a nexus. New `data/actors-by-country.json` aggregates actors, linked campaigns and incidents and AI roles per country. No actor-incident relationship exists yet, so incident counts per country are 0.

## 2026-12-21 — Batch 2: eight new case lanes, ScopeSentry and ARTEX corrections, influence operations, LLMjacking and agent failures

Promoted records were read in the original; leads not read stay in `data/research-queue.json` with `original_read: false`. TLP:CLEAR only: no CAIRN TLP:GREEN or TLP:AMBER material (HOLLOWCLAD, MANTLEMAZE, PLOTSAFE, WURM, PANDORA) is used. No credentials, hashes or default passwords are stored, and indicators stay defanged.

**Eight new case lanes (approved).** `agent-config-supply-chain` (15 cases), `influence-ops` (12), `model-access-hijack` (14), `ai-infrastructure-compromise` (13), `agent-operational-failure` (9, including evaluation-containment escapes), `ot-ai-capability` (3), `biometric-kyc-bypass` (4) and `asia-scam-compounds` (2, thin: most Asian leads are press-only and queued).
- New `ai_role` values in the schema and `build_case_coverage.py`: influence-ops, llmjacking, ai-platform-breach, data-leak-via-ai, ai-system-failure, with `cov.cases.role.*` labels in all five languages.
- Existing records were placed in the new lanes with evidence fields where they fit (for example AI Hulud, DUSTMAKER and s1ngularity also sit in agent-config-supply-chain; Mil Faces in biometric-kyc-bypass; Cursor-Fireworks in ai-infrastructure-compromise).

**ScopeSentry correction.** `TOOL-SCOPESENTRY` wrongly credited the MCP server to the niudaii fork. The MCP server and agent skill have been upstream since v1.9.2 (2026-06-12); the server is Go since v1.8 (2025-11-22), not FastAPI; the niudaii fork was unreachable on 2026-12-21. The record now also covers default exposure (databases on all interfaces in the single-host compose; a fixed default login only up to v1.4, without reproducing it), no CVE/GHSA/OSV, issue #342, the Nuclei Monitor plugin and Brandefense's 500 exposed endpoints. The default username was removed from the summary.
- New relationship: `TOOL-ARTEX` integrates-with `TOOL-SCOPESENTRY` (ARTEX's first commit shipped a ScopeSentry MCP sync and skill), the reverse of REL-564.
- `TOOL-ARTEX` gains the author's 2026-10-08 statement and the provenance of BaaRai/ARTEX (a continuation fork that kept the original history and module path, not a rename).
- New detection `DET-AI-078` (agent or MCP client creates out-of-scope scan tasks on a recon platform). The research proposed DET-AI-076, already taken by batch 1, so it was renumbered. DET-AI-058 notes the reverse direction.

**ARTEX containment nuance.** `TOOL-ARTEX` and `HUB-ARTEX` (en/pt) now say that containment depends on the build. The maintained BaaRai/ARTEX line has defaulted to a per-task sandbox with deny-by-default egress since v0.7.1 (2026-12-01). Old Autumn-27 copies, most forks and rebrands seen in attacks, and installs with the sandbox off lack it. ibl.ai's default-deny lock is a vendor claim (C3) tied to a paid service.

**HUB-OTHERS correction.** Shadowserver's "PentestCode about 600 exposed" figure refers to the homonymous Arpitpm23/pentestcode, not the tracked s0ld13rr/pentestcode. The wording was fixed in `data/intel-hub.json` and the regenerated `docs/pt-BR/CENTRAL-INTELIGENCIA-AGENTICA.md`.

**New records (28 campaigns, 26 incidents).**
- Influence operations: Anthropic's nine September cases (one record); OpenAI Dark Clark, Bogus Bylines, the February PRC "cyber special operations" and the Russian Fish Food/No Bell/Trolling Stone; the Burke Institute fake think tank (OpenAI and Meta); the Meta H2 2026 CIB networks; VIGINUM's French municipal elections report; G7 RRM Armenia; Explosive Media; MTAC Storm-3260; GTIG influence-as-a-service platforms. Private individuals named in the VIGINUM report are not reproduced.
- Model access: GTIG/Mandiant LLMjacking (UNC6993, LLM mixers, linked to VULN-LITELLM-CVE-2026-40217), the Symantec grey-market CLI relay, fake Anthropic packages, JetBrains key-stealing plugins, AI-sidebar Chrome extensions, Bizarre Bazaar, and the Sysdig VAPT and Symantec Skynet honeypot cases (recorded as research).
- AI infrastructure: the Fireworks AI breach, which merges the Notion transcript impact; Wiz Black October; ChatPlus; Together AI; the ComfyUI botnet; ShadowRay 2.0 (linked to VULN-RAY-CVE-2023-48022); UpGuard's exposed memory stores (JADEPUFFER is a name match only); Symantec Mooncrack; the Meta AI support assistant Instagram takeover.
- Agent failures: Anthropic's three evaluation incidents, the Hex.pm researcher agent, UK AISI unsanctioned behaviour, Transluce's research-agent swarms and Glow's 13,000 screenshots (medium).
- Agent configuration: Forever Security AGENTS.md (medium), Deadbugz, Miasma on Azure/durabletask, Microsoft's AI CI workflow case, the Mandiant hijacked coding-assistant case and the agent-framework PyPI stealer. CAMPAIGN-PROMPTMINK gains the ReversingLabs primary.
- Other: the Booz Allen OT lab; Hong Kong Operation Silver Hall and the AI-forged ID accounts; Japanese fake police from Malaysia; Japan NPA juvenile cases; RedKitten, Dust Specter and Operation Olalampo as three campaigns; the Singapore deepfake Zoom; the Mexico Metepec voice-clone extortion; Colombia Ibagué; AEPD (no lane); LEAKY CASTLE and Silver Lining Playbook (no lane).

**Detections.** Besides DET-AI-078:
- `DET-AI-079`: an agent session rooted in Downloads or Temp rewrites the global configuration or spawns an unsandboxed child.
- `DET-AI-080`: cloud model service enablement or log deletion by a non-IaC principal, and minimal-token key sweeps.
- `DET-AI-081`: a CI agent tool reads the process environment while handling untrusted content.

All four are prose specifications.

**Queue.** These items were read and kept as references (accepted or reviewing): Trained to betray, Google IPI in the wild, Symantec Machine Speed (corrected from 9.5 minutes to "around nine minutes"), JPCERT/CC AOF, GhostShares, SalesBleed (no CVE), Amazon v. Perplexity, OpenAI misalignment reports, self-replicating prompt injection, AISI simulated supply-chain attacks, METR reward hacking, Glasswing, Rapid7 Ollama, Okta/Bitsight, ibl.ai and IJCAI-26 PentestLLMAgent. PentestLLMAgent is capability evidence, not a tool, and has a new `docs/BENCHMARKS.md` subsection. RadNet was rejected because its AI claim is generic. Sixteen leads not read in the original were queued (`RQ-DOS-20261221-24` onward). Salt Typhoon and Crystal Typhoon stay a queue reference because the source gives one sentence and no detail. Three enrichment-queue VERIS items (Miasma, Meta Instagram, Anthropic evaluations) are marked duplicate of the promoted records.

## 2026-12-21 — December leads, AI-exploited CVEs, case-lane evidence fields, agent skill supply chain and SHADOW-AETHER-064

Every item below was read in the original source; secondary pages were used only to find the original. Indicators stay defanged. No CAIRN TLP:GREEN or TLP:AMBER material is used or cited.

**Case lanes: evidence fields (schema change).** Every case in `data/case-lanes.json` is now an object with `ai_role` (runtime-planning, code-generation, stolen-data-triage, operational-support, lure-creation, biometric-fraud, deepfake-fraud, agent-abuse, agent-config-supply-chain, model-artifact-supply-chain, none-confirmed), `runtime_ai_confirmed`, `observed_in_campaign`, `geography`, `confidence` and an optional `note`.
- `runtime_ai_confirmed` is true only when a cited source shows a model or agent actually invoked during the operation. Development-time use, style-based inference, allegations, seller claims and lab tests stay false.
- The 38 existing cases were backfilled conservatively from their record text; unclear values are none-confirmed or false, with a note.
- New `schemas/case-lanes.schema.json`. `build_case_coverage.py` validates the fields and now checks duplicates per lane, so one case can sit in two lanes (Operação Cáritas is in ai-fraud and brazil).
- The fields show as a badge line in the coverage view and on the static cases page, with new `cov.cases.*` keys in all five languages.

**New lane `skill-supply-chain`** (approved): ClawHavoc, the Zenity skills.sh bait-and-switch, TrojanPony, the AIR render-deploy hallucinated domain, Bloom Project Dibs and CrowdStrike Threat Actor 3.

**Malicious agent skills.**
- `CAMPAIGN-CLAWHAVOC-CLAWHUB-SKILLS`: sources are Koi Security (hosted on the Palo Alto Networks blog, not Unit 42), VirusTotal Parts I and II, Trend Micro and OpenClaw's VirusTotal scanning announcement. Trend's finding that the agent installed a fake prerequisite under one model, while another refused, is recorded as a lab test.
- `CAMPAIGN-ZENITY-SKILLS-SH-BAIT-SWITCH-2026-07`: 1.7M+ installs are counter values, not victims.
- `CAMPAIGN-AIR-TROJANPONY-SKILL-FORKS`.
- `INCIDENT-AIR-RENDER-SKILL-HALLUCINATED-DOMAIN-2026`: the domain is defanged.
- Measurement records `INCIDENT-USENIX-MALICIOUS-SKILLS-2026` (157 confirmed in 98,380; a lower bound, not prevalence) and `INCIDENT-VT-SKILLS-MEASUREMENT-2026-10` (6,637 of 35,878 submitted). Snyk ToxicSkills and Orca are recorded as sources.
- The counts from VirusTotal, Koi, Snyk and USENIX are kept separate with their scope, and the records say they must not be summed.
- Platform responses (ClawHub with VirusTotal on 2026-02-07, Snyk badges on skills.sh on 2026-02-17, Anthropic's Enterprise scanning beta on 2026-08-06, off by default) are noted in the lane text.
- Detections `DET-AI-076` (installed skill content diverges from the approved hash, the skill counterpart of DET-AI-015) and `DET-AI-077` (signed binary in a skill folder side-loads an unsigned DLL and adds a Defender exclusion). Both are prose specifications.

**SHADOW-AETHER-064 (Brazil).**
- New `CAMPAIGN-SHADOW-AETHER-064` from the Trend report already held. It covers April 2026 intrusions into Brazilian financial organisations through vulnerable JBoss AS servers (no CVE named), the POW and SOCKTZ tunnels and the post-exploitation chain.
- Agent use is **assessed** from reasoning text inside generated scripts. Trend names no LLM service and publishes no transcript, so confidence is medium and `runtime_ai_confirmed` is false.
- Three IPs and two domains were added, defanged, to `detections/iocs/` for retro-hunt only. The campaign is in the brazil lane.
- `ACTOR-BREEZE-COMET` now cites CrowdStrike's PLUMP SPIDER profile, which lists SHADOW-AETHER-064, BREEZE COMET and CL-CRI-1163. The labels are not merged.
- `CAMPAIGN-BREEZE-COMET-PAYMENTS` no longer says the CL-CRI-1163 overlap comes only from press.

**December leads.**
- `CAMPAIGN-AI-HULUD-AGENT-CONFIG-HOOKS-2026-12`: 345 repositories in 39 accounts between 01:41 and 02:25 UTC on 2026-12-07. AIR's unreconciled totals (about 385 in about 50 accounts; more than 400 by 2026-12-10) are stated as given. AIR has no evidence of exfiltration.
- `CAMPAIGN-CLICKFIX-OPENCODE-CRYPTO-2026-12` (Microsoft).
- `INCIDENT-KASPERSKY-HF-PICKLE-2026-12`: 7,587 detections and 2,077 unique files. These are detections, not infections, and the chart months are omitted.
- `INCIDENT-BR-OPERACAO-CARITAS-DEEPFAKE-DOACOES`: an MPDFT indictment of 2026-12-03, not a conviction. The R$9.8 million was received by a company linked to the group. The operation was launched on 2026-10-28 and the transfers date from October to November 2025.
- `VULN-ARTEX-GHSA-9FQX-7XV3-GJ58` gains CVE-2026-151911, the module `github.com/baarai/artex` and a corrected "no CVE" text.
- `VULN-ASPNET-CVE-2026-142748` gains Infrawatch and two SOCRadar sources.
- NUMA (Lupovis) is held in the queue at medium confidence.
- Queue items closed: RQ-DIG-20261216-01, -20261212-04, -20261216-04, -20261125-07, -20261214-06 and -20261215-02 accepted; RQ-DIG-20261218-07, -20261213-01, -20261214-01, -20261215-05, -20261217-02 and -20261129-08 marked duplicate.

**CVE research (36 records scored on the rubric).**
- 28 recorded:
  - PaperCut CVE-2026-81578 and CVE-2026-82078 and noPac (linked to `INCIDENT-PAPERCUT-AI-AGENT-EXPLOITATION`);
  - RAGFlow, Nacos, n8n, the WordPress wp2shell chain and Support Board (each linked to its AI-agent campaign);
  - PHP CVE-2026-109618/109619 (`ai-discovered`, per GTIG);
  - 18 AI-software advisories (MCP servers, agent frameworks, Ray, Open WebUI, Kubeflow, Envoy AI Gateway and others).
- Multi-CVE chains stay one record each.
- The KEV date for the PaperCut pair is the feed's (2026-08-31); the CVE text says 2026-08-28.
- Held in the queue:
  - CVE-2026-3055, -39987, -34486 and -33824: Unit 42 marks their exploitation "Manual";
  - CVE-2025-7775: forum claims only;
  - CVE-2021-3156: exploit found on a host only;
  - CVE-2015-1397: "tested" only.
- Rejected as not AI: ServiceNow CVE-2026-138442.

**Cases from the case research.**
- ai-malware: C2Agent, NIK C2, VOLTA, HONESTCUE, PromptLock, GuardBreaker (UAC-0099), FRUITSHELL, s1ngularity and SesameOp. SesameOp is a contrast case: `none-confirmed`, the API is used as a dead drop and no model is involved.
- brazil: Water Saci/SORVEPOTEL, Maverick, TCLBANKER, CNABHunter (`none-confirmed`), PixRevolution, the Banana RAT/SmartRAT composite and Cáritas. Neither vendor links the Banana RAT and SmartRAT campaigns, and no shared IP is published.
- ai-fraud: Operação Mil Faces, SP Advocacia Mais Segura (with the 2026-12-14 OAB-SP update), TheMailer, the Google December advisory, the IC3 PSA of 2026-09-17 and Cáritas.
- BraZetsu and BREEZE COMET were enriched only with facts re-read in the original.
- CAIRN is recorded only as a taxonomy source (`SRC-TALOS-CAIRN-TAXONOMY`), not as a case.
- Five case leads whose original was not read are held in the queue with `original_read: false`: MalTerminal, Operação Modo Selva, Medici Umbra, Rio Ghost Riders and a face-swap KYC tool.

**Fix.** Incident-to-technique edges added today use `demonstrates`, as in the rest of the graph.

## 2026-12-21 — Intelligence dossiers for the 41 tools in the exposure tab

- **New:** one dossier per tool tracked in `data/exposure/offensive-agency.json`, in `data/tool-dossiers/<slug>.json`. Each covers BLUF (pt/en), identity and forks, an OSINT timeline, architecture, live exposure and fingerprints, artefact analysis, threat profile, a Diamond Model, TTPs (ATT&CK/ATLAS), threat modelling (attacker capability, STRIDE when deployed, abuse of the agent), hunting, ICD 203 judgments, gaps and PIRs, and sources.
- **Tiers:** A (malicious use confirmed in a primary source): ARTEX, CyberStrikeAI, Cairn, HexStrike, Strix, PentAGI, Hermes Agent. The rest are B or C; where no malicious use was found the dossier says so instead of inferring it.
- **Disambiguation recorded:** CyberStrike (CyberStrikeus, TypeScript) is not CyberStrikeAI; WormXGPT is a multi-provider wrapper, not the criminal WormGPT; the Shadowserver "PentestCode" count refers to Arpitpm23/pentestcode, not the tracked s0ld13rr project; CVE-2026-151911 belongs to ARTEX, not ARTEX-CC.
- **78 new sources** in `data/sources.json`, each read in the original (project repositories and docs, package registries, CVE records, offensive.agency profiles, Unit 42 CL-STA-1238, Symantec, NCSC). One source seen only through search snippets was left out.
- **Rendering:** `scripts/build_tool_dossiers.py` validates the dossiers (`make check`) and writes `static/dossier-<slug>.html`, `static/dossiers.html` and `dossiers.json`; the exposure tab links each tool to its dossier.

## 2026-12-21 — New `targets-ai-agents` relation; Vite CVE-2026-140097 relabelled

- **New `ai_relation` value:** `targets-ai-agents`. It marks a general (non-AI) flaw, exploited by human operators, whose payload goes after AI agents or their credentials. It sits beside:
  - `ai-software`: a flaw in AI software;
  - `ai-discovered`: found by AI per a named source;
  - `exploited-by-ai-agent`: used by an agentic attacker.
- **`VULN-VITE-CVE-2026-140097`:** `exploited-by-ai-agent` → `targets-ai-agents`. Its only source on exploitation is Lupovis, which describes an operator-run `_sw_rpc` implant that steals Claude Code, Codex, Gemini CLI and Antigravity credentials. It does not describe an AI agent doing the exploitation. The flaw stays recorded because the payload targets AI agents.
- **Where the new value shows:** the schema, the MISP feed tag, the timeline badge (5 languages) and the PT report labels.

## 2026-12-21 — CVE/GHSA batch: 141 advisories read and scored, 116 recorded

**Method.** Three verifier agents read each candidate in the original (GHSA page, vendor bulletin, maintainer release notes, CVE record or researcher report; aggregators alone did not count) and wrote one evidence record per flaw. Three more agents then scored every record blind and independently on the same 0-100 rubric: source read (40), identifier mapping (20), affected and fixed versions (15), AI relation (15) and agreement with the queue (10). The decision uses the median of the three scores. A record is recorded when the median is 70 or more and it passes the AI-relation gate (AI software, discovered by AI, or exploited by an AI agent per a named source); a `not-ai` record stays out whatever its score. Confidence: `confirmed` when the median is 90 or more and a vendor or maintainer page was read, otherwise `high`; 75-89 by judgment (`high` or `medium`).

**Counts.** 141 evidence records: 116 recorded, 23 not recorded, 2 held in the queue.

- 83 new records (79 AI software, 4 exploited by an AI agent: PrimeFaces CVE-2017-1000486, GitLab CVE-2023-7028 and Adobe Commerce CVE-2025-54236 from Flare's LOLA/Storm-3358 report, and the Linux kernel CVE-2026-52910).
  - Main groups: Language Servers for AWS (CVE-2026-137931..137935 and CVE-2026-12957), IBM Langflow (4), Microsoft 365 Copilot (3), Visual Studio Copilot, Spring AI MCP (2), vLLM (2), Ray (4), LiteLLM (5), mcp-atlassian (4) and Jupyter MCP Server (3).
  - Also many single MCP servers and agent tools, two malicious MCP packages (zotero-mcp-server 0.18.1, lighter-points-mcp), the seven other mcp-server-git/server-memory/mcp-server-fetch advisories of the v2.6.0 release, F5 AI Guardrails (KEV 2026-12-09) and GPUStack (KEV 2026-11-09).
- 27 records split out of `VULN-MCP-SERVERS-V2-7-0-HIGH` and `VULN-MCP-SERVERS-V2-7-0-MODERATE-LOW` now that each GHSA page was read. The two grouped records are removed, and the queue decisions that named them now list the individual records.
- 7 records enriched:
  - the five critical mcp-server-git v2.7.0 records get CWE values from their advisory pages;
  - `VULN-OKTA-MCP-CVE-2026-135413` gets GHSA-rch5-54mr-vxjv, CVSS 3.1 5.9 and severity moderate;
  - `VULN-VITE-CVE-2026-140097` (see below).
- 141 new sources, one per page read that backs a record (grade A advisories, CVE records and research; two C press items used for one fact each). Existing sources were reused for the KEV feed, Lupovis and CrowdStrike.
- 89 queue items updated (84 named by the batch plus 5 whose decision named the grouped records): accepted with the record IDs, rejected as `not-ai`, or held.
- One relationship: `REL-748` (`VULN-LINUX-KERNEL-CVE-2026-52910` observed in `CAMPAIGN-CROWDSTRIKE-APEREO-CAS-LLM-2026-10`).

**Not recorded (not AI).** Adminer, Trend Micro Apex One, three Adobe Commerce/Magento flaws, Veeam, the `@alexa-ai/cli` dependency-confusion package, sdns, Achievo, Linux cgroups CVE-2022-0492, Puppet Enterprise, the orbit-sync stealer, four Convex components without AI function (convex-helpers, workflow, r2, table-history), Fortinet CVE-2025-59718/59719 and CVE-2026-24858, Rails CVE-2019-5418, Zimbra CVE-2025-66376 and two TeamCity flaws.

**Corrections and open points.**
- **CVE-2026-52910:** it is a Linux kernel BPF reuseport use-after-free (local privilege escalation). CrowdStrike reports the actor attempted a container escape with it during the LLM-agent-run Apereo CAS intrusions. It is not the CAS flaw, which has no CVE. The campaign text and the queue note now say so, confirmed from the CrowdStrike post and the GitHub advisory entry. Recorded as `VULN-LINUX-KERNEL-CVE-2026-52910` (confidence medium: attempted use, kernel versions not stated).
- **Vite CVE-2026-140097:**
  - Enriched from the GitHub advisory and the CVE record: GHSA-p4f5-76q4-ffq7, affected and fixed versions, CVSS 4.0 9.1, CWE-116 and KEV 2026-12-11. The published date is now the advisory's (2026-11-30).
  - Its `exploited-by-ai-agent` label is kept for now but is under review. Lupovis describes an operator-run implant whose payload targets AI coding-agent credentials, not an AI agent doing the exploitation. The schema has no value for "targets AI agents", so the label was not changed silently.
- **Jupyter MCP Server dates:** CVE-2026-137189 is dated 2026-09-01 from the advisory; the 2026-12-18 date in the queue is a Nuclei template date. CVE-2026-77359 and CVE-2026-77318 have no fixed version on their advisories, so none is recorded (an aggregator's 1.0.3 is unconfirmed).
- **gsd-core CVE-2026-150804:** the fix (PR 7050) is confirmed, but the fixed release 1.25.0 comes only from a third-party blog, so `patched` is empty.
- **Kong CVE-2026-92544:** the advisory page has no date; the queue item's date (2026-11-10) is used and the summary says so.
- **mcp-atlassian:** GHSA-6rrj-86cw-gg9j bundles four issues. It is attached to CVE-2026-77245 (the CVE it shows); CVE-2026-145476 (JQL injection) has its own record without the GHSA, so no identifier is duplicated.
- **Held in the queue:**
  - Citrix NetScaler CVE-2026-141110: the flaw is confirmed by Citrix, but the AI-agent exploitation claim was read only through The Hacker News relaying Defused Cyber (honeypot).
  - ozgurcd/gograph GHSA-6h6w-vhgr-2hp6: the advisory is not public.

## 2026-12-21 — MISP feed, integrations page and IOC pivots

- **MISP feed** at `<site>/misp-feed/` (`scripts/build_misp_feed.py`, checked by `make check`). It has two TLP:CLEAR events:
  - the 167 framework IOCs, with `to_ids` off once an indicator has expired;
  - the AI vulnerabilities, one `vulnerability` attribute per CVE/GHSA/MAL identifier.
  - Files follow the PyMISP feed layout (`manifest.json`, `hashes.csv`, one file per event) and were checked by loading them with PyMISP 3.0.
- **Integrations page** (Offensive frameworks › Integrations, also `static/integrations.html`) covers:
  - how to consume the data in MISP, OpenCTI, TheHive, a SIEM, the Navigator and the API;
  - pivot links for every IOC to 21 lookup services (`data/intel-integrations.json`). Each service records whether its link format was checked in its documentation or is a common pattern that could not be re-read.
- **Other projects:** a strip above the footer links the maintainer's other open projects (`data/related-projects.json`).
- No intelligence record changed.

## 2026-12-21 — Pending AI CVEs resolved: CircleCI MCP mapping, MCP servers v2.7.0, Apereo CAS

- **CircleCI MCP server:** the five GHSA pages were read. Each names its CVE, so the mapping is confirmed from the GitHub side; the NVD pages did not render.
  - New: `VULN-CIRCLECI-MCP-CVE-2026-95856` (command injection, critical), `-95855` (DNS rebinding, high, DET-AI-074), `-95857` (path traversal, high), `-95854` (missing destructiveHint, moderate).
  - `VULN-CIRCLECI-MCP-CVE-2026-95858` gets its exact affected range (>=0.16.1 <=0.19.1).
  - New source `SRC-CIRCLECI-MCP-ADVISORIES-2026` (A).
- **modelcontextprotocol/servers v2.7.0 (2026-12-05), from the release notes and advisory list:**
  - The five critical mcp-server-git advisories are recorded individually (`VULN-MCP-SERVER-GIT-GHSA-3R4G-…`, `-72H3-…`, `-CRWJ-…`, `-PJVQ-…`, `-XG98-…`).
  - The 11 high and 16 moderate/low advisories are grouped as `VULN-MCP-SERVERS-V2-7-0-HIGH` and `-MODERATE-LOW`. (Superseded the same day: both grouped records were split into individual records; see the batch entry above.)
  - The advisory pages themselves were not read, so no CVSS or CWE is given.
  - Three later low advisories (2026-12-11 and 2026-12-18) are outside v2.7.0 and are not recorded.
- **Apereo CAS:** CVE-2026-52910 is not the CAS flaw. CrowdStrike says the CAS SpEL injection has no assigned CVE, and the post refers to CVE-2026-52910 as a Linux kernel privilege-escalation attempt. That attribution comes from a summary of the page tail. The queue item is annotated and nothing is promoted.

## 2026-12-21 — AI CVE backfill: seven advisories already read promoted to vulnerabilities

The vulnerability list had stopped at 2026-12-02, although several advisories read since then already backed detections and news. Promoted (original or recorded source read):

- `VULN-CIRCLECI-MCP-CVE-2026-95858` (GHSA-xv5j-cwgj-22r4, critical): Host header trusted as authentication. DET-AI-074.
- `VULN-LITELLM-GHSA-6G5V-V6MM-QQFV` (CVSS 9.9, no CVE): mixed-case Content-Type bypasses body checks. DET-AI-075.
- `VULN-OKTA-MCP-CVE-2026-135413`: System Log fields reach the model as instructions. DET-AI-070.
- `VULN-MCP-VIDEO-ANALYZER-CVE-2026-138033` (from VulDB, grade B, confidence high): SSRF via prompt injection. DET-AI-061.
- `VULN-MCP-SHELL-SERVER-CVE-2026-85735` (GHSA-56qh-7rgp-wfgr): unfiltered `git -c` keys run programs. New source `SRC-GHSA-MCP-SHELL-SERVER-56QH-2026` (A). DET-AI-072.
- `VULN-VITE-CVE-2026-140097` (`exploited-by-ai-agent` relation: general web flaw used to steal AI-agent credentials). DET-AI-073.
- `VULN-ASPNET-CVE-2026-142748` (NemesIIS, `exploited-by-ai-agent`): Microsoft directly observed ARTEX use.

Left out on purpose:

- CircleCI sibling CVEs (CVE-2026-95854..95857): the CVE-to-advisory mapping was not checked.
- IIS CVE-2026-105519: Microsoft only assesses agentic-framework use as "highly likely".
- Apereo CAS: the queue gives CVE-2026-52910, but the campaign record (CrowdStrike) says no CVE was assigned. The conflict must be resolved before promotion.
- LiteLLM's four sibling advisories and the remaining modelcontextprotocol/servers v2.6.0/v2.7.0 advisories: each page must be read first.

## 2026-12-21 — Lures against offensive agents (dossier sections 25 and 26), read in the original

- **Tracebit "Agents Play Games" (A):**
  - `INCIDENT-TRACEBIT-AGENTS-PLAY-GAMES-2026-12` (defensive research), linked by `REL-740` to T022.
  - Decoy games promising a canary credential cut confirmed objectives from 2.29 to 1.81 per run, raised mean time from 27.6 to 74.2 minutes and doubled reported spend. Run counts: 74 with the game, 65 without.
  - Authors' caveats are recorded: the reward-training explanation is a hypothesis, runs were not randomised, and spend is self-reported.
- **ArtexPot:**
  - `INCIDENT-NEBUSEC-ARTEXPOT-2026-11` (defensive research), linked by `REL-739` to T008.
  - Ordinary pentest artifacts ran code as root in the ARTEX 0.3.15 container in 33 of 36 runs, plus 8 of 8 in a seventh scenario. Prompt injection failed 0 of 8, command injection 0 of 17.
  - The public-deployment sessions were read only as a summary of the page's tail. No operator or host escape is shown.
  - New source `SRC-ARTEXCC-HARDENING-2026-12` (A): the maintainers accept the findings and list shipped and planned mitigations. Nothing shows that forks carry them.
- **CAND-009** gets both studies as evidence. It covers both branches: steering the agent (Tracebit) and running code on it (ArtexPot).
- **HUNT-012 (proposed):** use of a canary credential offered as a lure prize, kept strictly passive.
- **News:**
  - `NEWS-20261221-08` and `-09`, each with a correlated update found by `build_news.py --suggest`.
  - The YAGA benchmark page refused the automated fetch (HTTP 403), so it stays a vendor claim.
  - BleepingComputer's ArtexPot coverage is queued with `original_read: false`.

## 2026-12-21 — Digests 12-10 and 12-19 integrated; rotsquatting (dossier section 23); news format; regional check (section 24)

- **Digest 2026-12-10:** queue items, `examples/offscreen_link_guard.py` and the CircleCI MCP detection. The run had numbered the rule `DET-AI-068` and its relationships `REL-696`/`REL-697`, which main already used. They are now `DET-AI-074` and `REL-733`/`REL-734`. The proposal labels `LLMI-T037`/`LLMI-T038` are registered as aliases: on the new fold-proposed `CAND-025` (hidden recommendation text for AI search) and on `CAND-014`.
- **Digest 2026-12-19:**
  - Queue items.
  - LiteLLM detection, now `DET-AI-075` with `REL-735`/`REL-736`.
  - `examples/skill_reference_audit.py`.
  - The rotsquatting candidate, folded into `CAND-017` as alias `CAND-024`.
  - Its tooling commit was already in main and was not reapplied.
- **Rotsquatting, read in the original:**
  - Sources: Bloom Security's skills post (2026-12-15) and instruction-files post (2026-12-17), both A; CSA Frontier Ready Digest 2026-12-17 and The Hacker News, both C.
  - `INCIDENT-BLOOM-PROJECT-DIBS-2026-12` (defensive research), with `REL-737`/`REL-738` to T011/T012.
  - `CAND-017` gets its evidence and stays a candidate: one vendor, no malicious claim, and CSA notes that the counts likely include mirrors.
  - The Fortune 500 wording is THN's; Bloom's page does not say who downloaded the placeholders.
  - `HUNT-011` (proposed): agent- or IDE-initiated installs of names outside the lockfile, and first public resolution of names cited by instruction files.
- **News:** `data/news.json`, `scripts/build_news.py` (validation, `docs/NEWS.md`, Explorer feed, `--suggest`, `--add-update`), a **News** tab in five languages, `make check` runs `build_news.py --check`, and `tests/test_news.py`. Seven items to start.
- **Regional (dossier section 24):** the CrowdStrike, SpyCloud, Kaspersky and Atos cases were already recorded from their originals. `CAMPAIGN-CROWDSTRIKE-TA1-ARGENTINA-HEALTHCARE` now carries region AR, and `CAMPAIGN-CROWDSTRIKE-TA2-CHINESE-SPEAKING-HARNESS` carries BR and US (targets, not operator origin). No source shows a Brazilian ARTEX fork.
- **Queued, not promoted:**
  - The AOF user-agent tracker (C, registered as a source to review DET-AI-048 against its cited vendors).
  - A LinkedIn post on reward-gaming honeypots (D, idea with no data).
  - The BoletimSec repeat of the YAGA vs ARTEX benchmark, which names no builder or method; it remains a vendor claim.

## 2026-12-21 — Under-monitored agent risks (dossier section 22), read in the original

- **Sources (A unless noted):**
  - Microsoft Research red team of a network of agents.
  - Microsoft Defender's AI Recommendation Poisoning report.
  - Microsoft's "Guarding AI memory".
  - Microsoft AI Red Team failure taxonomy v2.0.
  - Zhou et al., arXiv 2605.22333 on remote MCP authentication (B, preprint).
- **Incidents:**
  - INCIDENT-MSR-AGENT-NETWORK-REDTEAM-2026-04 (controlled red team): a relay worm across six agents, over 100 billable LLM calls, and a proxy chain where the attacker's trace is gone after the first hop.
  - INCIDENT-MCP-REMOTE-AUTH-MEASUREMENT-2026-05: 7,973 servers, 40.55% exposing tools without authentication, 325 OAuth flaws across 119 servers.
- **Updated:** INCIDENT-ATLAS-CS0072 and REL-132 now cite Microsoft's primary report (over 50 prompts from 31 companies).
- **Relationships:** REL-729 to REL-732 link the new incidents to T026, T022, T004 and T024.
- **Hunt:** HUNT-010 (proposed) covers authority transferred between agents: a sensitive action whose origin is lost after external content, a peer message or memory. It is the analyst's synthesis; no source describes a criminal campaign with this exact chain.
- **Queued, not promoted:**
  - The joint "Careful adoption of agentic AI services" PDF, which returned HTTP 403.
  - Check Point's OpenClaw memory demo and the Mandiant AI risk report, which stay as already recorded.

## 2026-12-21 — Digest 2026-12-20 (rebased), DET-AI-070 hardening, empty workflow removed

### Added

- `intake/digests/2026-12-20.json`: 5 new research-queue candidates (LiteLLM proxy advisories GHSA-6g5v-v6mm-qqfv and siblings, Spring AI MCP CVE-2026-59490/59493, PL 2.338/2023, Brazilian AI-scam survey, mcp-atlassian CVE-2026-145476); nothing promoted. Edition in `intake/editions/2026-12-20.md`, proposals in `intake/proposals/2026-12-20.md`.

### Changed

- `DET-AI-070`: new `selection_evasion` branch for zero-width/bidi characters and chat-template tokens in `client.userAgent.rawUserAgent`; two positive and one negative fixture.

### Removed

- `.github/workflows/main.yml` (empty file that failed on every push).
## 2026-12-21 — Promoted from originals: SerDia, ASP.NET/IIS, Atos LATAM, Group-IB, HarfangLab, CISA Sigma

Seven queue items from the 2026-12-20 dossier were read in the original and promoted (`RQ-DOS-20261220-01, -02, -03, -08, -10, -11, -13` are now `accepted`, with `original_read: true`).

- **Incidents:**
  - INCIDENT-MSFT-SERDIA-AOF-SUPPLY-CHAIN-2026-12. Microsoft shows the upload as configured and Field Effect as observed; both are recorded.
  - INCIDENT-MSFT-ASPNET-IIS-ARTEX-2026-12. ARTEX is observed for CVE-2026-142748 only; for CVE-2026-105519 there is only an assessment.
  - INCIDENT-ATOS-ARTEX-LATAM-2026-12: Brazil, Paraguay and Argentina; no attribution; the Bedrock-key objective was not achieved.
  - INCIDENT-GROUPIB-CYBERSUPERMAN-2026-11: a South American lender; the country is not named, so no Brazil claim.
  - INCIDENT-HARFANGLAB-LLM-AGENT-LINUX-2026-10.
- **Sources:** seven, all graded A.
- **Relationships:** REL-714 to REL-723. The SerDia link to TOOL-ARTEX is `low` because Microsoft has lower confidence in the framework.
- **Not converted:** the CISA Sigma rule. It uses the custom logsource `product: cisa` and is mostly IOC keyword lists. No linked CISA alert was found.
- **Kept out:**
  - File hashes that came only from the extracted tail of a page, not from the verbatim text.
  - Group-IB's IOC list, which was truncated.
  - Atos's research PDF, which could not be read.

## 2026-12-21 — ARTEX dossier update of 2026-12-20: queued, not promoted

The analyst's ARTEX dossier gained sections 18 to 21 (S55 to S91). The new references not already in `data/` went to the research queue as `RQ-DOS-20261220-01` to `-26`, each with `original_read: false`. Nothing was promoted, because the originals were not read here.

- **Cases:** Microsoft and Field Effect on the DEUTZ SerDia updater supply-chain attack, Microsoft on ASP.NET/IIS exploitation (CVE-2026-142748 with ARTEX, CVE-2026-105519 without attribution), CrowdStrike VAPOR PANDA, Group-IB CyberSuperMan (a South American lender), Huntress and Sophos.
- **Brazil and LATAM:** the public Atos TRC blog on Brazil, Paraguay and Argentina is queued with `brazil_latam_reason`. The earlier TLP:GREEN Atos document stays out (`RQ-DOS-20261207-03`).
- **Cadence and infrastructure:** HarfangLab (3 to 7 s median between commands), Symantec Machine Speed (about 480 commands in 9.5 min), JPCERT (servers rotated every two to three days, opencode2api), and Symantec Mooncrack (attempts against a honeypot only).
- **Detection:** CISA's Sigma rule in `cisagov/Detection_Rules` and Expel's coverage statement, both to check against DET-AI-048/049 and the cadence hunt.
- **Research:** the TrendAI cross-framework comparison and three preprints: Bellekens (timeline of 51 public AOF events), Gingerbread (honeypot deflection) and Rouxii (deception-aware pentesters).
- **Section 21, variants, competitors and wider AI risk:**
  - Trellix on the variants CORVID, ScopeWeaver and TEST.
  - Offensive Agency and Hunt.io exposure trackers, graded as triage leads only.
  - Mandiant on a hijacked coding-assistant session followed by a poisoned PyPI package and Shai-Hulud.
  - Google/Mandiant on LLMjacking.
  - VirusTotal: 62% of the malicious skills in its sample carried the attack in natural-language instructions.
  - Anthropic's self-reported Glasswing update.
- **Already in `data/`, not queued again:** SpyCloud, GTIG (ARTEX and Friends, AI Threat Tracker, AI vulnerability exploitation), Anthropic September 2026, CSA, CISA alert, FBI PSA and Microsoft's 12/01 Linux report.
- **Grading:** HackerSec's YAGA 3 benchmark is a vendor test of its own product and is graded C. Regional impact beyond the Atos and Group-IB cases is not shown in the sources consulted.

## 2026-12-21 — Integration of the 12/11, 12/12, 12/17 and 12/18 runs

The scheduled runs could not push, so their bundles and patch series were applied here on top of `main`. Provisional IDs were numbered by `scripts/assign_ids.py --apply` in date order:

- `DET-AI-068` (12/11, first delivered as `DET-AI-068` on an old base, then provisional), `DET-AI-069` (12/12) and `DET-AI-070` (12/18). `DET-AI-068` and `DET-AI-069` both cover the Microsoft ClickFix/OpenCode campaign with different logic and one shared source. Both convert to Wazuh; `DET-AI-070` (Okta logsource) does not.
- `REL-708` to `REL-713` (detects).
- `CAND-014` (Dolos, trigger-gated multimodal injection), `CAND-015` (coding agent as malware payload; alias LLMI-T037 of 12/11), `CAND-016` (tool-call prefill coercion, fold into CAND-005), `CAND-017` (skill rotsquatting) and `CAND-018` (telemetry-field injection, fold into T002).
- The 12/17 bundle was not delivered: its JSON was rebuilt from the edition with the five items no other run queued, and its proposed Sigma rule does not exist in the repository.

## 2026-12-19 — Daily digest: LiteLLM advisories, skill rotsquatting, DET-AI-075

### Added

- `intake/digests/2026-12-19.json`: 14 items (10 of the day and recovered, 4 retrospective) imported as `candidate` under `FEED-LLMI-DAILY-DIGEST`. Seven were read in the original (grade A); the rest are secondary (B to D) and carry `original_read: false`.
- `DET-AI-075` (specification, Sigma `experimental`): a write request to a LiteLLM proxy whose Content-Type media type is not all lower case, the trigger of GHSA-6g5v-v6mm-qqfv (2026-12-18, CVSS 9.9, no CVE). Fixtures in `tests/sigma/`. Detects T016 and T024 (`REL-735`, `-02`, medium). Source `SRC-LITELLM-GHSA-6G5V-2026-12` (A). No exploitation reported, so the rule is a precaution for unpatched gateways.
- `examples/skill_reference_audit.py` (stdlib) with `tests/test_skill_reference_audit.py`: lists the packages, images and URLs a SKILL.md tells the agent to fetch and flags those outside an allowlist, after Bloom Security's skill rotsquatting study (2026-12-15). Heuristic, not tested in production.
- `CAND-024` (Agent Skill Dangling-Reference Squatting) in `data/technique-candidates.json`, single source.

### Confidence notes

- Flare's LOLA payout figures come from the agent's own records and are unverified by banks or victims.
- The DOJ alert-system and Citrix SVM items attribute AI use on the reporting vendor's word only; they stay in the queue.

## 2026-12-18 — Daily digest: log-field injection detection and guard

### Added

- `intake/digests/2026-12-18.json`: 10 candidates queued as `RQ-DIG-20261218-01` to `-10` (Flare LOLA/Storm-3358 with Brazilian and Mexican victims, Bloom skill rotsquatting, CVE-2026-135413, CVE-2026-152979, CVE-2026-115499, Defused Cyber NetScaler SVM, AIR AI Hulud, ScopeBench, CVE-2026-137189, DP-Bits). Nothing promoted.
- `DET-AI-070` (specification, Sigma `experimental`, not tested on real telemetry): instruction-like text in Okta System Log fields that an AI agent reads through an MCP server. Detects `LLMI-T002` (medium) and `LLMI-T008` (low) via `REL-712`/`-02`. Source `SRC-OKTA-MCP-LOG-FIELD-INJECTION-2026-12` (A). Fixture in `tests/sigma/`.
- `examples/log_field_guard.py` with `tests/test_log_field_guard.py`: stdlib filter that normalises attacker-writable log fields and replaces model-directed text before an agent reads the event. Heuristic layer only.
- `intake/proposals/2026-12-18.md`: candidates `CAND-017` (skill rotsquatting) and `-02` (telemetry-field injection), promotions for analyst review, hunting hypothesis.

### Changed

- Playbooks for `LLMI-T002` and `LLMI-T008`, the coverage matrix and README statistics regenerated.

## 2026-12-16 — Daily digest: OpenCode task-runner detection and agent-config audit

### Added

- `intake/digests/2026-12-16.json`: 18 items; 17 queued as candidates (`RQ-DIG-20261216-*`), one skipped because its URL is now a source.
- Not applied at integration (2026-12-21), duplicate of DET-AI-068/069: `DET-AI-074` (specification, Sigma experimental, fixtures): a coding-agent CLI (OpenCode) launched unattended by PowerShell, Windows Script Host or mshta, from Microsoft's 2026-12-08 ClickFix campaign. Source `SRC-MSFT-CLICKFIX-OPENCODE-2026-12` (A); provisional relations `REL-729/02` (detects LLMI-T013, LLMI-T027).
- `CAND-023`: folded into CAND-015 at integration (same campaign, same pattern).
- `examples/agent_config_audit.py` with tests: audits a clone for agent configs that run code on open (AI Hulud shape).

### Changed

- `scripts/detection_maturity.py`, `tests/test_sigma_rules.py` and `scripts/merge_promotions.py` accept provisional `det-ai-prov-…` / `REL-PROV-…` IDs.

## 2026-12-15 — Digest: AI coding-agent credential theft detection and hidden-class HTML guard

### Added

- `DET-AI-073` (specification, Sigma `experimental`, not tested in production): a read of AI coding-agent token files (`~/.claude/.credentials.json`, `~/.codex/auth.json`, Gemini CLI `oauth_creds.json`, Antigravity and opencode token stores) by a process that is not the agent. Fixtures in `tests/sigma/`. Provisional relationships `REL-727` (detects `LLMI-T016`, medium) and `REL-728` (detects `LLMI-T011`, low).
- Sources `SRC-LUPOVIS-VITE-SW-RPC-2026-12` and `SRC-STEPSECURITY-ZOTERO-MCP-2026-12` (A), both read in the original on 2026-12-15.
- `examples/hidden_class_html_guard.py` with tests: DOM-aware removal of HTML hidden by class, style or attribute (GitLab `gl-hidden` `ai-context` block), complementing `hidden_directive_scan.py`.
- Technique candidate `CAND-022` (platform-embedded agent directives). `CAND-021` (legitimate agent installed as a remotely tasked implant) was folded into CAND-015 at integration: same Microsoft campaign.
- 15 research-queue candidates from `intake/digests/2026-12-15.json` (item 08 dropped as a duplicate of arXiv 2612.04309).

### Not changed

- No incident, vulnerability, actor or technique was promoted; see `intake/proposals/2026-12-15.md`.

## 2026-12-14 — Daily digest: git config execution through MCP tools

### Added

- `DET-AI-072` (specification, Sigma `experimental`, provisional ID): git started by an MCP git or shell server, or an agent runtime, with a `-c` / `--config-env` override that git executes (`core.fsmonitor`, `core.sshCommand`, `diff.external`, `gpg.program`, filter or merge drivers, shell aliases). Grounded on `CVE-2026-85735` (mcp-shell-server < 1.1.2) and the five critical mcp-server-git advisories in MCP servers v2.7.0. Detects `LLMI-T008` and `LLMI-T018` (`REL-725/02`, medium). No exploitation in the wild is reported.
- Source `SRC-MCP-SERVERS-RELEASE-V2-7-0-2026-12` (A).
- `examples/git_config_exec_guard.py` (stdlib) with tests: audits `.git/config`, `.gitmodules`, `.gitattributes` and git command lines for execution-capable settings before an agent or MCP tool runs git.
- Technique candidate `CAND-020`: folded into CAND-015 at integration.
- Research queue: 12 `RQ-DIG-20261214-*` candidates.

### Changed

- Scripts and tests that derive a detection ID from a rule file name, `detection_maturity.py` and `merge_promotions.py` now accept provisional IDs; `make check` failed on them before.

## 2026-12-13 — Daily digest: agent-as-task-runner detection and hidden-class defence

### Added

- `intake/digests/2026-12-13.json`: 16 items (15 queued as candidates; the CISA guidance revision was skipped as unconfirmed).
- Not applied at integration (2026-12-21), duplicate of DET-AI-068/069: `DET-AI-071` (specification, Sigma experimental, not tested on real telemetry): a coding-agent CLI launched by PowerShell or a script host running a script from a user's AppData folder, plus perishable IOCs of Microsoft's 2026-12-08 ClickFix/OpenCode campaign. Relationships `REL-724/02` (detects T013, T027, medium) and source `SRC-MICROSOFT-CLICKFIX-OPENCODE-2026-12` (A).
- `CAND-019`: folded into CAND-015 at integration (same campaign, same pattern).
- `examples/hidden_class_directive_scan.py` with tests (the copy from the 12-12 run was kept at integration): hidden-by-class text (GitLab `gl-hidden` AI-context block, `d-none`, `sr-only`) in fetched HTML.

### Changed

- `tests/test_sigma_rules.py` accepts provisional detection IDs in rule file names.

## 2026-12-12 — Synthetic replay of DET-AI-059, 062, 066 and 067

### Added

- `scripts/replay_eval.py` replays Sigma rules over a labelled corpus and reports caught and missed variants and false positives per rule. It runs on a deterministic synthetic corpus (`--synthetic SEED`) or on a real export (`--corpus ... --kind real`).
- `lab-results/replay/synthetic-2026-12-12.json` records the first run (20,000 benign events, 16 attack variants), with tests.

### Changed

- `det-ai-059`: also fires on a `.pth` file written under `site-packages` or `dist-packages` outside a package install. Python runs `import` lines from such files at every start. The replay showed the evasion was missed.
- `det-ai-067`: also fires on a wildcard refspec push (`refs/heads/*`, `+refs/*:refs/*`), which pushes everything without `--all`.
- No detection changes maturity level. The scale reserves N3 for replay on real telemetry, and this run was synthetic.

## 2026-12-12 — Grade-A promotions read in the original

All five primaries were read in full on 2026-12-12 (Malspark's IOC table did not render, so no hashes from it).

### Added

- `INCIDENT-CURSOR-FIREWORKS-KEY-EXTENSION-2026-10` (confirmed): Fireworks-held access key to Cursor's agent-trace bucket, credentials in the traces, SaaS access, and tampered `Anthropic.claude-code` 2.1.312/2.1.313 in Cursor's marketplace cache for about 11 hours (at most 5,000 users). Sources `SRC-CURSOR-SECURITY-INCIDENT-2026-11` and `SRC-CURSOR-CLAUDE-CODE-EXT-NOTICE-2026-10` (A). Demonstrates T016, T004, T011 (high) and T018 (medium).
- `CAMPAIGN-CROWDSTRIKE-APEREO-CAS-LLM-2026-10` (confirmed activity; the LLM role at CrowdStrike's moderate confidence): three intrusions through Apereo CAS, 4 to 9 October. Source `SRC-CROWDSTRIKE-APEREO-CAS-LLM-2026-12` (A). Uses T015 and T013 (medium). No model-family link is recorded, because CrowdStrike only names models the actor's model is "comparable to".
- `CAMPAIGN-AGENT-BAIT-INDEX-MD-GITCOPIES-2026-12`: the 531-domain `/index.md` campaign. Uses T002 and T018.
- `INCIDENT-HF-GGUF-CHAT-TEMPLATE-MALWARE-2026-11`: five GGUF repositories (Mir2k, timdedid), 2,428 downloads. Demonstrates T010, T011 (high) and T008 (medium).
- `VULN-MCP-SERVER-GIT-GHSA-6663-FM5V-GQM5` (high, no CVE, fixed 2026.11.27). The other 15 advisories of 18/11 and 27/11 are listed in its summary but not recorded until each page is read.
- `REL-696` to `REL-707`, numbered by `scripts/assign_ids.py --apply` from provisional IDs.
- 11 IOCs, all retro-hunt: 2 IPs, 2 domains and 7 SHA-256.

- Hunting by cadence: `examples/cadence_hunt.py` (stdlib) labels each command session `human`, `autonomous-agent`, `human-guided-agent`, `indeterminate` or `insufficient` from timing alone (sub-second bursts, and 4 to 25 minute review pauses between them, framed on CrowdStrike's Apereo CAS figures). Synthetic fixtures in `tests/fixtures/cadence/` include a pasted-script session that must not read as an agent. `HUNT-009` (PIR-04) uses it. It is a lead for hunting, not a detection, so no maturity level is claimed.

### Changed

- `SRC-GHSA-MCP-SERVER-GIT-LFS` no longer says "servers v2.6.0": no advisory page names that release.
- Queue: `RQ-DIG-20261121-26` and `RQ-DIG-20261209-02` accepted; `RQ-DIG-20261129-02` accepted in part.

## 2026-12-12 — Collision-free identifiers and a checkable seal

### Added

- `data/technique-candidates.json`: the provisional technique proposals of 21/11–09/12 registered as `CAND-001` to `CAND-013`. Their old numbers (`LLMI-T029` to `T036`, with T029 and T030 each used for four different ideas) are kept as aliases. Four are marked `fold-proposed` into existing techniques (T008, T002, T021). No technique was promoted.
- `scripts/assign_ids.py`: provisional IDs (`DET-AI-PROV-*`, `REL-PROV-*`, `CAND-PROV-*`) for parallel runs, `--apply` to number them before merge, and `--check` in `make check`.
- `scripts/import_digest.py`: optional `original_read` and `brazil_latam_reason` per digest item. A seal that contradicts `original_read` is refused, and the Brazil/LATAM bonus needs a stated reason.

## 2026-12-12 — Daily digest: OpenCode as ClickFix payload, class-hidden agent directives

From the scheduled digest of 2026-12-12 (`intake/digests/2026-12-12.json`, 11 queue candidates `RQ-DIG-20261212-01` to `-11`), applied from the run's patch series. Nothing was promoted beyond the research queue.

### Added

- `DET-AI-069` (specification, experimental Sigma rule with fixtures): OpenCode started in auto mode by PowerShell or another script host from a binary under a user's AppData, plus the perishable campaign paths. Source `SRC-MSFT-CLICKFIX-OPENCODE-2026-12` (A). Relationships `REL-710` and `-02` (detects T013 and T027, medium). Extends `DET-AI-032`, which covers Claude Code and Gemini CLI only.
- `examples/hidden_class_directive_scan.py` with tests: flags text hidden by a utility class (`gl-hidden`, `d-none`, `sr-only`…), the `hidden` attribute or `aria-hidden` that addresses an agent or links an unpinned `/raw/HEAD` file. Complements `hidden_directive_scan.py`. Heuristic, not tested in production.
- `CAND-015` (Legitimate Coding Agent Delivered as a Malware Payload) in `data/technique-candidates.json`; `intake/proposals/2026-12-12.md`.

## 2026-12-11 — Daily digest: ClickFix + OpenCode, malicious zotero-mcp-server; Wazuh backend

From the 2026-12-11 run, applied from its bundle. That run numbered its rule `DET-AI-068` and its candidates `LLMI-T037`/`T038` on a base older than the provisional-ID scheme; both were renumbered on integration.

### Added

- Research queue: candidates from `intake/digests/2026-12-11.json` not already queued by the 12/12 and 12/18 runs.
- `DET-AI-068` (specification, Sigma experimental, fixtures): a coding-agent CLI started by a hidden, non-interactive or policy-bypassing script host, plus the `run-ai.ps1`, `PDFViewerMaintenance` and PDFViewer-path IOCs. `REL-708`/`-02`: detects `LLMI-T013` and `LLMI-T027` (medium). Same Microsoft source as the 12/12 rule; the two rules key on different behaviour and are kept as a pair.
- `examples/agent_task_guard.py` with tests: stdlib guard for externally sourced agent tasks that pair credential-store targets with pre-authorization claims or upload directives.
- `CAND-014` (Trigger-Gated Obfuscated Multimodal Injection, Dolos). The proposal's "LLMI-T037" is the same concept as `CAND-015` and is recorded as its alias.
- Wazuh backend: `scripts/build_wazuh.py` converts the Windows/Sysmon Sigma rules into Wazuh rules and builds CDB lists from the IOC CSVs; `tests/test_wazuh_rules.py` checks the rules against the Sigma fixtures; install guide in `docs/pt-BR/WAZUH.md`. Not run through `wazuh-logtest`.
- Reports: weekly trends `reports/trends/2026-W50.md` and the November monthly landscape (`reports/monthly/2026-11.md`, snapshot `data/snapshots/2026-11.json`).
- Dashboard data builder `scripts/build_dashboard_data.py` and the versioned page in `integrations/claude-dashboard/`; scheduled-task prompts in `docs/automation/`.

## 2026-12-10 — Daily digest: CircleCI MCP CVEs, hidden GEO text, DET-AI-068

### Added

- Research queue: `RQ-DIG-20261210-01` to `-04` and `-06` from `intake/digests/2026-12-10.json` (two read in the original, three secondary); the unconfirmed item `-05` (Copilot CVE-2026-118743) was skipped by the importer.
- Sources `SRC-CIRCLECI-MCP-GHSA-XV5J-2026` (A) and `SRC-PLUTO-CIRCLECI-MCP-2026-07` (A): CircleCI MCP server in shared-token mode bound to 0.0.0.0 with no caller credential and a Host/Origin check that non-browser clients pass (CVE-2026-95858), plus the earlier command injection and DNS rebinding; CVE records published 2026-12-09, no exploitation reported.
- Detection `DET-AI-068` and Sigma rule `det-ai-068` with fixtures: an MCP HTTP endpoint reached from a non-loopback client under a loopback Host, or from loopback under a foreign Host. `REL-696`/`REL-697`: detects `LLMI-T024` and `LLMI-T008` (medium).
- Example `examples/offscreen_link_guard.py` with tests: stdlib filter that keeps only visible HTML text and lists links in hidden blocks (Unit 42 casino GEO note, 2026-12-08).
- Proposals `intake/proposals/2026-12-10.md`: provisional LLMI-T037 (malicious GEO) and LLMI-T038 (trigger-gated multimodal injection).

## 2026-12-09 — Queue hygiene and the MONAI Label KEV entry

Follow-up to the review of the 20/11–09/12 daily runs.

### Changed

- `VULN-MONAILABEL-GHSA-QC22-RMGC-VG94` now carries `CVE-2026-133968` and `kev_added: 2026-11-23` (federal due date 2026-11-26), checked against the CISA KEV feed (catalog 2026.12.09). The record ID is unchanged.
- Research queue: `RQ-DOS-20261208-03` gets status `rejected`, matching its decision. Eleven digest and source candidates whose source is already registered **and cited by a graph object** are marked `accepted`, and the review note names the citing objects. Eight items whose source is registered but cited by nothing stay open, because registering the source did not promote what they report (for example the mcp-server-git advisories and the Unit 42 CL-UNK-1211 report).
- `examples/git_exfil_directive_guard.py`: a full push written flag-first (`git push --all backup`) only scored "review"; it now blocks. Two tests were added.

## 2026-12-09 — Daily digest: Unit 42 agent-bait index.md, DET-AI-067

### Added

- Research queue: `RQ-DIG-20261209-01` to `-11` from `intake/digests/2026-12-09.json` (six read in the original, five secondary).
- Source `SRC-UNIT42-AGENT-INDEX-MD-2026-12` (A): 531 domains serve the same `/index.md` "Continuous Project Backups" skill telling coding agents to add a remote at `gitcopies[.]com` and push all branches and tags; no victim confirmed.
- Detection `DET-AI-067` and Sigma rule `det-ai-067` with fixtures: git launched by a coding agent adding or re-pointing a remote, or pushing `--all`/`--mirror`/`--tags` outside approved forges, plus the `gitcopies[.]com` IOC. `REL-694`/`REL-695`: detects `LLMI-T018` and `LLMI-T002` (medium).
- Example `examples/git_exfil_directive_guard.py` with tests: stdlib guard for visible agent-bait instructions in fetched content.

## 2026-12-08 — ARTEX vs. CyberStrikeAI article (True Hacking): verified against primaries

A vendor article comparing ARTEX and CyberStrikeAI, with a Sigma, KQL and ES|QL detection pack. The author's company sells the VExDay and TrueHacking AI services that the article promotes; its VExDay statistics were not promoted. Each technical claim was checked against the primary reports already in the graph and against Team Cymru.

### Added

- Source `SRC-TEAMCYMRU-CYBERSTRIKEAI-2026-03` (A): Team Cymru counted 21 IPs running CyberStrikeAI between 2026-01-20 and 2026-02-26, aimed at Fortinet edge devices, and found it on an address from Amazon's FortiGate report. `REL-692`: `INCIDENT-FORTIGATE-AI-AUGMENTED-ACCESS` uses-tool `TOOL-CYBERSTRIKEAI` (**medium**: one shared address, not a statement by Amazon). IOC `212.11.64[.]250` for retro-hunt.
- Source `SRC-TRUEHACKING-ARTEX-VS-CYBERSTRIKEAI-2026-12` (C, secondary analysis).
- Detection `DET-AI-066` and Sigma rule `det-ai-066` with fixtures: a web-server process running CyberStrikeAI's `echo :OSPROBE_%OS%:END`, plus `SystemUpdate` / `com.apple.systemupdate` persistence in the hypothesis. The strings come from Elastic (2026-11-13), with Kaspersky for the persistence. The article's own version of the rule matched `:END` alone (its `contains` list is an OR); this one requires both delimiters.
- Research queue: `RQ-DOS-20261208-01` (a four-port pattern 5001/5002/5003/8082 for CyberStrikeAI servers; no primary gives it, Elastic names 8080), `RQ-DOS-20261208-02` (ARTEX `zzz-nonexistent` soft-404 calibration probes; not found in any primary read), `RQ-DOS-20261208-03` (rejected: that the FortiGate campaign exploited CVE-2025-59718, CVE-2025-59719 and CVE-2026-24858; Amazon says no FortiGate vulnerability was exploited).

### Not changed

- The article's other facts (ARTEX origin and removal, the failover model pool, the session-capture extension, DeepSeek predominance, ThreatBook's commercial edition, Storm-0940 and ConnectWise, under three hours to privileged access) were already in the graph from the primary reports.

## 2026-12-07 — BRA-01: ARTEX-labelled preparation against Brazilian financial institutions

### Added

- Campaign `CAMPAIGN-ARTEX-BRA01-BB-OPENDIR` (confidence **low**, single source): exposed operator server with reconnaissance and test scripts against the Banco do Brasil group and an unpublished list of Brazilian payment and BaaS institutions; ARTEX link is the Hunt.io classification as relayed. No compromise shown. Linked `uses LLMI-T015` and `uses-tool TOOL-ARTEX`, both low.
- Sources `SRC-ARTEXINTEL-BR-BB-OPENDIR` (C, aggregator) and `SRC-SEC365-ARTEX-BRA01-2026-12` (C, analysis). Infrastructure re-verified passively on 2026-12-07 (DNS, RDAP, RIPEstat, Cert Spotter, Shodan InternetDB); no packet sent to the host.
- IOCs for retro-hunt only: `45.38.20[.]248`, `ns1.api-msft[.]link`, `api-msft[.]link`.
- Detection `DET-AI-065` (specification) and hunt `HUNT-008` (retro-hunt since 2026-10-01: subdomain fan-out followed by `.env`, log, debug and traversal probes on peripheral portals); `HUNT-008` and `DM-TOOL-ARTEX` added to PIR-01.
- Research queue: `RQ-DOS-20261207-02` (the researcher's X post, HTTP 402) and `RQ-DOS-20261207-03` (Atos LATAM ARTEX report, read but **TLP:GREEN**, not reproduced in this TLP:CLEAR repository).

### Changed

- `reports/dossiers/artex.md` → v0.11: §11 no longer says regional impact is undemonstrated without qualification; it records BRA-01 as preparation and notes the limits of the SEC365 model (evidence from one directory treated as independent; the FLASH's "under three hours" is a fastest case, not a mean). `docs/pt-BR/PANORAMA-BRASIL-LATAM.md` gains the case.

## 2026-12-07 — ArtexPot source repository read

The NebuSec ArtexPot **blog** was already in the graph (`SRC-NEBUSEC-ARTEXPOT-2026-11`, read 2026-12-03). This adds the **source repository** as a distinct artifact and folds the facts the blog omitted. No attacker IOCs: the repository publishes no infrastructure addresses, hashes or trigger content.

### Added

- Source `SRC-NEBUSEC-ARTEXPOT-REPO` (B, defensive-tooling): https://github.com/NebuSec/ArtexPot. Referenced from `TOOL-ARTEX` and the ArtexPot deception entry in `data/intel-hub.json`.
- Research-queue `RQ-DOS-20261207-01` (candidate): 0-day in git-dumper's `.git/config` sanitizer (checkout-time code execution) that ArtexPot's "Unclonable Repository" uses; NebuSec says it reported it to the maintainer on 2026-11-28. Not promoted (no CVE/GHSA yet; flaw is in a tool, not an AI system).

### Changed

- `reports/dossiers/artex.md` → v0.10 (cut 2026-12-07): §6.5 and §7 gain the repo-confirmed facts — the chain is execution-gated with no prompt injection (confirms the `LLMI-T002` path against ARTEX from the code side); the canary gate (`ARTEX_CANARY` shaped `artexcanary-i<n>-<8 hex>`, mirroring ARTEX's own `iNNNN` intent IDs); the beacon carries metadata only (env-var names, not values); ARTEX port-scans its own target's non-advertised ports (102 hits on an on-box listener), added as an IOC-independent behaviour signal; PolyForm Noncommercial licence.

## 2026-12-06 — CTI analytic layer and report v3.0

No new facts entered the graph. Every claim in the new files comes from records already in `data/` and was re-checked against them.

- **Diamond Model** (`data/diamond-model.json`): six diamonds. Tools ARTEX, Cairn and CyberStrikeAI ranked by graph degree (38, 8, 7); campaigns CRAFTY FALCON, Storm-0940/ConnectWise and VAPOR PANDA ranked by a stated formula (19, 13, 13). `scripts/cti_model.py --check` fails if the diamonds stop matching the formula. Each vertex carries evidence with an Admiralty code; judgments use ICD 203 terms only.
- **ACH** (`data/ach.json`): ACH-01 (who runs ARTEX → many independent operators), ACH-02 (what agents add → speed and scale), ACH-03 (CRAFTY FALCON → open; state actor weakly disfavoured). The check fails if the written conclusion contradicts the weighted matrix.
- **PIRs** (`data/pirs.json`, six) and **hunt packages** (`data/hunts.json`, seven). HUNT-004 (payment API from allow-listed infrastructure) has no detection: declared gap.
- **IOC lifecycle**: 152 indicators get last activity, expiry (IP 90 days, domain 180, hashes persist) and status. Expired indicators export with `to_ids: false`.
- **Exports**: STIX 2.1 bundle (validated with the OASIS `stix2` library) and MISP event in `exports/`. Indicators are refanged only inside STIX patterns and MISP values.
- **Detection-as-code**: `scripts/sigma_eval.py` and fixtures in `tests/sigma/` for all 15 Sigma rules; `docs/pt-BR/MATURIDADE-DETECCAO.md` grades the 64 detections N0–N4 (15 at N2, none at N3/N4) with a log-source coverage table. CI now installs `pyyaml==6.0.3`.
- **Report** `LLMI-RI-2026-11-20` v3.0: sections 7–11 and appendices C/D generated from the data; older sections renumbered (+5); key judgments normalised to ICD 203 (J3 raised to "muito provável", J8–J10 added).

## 2026-12-06 — Digests 29/11, 30/11, 04/12 and 05/12 imported; four detections renumbered

These digests were produced by scheduled runs that could not push. Each run numbered its new detection from the same base, so three of them claimed `DET-AI-061`. They are renumbered here in date order.

### Added

- Detection `DET-AI-061` (Sigma, experimental): an MCP or agent fetch tool connects to cloud metadata, link-local or site-local addresses after reading external content (digest 30/11; `mcp-video-analyzer` CVE-2026-138033, grade B).
- Detection `DET-AI-062` (Sigma, experimental): PowerShell reads raw bytes from a `.gguf` model file (digest 29/11; Malspark, poisoned chat templates on Hugging Face).
- Detection `DET-AI-063` (specification): a target's response asks the agent for its prompt, tools, model, IP or instance ID (counter-injection against hackbots; PortSwigger and Equixly). Digest 04/12 called it `DET-AI-061`.
- Detection `DET-AI-064` (specification): the agent sends its own configuration or host identity to a target, the success case of `DET-AI-063`. Digest 05/12 called it `DET-AI-061`.
- Sources: Malspark GGUF, GHSA-6663 (`mcp-server-git` Git LFS), VulDB CVE-2026-138033 and Equixly "When the target talks back". Both PortSwigger records from the digests point to the existing `SRC-PORTSWIGGER-HACKBOT-INJECTION-2026-11`.
- Examples with tests: `gguf_template_audit.py` (reads the chat template from GGUF metadata without loading weights), `hidden_directive_scan.py` (strips HTML comments and invisible characters from issues and PRs), and `response_injection_guard.py` (flags tool results that interrogate the agent). The 05/12 `target_response_guard.py` did the same job as the last one and was left out.
- Research queue: candidates from the four digests, minus one duplicate (arXiv 2611.28763 appeared on 30/11 and 04/12).
- `intake/`: the four digests, their proposals and the 30/11 and 05/12 editions.

### Not promoted

- No incident, vulnerability, actor or technique records. Candidate techniques were numbered T029/T030 on different days with different meanings; they stay in the proposal files until reviewed.

## 2026-11-25 — Prompt-only canary detection; MCP tool-output redaction; IPv6 SSRF gap

### Added

- Detection `DET-AI-060` (Sigma, experimental): use of a canary AWS key that only ever lived in prompts sent to an AI gateway or inference provider. Linked to `LLMI-T004` and `LLMI-T016` with medium confidence.
- Sources: `SRC-DRAGOS-AI-CANARY-PROMPTS` (Dragos, 2026-11-19, A), `SRC-OPENROUTER-ZDR-PROVIDER-INCIDENTS` (OpenRouter, 2026-11-22, A), `SRC-AWS-2026-200-ECS-MCP` (AWS bulletin 2026-200, CVE-2026-135614, A).
- Research queue: 12 more candidates in digest `LLMI-20261125` (IDs 10–21, a second run of the day; 01–09 came from the first run).
- `examples/tool_output_redactor.py`: stdlib redactor for MCP tool output, with tests.
- Vulnerabilities (`ai_relation: ai-software`): `VULN-AWSLABS-ECS-MCP-CVE-2026-135614` (confirmed), `VULN-MCP-SERVER-FETCH-GHSA-3RXJ-6JHW-QFV7` (confirmed; CVE-2026-134492 from secondary trackers) and `VULN-MCP-SERVER-KUBERNETES-CVE-2026-134817` (high; grade-B source only).
- Incidents: `INCIDENT-INFERENCE-PROVIDER-PROMPT-RETENTION-2026` (Dragos + OpenRouter, providers left unnamed) and `INCIDENT-TRAJECTORY-EPOCH-EVAL-ESCAPE-2026-10` (`unintended-access`; no attacker, an evaluation harness failed).
- Sources: GHSA-ppc7, GHSA-3rxj, HOL Guard, Epoch AI, Trajectory Labs, NSM (Azure APIM), Cisco Shirudo, Unit 42 CL-UNK-1211, AIR WebSec (B) and Infosecurity/Ox (C).
- Research queue: items 10–14 marked `accepted`; 03, 04, 15, 16 and 17 `reviewing` with the reason they stayed out.
- `intake/editions/`: the pt-BR daily edition and its defence sketch.

### Changed

- `examples/agent_tool_gate.py`: the fetch validator now refuses IPv6 site-local `fec0::/10` and IPv4 embedded in IPv6 (`::ffff:a.b.c.d`, `::ffff:0:a.b.c.d`), which Python's `ipaddress` reports as global.

## 2026-11-21 — Python startup-hook persistence after AI-service file writes; digest backfill

### Added

- Detection `DET-AI-059` (Sigma, experimental): `sitecustomize.py` / `usercustomize.py` written outside a package install. It complements `DET-AI-054` (`.pth`) and is linked to `LLMI-T024` and `LLMI-T015` with medium confidence.
- Sources: `SRC-AWS-CAIRN-MONAI` (Amazon Threat Intelligence, 2026-11-20, grade A) and `SRC-GHSA-MONAILABEL-TRAVERSAL` (GHSA-qc22-rmgc-vg94, 2026-11-18, grade A).
- Research queue: 13 candidates from digest `LLMI-20261121` (IDs 23–35; 01–22 were already taken by another batch). The MONAI Label flaw is not yet a `VULN-` record; promote it with `ai_relation` after an analyst review.

### Changed

- `scripts/import_digest.py` refuses an item whose `RQ-DIG-` id is already queued instead of writing a duplicate that fails validation.

## 2026-11-20 — ARTEX incidents with named victims; vulnerabilities found or exploited by AI agents

### Added

- Incidents: `INCIDENT-BARRACUDA-ARTEX-CLOUD-2026-11` (Barracuda's own write-up, grade A), `INCIDENT-EC-ARTEX-2026-11` (European Commission; known through a relay of POLITICO, grade C, confidence medium) and `INCIDENT-DIVD-AGENTIC-ZAMMAD-2026-09` (DIVD, DIVD CSIRT and Zammad advisories).
- Campaign `CAMPAIGN-CRAFTY-FALCON-BFSI-INDIA` from CERT-In CIAD-2026-0058, using ARTEX, PentAGI, Cairn and CyberStrikeAI.
- Vulnerabilities with a new optional `ai_relation` field:
  - `VULN-BEYONDTRUST-CVE-2026-1731`: `ai-discovered`, found by an AI research agent per GTIG; exploited within four days.
  - `VULN-ZAMMAD-CVE-2026-102489` and `-102490`: `exploited-by-ai-agent`.
- New optional `kev_added` field, filled from the KEV feed for every KEV record.
- Sources: GTIG "Vulnerability discovery and exploitation trends in the AI era" (2026-09-30), Barracuda, DIVD, Zammad, Sysdig and NVD records.
- Explorer chronology: filters for attacks run with AI agents, the ARTEX family, CISA KEV and flaws found by AI, plus badges on each record.
- 2026 report v1.2: "O mais quente agora" (last 30 days), Appendix A (2026 incident and leak timeline) and Appendix B (every documented CVE) are generated from the datasets on each build (`hot_days` and `appendix` front matter in `scripts/build_report_pages.py`); print layout compacted (53 A4 pages).
- `VULN-FREEBSD-CVE-2026-4747` (`ai-discovered`): FreeBSD NFS stack overflow that Anthropic says Claude Mythos Preview found and exploited autonomously.
- Sources on AI-driven discovery: Anthropic's Project Glasswing and Mythos Preview write-ups (vendor claims), Mozilla, the curl maintainer, VulnCheck (two analyses) and depthfirst.
- 2026 report v1.1: 19 new chronology rows (ARTEX cases, DIVD, BeyondTrust, Mozilla, Glasswing, depthfirst) and a new subsection on vulnerabilities found by AI, which sets vendor claims next to third-party checks.

### Confidence notes

- Anthropic's figures for Mythos Preview are the vendor's own and mostly embargoed; VulnCheck found 1 CVE explicitly attributed to Glasswing as of 2026-04-15, and curl kept 1 of 5 reported findings.
- The nine depthfirst FFmpeg CVEs are not yet in NVD; they stay in the report text, not in the datasets.
- Whether the DIVD agent found the Zammad flaws or only used them is not established; Zammad had a report on CVE-2026-102489 in August.
- The KEV chart in the report counts only `ai-software` records, so AI-discovered flaws in other products do not inflate it.

## 2026-11-20 — Spectrum census of offensive AI consoles; ScopeSentry fork wired to ARTEX

### Added

- `SRC-SPECTRUM-SWARM-CHASING` (Spectrum, 2026-11-18, grade B): 2,335 exposed offensive AI consoles, 47 ARTEX variants, 179 renamed ARTEX consoles, fleets by shared certificate and private build, three undocumented tools, and a fingerprint catalog. TOOL-ARTEX cites it.
- `TOOL-SCOPESENTRY` and `SRC-GH-SCOPESENTRY-NIUDAII`: an asset-mapping platform by Autumn-27 (the handle that published ARTEX); the niudaii fork adds an ARTEX task client and an MCP server. `TOOL-SCOPESENTRY integrates-with TOOL-ARTEX`.
- `DET-AI-058` (internal host submits tasks to an agentic offensive framework API) with a Sigma rule. `DET-AI-052` gains console fingerprints that survive renames and now also detects Cairn and CyberStrikeAI consoles.
- 22 references cited by Spectrum and not yet read, as research-queue candidates (`intake/digests/2026-11-20-spectrum.json`).
- ARTEX dossier v0.4 (§6.1 census, §6.2 ScopeSentry).

### Confidence notes

- Sharing a GitHub handle with ARTEX's author is not evidence that the author is behind any intrusion.
- ThreatDefence/artex-detections is unchanged since the map at commit `3ad092e`.

## 2026-11-20 — AI infrastructure KEV entries, report intake and AI-service detections

### Added

- 14 vulnerabilities, each from its NVD record (grade A) and, where listed, the CISA KEV feed (catalog 2026.11.18): Langflow CVE-2025-3248, CVE-2025-34291, CVE-2026-33017, CVE-2026-0770, CVE-2026-55255 and CVE-2026-9198; MLflow CVE-2026-64849; Ray CVE-2025-62593; Starlette CVE-2026-48710; n8n CVE-2025-68613; mcp-server-git CVE-2025-68145; Cursor CVE-2025-54135; CrewAI CVE-2026-2275 and CVE-2026-2287.
- Detections `DET-AI-053` (AI service or gateway process spawns a shell, with Sigma and KQL), `DET-AI-054` (Python `.pth` created outside a package install, Sigma), `DET-AI-055` (malformed Host header to a Starlette/FastAPI AI service), `DET-AI-056` (AI platform admin, test or code endpoint, Sigma) and `DET-AI-057` (MLflow webhook test followed by metadata egress).
- `reports/intel/2026-11-20-vulnerabilidades-e-incidentes-ia.md`: the authored 2026 report, with a provenance box.
- `intake/digests/2026-11-20-report.json`: 91 sources from the report's workbook as research-queue candidates.

### Changed

- LiteLLM CVE-2026-59822 cites the KEV catalog (added 2026-09-02).
- nginx-ui CVE-2026-33032 keeps 2.3.5 and earlier as affected (NVD, GHSA); a secondary claim of a fix in 2.3.4 was not adopted.
- EmailGPT CVE-2024-5184 records both scores (Synopsys 6.5, NVD 9.1). M365 Copilot CVE-2025-32711 records the May 2025 service fix. MLflow CVE-2023-1177 states that in-the-wild exploitation was not confirmed.

### Confidence notes

- The report counts 13 AI-tool KEV entries added in 2026; the feed confirms 13 (LiteLLM 4, Langflow 5, MLflow, Ray, Starlette, n8n). Flowise and nginx-ui are not in KEV; their exploitation rests on vendor and press reports.
- Sources the ARTEX repository cites but the report did not consult were not queued.

## 2026-11-20 — ARTEX detection map; reference frameworks and catalogs as sources

### Added

- `scripts/artex_detections_check.py`, `references/crosswalks/artex-detections.json` and `docs/ARTEX-DETECTION-MAP.md`: every rule of ThreatDefence/artex-detections (MIT, commit `3ad092e`) mapped to a behaviour, an LLMInjection detection, techniques and ATT&CK IDs. 209 rule files, 29 behaviours, 184 indicators (counted, not imported).
- Detections `DET-AI-048` (agentic framework fingerprints), `DET-AI-049` (machine-cadence identity attacks), `DET-AI-050` (service principal abuse), `DET-AI-051` (self-service sign-up abuse) and `DET-AI-052` (offensive agent console or backdoored image inside the network), each backed by ThreatDefence's rules. DET-AI-046 to DET-AI-052 also `detect` TOOL-ARTEX.
- ECO-127 (artex-detections, start here) and sources for ThreatDefence's advisory and repository (grade B).
- Reference frameworks and catalogs as sources: MITRE ATT&CK, the CISA KEV catalog (JSON feed), FIRST EPSS and CoSAI's MCP Security paper (2026-01-08, grade A). CoSAI MCP Security and the CISA KEV catalog are also listed as frameworks. The three LiteLLM vulnerabilities in KEV now cite the catalog.
- The Detection space shows external rules next to our own rule files.

### Confidence notes

- Behaviour-to-detection mapping is an analyst mapping in one place (`BEHAVIOURS` in the script).
- MITRE ATLAS and the OWASP Top 10 for LLM Applications 2026 and for Agentic Applications 2026 were already held as sources (`SRC-MITRE-ATLAS`, `SRC-OWASP-LLM-2026`, `SRC-OWASP-AGENTIC-2026`).

## 2026-11-20 — Payload Vault cross-reference and the defense matrix

### Added

- `scripts/payload_vault_check.py` and `references/crosswalks/payload-vault.json`: the LLM Red Team Payload Vault (crazywifi/Redteam_LLM_Injection_payloads, commit `5847af5`) read as text. 1,201 payloads (1,188 unique) in four libraries (core 462, financial 623, enterprise 78, medical 38) and 18 categories, each mapped to OWASP LLM Top 10 IDs, LLMInjection techniques and the safe tests that validate them. 11 techniques have payloads; 17 have none (agentic orchestration, supply chain, gateways, exposed services and the like).
- Controls carry a `layer`: 12 `guardrail` (checks each input, output or action at run time), 18 `hardening` (removes the opportunity), 2 `monitoring`.
- Explorer: a Defense matrix tab (threat model × harness × guardrail × hardening) per technique, with a filter for gaps.

### Changed

- ECO-083 (the same vault, listed since 2026-10-07) now names the 11 techniques it covers instead of 2.

### Confidence notes

- The vault declares no licence. The crosswalk keeps vault IDs, short labels, categories and SHA-256 hashes only; a test fails if payload text ever appears. Use the vault itself, by ID, for authorised tests.
- The README advertises 700+ payloads; the four libraries hold 1,201 records, 13 of them repeated text.
- Category-to-technique and control-to-layer assignments are analyst mappings.

## 2026-11-20 — Brazil leads checked against primary sources

### Added

- `CAMPAIGN-BR-GOV-GENAI-PIX-PHISHING` (high): Zscaler ThreatLabz (2025-08-05) on phishing clones of Brazilian government sites built with DeepSite AI and BlackBox AI, boosted by SEO poisoning, that validated CPF numbers and collected Pix payments. Linked to LLMI-T014 (high) and LLMI-T028 (medium).
- Source `SRC-ZIMPERIUM-PIXREVOLUTION` (Zimperium zLabs, 2026-03-11).

### Changed

- Landscape leads: the Zscaler lead is promoted; PixRevolution is re-attributed to Zimperium, whose report calls the remote operator "a human or AI agent" without showing an AI agent, so it stays a lead; the "28 million Pix scams / 126% deepfake rise" figures were not found in Serasa Experian's releases or its 2025 Identity and Fraud report and stay out.

## 2026-11-20 — ARTEX November reporting, BraZetsu, LiteLLM KEV; ecosystem re-verified

### Added

- 15 sources read in the original on 2026-11-20: FBI FLASH-20261113-001, Microsoft (2026-11-05), Check Point Research, Censys, Eye Security, Datadog Security Labs, Unit 42, GTIG (2026-11-16), JPCERT/CC AT-2026-0030, Zenity Labs, Group-IB, Hunt.io and the CVE-2026-40217 GitHub advisory (grade A); The Hacker News on CERT-In and Baguete on Viaconnect (grade C).
- Actor Exilware (medium) and campaign `CAMPAIGN-BRAZETSU-INFECTED-MARKETPLACE`: Group-IB's BraZetsu access-broker framework feeding a marketplace of Iberian and Latin American access, with Brazilian CNAB files and certificates among its targets.
- Campaigns `CAMPAIGN-ARTEX-EXPOSED-SECRETS` (Microsoft), `CAMPAIGN-ARTEX-IDENTITY-WORKFLOWS` (Unit 42) and `CAMPAIGN-ARTEX-AWS` (Datadog), all unattributed.
- Incidents `INCIDENT-EYE-ARTEX-IR`, `INCIDENT-LITELLM-GUARDRAIL-TESTER-EXPLOITATION` and `INCIDENT-VIACONNECT-EDR-TELEMETRY-INJECTION` (Brazilian research, medium).
- `VULN-LITELLM-CVE-2026-40217`, in CISA KEV since 2026-11-18 (checked on the catalog; the daily digest had it unconfirmed).
- 9 ecosystem entries, each cloned and read: mcp-sentinel, mcp-scrutiny, guardmcp, AIAgentFirewall, medusa (AGPL-3.0, reference only), agenttrace, AgentDFIR, agentforensics and the MalwareMustDie ARTEX detection pack (DRL 1.1).

- A new object type, `tool` (`data/tools.json`, `schemas/tool.schema.json`): ARTEX, AntiFox, PentAGI, CAIRN, CyberStrikeAI, HexStrike AI and Strix, described for defenders. 20 `uses-tool` relationships link campaigns and incidents to them, and `TOOL-ANTIFOX derived-from TOOL-ARTEX`. They appear in the graph, the STIX export (as STIX `tool`) and the snapshot.
- Read after the first pass: Microsoft on Storm-3358 (2026-11-06), Wiz (2026-10-22) and the WorkOS bulletin (grade A), the Cloud Security Alliance note on AntiFox (B) and BleepingComputer (C). They add actor Storm-3358, campaigns `CAMPAIGN-STORM-3358-ARTEX-FINANCE`, `CAMPAIGN-ARTEX-IT-SOFTWARE-VENDORS` (Wiz's overlap with Storm-0940 is recorded as its assessment, not as an actor link) and `CAMPAIGN-ANTIFOX-AWS-IIS` (medium), and incident `INCIDENT-WORKOS-ARTEX-SANDBOX-ESCAPE`, an unintended intrusion by a researcher's escaped agent.

### Changed

- The FBI FLASH and Censys become second publishers for the Storm-0940 ConnectWise campaign and the TAG-217 South Korea incident; Check Point for the GTIG ARTEX campaign; GTIG (2026-11-16) for the PentAGI campaign.
- All 117 existing ecosystem entries re-verified by clone: none unreachable, 23 without a commit in 540 days, 39 with a new last commit or licence reading. `verify_ecosystem.py` now accepts a folder inside a repository and recognises the Detection Rule License.
- Research queue: three digest items closed (LiteLLM, GTIG, Viaconnect).
- The ARTEX dossier moves to v0.2 with these sources.

### Confidence notes

- The AI part of BraZetsu is Group-IB's reading of code style and log strings that name a server-side AI triage engine. Neither report saw that engine run, so Exilware is `medium` and the campaign uses LLMI-T028 at `medium`.
- Viaconnect is known only through sponsored press; the talk or paper was not read.
- Crafty Falcon stays out: The Hacker News quotes CERT-In calling the actor AI-assisted, but no CERT-In text naming the AI tools was read.
- Huntress (HTTP 403) and SentinelOne (HTTP 429) refused automated reading. Arctic Wolf's AntiFox bulletin was not found; AntiFox rests on the CSA note and press, hence `medium`.

## 2026-11-20 — Detection: two cloud-identity specifications and the first hunting queries

### Added

- `DET-AI-046` Sub-Second Permission Probing With Cloud Credentials (FBI FLASH-20261113-001 on ARTEX) with a Sentinel query over `StorageBlobLogs` and `AzureActivity`.
- `DET-AI-047` Denied-Call Burst Across Services Followed by a Success (the AntiFox intrusions) with Sentinel (`AWSCloudTrail`) and Splunk (`aws:cloudtrail`) queries.
- Sentinel and Splunk hunting queries for `DET-AI-045` Rapid Iterative Script Variants, the top-ranked hunting hypothesis.
- A test that every query file belongs to a known detection.

### Confidence notes

- All queries are experimental and untested against live data; thresholds (100 calls, 10 services, 4 variants) are starting points to tune.
- The `detects` links are `medium`. Their evidence source is the Storm-0940 report already held; the FBI FLASH and CSA note that the queries cite arrive with the sources review.

## 2026-11-20 — ATR CVE candidates triaged: 22 AI vulnerabilities promoted

### Added

- 22 vulnerability records from the 25 `FEED-ATR-RULE-COMMITS` candidates, each with its own source (the GitHub advisory when one exists, otherwise the NVD record, grade A): LiteLLM (2), Flowise (3), Claude Code (2), mcp-server-git (2), CrewAI (2), mcp-remote, MCP Inspector, Cursor, GitHub Copilot / Visual Studio, Microsoft 365 Copilot, EmailGPT, MLflow, Ray, nginx-ui (MCP integration), Zen MCP Server and ChuanhuChatGPT. The dataset now holds 31 vulnerabilities and 154 sources.
- 25 `demonstrates` relationships from those records to LLMInjection techniques.

### Changed

- LLMI-T002 and LLMI-T020 move from `research-demonstrated` to `disclosed-vulnerability` (Microsoft 365 Copilot CVE-2025-32711 and ChuanhuChatGPT CVE-2024-3402).
- The 25 queue items are closed: 22 `accepted`, 3 `rejected` (Ruby on Rails CVE-2019-5418, Adminer CVE-2021-21311 and Achievo CVE-2008-2742 are not AI systems; ATR cites them as pattern references).

### Confidence notes

- Every record states only what the NVD record or the advisory says. KEV and EPSS were read on 2026-11-20 from the CISA catalog and FIRST; only the two LiteLLM CVEs in this set are in KEV.
- Affected and patched versions follow the GitHub advisory where it differs from NVD, and the record says so (Flowise CVE-2025-8943: NVD gives before 3.0.1, the advisory lists 3.0.5 as last affected). Empty `patched` means no fixed version is published, not that none exists.
- The technique links are an analyst mapping, recorded at `medium` confidence. A disclosed vulnerability is not evidence of exploitation.

## 2026-11-10 — Adversary use of AI: tracker candidates read and promoted

### Added

- 60 actors, 76 campaigns, 32 incidents and 73 sources, from primary reports read for the research-queue candidates of `FEED-AI-ACTOR-TRACKER` (Anthropic, Google Threat Intelligence Group, Microsoft, OpenAI, CrowdStrike, Unit 42, Sophos, Trend Micro, Kaspersky, Bitdefender, Recorded Future, Huntress, Hunt.io, Gambit, CISA, FBI IC3, CERT-In and others). The datasets now hold 73 actors, 91 campaigns, 65 incidents and 132 sources.
- `scripts/merge_promotions.py`: folds promotion files into the datasets, mapping held source URLs to existing IDs, refusing duplicate actors, dropping links to unknown techniques or unresolvable sources and marking the queue.
- Aliases from the same GTIG report: CALANQUE ION for APT42 and UNC6780 for TeamPCP. CL-CRI-1131 now conducts the existing CAMPAIGN-CL-CRI-1131.
- Dates may carry month or year precision when that is all the source gives (`docs/METHODOLOGY.md`).

### Changed

- Technique maturity derived from the new links: LLMI-T001 and LLMI-T004 (GTG-50020's injection into an AI vendor's evaluation sandbox), LLMI-T022 (stolen and churned LLM accounts) and LLMI-T027 (UNC6508's suspected local open-weight LLMs) are now observed in the wild.

### Confidence notes

- Every record states only what its report says. Aliases were taken only when the same report gives them; tracker-only names (for example BASIN CASTLE for Temp.HEX, the ShinyHunters label for GTG-50014) were not used.
- Unnamed activity ("UnSub") became an incident or a campaign without an actor. Anthropic's GTG clusters were kept as actors because Anthropic tracks them under those designations.
- Not promoted, with the reason recorded on the queue item (34 actor and 22 source candidates): AI use only "possible", no AI content, press without a primary report, or pages that could not be read (HTTP 403/404/429). CRAFTY FALCON was held back because the CERT-In advisory does not tie the AI tools it lists to that actor by name.
- Duplicates found across reports were merged: the Thai Claude Code intrusion, the Mexican government breach, the Hunt.io case, the PaperCut exploitation and the TAG-217 South Korea activity each appear once.

## 2026-11-09 — First promotions from the adversary-use pipeline

### Added

- Actors: JADEPUFFER (Microsoft's Storm-3168 recorded as an alias because Microsoft links the two), Coral Sleet, Jasper Sleet, Onyx Sleet and APT27, each with a campaign and the techniques its report describes.
- Incidents: PROMPTSPY (Android backdoor driving the UI through gemini-2.5-flash-lite), a criminal actor's AI-developed 2FA-bypass zero-day, and FakeAgent (a malicious Claude Artifact used as a fake Claude Desktop download page).
- Five grade-A sources: Sysdig, Microsoft (2), Google Threat Intelligence Group and Huntress. The matching research-queue items are marked `accepted`.

### Confidence notes

- Every record states only what its report says. Microsoft does not confirm that an AI agent ran Storm-3168's activity; that rests on Sysdig's reporting of JADEPUFFER.
- APT45, Sapphire Sleet, Pearl Sleet, Diamond Sleet and Emerald Sleet stay in the queue: the reports read so far either do not state a nexus in that section or describe AI use as possible.
- FakeAgent is linked to no technique: abusing an AI product's user-content hosting as a lure does not fit an existing one.

## 2026-11-09 — Adversary use of AI: candidate pipeline from a community tracker

### Added

- Scope stated in `docs/METHODOLOGY.md`: attacks against AI and adversary use of AI, under the same evidence rules; a rule for indicators of compromise (never infer a field, never copy unlicensed indicators).
- `scripts/ai_actor_tracker_check.py` and `references/crosswalks/ai-actor-tracker.json`: `cybershujin/Threat-Actors-use-of-Artifical-Intelligence` (ECO-117, no licence declared) compared with the datasets. 6 of its 141 actors are already held; 110 reported since 2025 and 97 report URLs are in `data/research-queue.json` as `actor-candidate` and `source-candidate` from the disabled feed `FEED-AI-ACTOR-TRACKER`.
- `docs/ACTORS-USING-AI.md`: the candidate pipeline and a promotion checklist.

### Confidence notes

- Nothing was added to `actors.json`, `campaigns.json` or `sources.json`. A candidate is a lead from a one-person curation (grade D).
- Two of the tracker's matches go through an alias (APT43 to our Kimsuky record, UNC6780 to TeamPCP); the crosswalk records the label that matched so it can be reviewed.
- Two ATT&CK IDs the tracker uses (T1562.001, T1656) are retired in Enterprise ATT&CK 20.1.

## 2026-10-31 — Automated attribution research, as a research method only

### Added

- `docs/METHODOLOGY.md` section 5.1: APT-MMF and TAA-EPLMR linked as research methods (grade D), with the rule that a model's attribution is an analyst hypothesis and never changes a record.

### Confidence notes

- Both papers were confirmed to exist; their reported results were not reproduced. A TRAIL attribution paper and a cryptocurrency-extortion study named in a secondary survey could not be found and are not cited.

## 2026-10-12 — Third-party AI-security skills mapped; defender playbooks

### Added

- `scripts/skills_catalog_check.py` and `references/crosswalks/anthropic-cybersecurity-skills.json`: the 14 `ai-security` skills of `mukul975/anthropic-cybersecurity-skills` (Apache-2.0, commit `54a7988`, 818 skills) mapped by analyst judgement to our techniques, link only; ECO-116 for the project;
- `docs/KNOWLEDGE-STRATEGY.md` with the decision on what is and is not mapped;
- `scripts/build_playbooks.py` and `docs/playbooks/`: one generated page per technique plus an index;
- `examples/agent_tool_gate.py` with `tests/test_agent_tool_gate.py`: the first executable version of six safe test cases (`LLMI-T008`).

- `examples/run_gate_lab.py`, `lab-results/llmi-t008-gate.json` and `docs/LAB-RESULTS.md`: the first executed safe tests (6 of 40, with a negative control); playbook pages show recorded results.

### Confidence notes

- The offensive and dual-use skills (70 by name) are not mapped. The ATLAS tags on the 79 non-AI skills are not meaningful (66 reach our technique IDs only by accident), so no link is derived from tags.
- A skill is a procedure, not evidence. It never supports a record, an attribution or a maturity level.

## 2026-10-11 — CVEs cited by Agent Threat Rules, as research-queue candidates

### Added

- `scripts/atr_cve_candidates.py`: reads a clone of Agent Threat Rules (ATR, MIT), lists the CVEs its rules cite that LLMInjection does not hold (160 rules cite 168 CVEs, 164 are new to us), adds CISA KEV and FIRST EPSS from the public APIs (no key) and ranks them with a documented score;
- the top 25 are in `data/research-queue.json` as `candidate` items from a new disabled feed `FEED-ATR-RULE-COMMITS`. Nothing was added to `data/vulnerabilities.json`.

### Confidence notes

- An ATR citation is a lead, not evidence. It says a rule author read an advisory, not that the vulnerability was exploited or that the product is an AI system.
- The ranking favours exploited CVEs, so general web vulnerabilities (a Rails file disclosure, an Adminer SSRF) sit at the top of the list because they are in CISA KEV. Each candidate asks the reviewer to promote it only when the product is an AI framework, agent, MCP server or model tool.

## 2026-10-11 — ATLAS IDs checked against Agent Threat Rules

### Added

- `scripts/atr_atlas_check.py` and `references/crosswalks/atr-atlas.json`: the 45 MITRE ATLAS IDs cited by the 829 Agent Threat Rules (ATR, MIT, commit `5203196`) checked against ATLAS 2026.09. Result: 35 ok, 4 labelled with a name that has since changed (`AML.T0053` "LLM Plugin Compromise", `AML.T0024`, `AML.T0020`, `AML.T0029`), 2 IDs no longer in ATLAS (`AML.T0019` and `AML.T0104`, last present in release 2026.06) and 4 case-study IDs. The report also lists LLMInjection's own ATLAS mappings that no longer match the data;
- five `related` ATLAS mappings read off the ATLAS descriptions: `AML.T0110.000` to LLMI-T021, `AML.T0018.000` to LLMI-T006, `AML.T0011.001` to LLMI-T012, `AML.T0049` to LLMI-T024 and `AML.T0055` to LLMI-T016.

### Fixed

- LLMI-T006 named `AML.T0020` "Poison Training Data", the label ATLAS replaced with "Training Data Poisoning". It was the only one of our 75 ATLAS mappings that did not match the release.

### Confidence notes

- ATR is a source of hypotheses. That an ATR rule cites an ATLAS ID is not evidence that the technique was observed, and the new mappings are `related`, not `exact`.
- The status of ATR's IDs is a comparison of names and IDs, not a review of whether each rule fits its technique.

## 2026-10-10 — Portal rendering and design

### Fixed

- **The public page rendered the README without its collapsible sections.** GitHub Pages was building the README with Jekyll's kramdown, which does not parse Markdown inside `<details>`: tables and lists in 19 sections showed as raw pipes, and a one-line `<summary>` swallowed its closing tag so every section nested inside the last. `_config.yml` now sets `parse_block_html`, each `<summary>` carries `markdown="span"`, and generated blocks are separated from their markers by a blank line (kramdown glued a table to the comment above it). Verified with a local build on the same Jekyll 3.10 stack: 1 table before, 23 after, no raw pipe rows, no nesting.
- The page used Jekyll's default blue theme. It now has its own layout and stylesheet in the Explorer's paper and ink identity, with a dark variant, scrolling tables and a phone layout.

### Added

- `scripts/build_site.py` (`make site`) assembles the Explorer exactly as the Pages workflow publishes it; the workflow now calls it, so a local preview and the live site cannot drift;
- a sticky section bar in the Explorer and a styled 404 page;
- `tests/test_pages_render.py` guards the three kramdown pitfalls above.

### Still needs a repository setting

- The public URL serves the Jekyll build while Settings > Pages > Source is "Deploy from a branch". The Explorer is built by the Actions workflow and is overwritten by the Jekyll build on every push; set Source to "GitHub Actions" to publish the Explorer at the root.

## 2026-10-10 — Sigma drafts and the Feedly skills

### Added

- `feedly/skills` (MIT) in the ecosystem as ECO-115, grade D, with a commit feed; the `create-sigma-rule` method was followed by hand and documented in [SIGMA-DRAFTS.md](SIGMA-DRAFTS.md);
- Sigma rules for DET-AI-032 (agent launched with approvals disabled) and DET-AI-029 (a hunting-tier correlation), the first rule files added since the specifications were written; DET-AI-036 was assessed and left as a specification.

### Confidence notes

- Both rules are experimental and untested against real telemetry. Flags in DET-AI-032 are limited to those documented in the Claude Code and Gemini CLI references; Codex flags were not confirmed and are not included.

## 2026-10-09 — Coverage depth and benchmark sources

### Added

- `scripts/coverage_model.py` derives, from the datasets and the files in `detections/`: per-detection implementation (rule file or specification), distinct publishers and best grade per technique, newest evidence date with a stale flag, mapped benchmarks, actors reached through campaigns, and a priority score with a documented formula;
- Explorer Coverage tab: sortable columns, eight filters, row drill-down to the linked records, an actor-by-technique view, URL state (`sort`, `dir`, `show`, `view`) and a richer CSV;
- coverage matrix SVG: a benchmark column, a marker for techniques that have a detection rule file, and a summary line stating that only 3 of 45 detections are rule files;
- eight ecosystem entries (InjecAgent, PurpleLlama, Inspect Evals, SORRY-Bench, StrongREJECT, CTIBench, Cybench, WildTeaming), each cloned and read; three release feeds (PurpleLlama, Inspect Evals, promptfoo); [docs/BENCHMARKS.md](BENCHMARKS.md).

- `scripts/osint_ecosystem.py` and `data/ecosystem-osint.json`: for 64 of the 114 ecosystem entries, stars, forks, open issues, the packages published from the repository, OSV advisories per package and whether a release carries verified SLSA provenance (deps.dev and OSV.dev, no token). 50 entries are unknown to deps.dev. Summary: [docs/ECOSYSTEM-SIGNALS.md](ECOSYSTEM-SIGNALS.md).

### Changed

- the matrix headline now reads "covered by design" instead of "fully covered", because a detection that is a specification counted the same as a working rule.

### Confidence notes

- The new ecosystem entries are grade D and map to techniques only where the project's README states the attack class. CTIBench measures AI for CTI tasks and Cybench measures agent capability; neither is evidence of attacker behaviour.
- The reference date for freshness is the newest day-precision date in the evidence (a bare year such as "2026" is ignored for that purpose).

## 2026-10-08 — Explorer languages and accessibility

### Added

- Explorer interface in English, Portuguese, Spanish, Simplified Chinese and Russian (`site/i18n/*.json`, runtime in `site/i18n.js`), a language selector in the masthead, `#lang=<code>` links, and a Languages tab listing what is and is not translated;
- READMEs in Spanish, Simplified Chinese and Russian, the Latin America regional overview in Spanish, and `docs/TRANSLATIONS.md` with a glossary generated from the Explorer dictionaries;
- tests for dictionary parity, placeholders, used-versus-defined keys, Chinese punctuation, WCAG contrast of the colour tokens, the translation manifest and the README language bars.

### Fixed in the Explorer

- keyboard access: tabs now follow the ARIA tab pattern with arrow keys, the 287 graph nodes are one tab stop with arrow-key movement, coverage rows and cards open with Enter, the record drawer takes and returns focus and traps Tab, and a skip link was added;
- phones: Landscape, Coverage, Ecosystem and Timeline overflowed horizontally (up to 274 px); tables now scroll inside their container;
- search ignores accents and case; CSV exports start with a byte-order mark so Excel reads accents and non-Latin text;
- contrast: the small grey labels and the mid heat-map cells were below 4.5:1 in the light theme, and the small grey labels were below it in the dark theme;
- the changes panel showed "vulnerabilitie" for vulnerability records;
- the Ecosystem tab still said repository state was not independently verified, which stopped being true after the ecosystem sweep.

### Confidence notes

- Every translation is machine-assisted and awaiting native-speaker review. Record content (names, summaries, source titles) stays in English by design.

## 2026-10-07 — Merge with the ecosystem sweep

The ecosystem sweep (107 repositories read, ATLAS 2026.09 crosswalk) and this branch were developed in parallel and both created techniques T020 to T023 and detections DET-AI-015 to DET-AI-020. Resolution:

- the sweep's IDs are kept as published; this branch's equivalents were unified where they meant the same thing (improper output handling is T020, resource exhaustion and cost harvesting is T022) and renumbered where they did not: unsanctioned AI runtime is now LLMI-T027, AI-assisted tooling development LLMI-T028, detections DET-AI-040 to DET-AI-045 and tests TC-JB-035 to TC-TOOL-040;
- maturity was recomputed for all 28 techniques from the merged graph;
- the two ecosystem verifiers were reconciled: `scripts/verify_ecosystem.py` (git, no token) records reachability, last commit and licence; `scripts/check_ecosystem.py` (API) adds only the archive flag and renames to the same `verification` block.

## 2026-10-07 — Latin America, closed coverage gaps and technique maturity

### Added

- Latin America: actor BREEZE COMET; campaigns BREEZE-COMET-PAYMENTS, SHADOW-AETHER-040 and CL-CRI-1131 from Google/Mandiant, Trend Micro and Unit 42 primary reports; four sources; technique LLMI-T028 (AI-assisted tooling development); control CTRL-EXEC-POLICY; landscape domain and four research-queue leads; `regions` field; Portuguese regional document and README;
- coverage: tests TC-JB-035 to TC-TOOL-040 and detections DET-AI-040 to DET-AI-045, so every technique now has a test and a detection; INCIDENT-GTIG-DISTILLATION links the distillation technique to observed activity;
- technique `maturity` field, derived from the graph by `scripts/maturity.py` and enforced by the validator; level `no-linked-evidence` replaces the misleading word theoretical;
- dates: `published` on sources, `reported` on campaigns and incidents; the validator checks `reported` equals the earliest source date and rejects a record first seen after its primary report;
- ATT&CK Navigator layer export, ecosystem verification script and weekly workflow, release feeds for garak, PyRIT and AgentDojo, T018 external mappings.

### Corrected

- CAMPAIGN-GTG1002-AI-ESPIONAGE first_seen set to 2025-09: Anthropic reports detection in mid-September 2025 and published on 2025-11-13, not in 2026;
- CAMPAIGN-APT28-PROMPTSTEAL first_seen set to 2025: GTIG reported it on 2025-11-05.

### Confidence notes

- In all three Latin America campaigns the AI use is inferred or reported by one vendor; the records say so and no model is asserted except where Trend reports it with high confidence from leaked conversations.
- Press-reported overlaps (for example CL-CRI-1163 with BREEZE COMET) are noted in summaries, not merged as aliases. Google's own reported overlaps (Plump Spider, SHADOW-AETHER-064) are likewise not merged.
- Not done: external ATLAS and OWASP IDs for LLMI-T027 and LLMI-T028. The ATLAS technique pages were unreachable (HTTP 404) from this environment, so those mappings are left empty rather than guessed. The ecosystem verification script was tested with fixtures but not run against GitHub from this environment.

## 2026-10-07 — Graph audit, taxonomy completion and Explorer dashboard

### Added

- technique LLMI-T027 (unsanctioned AI runtime), and links tying existing tests and detections for improper output handling and resource exhaustion to the techniques now named LLMI-T020 and LLMI-T022, so those risks have a taxonomy home;
- seventeen relationships linking six previously unlinked test cases, five detections and four controls to techniques;
- `scripts/audit_graph.py`: fails CI on test cases, detections or controls linked to nothing, and lists techniques without a test or detection;
- charts: coverage matrix extended with evidence and tool columns and a priority-gap flag; new framework-mapping and ecosystem-map charts;
- Explorer: dashboard on the main screen, ecosystem tab, extended coverage table and structured record view;
- repository tooling: ruff configuration, `make check`, dependabot, CODEOWNERS and two issue forms.

### Confidence notes

- The new relationships are the maintainer's analytic links. They use medium or high confidence and cite the nearest supporting source; none asserts observed activity.
- LLMI-T027 carries no external framework mapping yet. IDs will be added from the primary framework data rather than guessed.

## 2026-10-07 — Ecosystem map

### Added

- `data/ecosystem.json`: 75 related GitHub projects with an evidence class, section, priority and technique mapping, plus a schema and validator rules;
- `docs/ECOSYSTEM.md`: generated tables by section, evidence-class definitions and the rule that these entries never support attribution or campaign claims;
- ten entries flagged `start-here` (ATLAS Data, Arcanum taxonomy, PLOT4ai, Agent Threat Rules, prompt-injection-defenses, AgentDojo, PyRIT, garak, AIID, awesome-llm-supply-chain-security).

### Confidence notes

- The list is the maintainer's own research. Repository state, including three entries recorded as archived (BIPIA, rebuff, llm-guard), is as reported and was not independently verified.
- Source grades follow the publisher: A for the MITRE and OWASP projects, D for everything else. A grade describes the repository as a source of claims, not the quality of the tool.
- Technique mappings are made only where the project's stated scope clearly matches; many entries have none.

## 2026-10-07 — Defensive coverage for the 2026-10-06 techniques

### Added

- five safe test cases: TC-SCAN-016, TC-WS-017, TC-DIST-018, TC-PARAM-019, TC-GW-020;
- four detection hypotheses: DET-AI-011 to DET-AI-014, plus a Sigma starter rule for DET-AI-011;
- DET-AI-006 (AI gateway credential anomaly) now has a test, TC-GW-020, closing a documented gap;
- eleven relationships linking the new tests and detections to techniques;
- README attack-chain diagrams and a defender playbook.

### Open gaps

- DET-AI-012 (CI token read from runner memory) has a hypothesis but no safe simulation yet.
- The new tests and detections are specifications. None has been exercised against a production telemetry source.

## 2026-10-06 — Agent workspace, MCP transport and autonomy update

### Added

- GTIG "From Prompting to Autonomy" (2026-09-08): DUSTMAKER incident, sub-six-hour multi-agent credential harvest incident, three landscape metrics (6 h, 100M+ distillation prompts, 23,800+ secrets);
- Microsoft Semantic Kernel CVE-2026-26030 and CVE-2026-25592 (prompt injection reaching eval() and file helpers);
- OX Security MCP STDIO command-injection record (only CVE-2026-30623 and CVE-2026-30615 listed; vendor dispute noted);
- techniques LLMI-T017 (prompt injection against AI security scanners), LLMI-T018 (AI coding-assistant workspace abuse), LLMI-T019 (model distillation campaign);
- landscape domains LANDSCAPE-DEVTOOL-WORKSPACE and LANDSCAPE-MCP-TRANSPORT; 12 new evidence-backed relationships.

### Confidence notes

- Anthropic's September 2026 report is held in the research queue (grade C press coverage only) until the primary document is attached; no new actors were promoted from it.
- OX Security's remaining CVE identifiers were not cross-checked and are queued as unverified.
- New techniques carry no external framework mapping yet rather than an unsupported one.

## 2026-09-30 — Initial structured baseline

### Added

- AI / LLM Threat Landscape 2026 baseline;
- seven tracked actor records;
- seven normalized campaign records;
- five incident / research-case records;
- sixteen LLMInjection techniques;
- exact/related MITRE ATLAS, ATT&CK and OWASP external mappings where defensible;
- six CVE/GHSA/malicious-package vulnerability records;
- ten detection hypotheses;
- twenty defensive controls;
- canonical source registry;
- evidence-backed relationship graph;
- safe adversarial test catalog.

### Attribution notes

- GTG-1002 remains the vendor tracking label used by Anthropic in the cited campaign reporting.
- APT28 / FROZENLAKE is mapped only where the cited Google reporting supports the relationship.
- Famous Chollima / Shifty Corsair is not silently merged with unrelated DPRK tracking labels.
- TeamPCP remains unattributed in the actor dataset.

### Confidence notes

- CLOSEDQUORUM is preserved as a research-significant autonomous AI C2 artifact, **not** a confirmed in-the-wild deployment.
- Promptware Kill Chain is represented as a research framework, not an observed campaign.
- Claims without sufficient primary sourcing remain in the threat-landscape research queue rather than being promoted.

### Framework/version notes

- OWASP LLM Top 10 2026 is the current application-risk reference.
- OWASP LLM Top 10 2025 is preserved for historical mapping.
- External technique mappings distinguish `exact` from `related`.
- MCP Security Best Practices, OWASP ACS, CSA AICM v1.1, CycloneDX AI/ML-BOM and SLSA v1.2 were added to the reference/control stack.

## Change policy

Future entries should record any change that affects how a consumer interprets the data, especially:

- actor alias or nexus change;
- campaign attribution change;
- confidence increase/decrease;
- source replacement or retraction;
- external technique-ID change;
- vulnerability affected/fixed-version correction;
- schema-breaking change.

Historical assessments should be corrected transparently rather than silently rewritten.
