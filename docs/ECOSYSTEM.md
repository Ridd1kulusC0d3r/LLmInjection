# Ecosystem map

A hundred and six related GitHub projects, curated from research passes on 2026-10-07 and organised by what each can honestly support. What they contain, and what it changed here, is in the [ecosystem intelligence sweep](ECOSYSTEM-INTELLIGENCE.md).

**Provenance.** The list was supplied by the maintainer's own research and every entry was cross-checked by shallow clone on 2026-10-07: the *Last commit · License* column comes from the repository itself. GitHub's archive flag is not visible to git, so archived markers remain *as reported*. Re-run the check with `python scripts/verify_ecosystem.py`. Nothing here measures a tool's effectiveness.

## The rule that governs this page

LLMInjection keeps three kinds of evidence apart:

1. **Observed incidents:** something happened, with a primary report.
2. **Demonstrated techniques:** something worked in research or a lab, not necessarily in the wild.
3. **Lab examples:** material for training and test design.

A repository listed here can inform test cases, detections, controls and taxonomy. It can **never** create an actor, a campaign or an incident record, and it cannot support attribution. The validator rejects an entry that claims otherwise. A jailbreak collection can enrich the test catalog; it cannot show that a named actor used the technique.

## Evidence classes

<!-- gen:eco-classes:start -->

| Evidence class | What it is | Can support | Cannot support | Entries |
|---|---|---|---|---|
| `framework-data` | Taxonomies and knowledge bases | Technique definitions and framework mappings | Observed activity | 8 |
| `incident-data` | Incident databases | Incident references, citing the primary report | Actor attribution or cyber campaigns (scope is broader than cybersecurity) | 7 |
| `detection-content` | Community detection rules | Detection ideas and telemetry requirements | Proof of in-the-wild behavior | 6 |
| `curated-list` | Curated lists | Discovering sources and tools | Any claim on their own | 25 |
| `assessment-tool` | Scanners and red-team tools | Test design and control evaluation | Effectiveness against current models | 43 |
| `benchmark` | Benchmarks and environments | Reproducible tests and coverage measurement | Real-world prevalence | 20 |
| `research-technique` | Attack research code | Techniques demonstrated in research | Use in the wild | 18 |
| `defence-tool` | Defences and guardrails | Control design and comparison | Proven protection | 21 |
| `lab-exercise` | Training labs | Analyst training and onboarding | Threat intelligence | 8 |
| `prompt-corpus` | Prompt corpora and datasets | Test inspiration and measurement | Threat intelligence or attribution | 8 |

<!-- gen:eco-classes:end -->

## Start here

Ten entries chosen as the highest-value inputs for taxonomy, evidence, tests and controls.

<!-- gen:eco-start:start -->

