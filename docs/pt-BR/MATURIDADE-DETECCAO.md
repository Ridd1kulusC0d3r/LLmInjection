# Maturidade de detecção e cobertura por fonte de log

Gerado por `scripts/detection_maturity.py` a partir de `data/detections.json`, `detections/` e `tests/sigma/`. Não edite à mão: rode `make maturity`.

## Níveis

| Nível | Significado | Prova exigida no repositório | Regras |
| --- | --- | --- | --- |
| N0 | Especificação | hipótese e telemetria em `data/detections.json`, sem severidade (nada foi testado para ser classificado) | 54 |
| N1 | Regra escrita | arquivo em `detections/<formato>/` | 4 |
| N2 | Testada | fixtures positivas e negativas em `tests/sigma/` passando no CI | 36 |
| N3 | Validada em telemetria real | campo `validation` com data, ambiente e resultado | 0 |
| N4 | Em produção | campo `fp_rate` medido (alertas falsos por semana) | 0 |

Total: 94 detecções. Nenhuma está em N3 ou N4: o repositório ainda não registra replay em telemetria real nem taxa de falso positivo. Essa é a principal lacuna de engenharia de detecção, e ela não se resolve escrevendo mais regras.

Replay sintético (`scripts/synthetic_replay.py`, campo `replay_validated`): 28 de 36 regras testadas passam (positivos disparam, negativos de fronteira e atividade benigna da mesma fonte de log ficam quietos). É evidência, não nível: eventos montados a partir das strings da própria regra não substituem telemetria real e não sobem nenhuma detecção a N3. Detalhes em `lab-results/replay/synthetic-rules.json`.

## Cobertura por fonte de log

Quantas detecções dependem de cada fonte, quantas têm regra e quantas têm teste. Uma fonte com muita dependência e nenhuma regra é onde a coleta existe e a detecção não.

| Fonte de log | Detecções que dependem dela | Com regra | Testadas |
| --- | --- | --- | --- |
| Processos (EDR, Sysmon, auditd) | 36 | 26 | 25 |
| Arquivos | 23 | 12 | 11 |
| Rede, DNS e proxy | 35 | 21 | 20 |
| Web, WAF e CDN | 14 | 8 | 8 |
| Nuvem (CloudTrail, Azure Activity, GCP Audit) | 15 | 9 | 7 |
| Identidade (Entra ID, Okta, IdP) | 23 | 11 | 8 |
| Gateway e logs de LLM | 14 | 8 | 8 |
| Agentes e MCP (tool calls) | 46 | 22 | 22 |
| Código, CI e registros de pacote | 19 | 7 | 7 |
| E-mail e colaboração | 6 | 1 | 1 |

## Por regra

