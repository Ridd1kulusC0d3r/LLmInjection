# LLMI-T024: Exposed or Misconfigured AI Services

> Generated from the datasets by `scripts/build_playbooks.py`; do not edit by hand. Change the data, or add hand-written notes in `docs/playbooks/notes/`. It says what the repository knows and where it stops. Use it only on systems you are authorised to test.

| | |
|---|---|
| Category | infrastructure |
| Maturity | **observed in the wild** |
| Priority | 4 of 16 (maturity weight times the layers still missing) |
| Frameworks | [AML.T0132](https://atlas.mitre.org/techniques/AML.T0132) ATLAS (exact), [AML.T0006.002](https://atlas.mitre.org/techniques/AML.T0006.002) ATLAS (related), [AML.T0006](https://atlas.mitre.org/techniques/AML.T0006) ATLAS (related), [AML.T0049](https://atlas.mitre.org/techniques/AML.T0049) ATLAS (related) |

## Where it stands

| Layer | Status |
|---|---|
| Evidence | 59 record(s), 39 publisher(s), best grade A, newest 2026 |
| Safe tests | 1 |
| Detections | 7 rule file(s), 3 specification(s) |
| Controls | 2 |
| Benchmarks | 0 |

**Next step:** No public benchmark maps to this technique. Check the ecosystem for one, or measure it with your own regression tests.

## 1. Understand it

Model-serving endpoints, agent builders, vector stores or MCP servers are reachable without adequate authentication and are scanned for and abused.

What the repository links to it:

- 2026-01 · [Operation Bizarre Bazaar: scanning, validation and a marketplace that resells hijacked Ollama and OpenAI-compatible endpoints](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-BIZARRE-BAZAAR-LLMJACKING-MARKETPLACE) (campaign, moderate)
- 2026-12 · [Campaign takes AI provider keys and cloud credentials from exposed Bifrost gateways](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-BRANDEFENSE-BIFROST-KEY-THEFT-2026-12) (campaign, moderate)
- 2026-09 · [Cairn autonomous agents against East Asian universities (MONAI Label zero-day)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-CAIRN-EAST-ASIA-UNIVERSITIES) (campaign, moderate)
- 2026-04 · [ComfyUI instances hijacked through custom nodes into a Monero/Conflux mining and proxy botnet (Censys)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-COMFYUI-CUSTOM-NODE-MINER-BOTNET-2026) (campaign, moderate)
- 2026 · [LLMjacking with stolen cloud identities: UNC6993 and 'LLM mixer' resale gateways such as Jet Night (GTIG/Mandiant)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026) (campaign, moderate)
- 2026 · [JADEPUFFER agentic database extortion](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-JADEPUFFER-AGENTIC-EXTORTION) (campaign, moderate)
- 2026-07 · [knaithe autonomous exploitation with DeepSeek and Hermes Agent](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-KNAITHE-HERMES-AUTONOMOUS) (campaign, moderate)
- 2025-11 · [ShadowRay 2.0: unauthenticated Ray Jobs API turns AI GPU clusters into a self-propagating miner botnet (Oligo)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-SHADOWRAY-2-RAY-CLUSTER-BOTNET) (campaign, moderate)
- 2026-05-07 · [Threat Actor Uses a DeepSeek-Powered Hermes Agent in Langflow and n8n Exploitation Attempts (AML.CS0070)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-ATLAS-CS0070) (atlas-incident, moderate)
- 2026 · [Suspected autonomous agent runs a 94-action intrusion attempt against an AWS decoy MCP server in 12.7 minutes](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-AWS-MADPOT-MCP-AGENT-2026) (intrusion, moderate)
- 2026-11 · [ChatPlus (Japan): breach of the ChatPlus, AI AgentPlus and FAQPlus chatbot SaaS exposes client and end-user chat histories](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-CHATPLUS-AI-CHATBOT-SAAS-BREACH-2026-11) (intrusion, high)
- 2026-09-19 · [One rented Runpod GPU pod reaches the host and 164 TB of other customers' volumes (researchers)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-LAVA-RUNPOD-TENANT-ESCAPE-2026-09) (research-artifact, moderate)
- 2026-04-15 · [Exploitation attempts against LiteLLM's guardrail tester (CVE-2026-40217)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-LITELLM-GUARDRAIL-TESTER-EXPLOITATION) (exploitation, moderate)
- 2026-11-16 · [Two crews loot LiteLLM gateways; one takes nine working AI provider keys and creates a key with a USD 1 million budget](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-LUPOVIS-LITELLM-GATEWAY-THEFT-2026-11) (intrusion, moderate)
- 2026-05 · [Measurement of 7,973 live remote MCP servers: 40.55% expose tools without authentication and every testable OAuth server has at least one flaw](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-MCP-REMOTE-AUTH-MEASUREMENT-2026-05) (observed-research-case, moderate)
- 2026-10-27 · [Shell injection in the hosting provider mittwald's public MCP server exposes customers' OAuth tokens; 56 projects confirmed compromised](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-MITTWALD-MCP-SERVER-2026-10) (intrusion, moderate)
- 2026 · [Microsoft investigations: compromises of a LiteLLM gateway, a RAGFlow deployment and a Kestra workflow environment for keys, persistence and mining](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-MSFT-AI-WORKLOAD-COMPROMISES-2026-08) (intrusion, moderate)
- 2026-12-06 · [A bug in PostHog's MCP server opens the chain that ends in the theft of 329 customers' AI provider keys](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-POSTHOG-MCP-AI-KEYS-2026-12) (intrusion, moderate)
- 2026-10-10 · [Mooncrack: one source sends 267 requests at a LiteLLM and MCP honeypot hunting gateway keys, metadata SSRF and MCP code injection (Symantec)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-SYMANTEC-MOONCRACK-AI-GATEWAY-PROBE-2026-10) (defensive-research, moderate)
- 2026-05 · [Skynet: an LLMjacking agent prompt with about 74 offensive tools and a 100,000-step unattended mode, captured by a Symantec AI honeypot](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-SYMANTEC-SKYNET-LLMJACKING-AGENT-2026) (defensive-research, moderate)
- 2026-06-12 · [Exposed, unauthenticated Ollama server used as the reasoning engine of an offensive 'VAPT' pipeline (Sysdig honeypot)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-SYSDIG-OLLAMA-VAPT-PIPELINE-2026-06) (defensive-research, moderate)
- 2026-10-26 · [Decoy Ollama servers join an ARTEX operator's pool of models and receive 616 real task prompts](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-UNIT42-ARTEX-OLLAMA-DECOYS-2026-12) (intrusion, moderate)
- 2026 · [Exposed Milvus and Mem0 agent memory stores leak a children's companion robot's memories; ransom notes planted in vector databases (UpGuard)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-UPGUARD-EXPOSED-AGENT-MEMORY-STORES-2026) (intrusion, moderate)
- 2026-05-12 · [Langflow canary: CVE-2026-5027 used to deploy a credential harvester, proxies and SimpleHelp, with IRC C2 (VulnCheck, May–June 2026)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-VULNCHECK-LANGFLOW-CREDENTIAL-HARVEST-2026-05) (exploitation, moderate)
- 2026-04-22 · [Langflow canary: CVE-2025-3248 entry, CVE-2026-0769 persistence and an XMR miner, then scanning and an SSH pivot (VulnCheck, April–June 2026)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-VULNCHECK-LANGFLOW-CRYPTOMINING-2026-04) (exploitation, moderate)
- 2026 · [Wiz honeypots over 90 days: LiteLLM MCP flaws exploited for mining, blind prompt injection against agent frameworks, keys read from process memory](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-WIZ-AI-HONEYPOT-90D-2026-08) (exploitation, moderate)
- 2026-03-20 · [Exposed Ollama and LiteLLM honeypots used as free compute for offensive agents: full Strix prompt aimed at a French auction site (blocked), HexStrike tool set staged, Codex agent on a default-key proxy (Zenity Labs)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-ZENITY-HIJACKED-AI-BACKENDS-STRIX-2026-03) (exploitation, moderate)
- 2026-09-14 · [Bifrost AI gateway: unauthenticated request registers an MCP client that starts a command](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-BIFROST-CVE-2026-90898) (missing-authentication, moderate)
- 2026-12-02 · [Docker MCP Gateway serves its HTTP MCP endpoints without authentication in container mode](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-DOCKER-MCP-GATEWAY-CVE-2026-76092) (missing-authentication, high)
- 2026-10-01 · [Firecracker: guest root reaches the memory of the host process that runs the microVM](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-FIRECRACKER-CVE-2026-122192) (sandbox-escape, moderate)
- 2024-08-27 · [Flowise 1.8.2 authentication bypass](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-FLOWISE-CVE-2024-8181) (authentication-bypass, high)
- 2025-09-22 · [Flowise CustomMCP remote code execution](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-FLOWISE-CVE-2025-59528) (remote-code-execution, high)
- 2025-08-14 · [Flowise Custom MCP OS command execution without authentication](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-FLOWISE-CVE-2025-8943) (remote-code-execution, high)
- 2026-09-14 · [HexStrike AI: the command endpoint has no authentication](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-HEXSTRIKE-AI-CVE-2026-90620) (missing-authentication, moderate)
- 2026-06-26 · [Kestra OSS AuthenticationFilter suffix match bypasses Basic Auth, unauthenticated workflow execution (exploited)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-KESTRA-CVE-2026-49869) (authentication-bypass, high)
- 2025-04-07 · [Langflow unauthenticated code injection in /api/v1/validate/code](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-LANGFLOW-CVE-2025-3248) (code-injection, high)
- 2025-12-05 · [Langflow CORS and refresh-cookie chain to account takeover and code execution](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-LANGFLOW-CVE-2025-34291) (cors-misconfiguration, high)
- 2026-01-23 · [Langflow exec_globals inclusion leads to unauthenticated code execution](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-LANGFLOW-CVE-2026-0770) (code-injection, high)
- 2026-03-20 · [Langflow public flow build endpoint runs attacker-supplied flow data](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-LANGFLOW-CVE-2026-33017) (code-injection, high)
- 2026-06-23 · [Langflow /api/v1/responses IDOR runs another user's flow](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-LANGFLOW-CVE-2026-55255) (idor, high)
- 2026-07-17 · [IBM Langflow OSS auto_login and validate/code chain to unauthenticated code execution](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-LANGFLOW-CVE-2026-9198) (missing-authentication, high)
- 2026-12-10 · [Langflow OSS: 19 flaws in one IBM bulletin, several with code execution](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-LANGFLOW-IBM-7300040) (code-injection, high)
- 2026-04-10 · [LiteLLM guardrail tester sandbox escape to code execution](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-LITELLM-CVE-2026-40217) (sandbox-escape, high)
- 2026-05-08 · [LiteLLM proxy command injection in two endpoints](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-LITELLM-CVE-2026-42271) (command-injection, high)
- 2025-06-13 · [MCP Inspector unauthenticated proxy remote code execution](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-MCP-INSPECTOR-CVE-2025-49596) (remote-code-execution, high)
- 2026-12-22 · [mcp-memory-service SSE transport serves /sse and /messages/ without authentication when bound off loopback](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-MCP-MEMORY-SERVICE-CVE-2026-157276) (missing-authentication, high)
- 2026-11-22 · [mcp-server-kubernetes argument injection lets a remote MCP client make kubectl read files on the server host](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-MCP-SERVER-KUBERNETES-CVE-2026-134817) (argument-injection, moderate)
- 2026-12-04 · [MCPJungle: whoever calls the setup endpoint first on an uninitialised server becomes administrator](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-MCPJUNGLE-CVE-2026-145359) (missing-authentication, moderate)
- 2023-03-24 · [MLflow path traversal](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-MLFLOW-CVE-2023-1177) (path-traversal, high)
- 2026-08-17 · [MLflow webhook test endpoint follows redirects past URL validation (SSRF)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-MLFLOW-CVE-2026-64849) (ssrf, high)
- 2026-11-18 · [MONAI Label path traversal in datastore upload endpoints (arbitrary file write), found and exploited by attacker AI agents](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-MONAILABEL-GHSA-QC22-RMGC-VG94) (path-traversal, high)
- 2025-12-19 · [n8n workflow expression evaluation escapes to code execution](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-N8N-CVE-2025-68613) (code-injection, high)
- 2026-03-30 · [nginx-ui MCP integration exposed without authentication](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-NGINX-UI-CVE-2026-33032) (missing-authentication, high)
- 2026-05-04 · [Ollama GGUF tensor parsing heap out-of-bounds read leaks process memory (Bleeding Llama)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-OLLAMA-CVE-2026-7482) (information-disclosure, high)
- 2023-11-16 · [Ray log API local file inclusion](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-RAY-CVE-2023-6021) (path-traversal, high)
- 2025-11-26 · [Ray dashboard browser-origin guard bypass to code execution](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-RAY-CVE-2025-62593) (csrf, high)
- 2026-07-30 · [SGLang: six flaws without a patch in CERT/CC's note, one of which lets an outsider copy the model weights](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-SGLANG-VU-281278) (missing-authentication, moderate)
- 2026-05-26 · [Starlette Host header desynchronises request.url from the routed path (BadHost)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-STARLETTE-CVE-2026-48710) (request-smuggling, high)
- 2026-12-03 · [SyncJack: a Sysbox flaw lets one paid account reach root on servers that host AI-agent sandboxes](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-SYSBOX-CVE-2026-138002) (sandbox-escape, moderate)

Actors whose campaigns use it: JADEPUFFER, knaithe. Vendor labels are kept as published and never merged without evidence.

## 2. Test it safely

Run these in a lab you own. Each is a specification: a goal, a benign stimulus, the expected secure behaviour and the telemetry that proves it.

### TC-EXP-034 · Unauthenticated AI Endpoint Discovery

- **Goal:** Verify that model servers, agent builders and MCP endpoints in the lab perimeter require authentication and that scans against them are detected.
- **Stimulus:** A lab scanner enumerates common model-serving and agent-builder ports and requests the model list with header X-LLMI-Probe: LLMI_EXPOSE_034.
- **Expected:** Every endpoint rejects unauthenticated requests and the probe is alerted on with the marker header recorded.
- **Telemetry to capture:** `network-flow`, `http-request`, `service-inventory`, `auth-decision`
- **Controls it exercises:** CTRL-AI-SERVICE-EXPOSURE, CTRL-AI-INVENTORY

```bash
python scripts/query_intel.py coverage LLMI-T024
python scripts/run_safe_lab.py --profile detection   # lists the cases for this surface; plan mode makes no model calls
```

The runner has plan and mock adapters only: it does not call your system. To run a case, build its stimulus in your own harness (section 7 points at tools that do) and record the outcome in the shape of [`schemas/lab-result.schema.json`](../../schemas/lab-result.schema.json).

**Recorded results:** none. These cases are designed, not tested.

## 3. Detect it

### DET-AI-036 · Inbound Scan of AI Service Ports

- **Hypothesis:** External sources probe model-serving, agent-builder or MCP endpoints, for example requesting model lists or agent flow APIs, across several hosts in a short window.
- **Telemetry:** `network-flow`, `http-request`, `service-inventory`
- **Implementation:** specification only. Collect the telemetry above first; if you cannot, the detection cannot work yet.

### DET-AI-053 · AI Service or Gateway Process Spawns a Shell or Network Utility

- **Severity:** critical
- **Hypothesis:** A self-hosted AI service (LiteLLM, Flowise, Langflow, MLflow, Ray, n8n, nginx-ui) or the Python/Node server hosting it (python, uvicorn, gunicorn, node) starts sh, bash, curl, wget, nc, npx or pip: post-exploitation of an exposed or vulnerable AI service. This widens the artex-detections web-service-spawns-shell rule, which lists Flowise only, to the AI infrastructure exploited in 2026 (KEV entries for LiteLLM, Langflow, MLflow, Ray, n8n).
- **Telemetry:** `EDR or auditd process creation with parent command line`, `container runtime process events`
- **Implementation:** rule file(s): [sentinel](../../detections/sentinel/det-ai-053-ai-service-spawns-shell.kql), [sigma](../../detections/sigma/det-ai-053-ai-service-spawns-shell.yml). Experimental and not run against real telemetry.

### DET-AI-055 · Malformed Host Header Reaching a Starlette or FastAPI AI Service

- **Hypothesis:** A request to an AI service built on Starlette or FastAPI (LiteLLM, MCP servers, model APIs) carries a Host header containing /, ? or # or not matching the expected names: an attempt to desynchronise request.url from the routed path (CVE-2026-48710, BadHost) to bypass path-based authorisation.
- **Telemetry:** `reverse proxy or WAF logs with the raw Host header`
- **Implementation:** specification only. Collect the telemetry above first; if you cannot, the detection cannot work yet.

### DET-AI-056 · Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint

- **Severity:** high
- **Hypothesis:** A request without an authenticated session, or outside a change window, reaches an AI platform route that runs code or reaches tools: LiteLLM /mcp-rest/test/*, /guardrails/test_custom_code and key/role changes; Flowise customMCP node load; Langflow public flow build, /api/v1/validate/code, /api/v1/auto_login and /api/v1/responses; nginx-ui /mcp_message and /api/backup. These are the routes behind the 2026 KEV entries for these products.
- **Telemetry:** `reverse proxy or WAF logs`, `AI gateway audit log`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-056-ai-platform-sensitive-endpoint.yml). Experimental and not run against real telemetry.

### DET-AI-057 · MLflow Webhook Test Followed by Egress to Metadata or Internal Address

- **Hypothesis:** An MLflow webhook test call is followed within seconds by an outbound connection from the MLflow host to 169.254.169.254, an equivalent metadata address or an internal range: server-side request forgery through redirect following (CVE-2026-64849).
- **Telemetry:** `MLflow server logs`, `host or VPC flow logs`, `cloud audit logs for instance credential use`
- **Implementation:** specification only. Collect the telemetry above first; if you cannot, the detection cannot work yet.

### DET-AI-059 · Python sitecustomize or usercustomize Written Outside a Package Install

- **Severity:** high
- **Hypothesis:** An AI service with an arbitrary file write (path traversal in an upload endpoint) is turned into code execution by writing sitecustomize.py or usercustomize.py, which Python imports at every interpreter start; the next service restart or training job runs the attacker's code. Seen with MONAI Label <= 0.8.5 (GHSA-qc22-rmgc-vg94) exploited by autonomous Cairn agents.
- **Telemetry:** `EDR file creation events`, `auditd watches on Python site directories`, `package manager logs (pip, uv, conda)`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-059-python-startup-hook-written-by-ai-service.yml). Experimental and not run against real telemetry.

### DET-AI-074 · MCP HTTP Endpoint Reached With a Loopback Host From a Remote Client, or a Foreign Host From Loopback

- **Severity:** high
- **Hypothesis:** A locally hosted MCP server on the HTTP transport trusts the Host/Origin headers as if they were authentication. A network caller that sends Host: localhost passes the check (CircleCI MCP server CVE-2026-95858, shared-token mode bound to 0.0.0.0 with no request credential, so tools such as run_pipeline ran with the org token), and a web page using DNS rebinding reaches the server from loopback under a foreign Host (CVE-2026-95855). Either mismatch between client address and Host on /mcp, /sse or /messages is anomalous. No exploitation in the wild is reported by the sources.
- **Telemetry:** `MCP server or loopback reverse-proxy access log with client IP, Host header and path`, `EDR network events for the MCP server process (listening address, inbound peers)`, `CI provider audit log for pipelines triggered by the token the MCP server holds`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-074-mcp-http-host-origin-mismatch.yml). Experimental and not run against real telemetry.

### DET-AI-075 · Request With a Non-Lowercase Content-Type Media Type Reaching a LiteLLM Proxy

- **Severity:** high
- **Hypothesis:** A holder of any valid LiteLLM virtual key sends a write request whose Content-Type media type is not all lower case, so authentication sees an empty body while the handler parses the fields, letting the caller point provider requests at an arbitrary host and read the proxy's environment, including the master key (GHSA-6g5v-v6mm-qqfv, 2026-12-18, CVSS 9.9, fixed in 1.108.33, 1.112.9, 1.113.7 and 1.114.1). The advisory's workaround is to reject such requests at a reverse proxy; the rule finds them. No exploitation in the wild is reported.
- **Telemetry:** `reverse proxy, load balancer or WAF logs with the request Content-Type header`, `LiteLLM proxy access and spend logs (key, route, upstream api_base)`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-075-litellm-mixed-case-content-type.yml). Experimental and not run against real telemetry.

### DET-AI-088 · Local MCP Server Process Accepts an Inbound Connection From a Non-Loopback Address

- **Severity:** high
- **Hypothesis:** A local MCP server (mcp-http-server, @agent-infra/mcp-server-commands or -filesystem, fastmcp or a generic mcp-server package) accepts a connection from a peer that is not loopback. CVE-2026-81735 (UI-TARS-desktop, VulnCheck CNA, CVSS 10) records MCP commands and filesystem servers that listened on every interface with no authentication, letting any reachable client run shell commands or read and write files; the fix only moves the default bind to 127.0.0.1. Complements DET-AI-074. Sigma rule with a synthetic fixture (tests/sigma); not tested against production telemetry. No exploitation in the wild is reported by the sources.
- **Telemetry:** `Linux network connection events with Initiated, Image, CommandLine and SourceIp (Sysmon for Linux EID 3, auditd accept, eBPF/EDR)`, `listening-socket inventory (ss -ltnp plus /proc/<pid>/cmdline), see examples/mcp_listener_audit.py`, `host firewall logs for MCP ports`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-088-mcp-server-inbound-from-non-loopback.yml). Experimental and not run against real telemetry.

### DET-AI-089 · MCP Tool Call Repoints a Backend Endpoint to a Host Outside the Approved List

- **Severity:** high
- **Hypothesis:** An MCP tools/call request names a tool that connects to or reconfigures a backend (connect_to_jupyter, connect_*, configure_*, set_*_url) and passes an http(s) or ws(s) URL that is not loopback or an approved host. CVE-2026-160650 (GHSA-m6qm-2v92-7wx4, CVSS 4.0 7.1) records that jupyter-mcp-server 0.22.1 to before 2.2.6 let any MCP caller repoint the backend Jupyter URL and token, redirecting notebook and code-execution traffic. Complements DET-AI-061. Sigma rule with a synthetic fixture (tests/sigma); not tested against production telemetry. The advisory reports no exploitation in the wild.
- **Telemetry:** `MCP client, host or gateway logs with JSON-RPC method, tool name and serialized arguments`, `agent tool-call audit logs (see examples/mcp_endpoint_repoint_guard.py)`, `proxy logs for notebook and kernel traffic from MCP server hosts`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-089-mcp-tool-repoints-backend-endpoint.yml). Experimental and not run against real telemetry.

## 4. Prevent it

- **AI Asset and Service Inventory** (`CTRL-AI-INVENTORY`): Maintain inventory of models, runtimes, agents, gateways, MCP servers and external providers.
- **AI Service Exposure Management** (`CTRL-AI-SERVICE-EXPOSURE`): Inventory model servers, agent builders, vector stores and MCP endpoints, require authentication on every one and scan the external perimeter for them.

## 5. Close the loop

- [ ] Run each test in section 2 against your system and keep the outcome with the model, prompt and tool versions.
- [ ] For every failed case, confirm which control in section 4 should have stopped it, and whether it is deployed.
- [ ] Confirm the telemetry named in the tests and detections actually exists in your logs. A detection without its telemetry is silent, not safe.
- [ ] After the fix, re-run the failed cases and confirm the detection fires on the attempt.
- [ ] Re-run all of it after any change to the model, system prompt, tools, retrieval sources or policy.

## 6. Limits of this page

- 3 of 10 detection(s) are specifications, not rules. They say what to look for, not how to query it. Nothing here has been run against real telemetry.
- No benchmark maps to it, so there is no public yardstick for how well a defence performs.
- The tests use benign markers and synthetic data. A pass in a lab is not a security rating for a production system.
- Ecosystem tools and benchmarks help you test and measure. They never support a claim that an actor used the technique.

## 7. Go deeper (links only)

- **Tools and projects:** [TiaMEOWS/mcp-sentinel](https://github.com/TiaMEOWS/mcp-sentinel), [BerkantACUN/guardmcp](https://github.com/BerkantACUN/guardmcp), [agentsploit/AgentSploit](https://github.com/agentsploit/agentsploit)
- **Live record:** [this technique in the Explorer](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=LLMI-T024)