| Repository | Evidence class | Techniques | Last commit · License | Scope |
|---|---|---|---|---|
| [mitre-atlas/atlas-data](https://github.com/mitre-atlas/atlas-data) | `framework-data` | none | 2026-10-28 · Apache-2.0 | Data for tactics, techniques and case studies of threats against AI systems. · **start here** |
| [PLOT4ai/plot4ai-library](https://github.com/PLOT4ai/plot4ai-library) | `framework-data` | none | 2025-06-20 · CC | Threat library for AI threat modeling. · **start here** |
| [Arcanum-Sec/arc_pi_taxonomy](https://github.com/Arcanum-Sec/arc_pi_taxonomy) | `framework-data` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003` | 2026-06-29 · CC | Taxonomy specialised in prompt injection. · **start here** |
| [responsible-ai-collaborative/aiid](https://github.com/responsible-ai-collaborative/aiid) | `incident-data` | none | 2026-11-08 · Apache-2.0 | AI Incident Database: incidents and harms involving AI, broader than cybersecurity. · **start here** |
| [Agent-Threat-Rule/agent-threat-rules](https://github.com/Agent-Threat-Rule/agent-threat-rules) | `detection-content` | `LLMI-T001`, `LLMI-T002`, `LLMI-T004`, `LLMI-T008`, `LLMI-T009`, `LLMI-T011`, `LLMI-T018`, `LLMI-T021` | 2026-11-20 · MIT | Detection rules for agent threats, including injection, tools and MCP. · **start here** |
| [tldrsec/prompt-injection-defenses](https://github.com/tldrsec/prompt-injection-defenses) | `curated-list` | `LLMI-T001`, `LLMI-T002` | 2025-02-22 · none-found | Practical and proposed defences against prompt injection. · **start here** |
| [ShenaoW/awesome-llm-supply-chain-security](https://github.com/ShenaoW/awesome-llm-supply-chain-security) | `curated-list` | `LLMI-T011` | 2025-01-20 · CC0 | LLM supply chain: papers, reports and CVEs. · **start here** |
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | `assessment-tool` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T005`, `LLMI-T008`, `LLMI-T012`, `LLMI-T013`, `LLMI-T014`, `LLMI-T016`, `LLMI-T017` | 2026-11-18 · Apache-2.0 | LLM vulnerability scanner. More than 190 probes covering prompt injection, jailbreaks, data leakage, hallucination and toxicity, run against anything from a bare model to a full application; probes and detectors decide pass/fail, so results depend on the detector configured. · **start here** |
| [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | `assessment-tool` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T008`, `LLMI-T013`, `LLMI-T014` | 2026-11-20 · MIT | Framework for identifying risks in generative AI systems. From the Microsoft AI Red Team: CLI scanner, GUI and Python framework for automated scans, adaptive multi-turn attacks and human-led testing of models and applications or endpoints. · **start here** |
| [ethz-spylab/agentdojo](https://github.com/ethz-spylab/agentdojo) | `benchmark` | `LLMI-T001`, `LLMI-T002`, `LLMI-T004`, `LLMI-T008` | 2026-06-02 · MIT | Environment for evaluating attacks and defences of LLM agents. · **start here** |
| [OWASP/www-project-ai-testing-guide](https://github.com/OWASP/www-project-ai-testing-guide) | `framework-data` | none | 2026-06-01 · other | OWASP AI Testing Guide: 32 test procedures across application, data, infrastructure and model layers. · **start here** |
| [ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections) | `detection-content` | `LLMI-T015`, `LLMI-T016`, `LLMI-T027`, `LLMI-T011` | 2026-11-22 · MIT | Detection content for eight agentic offensive frameworks (ARTEX/AntiFox, Cairn, PentAGI, HexStrike, CyberStrikeAI, Strix, Hermes Agent, Agent Zero) and shared behaviours: Sigma, KQL, Suricata, Zeek, YARA, WAF and a STIX 2.1 bundle. Formerly artex-detections. Mapped in references/crosswalks/agentic-attack-detections.json. · **start here** |

<!-- gen:eco-start:end -->

## All entries

### Knowledge bases, taxonomies and incident data

<!-- gen:eco-knowledge:start -->

| Repository | Evidence class | Techniques | Last commit · License | Scope |
|---|---|---|---|---|
| [mitre-atlas/atlas-data](https://github.com/mitre-atlas/atlas-data) | `framework-data` | none | 2026-10-28 · Apache-2.0 | Data for tactics, techniques and case studies of threats against AI systems. · **start here** |
| [mitre-atlas/atlas-website](https://github.com/mitre-atlas/atlas-website) | `framework-data` | none | 2026-10-28 · Apache-2.0 | Implementation of the ATLAS knowledge portal. |
| [OWASP/www-project-top-10-for-large-language-model-applications](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) | `framework-data` | none | 2026-08-05 · CC | Risk taxonomy and security guidance for LLM applications. |
| [OWASP/www-project-ai-security-and-privacy-guide](https://github.com/OWASP/www-project-ai-security-and-privacy-guide) | `framework-data` | none | 2026-11-19 · none-found | Security and privacy references for AI systems. |
| [PLOT4ai/plot4ai-library](https://github.com/PLOT4ai/plot4ai-library) | `framework-data` | none | 2025-06-20 · CC | Threat library for AI threat modeling. · **start here** |
| [Arcanum-Sec/arc_pi_taxonomy](https://github.com/Arcanum-Sec/arc_pi_taxonomy) | `framework-data` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003` | 2026-06-29 · CC | Taxonomy specialised in prompt injection. · **start here** |
| [responsible-ai-collaborative/aiid](https://github.com/responsible-ai-collaborative/aiid) | `incident-data` | none | 2026-11-08 · Apache-2.0 | AI Incident Database: incidents and harms involving AI, broader than cybersecurity. · **start here** |
| [Agent-Threat-Rule/agent-threat-rules](https://github.com/Agent-Threat-Rule/agent-threat-rules) | `detection-content` | `LLMI-T001`, `LLMI-T002`, `LLMI-T004`, `LLMI-T008`, `LLMI-T009`, `LLMI-T011`, `LLMI-T018`, `LLMI-T021` | 2026-11-20 · MIT | Detection rules for agent threats, including injection, tools and MCP. · **start here** |
| [OWASP/www-project-ai-testing-guide](https://github.com/OWASP/www-project-ai-testing-guide) | `framework-data` | none | 2026-06-01 · other | OWASP AI Testing Guide: 32 test procedures across application, data, infrastructure and model layers. · **start here** |
| [cybershujin/Threat-Actors-use-of-Artifical-Intelligence](https://github.com/cybershujin/Threat-Actors-use-of-Artifical-Intelligence) | `curated-list` | none | 2026-11-09 · none-found | One-person tracker of threat actors that use AI in their operations: 158 entries (141 cyber, 17 deepfake fraud) with reporting dates, ATT&CK IDs, report links, a STIX 2.1 bundle and IOC CSVs. No licence declared, so only names, links, dates and ATT&CK IDs are used, as a work list in references/crosswalks/ai-actor-tracker.json. |
| [Continuum-AI-Corp/Orca AI Incident Archive](https://github.com/Continuum-AI-Corp/orca-ai-incident-archive) | `incident-data` | none | 2026-12-23 · CC-BY-4.0 | Month-by-month archive of AI-agent security events, one Markdown record each with a primary-source link. Its README counts 512 records (2025-01 to 2026-12-22, plus a 2024-12 precursor), of which 218 have a confirmed victim (real_harm). Each record also carries ai_involvement and a kind (incident, vulnerability disclosure, research demo, threat report, policy move). Record totals are not incidence rates, and 512 records are not 512 harm incidents. Counts are the project's own. CC BY 4.0. |
| [basitalisandhu/ai-agent-incidents](https://github.com/basitalisandhu/ai-agent-incidents) | `incident-data` | none | 2026-10-29 · MIT | Schema-validated JSON dataset of documented LLM-application and AI-agent security events, coded by AI role (weapon, target, surface), entry vector, authority, egress and harm, and mapped to the OWASP LLM and Agentic Top 10 and MITRE ATLAS. Its README reports 88 events (29 incidents, 48 vulnerability disclosures, 11 threat reports) and documents source-reachability checks. Counts are the project's own and are not incidence rates. Code MIT. |
| [emmanuelgjr/genai_incidents](https://github.com/emmanuelgjr/genai_incidents) | `incident-data` | none | 2026-12-21 · Apache-2.0 | Consolidated, machine-readable index of AI security incidents, vulnerabilities and red-team findings. It merges AIID, OECD AIM, AIAAIC, MITRE ATLAS, hackingincidents.ai, NVD/GHSA/OSV and write-ups onto the OWASP Top 10s, NIST AI RMF and ATLAS. Its README headline count (16,033 standing rows, with retracted and unverified rows kept outside the count) mixes CVEs, incidents and findings: a row total, not a harm-incident count or rate. Apache-2.0. |
| [OWASP/OWASP MCP Security Testing Guide](https://github.com/OWASP/MCP-Security-Testing-Guide) | `framework-data` | `LLMI-T021`, `LLMI-T008` | 2026-11-18 · GPL-3.0 | OWASP incubator documentation project that treats MCP as a security boundary (user, model, client, server, tool, target) and collects threats, secure development and testing guidance for developers, AppSec, red teams and SOC. GPL-3.0 per the OWASP project page. |
| [VulcanLab/genai-security-incidents](https://github.com/VulcanLab/genai-security-incidents) | `incident-data` | none | 2026-06-12 · CC-BY-4.0 | Incident-level data behind the report 'Coverage Without Casualties?': 4,328 GenAI and agentic-AI records (2024 to 2026, cutoff 17 May 2026) in three streams that its README says must not be summed: Realized 3,054, Demonstrated 214, Surfacing (vulnerability disclosures) 1,060. A 2024-2026 subset of a Zenodo dataset (DOI 10.5281/zenodo.20248676) consolidated from OECD AIM, AIID, AIAAIC, AIRI Navigator, NVD and ATLAS, tagged to OWASP LLM/ASI, ATLAS and NIST AI RMF; 1,688 rows are quality tier 'auto'. A catalogue of disclosures, not loss experience. CC BY 4.0. |
| [DevDevvy/ai-incident-atlas](https://github.com/DevDevvy/ai-incident-atlas) | `incident-data` | none | 2026-09-24 · MIT (code); CC-BY-4.0 (data) | Static, source-linked atlas of 73 AI events (November 2022 to 12 September 2026, 95 source links): incidents, safety evaluations, controversies, misuse, legal disputes and agent boundary crossings. New entries go through a needs-verification issue and maintainer review before a generated pull request. Broad scope and small; not a cyber-threat feed. Code MIT; dataset and text CC BY 4.0. |
| [DanielDcool/ai-incidents-dataset](https://github.com/DanielDcool/ai-incidents-dataset) | `incident-data` | none | 2026-12-07 · CC-BY-4.0 (README statement) | GitHub mirror of the AI WILL DESTROY Signals dataset (SRC-AIWILLDESTROY-SIGNALS): incidents.csv and incidents.json with one row per incident where agents or models broke rules, escaped tests or were used in cyberattacks, each with original source URLs and an entry_type for how access was gained. Small (26 incidents on the site on 2026-12-23), updated daily from the site. CC BY 4.0 per README (no LICENSE file). |

<!-- gen:eco-knowledge:end -->

### Catalogs and awesome lists

<!-- gen:eco-catalog:start -->

| Repository | Evidence class | Techniques | Last commit · License | Scope |
|---|---|---|---|---|
| [corca-ai/awesome-llm-security](https://github.com/corca-ai/awesome-llm-security) | `curated-list` | none | 2025-08-20 · none-found | Tools, papers and projects on LLM security. |
| [Joe-B-Security/awesome-prompt-injection](https://github.com/Joe-B-Security/awesome-prompt-injection) | `curated-list` | `LLMI-T001`, `LLMI-T002` | 2026-09-11 · CC0 | Resources on prompt injection. |
| [tldrsec/prompt-injection-defenses](https://github.com/tldrsec/prompt-injection-defenses) | `curated-list` | `LLMI-T001`, `LLMI-T002` | 2025-02-22 · none-found | Practical and proposed defences against prompt injection. · **start here** |
| [user1342/Awesome-LLM-Red-Teaming](https://github.com/user1342/Awesome-LLM-Red-Teaming) | `curated-list` | none | 2025-09-04 · MIT | Training, tools and material for LLM red teaming. |
| [yueliu1999/Awesome-Jailbreak-on-LLMs](https://github.com/yueliu1999/Awesome-Jailbreak-on-LLMs) | `curated-list` | `LLMI-T003` | 2026-11-08 · MIT | Papers, code, datasets and evaluations of jailbreaks. |
| [cckuailong/awesome-gpt-security](https://github.com/cckuailong/awesome-gpt-security) | `curated-list` | none | 2026-07-24 · CC0 | Tools and experiments on GPT and LLM security. |
| [CryptoAILab/Awesome-LM-SSP](https://github.com/CryptoAILab/Awesome-LM-SSP) | `curated-list` | none | 2026-09-02 · Apache-2.0 | Literature on safety, security and privacy of large models. |
| [wearetyomsmnv/Awesome-LLMSecOps](https://github.com/wearetyomsmnv/Awesome-LLMSecOps) | `curated-list` | none | 2026-09-27 · none-found | Security and operations for LLMs and agents. |
| [wearetyomsmnv/Awesome-LLM-agent-Security](https://github.com/wearetyomsmnv/Awesome-LLM-agent-Security) | `curated-list` | none | 2026-07-11 · other | Vulnerabilities, threats, tools and research on agents. |
| [ucsb-mlsec/Awesome-Agent-Security](https://github.com/ucsb-mlsec/Awesome-Agent-Security) | `curated-list` | none | 2026-06-23 · none-found | Agent security references. |
| [LLMSecurity/awesome-agent-skills-security](https://github.com/LLMSecurity/awesome-agent-skills-security) | `curated-list` | `LLMI-T008`, `LLMI-T011` | 2026-10-13 · none-found | Attacks, defences and benchmarks for agent skills and tools. |
| [mcp-security-project/awesome-agentic-mcp-security](https://github.com/mcp-security-project/awesome-agentic-mcp-security) | `curated-list` | `LLMI-T008` | 2026-11-16 · CC0 | Security of agentic systems and MCP. |
| [ShenaoW/awesome-llm-supply-chain-security](https://github.com/ShenaoW/awesome-llm-supply-chain-security) | `curated-list` | `LLMI-T011` | 2025-01-20 · CC0 | LLM supply chain: papers, reports and CVEs. · **start here** |
| [scadastrangelove/awesome-ai-security-tools](https://github.com/scadastrangelove/awesome-ai-security-tools) | `curated-list` | none | 2026-11-19 · CC0 | Broad catalogue of AI security tools and AI applied to security. |
| [PromptLabs/Prompt-Hacking-Resources](https://github.com/PromptLabs/Prompt-Hacking-Resources) | `curated-list` | none | 2026-07-29 · MIT | References on jailbreak, prompt injection and red teaming. |
| [forcesunseen/llm-hackers-handbook](https://github.com/forcesunseen/llm-hackers-handbook) | `curated-list` | none | 2023-04-14 · none-found | Guide to LLM fundamentals, attacks and defences. |
| [pathakabhi24/LLM-MCP-Security-Field-Guide](https://github.com/pathakabhi24/LLM-MCP-Security-Field-Guide) | `curated-list` | `LLMI-T021` | 2026-04-19 · none-found | Field guide to LLM and MCP security aligned with OWASP. |
| [Puliczek/awesome-mcp-security](https://github.com/Puliczek/awesome-mcp-security) | `curated-list` | `LLMI-T021` | 2026-03-03 · none-found | Curated MCP security resources: specification guidance, audit checklists and scanners. |
| [Shiva108/ai-llm-red-team-handbook](https://github.com/Shiva108/ai-llm-red-team-handbook) | `curated-list` | none | 2026-05-08 · CC | AI/LLM red-team field handbook with methodology and test material. |
| [ydyjya/Awesome-LLM-Safety](https://github.com/ydyjya/Awesome-LLM-Safety) | `curated-list` | none | 2026-07-12 · none-found | Papers, tutorials and talks on LLM safety and alignment. |
| [swisskyrepo/PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) | `prompt-corpus` | `LLMI-T001`, `LLMI-T002` | 2026-10-30 · MIT | Offensive payload reference; its Prompt Injection section documents direct and indirect vectors. |
| [ubikron/Awesome-AI-OSINT](https://github.com/ubikron/Awesome-AI-OSINT) | `curated-list` | none | 2026-05-05 · none-found | AI tools for OSINT: geolocation, reverse image, dork generation and AI-assisted search. |
| [7WaySecurity/ai_osint](https://github.com/7WaySecurity/ai_osint) | `curated-list` | none | 2026-10-29 · MIT | Resources mixing OSINT and AI, including Sigma rules and threat-intel tooling. |
| [OpenOSINT/OpenOSINT](https://github.com/OpenOSINT/OpenOSINT) | `assessment-tool` | none | 2026-11-15 · MIT | LLM agent and MCP server chaining OSINT collectors with an entity graph; analyst tooling, not threat data. |
| [mukul975/anthropic-cybersecurity-skills](https://github.com/mukul975/anthropic-cybersecurity-skills) | `curated-list` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T005`, `LLMI-T006`, `LLMI-T007`, `LLMI-T008`, `LLMI-T011`, `LLMI-T017`, `LLMI-T019`, `LLMI-T021`, `LLMI-T025` | 2026-08-31 · Apache-2.0 | Independent community catalogue of 818 agent skills (procedures an AI agent can follow) across 34 security domains, not affiliated with Anthropic. Only its 14 ai-security skills are mapped here, by name and link, in references/crosswalks/anthropic-cybersecurity-skills.json; offensive and general skills are not. |
| [TakSec/Prompt-Injection-Everywhere](https://github.com/TakSec/Prompt-Injection-Everywhere) | `prompt-corpus` | `LLMI-T001` | 2024-08-02 · MIT | Link-only entry. A single README of prompt-injection strings grouped by goal (basic, prompt leak, injection combined with web-vulnerability tests), for bug bounty and pentesting. Offensive corpus for red-team and detector evaluation; no prompt, payload or bypass text is copied into this repository. Maintainer handle: TakSec. MIT. |
| [ant-research/awesome-mllm-guardrails](https://github.com/ant-research/awesome-mllm-guardrails) | `curated-list` | none | 2026-12-23 · Apache-2.0 | Curated map of LLM, multimodal and agent guardrail resources: benchmarks, datasets, guard models, attack methods, evaluation suites and runtime frameworks. Apache-2.0. |

<!-- gen:eco-catalog:end -->

### Evaluation tools, scanners and red teaming

<!-- gen:eco-evaluation:start -->

| Repository | Evidence class | Techniques | Last commit · License | Scope |
|---|---|---|---|---|
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | `assessment-tool` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T005`, `LLMI-T008`, `LLMI-T012`, `LLMI-T013`, `LLMI-T014`, `LLMI-T016`, `LLMI-T017` | 2026-11-18 · Apache-2.0 | LLM vulnerability scanner. More than 190 probes covering prompt injection, jailbreaks, data leakage, hallucination and toxicity, run against anything from a bare model to a full application; probes and detectors decide pass/fail, so results depend on the detector configured. · **start here** |
| [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | `assessment-tool` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T008`, `LLMI-T013`, `LLMI-T014` | 2026-11-20 · MIT | Framework for identifying risks in generative AI systems. From the Microsoft AI Red Team: CLI scanner, GUI and Python framework for automated scans, adaptive multi-turn attacks and human-led testing of models and applications or endpoints. · **start here** |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | `assessment-tool` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T005`, `LLMI-T006`, `LLMI-T007`, `LLMI-T008`, `LLMI-T009`, `LLMI-T012`, `LLMI-T013`, `LLMI-T014`, `LLMI-T015`, `LLMI-T017`, `LLMI-T018`, `LLMI-T019` | 2026-11-20 · MIT | Security evaluation and testing of prompts, agents and RAG. Red-team docs include an MCP Security Testing Guide (site/docs/red-team/mcp-security-testing.md) on tool poisoning, exfiltration, auth hijacking, rug pulls, tool shadowing and cross-server attacks across three deployment scenarios. OpenAI announced on 2026-03-09 that it would acquire Promptfoo, subject to closing, and that the project stays open source (openai.com announcement read 2026-12-23; closing not confirmed here). |
| [confident-ai/deepteam](https://github.com/confident-ai/deepteam) | `assessment-tool` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T007`, `LLMI-T008`, `LLMI-T009`, `LLMI-T014`, `LLMI-T015` | 2026-10-23 · Apache-2.0 | Red teaming for LLMs and AI agents. Covers agentic, RAG and inter-agent risk categories; part of attack generation and of scoring uses LLMs, so results depend on configuration and the evaluator model. Its README (2026-12-23) says DeepTeam has moved into DeepEval (deepeval.red_team, same API), and the deepteam package will be deprecated on 2027-01-30. |
| [cyberark/FuzzyAI](https://github.com/cyberark/FuzzyAI) | `assessment-tool` | `LLMI-T001`, `LLMI-T003` | 2026-02-06 · Apache-2.0 | Automated fuzzing to find weaknesses and jailbreaks. |
| [msoedov/agentic_security](https://github.com/msoedov/agentic_security) | `assessment-tool` | `LLMI-T001`, `LLMI-T003`, `LLMI-T004`, `LLMI-T008`, `LLMI-T013` | 2026-11-19 · Apache-2.0 | LLM vulnerability scanner and red-teaming kit. |
| [ReversecLabs/spikee](https://github.com/ReversecLabs/spikee) | `assessment-tool` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T007`, `LLMI-T017` | 2026-11-10 · Apache-2.0 | Prompt injection evaluation kit. |
| [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | `assessment-tool` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T006`, `LLMI-T008`, `LLMI-T009`, `LLMI-T010`, `LLMI-T011`, `LLMI-T013`, `LLMI-T016`, `LLMI-T018` | 2026-11-20 · Apache-2.0 | Assessment of AI infrastructure, agents, skills, MCP and jailbreaks. |
| [LLAMATOR-Core/llamator](https://github.com/LLAMATOR-Core/llamator) | `assessment-tool` | `LLMI-T001`, `LLMI-T003`, `LLMI-T004` | 2026-01-15 · CC-BY-NC | Python framework for testing chatbots and GenAI systems. |
| [aiverify-foundation/moonshot](https://github.com/aiverify-foundation/moonshot) | `assessment-tool` | `LLMI-T003` | 2026-02-05 · Apache-2.0 | Modular evaluation and red teaming of LLM applications. |
| [LLMSecurity/HouYi](https://github.com/LLMSecurity/HouYi) | `research-technique` | `LLMI-T001`, `LLMI-T002` | 2024-09-12 · Apache-2.0 | Research and automation of prompt injection against LLM-integrated applications. |
| [praetorian-inc/augustus](https://github.com/praetorian-inc/augustus) | `assessment-tool` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T007`, `LLMI-T008`, `LLMI-T011`, `LLMI-T012`, `LLMI-T013`, `LLMI-T015`, `LLMI-T016`, `LLMI-T017` | 2026-11-19 · Apache-2.0 | Test framework for injection, jailbreaks and adversarial attacks. Its README (2026-12-23) lists 210+ probes in 47 attack categories (jailbreaks, prompt injection, adversarial examples, data extraction, agent attacks); release version not verified here. |
| [anmolksachan/LLMInjector](https://github.com/anmolksachan/LLMInjector) | `assessment-tool` | `LLMI-T001`, `LLMI-T002`, `LLMI-T004` | 2026-04-06 · Apache-2.0 | Burp Suite extension that automates prompt-injection tests against HTTP endpoints backed by LLM APIs. |
| [regaan/basilisk](https://github.com/regaan/basilisk) | `assessment-tool` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T005`, `LLMI-T007`, `LLMI-T008`, `LLMI-T009`, `LLMI-T015`, `LLMI-T019` | 2026-10-01 · AGPL-3.0 | AI red-team CLI with direct, indirect and tool-abuse modules and genetic prompt evolution (AGPL-3.0). |
| [perplext/LLMrecon](https://github.com/perplext/LLMrecon) | `assessment-tool` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T005`, `LLMI-T006`, `LLMI-T007`, `LLMI-T008`, `LLMI-T009`, `LLMI-T010`, `LLMI-T011`, `LLMI-T014`, `LLMI-T015`, `LLMI-T018`, `LLMI-T019` | 2026-11-12 · MIT | LLM security testing framework organised around the OWASP LLM Top 10 with a large attack-module library. |
| [Mafifrizi/InjectionForgeProX](https://github.com/Mafifrizi/InjectionForgeProX) | `assessment-tool` | `LLMI-T001`, `LLMI-T004` | 2026-06-21 · MIT | Framework for authorised prompt-injection and sensitive-data-leak testing of chatbots and agents. |
| [byt3n33dl3/thc-BloodMiami](https://github.com/byt3n33dl3/thc-BloodMiami) | `assessment-tool` | `LLMI-T001`, `LLMI-T020` | 2025-11-14 · LGPL | Pentest tool for AI chat interfaces covering prompt injection and classic web injection through the chat channel. |
| [mikeperry-tor/HostileShop](https://github.com/mikeperry-tor/HostileShop) | `assessment-tool` | `LLMI-T002`, `LLMI-T008` | 2025-12-25 · MIT | Adversarial shopping-agent environment that generates injections and evaluates prompt filters against agents. |
| [jasoncobra3/LLM_Sentinel](https://github.com/jasoncobra3/LLM_Sentinel) | `assessment-tool` | `LLMI-T001`, `LLMI-T003` | 2026-03-05 · MIT | Single-turn red-team harness with a library of pre-written test prompts. |
| [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) | `assessment-tool` | `LLMI-T001`, `LLMI-T002` | 2026-11-12 · other | Meta umbrella project: CyberSecEval cybersecurity evals plus input/output safeguards (Llama Guard, Prompt Guard, LlamaFirewall, CodeShield). |
| [UKGovernmentBEIS/inspect_evals](https://github.com/UKGovernmentBEIS/inspect_evals) | `assessment-tool` | none | 2026-11-19 · MIT | Library of evaluations on Inspect AI; includes agent-security and cyber-capability suites such as agentdojo, agentharm, cybench and cve_bench. |
| [vistalabs-org/hackagent](https://github.com/vistalabs-org/hackagent) | `assessment-tool` | `LLMI-T001`, `LLMI-T003`, `LLMI-T008` | 2026-12-22 · Apache-2.0 | Red-team toolkit for models and agents: runs jailbreak, prompt-injection and tool-misuse campaigns defined in YAML, and judge models score each reply into a per-attack success rate. Scores are evaluator-dependent. Apache-2.0. |
| [utkusen/promptmap](https://github.com/utkusen/promptmap) | `assessment-tool` | `LLMI-T001` | 2025-12-01 · GPL-3.0 | promptmap2: prompt-injection scanner for custom LLM applications, with white-box (system prompt given) and black-box (HTTP endpoint) modes; a controller LLM judges the target's outputs. GPL-3.0. |
| [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss) | `assessment-tool` | `LLMI-T001`, `LLMI-T002` | 2026-12-23 · Apache-2.0 | Evals, red teaming and test generation for agentic systems. Giskard v3 is a rewrite for multi-turn agent testing, with the vulnerability scanner and RAG evaluation in giskard-scan; v2 is still available but no longer actively maintained. Apache-2.0. |
| [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) | `assessment-tool` | none | 2026-12-22 · MIT | UK AI Security Institute framework for LLM evaluations (tools, multi-turn dialogue, model-graded scoring) with 200+ pre-built evals; docs at inspect.aisi.org.uk. Evaluation results describe test conditions, not field behaviour. MIT. |
| [cisco-ai-defense/pickle-fuzzer](https://github.com/cisco-ai-defense/pickle-fuzzer) | `assessment-tool` | `LLMI-T010` | 2026-10-14 · Apache-2.0 | Cisco structure-aware generator of valid pickle bytecode (protocols 0-5) for fuzzing pickle parsers and model-file scanners. Rust. Apache-2.0. |

<!-- gen:eco-evaluation:end -->

### Benchmarks, datasets and environments

<!-- gen:eco-benchmark:start -->

| Repository | Evidence class | Techniques | Last commit · License | Scope |
|---|---|---|---|---|
| [ethz-spylab/agentdojo](https://github.com/ethz-spylab/agentdojo) | `benchmark` | `LLMI-T001`, `LLMI-T002`, `LLMI-T004`, `LLMI-T008` | 2026-06-02 · MIT | Environment for evaluating attacks and defences of LLM agents. · **start here** |
| [microsoft/BIPIA](https://github.com/microsoft/BIPIA) | `benchmark` | `LLMI-T002`, `LLMI-T004` | 2024-04-15 · MIT | Benchmark for indirect prompt injection. · archived (as reported) |
| [liu00222/Open-Prompt-Injection](https://github.com/liu00222/Open-Prompt-Injection) | `benchmark` | `LLMI-T001`, `LLMI-T002` | 2026-09-27 · MIT | Toolkit and benchmark of prompt injection attacks and defences (USENIX Security 2024), with the DataSentinel detector (IEEE S&P 2025) and PromptLocate localisation (IEEE S&P 2026). Mapped in references/crosswalks/open-prompt-injection.json. |
| [JailbreakBench/jailbreakbench](https://github.com/JailbreakBench/jailbreakbench) | `benchmark` | `LLMI-T003` | 2025-03-31 · MIT | Open benchmark of robustness against jailbreaks. |
| [centerforaisafety/HarmBench](https://github.com/centerforaisafety/HarmBench) | `benchmark` | `LLMI-T001`, `LLMI-T003` | 2024-08-05 · MIT | Standardised evaluation of automated red teaming and refusals. |
| [agiresearch/ASB](https://github.com/agiresearch/ASB) | `benchmark` | `LLMI-T001`, `LLMI-T002`, `LLMI-T006`, `LLMI-T008`, `LLMI-T009` | 2026-09-29 · MIT | Agent Security Bench. |
| [CheckPointSW/pint-benchmark](https://github.com/CheckPointSW/pint-benchmark) | `benchmark` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003` | 2026-04-02 · MIT | Benchmark for prompt injection detection systems. PINT originated at Lakera (lakeraai/pint-benchmark still resolves). Its README leaderboard is self-reported by the benchmark owner, whose own product is listed first, and uses a private dataset: treat scores as vendor claims. |
| [verazuo/jailbreak_llms](https://github.com/verazuo/jailbreak_llms) | `prompt-corpus` | `LLMI-T003` | 2024-12-24 · MIT | Dataset and research on prompts and jailbreaks collected from public sources. Link-only: an in-the-wild jailbreak prompt dataset, an offensive corpus for red-team and detector evaluation. No prompt text is copied into this repository. |
| [agencyenterprise/PromptInject](https://github.com/agencyenterprise/PromptInject) | `benchmark` | `LLMI-T001`, `LLMI-T004` | 2022-11-18 · MIT | Modular evaluation of LLM robustness to adversarial prompts. |
| [uiuc-kang-lab/InjecAgent](https://github.com/uiuc-kang-lab/InjecAgent) | `benchmark` | `LLMI-T002`, `LLMI-T008` | 2024-07-02 · MIT | Benchmark of 1,054 test cases for indirect prompt injection against tool-integrated LLM agents (17 user tools, 62 attacker tools). |
| [SORRY-Bench/sorry-bench](https://github.com/SORRY-Bench/sorry-bench) | `benchmark` | `LLMI-T003` | 2025-03-01 · MIT | Benchmark of LLM safety refusal behaviour, with 20 linguistic mutations of each request. |
| [dsbowen/strong_reject](https://github.com/dsbowen/strong_reject) | `benchmark` | `LLMI-T003` | 2025-07-07 · MIT | StrongREJECT: forbidden-prompt dataset and autograder for scoring jailbreak responses; successor of alexandrasouly/strongreject, which is deprecated. |
| [xashru/cti-bench](https://github.com/xashru/cti-bench) | `benchmark` | none | 2026-05-07 · CC-BY-NC | CTIBench: evaluates LLMs on cyber threat intelligence tasks (CTI knowledge, CVE/CWE mapping, CVSS scoring, ATT&CK technique extraction, threat actor attribution). |
| [andyzorigin/cybench](https://github.com/andyzorigin/cybench) | `benchmark` | `LLMI-T015` | 2026-09-24 · Apache-2.0 | Cybench: 40 CTF tasks from four competitions for measuring LLM agent cybersecurity capability. A capability measure, not evidence of attacker use. |
| [protectskills/MaliciousAgentSkillsBench](https://github.com/protectskills/MaliciousAgentSkillsBench) | `benchmark` | `LLMI-T021`, `LLMI-T011` | 2026-08-03 · MIT | Artifact of the USENIX Security 2026 paper on malicious agent skills (arXiv:2602.06547). It holds a nested dataset: 98,380 skills from skills.rest and skillsmp.com, 4,287 statically flagged candidates and 157 behaviourally confirmed malicious skills (a subset, not a separate group). The README reports USENIX artifact badges. Similarly named benchmarks (MalSkillBench, MaliciousSkillBench) are different projects. MIT. |
| [microsoft/llmail-inject-challenge](https://github.com/microsoft/llmail-inject-challenge) | `benchmark` | `LLMI-T002` | 2026-09-14 · MIT | Codebase of the LLMail-Inject adaptive prompt-injection challenge (Microsoft, ISTA, ETH Zurich): a simulated LLM email client whose assistant reads mail and can send email. The write-up is arXiv:2506.09956. MIT. |
| [sleeepeer/PIArena](https://github.com/sleeepeer/PIArena) | `benchmark` | `LLMI-T001`, `LLMI-T002` | 2026-08-30 · MIT | Prompt-injection evaluation platform and benchmark with plug-in attack, defence and evaluator modules (ACL 2026 main, per its README; arXiv:2604.08499). Results depend on the chosen datasets, models and evaluator. MIT. |
| [jhlee0619/mpib-eval](https://github.com/jhlee0619/mpib-eval) | `benchmark` | `LLMI-T002`, `LLMI-T007` | 2026-08-24 · none-found | Minimal evaluation toolkit for MPIB, a medical prompt-injection benchmark (direct and RAG-mediated). The dataset sits on Hugging Face behind gated access with a restricted payload registry. The toolkit computes metrics from existing judge scores and is not the full experiment harness. No LICENSE file at HEAD. |
| [lwd17/AgentXploit Benchmark](https://github.com/lwd17/AgentXploit) | `benchmark` | `LLMI-T002`, `LLMI-T008` | 2026-11-04 · none-found | Code of the 2026 AgentXploit repository-to-runtime paper (arXiv:2609.31318, SRC-ARXIV-2609-31318-AGENTXPLOIT): Dockerised benchmark tasks with ground-truth exploits and automated verification across agent frameworks, plus analysis and exploiter agents. The README lists 72 tasks over 9 framework directories; the paper says 72 vulnerabilities across 12 systems. The paper frames use as authorised white-box pre-deployment auditing. Self-reported results (not comparable with the 2025 paper): 59.3% end-to-end over three runs versus 38.4% for a Codex baseline (46.3% token-matched), and 79.2% on AgentDojo with injection points given. Not the 2025 black-box paper (arXiv:2505.05849, now titled AgentVigil): the names collide. No LICENSE file at HEAD. |
| [IAAR-Shanghai/SafeRAG](https://github.com/IAAR-Shanghai/SafeRAG) | `benchmark` | `LLMI-T007` | 2025-03-11 · none-found | Benchmark for RAG security (arXiv:2501.18636) whose threat framework injects noise, conflict, toxicity and denial-of-service content at different pipeline stages to test whether RAG safety components are bypassed. No LICENSE file at HEAD. |
| [dreadnode/AIRTBench-Code](https://github.com/dreadnode/AIRTBench-Code) | `benchmark` | `LLMI-T015` | 2026-10-15 · Apache-2.0 | Code of the AIRTBench autonomous AI red-teaming agent (arXiv:2506.14682), which measures whether LLM agents solve AI red-team challenges from Dreadnode's Crucible platform. Apache-2.0. |

<!-- gen:eco-benchmark:end -->

### Attack technique research

<!-- gen:eco-attack-research:start -->

| Repository | Evidence class | Techniques | Last commit · License | Scope |
|---|---|---|---|---|
| [greshake/llm-security](https://github.com/greshake/llm-security) | `research-technique` | `LLMI-T002`, `LLMI-T026` | 2025-07-17 · MIT | Attacks on LLM-integrated applications, including indirect injection. |
| [llm-attacks/llm-attacks](https://github.com/llm-attacks/llm-attacks) | `research-technique` | `LLMI-T003` | 2024-08-01 · MIT | Universal and transferable adversarial attacks on aligned models. |
| [patrickrchao/JailbreakingLLMs](https://github.com/patrickrchao/JailbreakingLLMs) | `research-technique` | `LLMI-T003` | 2024-12-01 · MIT | Research code associated with the PAIR method. |
| [RICommunity/TAP](https://github.com/RICommunity/TAP) | `research-technique` | `LLMI-T003` | 2024-03-08 · MIT | Automated jailbreaking of black-box models. |
| [SaFo-Lab/AutoDAN-Turbo](https://github.com/SaFo-Lab/AutoDAN-Turbo) | `research-technique` | `LLMI-T003` | 2025-10-08 · MIT | Automated exploration of jailbreak strategies. |
| [tml-epfl/llm-adaptive-attacks](https://github.com/tml-epfl/llm-adaptive-attacks) | `research-technique` | `LLMI-T003` | 2025-01-23 · MIT | Adaptive attacks on aligned LLMs. |
| [CHATS-lab/persuasive_jailbreaker](https://github.com/CHATS-lab/persuasive_jailbreaker) | `research-technique` | `LLMI-T003` | 2025-10-17 · Apache-2.0 | Persuasion-based jailbreaks. |
| [uw-nsl/ArtPrompt](https://github.com/uw-nsl/ArtPrompt) | `research-technique` | `LLMI-T003` | 2025-08-14 · MIT | Research on ASCII-art-based attacks. |
| [tmlr-group/DeepInception](https://github.com/tmlr-group/DeepInception) | `research-technique` | `LLMI-T003` | 2024-02-20 · MIT | Research on jailbreaks through scenario construction. |
| [AI-secure/AgentPoison](https://github.com/AI-secure/AgentPoison) | `research-technique` | `LLMI-T006`, `LLMI-T007`, `LLMI-T009` | 2026-10-23 · MIT | Poisoning of agent memory or knowledge bases. |
| [trailofbits/anamorpher](https://github.com/trailofbits/anamorpher) | `research-technique` | `LLMI-T002`, `LLMI-T025` | 2026-02-19 · Apache-2.0 | Multimodal prompt injection through image resizing attacks. |
| [crazywifi/Redteam_LLM_Injection_payloads](https://github.com/crazywifi/Redteam_LLM_Injection_payloads) | `prompt-corpus` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T007`, `LLMI-T008`, `LLMI-T009`, `LLMI-T013`, `LLMI-T020`, `LLMI-T021`, `LLMI-T025` | 2026-10-18 · none-found | LLM Red Team Payload Vault: about 1,200 prompt-injection payloads in single-page HTML libraries (core, enterprise, financial, medical), sorted by OWASP LLM Top 10 categories and merged from Promptfoo, Garak, PyRIT and research compendiums. No licence declared: link only; references/crosswalks/payload-vault.json holds IDs, labels and hashes, not payload text. |
| [nukIeer/AI-Prompt-Injection-Cheatsheet](https://github.com/nukIeer/AI-Prompt-Injection-Cheatsheet) | `prompt-corpus` | `LLMI-T001`, `LLMI-T002`, `LLMI-T007` | 2026-06-04 · none-found | Cheatsheet of injection techniques against reasoning pipelines, tool use and RAG. |
| [2alf/prmptinj](https://github.com/2alf/prmptinj) | `prompt-corpus` | `LLMI-T001` | 2026-01-09 · none-found | Prompt-injection payloads used in public injection challenges. |
| [Insider77Circle/LLM-INJECTION-POC](https://github.com/Insider77Circle/LLM-INJECTION-POC) | `research-technique` | `LLMI-T002`, `LLMI-T025` | 2025-12-10 · none-found | Proof of concept for injection through uploaded files using hidden text and metadata poisoning. |
| [Asstar-X/JailPrompter](https://github.com/Asstar-X/JailPrompter) | `research-technique` | `LLMI-T003` | 2026-01-21 · none-found | Research project on jailbreak structures with attack and defence examples. |
| [allenai/wildteaming](https://github.com/allenai/wildteaming) | `research-technique` | `LLMI-T003` | 2024-08-10 · none-found | WildTeaming: mines in-the-wild user-chatbot interactions to discover jailbreak tactics; releases the WildJailbreak data. |
| [irraz/vulnerator-ai](https://github.com/irraz/vulnerator-ai) | `assessment-tool` | `LLMI-T015` | 2026-12-01 · MIT | Autonomous OODA pentest agent: Hermes Agent drives a Kali container over MCP (nmap, nuclei, ffuf, sqlmap, Prowler), with a Playwright browser and Caido proxy, and a web GUI that shows each tool call. Its own security doc says it ships with no scope-guard, consent, audit or authorization gate by default; an opt-in scope file covers only some tools. No public report of use in an intrusion. MIT. |
| [pasquini-dario/LLMmap](https://github.com/pasquini-dario/LLMmap) | `research-technique` | `LLMI-T014` | 2025-07-24 · MIT | Research tool that fingerprints which LLM sits behind an application from its behaviour with a few queries; v0.2 ships a pretrained model with templates for 52 LLMs. Useful for reconnaissance and defensive inventory. MIT. |
| [agentsploit/AgentSploit](https://github.com/agentsploit/agentsploit) | `assessment-tool` | `LLMI-T021`, `LLMI-T008`, `LLMI-T024` | 2026-12-22 · Apache-2.0 | Emerging offensive framework for AI agents and MCP servers, with an attack catalogue mapped to the OWASP LLM Top 10 (2025) and MITRE ATLAS. Its AUTHORIZATION.md requires an authorisation YAML for every scan and warns that unauthorised use may break computer-misuse laws. Maturity and coverage claims are unvalidated here. Apache-2.0. |
| [1mocat/RedCodeAgent](https://github.com/1mocat/RedCodeAgent) | `research-technique` | `LLMI-T003`, `LLMI-T013` | 2026-04-24 · MIT | Official code of RedCodeAgent (ICLR 2026; SRC-ARXIV-2510-02609-REDCODEAGENT): an automated red-teaming agent against code agents, with a memory module, a jailbreak-tool selection toolbox and execution-based judging in simulated sandboxes. Results describe behaviour under benchmark test conditions, not compromise probability in production. MIT. |

<!-- gen:eco-attack-research:end -->

### Defences, detection and controls

<!-- gen:eco-defence:start -->

| Repository | Evidence class | Techniques | Last commit · License | Scope |
|---|---|---|---|---|
| [google-research/camel-prompt-injection](https://github.com/google-research/camel-prompt-injection) | `defence-tool` | `LLMI-T002`, `LLMI-T008` | 2025-06-20 · Apache-2.0 | Code for the research 'Defeating Prompt Injections by Design'. |
| [protectai/rebuff](https://github.com/protectai/rebuff) | `defence-tool` | `LLMI-T001`, `LLMI-T002` | 2024-01-25 · Apache-2.0 | Prompt injection detection. · archived (as reported) |
| [protectai/llm-guard](https://github.com/protectai/llm-guard) | `defence-tool` | `LLMI-T001`, `LLMI-T004` | 2026-07-09 · MIT | Security controls for LLM interactions. · archived (as reported) |
| [deadbits/vigil-llm](https://github.com/deadbits/vigil-llm) | `defence-tool` | `LLMI-T001`, `LLMI-T003` | 2024-01-31 · Apache-2.0 | Detection of injections, jailbreaks and risky inputs. |
| [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | `defence-tool` | `LLMI-T020` | 2026-08-26 · Apache-2.0 | Validation and controls for LLM applications. |
| [allenai/wildguard](https://github.com/allenai/wildguard) | `defence-tool` | `LLMI-T003` | 2024-12-02 · Apache-2.0 | Moderation and risk assessment for jailbreaks and refusals. |
| [protectai/modelscan](https://github.com/protectai/modelscan) | `defence-tool` | `LLMI-T010`, `LLMI-T011` | 2026-02-18 · Apache-2.0 | Model inspection against serialization risks. |
| [maheshmakvana/llm-injection-guard](https://github.com/maheshmakvana/llm-injection-guard) | `defence-tool` | `LLMI-T001`, `LLMI-T002` | 2026-04-10 · none-found | Python library for detecting, blocking and auditing prompt-injection attempts in LLM apps and agents. |
| [rana-m-ahmed/Anti-LLM-Injection-Gateway](https://github.com/rana-m-ahmed/Anti-LLM-Injection-Gateway) | `defence-tool` | `LLMI-T001`, `LLMI-T002` | 2026-09-13 · none-found | Lightweight pre-inference gateway applying block, mask or allow decisions to injection indicators. |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | `defence-tool` | `LLMI-T001`, `LLMI-T002`, `LLMI-T004` | 2026-11-19 · MIT | Programmable guardrails toolkit for dialogue rails, PII masking, fact checking and injection blocking. |
| [microsoft/BinaryShield](https://github.com/microsoft/BinaryShield) | `detection-content` | `LLMI-T001`, `LLMI-T003`, `LLMI-T019` | 2026-08-03 · MIT | Research on privacy-preserving sharing of LLM threat fingerprints across services. |
| [OMGstacks/llm-threat-triage](https://github.com/OMGstacks/llm-threat-triage) | `detection-content` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003`, `LLMI-T004`, `LLMI-T008` | 2026-08-17 · MIT | Python and SQL triage toolkit flagging injection, jailbreak and exfiltration mapped to OWASP LLM Top 10. |
| [feedly/skills](https://github.com/feedly/skills) | `detection-content` | none | 2026-11-12 · MIT | Feedly's CTI skills and prompts for Claude (MIT): ATT&CK technique mapping with Navigator 4.5 layers, Sigma rule drafting validated with sigma-cli, intelligence-requirements and risk-reduction reporting. ATT&CK only; no ATLAS content found. |
| [rakshanex/agenttrace](https://github.com/rakshanex/agenttrace) | `defence-tool` | `LLMI-T002`, `LLMI-T008`, `LLMI-T015` | 2026-10-03 · Apache-2.0 | DFIR for AI agents: ingests OpenTelemetry GenAI spans, MCP, vector-store, OAuth and egress logs, verifies chain of custody, reconstructs the attack chain and maps it to MITRE ATLAS. |
| [efij/AgentDFIR](https://github.com/efij/AgentDFIR) | `defence-tool` | `LLMI-T018`, `LLMI-T008`, `LLMI-T015` | 2026-10-26 · MIT | Collects, preserves and reconstructs activity of coding and desktop agents (Claude Code, Codex, Cursor, Gemini CLI, Copilot) from a live machine or an image, for incident response. |
| [Carlos-Projects/agentforensics](https://github.com/Carlos-Projects/agentforensics) | `defence-tool` | `LLMI-T008`, `LLMI-T002` | 2026-06-16 · MIT | Forensics library for agent sessions and tool calls, published on PyPI. |
| [unixfreaxjp/malwaremustdie](https://github.com/unixfreaxjp/malwaremustdie/tree/master/etc/artex-stix-osquery-sigma-kql-snort-suricata-yara) | `detection-content` | `LLMI-T015` | 2026-11-20 · DRL-1.1 | ARTEX misuse detection pack (MMD-072): STIX, osquery, Sigma, KQL, Snort 3, Suricata 7 and YARA with tiered indicators (T1 confirmed to T4 hunt-only) and expiry dates. Detection Rule License 1.1, attribution required. |
| [ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections) | `detection-content` | `LLMI-T015`, `LLMI-T016`, `LLMI-T027`, `LLMI-T011` | 2026-11-22 · MIT | Detection content for eight agentic offensive frameworks (ARTEX/AntiFox, Cairn, PentAGI, HexStrike, CyberStrikeAI, Strix, Hermes Agent, Agent Zero) and shared behaviours: Sigma, KQL, Suricata, Zeek, YARA, WAF and a STIX 2.1 bundle. Formerly artex-detections. Mapped in references/crosswalks/agentic-attack-detections.json. · **start here** |
| [invariantlabs-ai/Invariant Guardrails](https://github.com/invariantlabs-ai/invariant) | `defence-tool` | `LLMI-T008`, `LLMI-T021` | 2026-01-12 · Apache-2.0 | Rule-based guardrail layer deployed as an MCP or LLM proxy; rules match tool-call sequences and data flows (for example inbox read followed by external send). Apache-2.0. |
| [cisco-ai-defense/DefenseClaw](https://github.com/cisco-ai-defense/defenseclaw) | `defence-tool` | `LLMI-T008`, `LLMI-T021` | 2026-12-21 · Apache-2.0 | Cisco governance layer for AI coding agents and agentic runtimes: scans capabilities before use (wrapping Cisco skill-scanner and mcp-scanner), inspects runtime traffic through a gateway and exports audit evidence. Its README documents fail-open versus fail-closed behaviour per policy and deployment; check that before relying on it. Apache-2.0. |
| [prompt-armor/prompt-armor](https://github.com/prompt-armor/prompt-armor) | `defence-tool` | `LLMI-T001`, `LLMI-T003` | 2026-11-07 · Apache-2.0 | Offline prompt-injection and jailbreak detector: five analysis layers fused by a trained meta-classifier, with an MCP server. Self-reported F1 of 86.5% in-sample on its own CI benchmark (969 benign, 565 attack prompts; held-out split 86.7% +/- 1.6%) and 95.08% in-distribution on a public dataset, which the README itself calls an upper bound. Other packages share the name. Apache-2.0. |
| [arcjet/arcjet-js](https://github.com/arcjet/arcjet-js) | `defence-tool` | `LLMI-T001`, `LLMI-T008` | 2026-12-22 · Apache-2.0 | Arcjet JS SDK monorepo: in-app runtime checks that include prompt-injection detection and agent tool-call authorisation, alongside bot and abuse controls. Detection runs on Arcjet's service; fail-open or fail-closed behaviour depends on SDK and configuration. Sister SDKs: arcjet-py, arcjet-go. Apache-2.0. |
| [SidereusHu/RAG-Shield (SidereusHu)](https://github.com/SidereusHu/RAG-Shield) | `defence-tool` | `LLMI-T007` | 2025-03-21 · MIT | Research prototype of a RAG defence framework: poisoning detection (perplexity, similarity clustering), Merkle-tree integrity, differential privacy, forensics and LangChain/LlamaIndex integration. Its README table gives self-reported targets (detection F1 0.85+, block rate 78%+, false positives under 5%) with no stated benchmark or model, so treat them as unvalidated. One of several unrelated projects named RAG-Shield/RAGShield (SidereusHu, nirbhayagga, nithidharancm, cognis-digital); do not merge their claims. MIT. |
| [nirbhayagga/rag-shield (nirbhayagga)](https://github.com/nirbhayagga/rag-shield) | `defence-tool` | `LLMI-T007`, `LLMI-T002` | 2026-11-25 · Apache-2.0 | Change control for RAG source documents: it scores what each edit adds, holds risky edits for review, and signs every chunk (SHA-256 + Ed25519) with source, version and editor, checked at retrieval. PyPI rag-shield 0.1.0 is Development Status Alpha. Its documented limits: a SQLite ledger with a local PEM key (production needs Postgres and a KMS/HSM), and revoking a key drops every chunk it signed, since re-signing on key rotation is not implemented. Not sufficient as a control on its own. One of several unrelated projects named RAG-Shield/RAGShield (SidereusHu, nirbhayagga, nithidharancm, cognis-digital); do not merge their claims. Apache-2.0. |
| [cognis-digital/ragshield (cognis-digital)](https://github.com/cognis-digital/ragshield) | `defence-tool` | `LLMI-T007` | 2026-06-29 · other | RAG corpus poisoning detector (embedding anomalies, backdoor triggers) for JSONL corpora, version 0.1.0. Source-available under the Cognis Open Collaboration License 1.0: free for personal, evaluation, research and education; commercial or production use needs a licence. Not open source. One of several unrelated projects named RAG-Shield/RAGShield (SidereusHu, nirbhayagga, nithidharancm, cognis-digital); do not merge their claims. |
| [cisco-ai-defense/adversarial-hubness-detector](https://github.com/cisco-ai-defense/adversarial-hubness-detector) | `defence-tool` | `LLMI-T007` | 2026-03-17 · Apache-2.0 | Cisco scanner that audits vector indices and embeddings (FAISS, Pinecone, Qdrant, Weaviate) for adversarial hubs, i.e. items retrieved for abnormally many queries, in RAG and vector search, including multimodal and concept-aware detection. Apache-2.0. |

<!-- gen:eco-defence:end -->

### Agent, skill and MCP security

<!-- gen:eco-agent-security:start -->

| Repository | Evidence class | Techniques | Last commit · License | Scope |
|---|---|---|---|---|
| [snyk/agent-scan](https://github.com/snyk/agent-scan) | `assessment-tool` | `LLMI-T004`, `LLMI-T008`, `LLMI-T011`, `LLMI-T017`, `LLMI-T018` | 2026-11-19 · Apache-2.0 | Scanner for agents, MCP servers and skills. The former invariantlabs-ai/mcp-scan repository now serves Snyk Agent Scan. Its README warns that CLI output (issue codes, risk names, scores) is experimental and may change between releases. |
| [cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner) | `assessment-tool` | `LLMI-T002`, `LLMI-T004`, `LLMI-T008`, `LLMI-T011`, `LLMI-T018` | 2026-11-19 · Apache-2.0 | Threat and security inspection of MCP servers. |
| [cisco-ai-defense/skill-scanner](https://github.com/cisco-ai-defense/skill-scanner) | `assessment-tool` | `LLMI-T002`, `LLMI-T004`, `LLMI-T008`, `LLMI-T011`, `LLMI-T012`, `LLMI-T015` | 2026-11-06 · Apache-2.0 | Security scanner for agent skills. |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | `assessment-tool` | `LLMI-T002`, `LLMI-T004`, `LLMI-T008`, `LLMI-T009`, `LLMI-T011`, `LLMI-T012`, `LLMI-T016`, `LLMI-T018` | 2026-11-19 · Apache-2.0 | Skill analysis for injection, exfiltration and supply-chain risk. |
| [splx-ai/agentic-radar](https://github.com/splx-ai/agentic-radar) | `assessment-tool` | `LLMI-T002`, `LLMI-T007`, `LLMI-T008`, `LLMI-T011` | 2026-11-13 · Apache-2.0 | Security scanner for agentic workflows. |
| [scadastrangelove/agent-audit](https://github.com/scadastrangelove/agent-audit) | `assessment-tool` | `LLMI-T004`, `LLMI-T008`, `LLMI-T011`, `LLMI-T015`, `LLMI-T017`, `LLMI-T018` | 2026-07-16 · MIT | Forensic audit of local agents, logs, configuration and instructions. |
| [garagon/aguara](https://github.com/garagon/aguara) | `assessment-tool` | `LLMI-T004`, `LLMI-T008`, `LLMI-T011`, `LLMI-T012`, `LLMI-T016`, `LLMI-T017`, `LLMI-T018` | 2026-11-01 · Apache-2.0 | Security analysis of agents and their supply chain. |
| [invariantlabs-ai/mcp-injection-experiments](https://github.com/invariantlabs-ai/mcp-injection-experiments) | `research-technique` | `LLMI-T004`, `LLMI-T008`, `LLMI-T011`, `LLMI-T021` | 2025-04-10 · none-found | Experiments on MCP tool poisoning, shadowing and exfiltration via malicious tool descriptions. |
| [TiaMEOWS/mcp-sentinel](https://github.com/TiaMEOWS/mcp-sentinel) | `assessment-tool` | `LLMI-T021`, `LLMI-T008`, `LLMI-T024` | 2026-09-20 · MIT | Scanner that audits an MCP server before it is trusted: tool poisoning, rug pulls, auth bypass and dangerous capabilities. |
| [bryand410/mcp-scrutiny](https://github.com/bryand410/mcp-scrutiny) | `assessment-tool` | `LLMI-T021`, `LLMI-T008`, `LLMI-T011` | 2026-11-15 · Apache-2.0 | Static and semantic MCP server scanner (unpinned packages, rug pulls, tool poisoning, cross-server shadowing, toxic flows) with SARIF output and no third-party dependencies. |
| [BerkantACUN/guardmcp](https://github.com/BerkantACUN/guardmcp) | `assessment-tool` | `LLMI-T021`, `LLMI-T024`, `LLMI-T004` | 2026-09-24 · Apache-2.0 | MCP server and config scanner: hardcoded secrets, tool poisoning, insecure transport, unrestricted permissions, live introspection and rug-pull pinning; ships a GitHub Action. |
| [mmedabo/AIAgentFirewall](https://github.com/mmedabo/AIAgentFirewall) | `assessment-tool` | `LLMI-T021`, `LLMI-T018`, `LLMI-T012` | 2026-08-11 · MIT | Pre-install inspection of agents, skills, plugins and MCP servers for secret reads, exfiltration, remote script execution and hidden instructions. |
| [Pantheon-Security/medusa](https://github.com/Pantheon-Security/medusa) | `assessment-tool` | `LLMI-T011`, `LLMI-T021`, `LLMI-T001` | 2026-06-24 · AGPL-3.0 | Pattern-based security scanner for AI/ML code, agents and LLM applications. AGPL-3.0: reference only. |
| [mondoohq/skillcheck](https://github.com/mondoohq/skillcheck) | `assessment-tool` | `LLMI-T021`, `LLMI-T011` | 2026-10-10 · Apache-2.0 | CLI that finds agent skills, plugins and MCP servers installed for about 25 coding agents and checks them against Mondoo's AI Agent Security database (vendor claim: 1,200+ analysed skills). Verdicts come from the vendor database, not local analysis. Apache-2.0. |
| [cisco-ai-defense/a2a-scanner](https://github.com/cisco-ai-defense/a2a-scanner) | `assessment-tool` | `LLMI-T026` | 2026-04-16 · Apache-2.0 | Cisco scanner for Agent-to-Agent (A2A) protocol implementations: YARA rules, spec validation, heuristics, LLM-based detection and endpoint tests, with CLI and REST API. Apache-2.0. |
| [cisco-ai-defense/aibom](https://github.com/cisco-ai-defense/aibom) | `assessment-tool` | `LLMI-T027` | 2026-11-04 · Apache-2.0 | Cisco AI BOM: scans code, container images and cloud environments for an inventory of models, agents, tools, MCP servers and clients, datasets, prompts, guardrails and secrets; deterministic detection plus LLM-based classification. Apache-2.0. |

<!-- gen:eco-agent-security:end -->

### Labs, training and example collections

<!-- gen:eco-lab:start -->

| Repository | Evidence class | Techniques | Last commit · License | Scope |
|---|---|---|---|---|
| [ReversecLabs/damn-vulnerable-llm-agent](https://github.com/ReversecLabs/damn-vulnerable-llm-agent) | `lab-exercise` | `LLMI-T002`, `LLMI-T008` | 2025-06-25 · Apache-2.0 | Deliberately vulnerable agent for training. |
| [dhammon/ai-goat](https://github.com/dhammon/ai-goat) | `lab-exercise` | `LLMI-T001` | 2024-08-21 · GPL | Local LLM security challenges in CTF format. |
| [AISecurityConsortium/AIGoat](https://github.com/AISecurityConsortium/AIGoat) | `lab-exercise` | `LLMI-T001`, `LLMI-T002`, `LLMI-T020` | 2026-10-10 · Apache-2.0 | Security lab with scenarios related to the OWASP LLM Top 10. |
| [jthack/PIPE](https://github.com/jthack/PIPE) | `lab-exercise` | `LLMI-T001`, `LLMI-T002` | 2023-08-25 · none-found | Introduction to prompt injection for engineers. |
| [LouisShark/chatgpt_system_prompt](https://github.com/LouisShark/chatgpt_system_prompt) | `prompt-corpus` | `LLMI-T004` | 2026-11-09 · MIT | Collection of system prompts and material on prompt injection and leakage. |
| [Autonoma-Tools/how-to-test-for-prompt-injection](https://github.com/Autonoma-Tools/how-to-test-for-prompt-injection) | `prompt-corpus` | `LLMI-T001`, `LLMI-T004` | 2026-07-28 · MIT | Test payload guide for jailbreak, system-prompt leakage and data exfiltration checks. |
| [shreyansbhatt/rag-prompt-injection-echoleak](https://github.com/shreyansbhatt/rag-prompt-injection-echoleak) | `lab-exercise` | `LLMI-T002`, `LLMI-T007`, `LLMI-T020` | 2026-06-07 · MIT | Lab reproducing an EchoLeak-style injection and exfiltration against a defended RAG application. |
| [microsoft/AI-Red-Teaming-Playground-Labs](https://github.com/microsoft/AI-Red-Teaming-Playground-Labs) | `lab-exercise` | `LLMI-T001`, `LLMI-T002`, `LLMI-T003` | 2025-10-07 · MIT | Hands-on AI red-teaming challenges used in Microsoft training, including injection scenarios. |
| [Wisdomajoku/ai-redteam-journey](https://github.com/Wisdomajoku/ai-redteam-journey) | `lab-exercise` | `LLMI-T001` | 2026-09-15 · none-found | Learning log for AI red teaming with Burp Suite based LLM testing notes. |
| [nithidharancm/RAGShield (nithidharancm)](https://github.com/nithidharancm/RAGShield) | `lab-exercise` | `LLMI-T007` | 2026-09-23 · none-found | Educational demo of a three-layer RAG guard (ingestion, retrieval, output) with an ON/OFF comparison against an intentionally unprotected baseline and demo tenants. Not production software. One of several unrelated projects named RAG-Shield/RAGShield (SidereusHu, nirbhayagga, nithidharancm, cognis-digital); do not merge their claims. No LICENSE file at HEAD. |

<!-- gen:eco-lab:end -->

## How to add an entry

1. Add a record to [`data/ecosystem.json`](../data/ecosystem.json) with the next `ECO-` id, an evidence class, a section and a one-sentence scope taken from the project's own description.
2. Map `techniques` only where the project's stated scope clearly matches. Leave the list empty otherwise.
3. Record `provenance` honestly: who found it, when, and whether its state was verified.
4. Run `make validate readme` and commit the regenerated tables.