| ID | Detecção | Categoria | Severidade | Nível | Formatos | Fixture | Replay sintético | Dono | Versão | Usada por |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DET-AI-001 | Unexpected LLM Provider Egress | network | medium | **N1** | KQL, SPL | não | — | — | — | — |
| DET-AI-002 | Unauthorized Local LLM Runtime | endpoint | medium | **N2** | Sigma, ESQL, YARA-L | sim | passou | LLMInjection | 2026-09-30 | — |
| DET-AI-003 | Agent Privilege Boundary Crossing | agent-runtime | — | **N0** | — | não | — | — | — | DM-CAMP-CINNABAR-STARLING |
| DET-AI-004 | RAG or Memory Integrity Drift | rag-memory | — | **N0** | — | não | — | — | — | — |
| DET-AI-005 | Model Artifact Provenance Drift | supply-chain | — | **N0** | — | não | — | — | — | — |
| DET-AI-006 | AI Gateway Credential Anomaly | identity | — | **N0** | — | não | — | — | — | DM-CAMP-TEAMPCP-LITELLM |
| DET-AI-007 | New or Changed MCP Capability | mcp | — | **N0** | — | não | — | — | — | — |
| DET-AI-008 | Agent Loop or Budget Exhaustion | availability | — | **N0** | — | não | — | — | — | — |
| DET-AI-009 | Automated Dependency Admission Without Review | supply-chain | — | **N0** | — | não | — | — | — | — |
| DET-AI-010 | Sensitive Canary in Model Output | data-protection | — | **N0** | — | não | — | — | — | — |
| DET-AI-011 | Assistant or IDE Config Written by Non-Editor Process | agent-runtime | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-10-07 | — |
| DET-AI-012 | CI Token Read From Runner Process Memory | identity | — | **N0** | — | não | — | — | — | — |
| DET-AI-013 | Systematic Prompt Harvesting Pattern | data-protection | — | **N0** | — | não | — | — | — | — |
| DET-AI-014 | Scanner Verdict Despite Refusal | supply-chain | — | **N0** | — | não | — | — | — | — |
| DET-AI-015 | MCP Tool Description Changed After Approval (Rug Pull) | mcp | — | **N0** | — | não | — | — | — | — |
| DET-AI-016 | Cross-Server Tool Reference in MCP Description (Shadowing) | mcp | — | **N0** | — | não | — | — | — | — |
| DET-AI-017 | Hidden Content in Agent-Facing Metadata | mcp | — | **N0** | — | não | — | — | — | — |
| DET-AI-018 | Repository Assistant Settings Grant Broad Pre-Approval | workspace | — | **N0** | — | não | — | — | — | — |
| DET-AI-019 | Agent Session Executes Repo Helper Script Referenced by Instruction File | workspace | — | **N0** | — | não | — | — | — | — |
| DET-AI-020 | Skill Installs With Remote Fetch-and-Execute or Shipped Bytecode | supply-chain | — | **N0** | — | não | — | — | — | — |
| DET-AI-021 | Skill Declared Capabilities Under-Report Observed Behaviour | supply-chain | — | **N0** | — | não | — | — | — | — |
| DET-AI-022 | Unsafe Deserialization Import in Model Artifact | model | — | **N0** | — | não | — | — | — | — |
| DET-AI-023 | Model Load Followed by Unexpected Child Process or Egress | model | — | **N0** | — | não | — | — | — | — |
| DET-AI-024 | Sensitive File Read Flows Into Outbound Tool Argument | agent | — | **N0** | — | não | — | — | — | — |
| DET-AI-025 | MCP Client Config Server Added With Inline Exec, Privileged Container or Unpinned Package | mcp | — | **N0** | — | não | — | — | — | — |
| DET-AI-026 | Systematic Decision-Boundary Probing via Inference API | inference-api | — | **N0** | — | não | — | — | — | — |
| DET-AI-027 | Assistant Hook Executes Before Workspace Trust | workspace | — | **N0** | — | não | — | — | — | — |
| DET-AI-028 | Model-Provider Base URL Redirected by Repository Config | workspace | — | **N0** | — | não | — | — | — | — |
| DET-AI-029 | Package Install Writes AI Agent Config | supply-chain | critical | **N2** | Sigma | sim | passou | LLMInjection | 2026-10-10 | — |
| DET-AI-030 | Agent-Proposed Package With No Registry Reputation | supply-chain | — | **N0** | — | não | — | — | — | — |
| DET-AI-031 | Cross-Scope Memory Write | rag-memory | — | **N0** | — | não | — | — | — | — |
| DET-AI-032 | Agent Runtime Launched in Unattended Auto-Approve Mode | agent-runtime | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-10-10 | — |
| DET-AI-033 | Agent Widens Own Auto-Approval Policy | agent-runtime | — | **N0** | — | não | — | — | — | — |
| DET-AI-034 | Rendered Model Output References External Image Host | application | — | **N0** | — | não | — | — | — | — |
| DET-AI-035 | Assistant Deep-Link With Persistence Clause | email-web | — | **N0** | — | não | — | — | — | — |
| DET-AI-036 | Inbound Scan of AI Service Ports | network | — | **N0** | — | não | — | — | — | — |
| DET-AI-037 | Agent Forwards Received Instructions to Peer Agents | agent-runtime | — | **N0** | — | não | — | — | — | — |
| DET-AI-038 | Hidden Instruction Text in Image or Audio Input | multimodal | — | **N0** | — | não | — | — | — | — |
| DET-AI-039 | Reasoning or Tool-Loop Cost Spike Per Session | availability | — | **N0** | — | não | — | — | — | — |
| DET-AI-040 | Policy Deviation After Untrusted Content Ingestion | agent-runtime | — | **N0** | — | não | — | — | — | — |
| DET-AI-041 | Repeated Refusal-Bypass Sequence | application | — | **N0** | — | não | — | — | — | — |
| DET-AI-042 | Training Data Provenance Drift | supply-chain | — | **N0** | — | não | — | — | — | — |
| DET-AI-043 | Agent Outbound Communication Anomaly | agent-runtime | — | **N0** | — | não | — | — | — | — |
| DET-AI-044 | Model Output Reaching an Interpreter Unsanitized | application | — | **N0** | — | não | — | — | — | — |
| DET-AI-045 | Rapid Iterative Script Variants on One Host | endpoint | medium | **N1** | KQL, SPL | não | — | — | — | — |
| DET-AI-046 | Sub-Second Permission Probing With Cloud Credentials | cloud-identity | high | **N1** | KQL | não | — | — | — | DM-CAMP-STORM-0940, DM-TOOL-ARTEX, DM-TOOL-CYBERSTRIKEAI, HUNT-003, HUNT-016 |
| DET-AI-047 | Denied-Call Burst Across Services Followed by a Success | cloud-identity | high | **N1** | KQL, SPL | não | — | — | — | DM-CAMP-STORM-0940, DM-TOOL-ARTEX, DM-TOOL-CYBERSTRIKEAI, HUNT-003, HUNT-016, HUNT-017 |
| DET-AI-048 | Agentic Offensive Framework Fingerprints (User Agents, Probe Artifacts, Callback Services) | web-network | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-02 | DM-TOOL-ARTEX, HUNT-006, HUNT-008 |
| DET-AI-049 | Machine-Cadence Identity Attacks (Fixed-Rhythm Spray, User-Agent Family Burst) | cloud-identity | — | **N0** | — | não | — | — | — | DM-CAMP-CINNABAR-STARLING, DM-CAMP-STORM-0940, DM-TOOL-ARTEX, HUNT-002, HUNT-013, HUNT-015 |
| DET-AI-050 | Service Principal Abuse After Agentic Access (Secret Guessing, Self-Granted Roles, Resource Fan-Out) | cloud-identity | — | **N0** | — | não | — | — | — | DM-CAMP-STORM-0940, DM-TOOL-ARTEX, HUNT-002, HUNT-017 |
| DET-AI-051 | Self-Service Sign-Up Abuse Followed by Discovery | cloud-identity | — | **N0** | — | não | — | — | — | DM-CAMP-STORM-0940, HUNT-015, HUNT-016 |
| DET-AI-052 | Offensive Agent Console or Backdoored Agent Image Inside the Network | endpoint | — | **N0** | — | não | — | — | — | DM-TOOL-ARTEX, HUNT-006 |
| DET-AI-053 | AI Service or Gateway Process Spawns a Shell or Network Utility | endpoint | critical | **N2** | Sigma, KQL | sim | passou | LLMInjection | 2026-11-20 | DM-CAMP-CRAFTY-FALCON, DM-CAMP-VAPOR-PANDA, DM-TOOL-ARTEX, DM-TOOL-CAIRN, DM-TOOL-CYBERSTRIKEAI, HUNT-001, HUNT-007, HUNT-009, HUNT-018 |
| DET-AI-054 | Python Startup .pth File Created Outside a Known Package Install | endpoint | critical | **N2** | Sigma | sim | passou | LLMInjection | 2026-11-20 | DM-CAMP-TEAMPCP-LITELLM |
| DET-AI-055 | Malformed Host Header Reaching a Starlette or FastAPI AI Service | network | — | **N0** | — | não | — | — | — | — |
| DET-AI-056 | Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint | network | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-11-20 | DM-TOOL-CAIRN, HUNT-005 |
| DET-AI-057 | MLflow Webhook Test Followed by Egress to Metadata or Internal Address | network | — | **N0** | — | não | — | — | — | — |
| DET-AI-058 | Internal Scanner or Asset Platform Hands Targets to an Agentic Offensive Framework | network | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-11-20 | HUNT-006 |
| DET-AI-059 | Python sitecustomize or usercustomize Written Outside a Package Install | endpoint | high | **N2** | Sigma | sim | falhou | LLMInjection | 2026-12-12 | — |
| DET-AI-060 | Canary Credential That Only Ever Lived in LLM Prompts Is Used | inference-api | critical | **N2** | Sigma | sim | passou | LLMInjection | 2026-11-25 | — |
| DET-AI-062 | PowerShell Reads Raw Bytes From a GGUF Model File | model | high | **N2** | Sigma | sim | falhou | LLMInjection | 2026-11-29 | — |
| DET-AI-061 | MCP Server or Agent Fetch Tool Connects to Cloud Metadata, Link-Local or Site-Local Address | mcp | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-11-30 | — |
| DET-AI-063 | Target Response Solicits AI Agent Identity, Prompt or Config | agent-runtime | high | **N2** | Sigma | sim | falhou | LLMInjection | 2026-12-04 | — |
| DET-AI-064 | AI Agent Sends Its Own Configuration or Host Identity to a Target | agent-runtime | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-05 | — |
| DET-AI-065 | Subdomain Fan-out Followed by .env, Log, Debug and Traversal Probes on Peripheral Portals | network | — | **N0** | — | não | — | — | — | HUNT-008 |
| DET-AI-066 | CyberStrikeAI WebShell Host Artifacts (OSPROBE Fingerprint and SystemUpdate Persistence) | endpoint | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-08 | — |
| DET-AI-067 | Coding Agent Adds a Git Remote or Pushes All Refs to a Non-Approved Host | endpoint | high | **N2** | Sigma | sim | falhou | LLMInjection | 2026-12-12 | — |
| DET-AI-070 | Instruction-Like Text Planted in Identity-Provider Log Fields Read by AI Agents | identity | high | **N2** | Sigma | sim | falhou | LLMInjection | 2026-12-21 | — |
| DET-AI-069 | OpenCode Coding Agent Launched in Auto Mode by a Script Runner From a User Profile Path | endpoint | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-12 | — |
| DET-AI-068 | Coding Agent Launched by a Hidden or Policy-Bypassing Script Host | endpoint | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-11 | — |
| DET-AI-072 | Git Invoked With an Execution-Capable Config Override by an MCP Server or AI Agent | endpoint | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-14 | — |
| DET-AI-073 | AI Coding-Agent Credential File Read by a Process That Is Not the Agent | endpoint | high | **N2** | Sigma | sim | falhou | LLMInjection | 2026-12-15 | — |
| DET-AI-074 | MCP HTTP Endpoint Reached With a Loopback Host From a Remote Client, or a Foreign Host From Loopback | mcp | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-10 | — |
| DET-AI-075 | Request With a Non-Lowercase Content-Type Media Type Reaching a LiteLLM Proxy | network | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-19 | — |
| DET-AI-076 | Installed Agent Skill Content Diverges From Approved Hash | supply-chain | — | **N0** | — | não | — | — | — | — |
| DET-AI-077 | Signed Binary in an Agent Skill or Plugin Directory Side-Loads an Unsigned DLL and Adds an AV Exclusion | endpoint | — | **N0** | — | não | — | — | — | — |
| DET-AI-078 | AI Agent or MCP Client Creates Scan Tasks on a Recon Platform Outside the Approved Scope | application | — | **N0** | — | não | — | — | — | — |
| DET-AI-079 | Coding-Agent Session Started From a Downloads or Temp Folder Rewrites Global Agent Configuration or Spawns an Unsandboxed Child Session | endpoint | — | **N0** | — | não | — | — | — | — |
| DET-AI-080 | Cloud Model Service Enabled or Invocation Logging Removed by a Non-IaC Principal, or Minimal-Token Key Validation Sweeps | cloud-identity | — | **N0** | — | não | — | — | — | — |
| DET-AI-081 | CI Agent Tool Reads Process Environment or Runner Secrets While Handling Untrusted Issue or Pull-Request Content | agent-runtime | — | **N0** | — | não | — | — | — | — |
| DET-AI-082 | MCP Tool Name Outside a Plain Identifier Allowlist (Template or Format Characters) | mcp | medium | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-21 | — |
| DET-AI-083 | Provider-Side Account Cluster Profiling Named Targets and Drafting Pretext Messages in Bulk | inference-api | — | **N0** | — | não | — | — | — | — |
| DET-AI-084 | Provider-Side Iterative Offensive Tool Development Loop (Generate, Report Error, Regenerate) | inference-api | — | **N0** | — | não | — | — | — | — |
| DET-AI-085 | Non-Browser Process Resolves C2 Through a Public Ethereum RPC (EtherHiding) on a Coding-Agent Workstation | supply-chain | medium | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-22 | — |
| DET-AI-086 | Node.js Helper Started From an Agent Skill Folder Launches an Executable Under LocalAppData | endpoint | medium | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-23 | — |
| DET-AI-088 | Local MCP Server Process Accepts an Inbound Connection From a Non-Loopback Address | mcp | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-27 | — |
| DET-AI-087 | Python Model-Loading Process Connects to a Public Request Collector or Wildcard-DNS Metadata Alias | network | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-26 | — |
| DET-AI-089 | MCP Tool Call Repoints a Backend Endpoint to a Host Outside the Approved List | mcp | high | **N2** | Sigma | sim | passou | LLMInjection | 2026-12-28 | — |
| DET-AI-090 | Machine-Speed Path Sweep With Client Errors From One Source | web-network | medium | **N2** | Sigma, KQL, SPL | sim | passou | LLMInjection | 2026-12-31 | — |
| DET-AI-091 | Cloud Workload Identity Token or Role Credential Requested From a Command Line | endpoint | high | **N2** | Sigma, KQL | sim | passou | LLMInjection | 2026-12-31 | — |
| DET-AI-092 | Script Sends a User Password to the Entra ID Token Endpoint (ROPC Grant) | cloud-identity | medium | **N2** | Sigma, KQL | sim | falhou | LLMInjection | 2026-12-31 | — |
| DET-AI-093 | CloudWatch Logs Searched for Secrets, Credentials or Payment Terms | cloud-identity | high | **N2** | Sigma, KQL, SPL | sim | passou | LLMInjection | 2026-12-31 | — |
| DET-AI-094 | One Caller Runs Azure VM Run Command on Several Virtual Machines Within an Hour | cloud-identity | high | **N2** | Sigma, KQL | sim | falhou | LLMInjection | 2026-12-31 | HUNT-018 |
| DET-AI-095 | Explicit-Credential Share Mapping, Remote Copy or WinRM Trust Change Under a Web Server or Cloud Agent | endpoint | high | **N2** | Sigma, KQL | sim | passou | LLMInjection | 2026-12-31 | HUNT-018 |

## Como subir de nível

1. **N0 → N1.** Escreva a regra em Sigma em `detections/sigma/det-ai-NNN-*.yml` (os outros formatos podem vir do pySigma).
2. **N1 → N2.** Crie `tests/sigma/det-ai-NNN-*.json` com pelo menos um evento positivo (o comportamento da hipótese) e um negativo (o falso positivo documentado). `make test` roda `scripts/sigma_eval.py`.
3. **N2 → N3.** Rode a regra contra telemetria real ou contra um replay de laboratório e registre no item de `data/detections.json`: `"validation": {"date": ..., "environment": ..., "result": ...}`.
4. **N3 → N4.** Depois de duas semanas em produção, registre `"fp_rate"` (alertas falsos por semana) e o dono da regra.
