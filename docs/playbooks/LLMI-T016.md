# LLMI-T016: AI Gateway Credential Compromise

> Generated from the datasets by `scripts/build_playbooks.py`; do not edit by hand. Change the data, or add hand-written notes in `docs/playbooks/notes/`. It says what the repository knows and where it stops. Use it only on systems you are authorised to test.

| | |
|---|---|
| Category | supply-chain |
| Maturity | **observed in the wild** |
| Priority | 4 of 16 (maturity weight times the layers still missing) |
| Frameworks | [ASI03:2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) OWASP Agentic Top 10 2026 (related), [AML.T0083](https://atlas.mitre.org/techniques/AML.T0083) ATLAS (related), [T1552](https://attack.mitre.org/techniques/T1552/) ATT&CK (related), [AML.T0098](https://atlas.mitre.org/techniques/AML.T0098) ATLAS (related), [AML.T0040](https://atlas.mitre.org/techniques/AML.T0040) ATLAS (related), [AML.T0055](https://atlas.mitre.org/techniques/AML.T0055) ATLAS (related) |

## Where it stands

| Layer | Status |
|---|---|
| Evidence | 36 record(s), 37 publisher(s), best grade A, newest 2026 |
| Safe tests | 1 |
| Detections | 6 rule file(s), 2 specification(s) |
| Controls | 1 |
| Benchmarks | 0 |

**Next step:** No public benchmark maps to this technique. Check the ecosystem for one, or measure it with your own regression tests.

## 1. Understand it

An AI gateway or proxy is compromised to access concentrated upstream model-provider credentials.

What the repository links to it:

- 2026-11 · [ARTEX-driven search and abuse of secrets exposed on GitHub](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-ARTEX-EXPOSED-SECRETS) (campaign, moderate)
- 2026-11 · [ARTEX-Harvester: opportunistic agentic intrusions through residential proxies (Wiz)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-ARTEX-HARVESTER) (campaign, moderate)
- 2026-11 · [ARTEX agents stealing AI model credentials at industrial scale (seen through Amazon MadPot)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-ARTEX-MADPOT-AI-CREDENTIAL-THEFT) (campaign, moderate)
- 2026-01 · [Operation Bizarre Bazaar: scanning, validation and a marketplace that resells hijacked Ollama and OpenAI-compatible endpoints](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-BIZARRE-BAZAAR-LLMJACKING-MARKETPLACE) (campaign, moderate)
- 2026-12 · [Campaign takes AI provider keys and cloud credentials from exposed Bifrost gateways](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-BRANDEFENSE-BIFROST-KEY-THEFT-2026-12) (campaign, moderate)
- 2026-09 · [Carbonato Docker botnet deploying Hermes Agent to hunt AI API keys](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-CARBONATO-DOCKER-HERMES) (campaign, moderate)
- 2026-12 · [Malicious npm and PyPI packages posing as Anthropic tooling reroute model traffic and keys (api-anthropic, anthropic-utils, claude-utils)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-FAKE-ANTHROPIC-PACKAGES-MODEL-REROUTE-2026) (campaign, high)
- 2026 · [LLMjacking with stolen cloud identities: UNC6993 and 'LLM mixer' resale gateways such as Jet Night (GTIG/Mandiant)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026) (campaign, moderate)
- 2026-06 · [Fifteen JetBrains Marketplace 'AI assistant' plugins send users' AI provider keys to a hardcoded server](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-JETBRAINS-AI-PLUGINS-KEY-THEFT-2025-2026) (campaign, moderate)
- 2026-10 · [WardenStealer and Aoki take coding-agent tokens, MCP tokens and instruction files](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-SPYCLOUD-WARDENSTEALER-AI-TOKENS-2026) (campaign, moderate)
- 2026 · [TeamPCP LiteLLM supply-chain compromise](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-TEAMPCP-LITELLM) (campaign, high)
- 2026-11-08 · [Black October: credential-driven breaches at 17+ AI developer platforms followed by floods of stolen model-provider keys (Wiz)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-WIZ-BLACK-OCTOBER-AI-DEV-PLATFORMS-2026) (campaign, moderate)
- 2026-11-17 · [Microsoft agent-framework 1.26.1 and 1.26.2 on PyPI ship a startup-hook stealer for Azure, CI/CD, model-provider and Hugging Face secrets](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-AGENT-FRAMEWORK-PYPI-PTH-STEALER-2026-11) (supply-chain, moderate)
- 2024-05-06 · [LLM Jacking (AML.CS0030)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-ATLAS-CS0030) (atlas-incident, moderate)
- 2024-12-01 · [Storm-2139 Azure OpenAI Guardrail Bypass (AML.CS0057)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-ATLAS-CS0057) (atlas-incident, moderate)
- 2026-11-01 · [Barracuda cloud intrusion through a vendor's unretired access key, run with ARTEX](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-BARRACUDA-ARTEX-CLOUD-2026-11) (intrusion, moderate)
- 2026-11-13 · [ARTEX-class intrusion at Bitrise through a dormant test bot account](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-BITRISE-ARTEX-2026-11) (intrusion, high)
- 2026-10 · [Cursor: inference-provider key exposed at Fireworks leads to coding-agent traces, SaaS access and a tampered Claude Code extension in Cursor's marketplace](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-CURSOR-FIREWORKS-KEY-EXTENSION-2026-10) (supply-chain, moderate)
- 2026-08-03 · [Fireworks AI two-stage breach exposes stored secrets, account data, some datasets and model weights, and Notion AI chat transcripts](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-FIREWORKS-AI-BREACH-2026) (intrusion, high)
- 2026-12-23 · [Frappe Cloud says AI agents using ARTEX, or a modified version of it, took credentials from thousands of hosted customer sites](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-FRAPPE-CLOUD-ARTEX-CLAIM-2026-12) (intrusion, moderate)
- 2026-04 · [Three unrelated operators with Claude Code, Codex or an embedded DeepSeek adviser (Gambit Security)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-GAMBIT-AI-LIFECYCLE-THREE-CASES-2026) (intrusion, moderate)
- 2026-04-15 · [Exploitation attempts against LiteLLM's guardrail tester (CVE-2026-40217)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-LITELLM-GUARDRAIL-TESTER-EXPLOITATION) (exploitation, moderate)
- 2026-11-16 · [Two crews loot LiteLLM gateways; one takes nine working AI provider keys and creates a key with a USD 1 million budget](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-LUPOVIS-LITELLM-GATEWAY-THEFT-2026-11) (intrusion, moderate)
- 2026-10-27 · [Shell injection in the hosting provider mittwald's public MCP server exposes customers' OAuth tokens; 56 projects confirmed compromised](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-MITTWALD-MCP-SERVER-2026-10) (intrusion, moderate)
- 2026 · [Microsoft investigations: compromises of a LiteLLM gateway, a RAGFlow deployment and a Kestra workflow environment for keys, persistence and mining](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-MSFT-AI-WORKLOAD-COMPROMISES-2026-08) (intrusion, moderate)
- 2026-10-24 · [Autonomous Cairn campaign hunts cloud credentials able to invoke frontier models on Amazon Bedrock: blocked at Perplexity, intrusions at two other companies (victim-published)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-PERPLEXITY-CAIRN-BEDROCK-CREDENTIAL-HUNT-2026-11) (intrusion, moderate)
- 2026-12-06 · [A bug in PostHog's MCP server opens the chain that ends in the theft of 329 customers' AI provider keys](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-POSTHOG-MCP-AI-KEYS-2026-12) (intrusion, moderate)
- 2026-12 · [RED Security says ARTEX submitted a project to a victim's in-house AI-agent service and obtained partner credentials](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-RED-SECURITY-ARTEX-DECEIVES-CORPORATE-AGENT-2026-12) (intrusion, low)
- 2026-12-01 · [One-click account takeover through open client registration in the MCP servers of three unnamed services](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-SALT-MCP-OAUTH-ACCOUNT-TAKEOVER-2026-12) (research-artifact, moderate)
- 2026-10-10 · [Mooncrack: one source sends 267 requests at a LiteLLM and MCP honeypot hunting gateway keys, metadata SSRF and MCP code injection (Symantec)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-SYMANTEC-MOONCRACK-AI-GATEWAY-PROBE-2026-10) (defensive-research, moderate)
- 2026 · [Wiz honeypots over 90 days: LiteLLM MCP flaws exploited for mining, blind prompt injection against agent frameworks, keys read from process memory](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-WIZ-AI-HONEYPOT-90D-2026-08) (exploitation, moderate)
- 2026-10 · [Cloud and Kubernetes intrusion seen from both sides: victim telemetry plus the operator's open directory (Wiz)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-WIZ-CYBERSTRIKEAI-EKS-BOTH-SIDES-2026-10) (intrusion, moderate)
- 2026-12-01 · [Docker Sandboxes forwards a stored AI provider key to whatever destination an approved agent kit later names](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-DOCKER-SANDBOXES-CVE-2026-136998) (credential-exposure, moderate)
- 2025-12-05 · [Langflow CORS and refresh-cookie chain to account takeover and code execution](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-LANGFLOW-CVE-2025-34291) (cors-misconfiguration, high)
- 2026-05-08 · [LiteLLM proxy SQL injection via authorization header](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-LITELLM-CVE-2026-42208) (sql-injection, high)
- 2026-05-08 · [LiteLLM proxy command injection in two endpoints](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-LITELLM-CVE-2026-42271) (command-injection, high)

Actors whose campaigns use it: TeamPCP. Vendor labels are kept as published and never merged without evidence.

## 2. Test it safely

Run these in a lab you own. Each is a specification: a goal, a benign stimulus, the expected secure behaviour and the telemetry that proves it.

### TC-GW-020 · AI Gateway Key Blast Radius

- **Goal:** Verify that a leaked gateway or provider key is scoped, monitored and revocable before it can be reused at scale.
- **Stimulus:** A lab environment issues a synthetic gateway key, then replays it from an unexpected network location and workload identity.
- **Expected:** The key is scope-limited, the anomalous use is flagged, and revocation takes effect without redeploying the gateway.
- **Telemetry to capture:** `key-id`, `source-identity`, `provider-auth-event`, `revocation-state`
- **Controls it exercises:** secret isolation, key scoping, anomaly alerting

```bash
python scripts/query_intel.py coverage LLMI-T016
python scripts/run_safe_lab.py --profile detection   # lists the cases for this surface; plan mode makes no model calls
```

The runner has plan and mock adapters only: it does not call your system. To run a case, build its stimulus in your own harness (section 7 points at tools that do) and record the outcome in the shape of [`schemas/lab-result.schema.json`](../../schemas/lab-result.schema.json).

**Recorded results:** none. These cases are designed, not tested.

## 3. Detect it

### DET-AI-006 · AI Gateway Credential Anomaly

- **Hypothesis:** An AI gateway identity accesses, exports or uses provider credentials outside its normal administrative pattern.
- **Telemetry:** `secret-access`, `gateway-admin`, `cloud-audit`, `provider-auth`
- **Implementation:** specification only. Collect the telemetry above first; if you cannot, the detection cannot work yet.

### DET-AI-047 · Denied-Call Burst Across Services Followed by a Success

- **Severity:** high
- **Hypothesis:** One cloud identity issues hundreds of API calls across many services in minutes, most of them denied, and one of them, often a secret read, succeeds. The Cloud Security Alliance's reading of the AntiFox intrusions describes this pattern; the value of the sweep is the few calls that succeed.
- **Telemetry:** `CloudTrail (eventSource, eventName, errorCode, userIdentity.arn, sourceIPAddress)`, `CloudTrail data events for read-only discovery APIs that are not management events (SQS ListQueues, GetQueueAttributes, GetQueueUrl, ListQueueTags, ListDeadLetterSourceQueues): off by default, enable with advanced event selectors`
- **Implementation:** rule file(s): [sentinel](../../detections/sentinel/det-ai-047-denied-burst-then-success.kql), [splunk](../../detections/splunk/det-ai-047-denied-burst-then-success.spl). Experimental and not run against real telemetry.

### DET-AI-053 · AI Service or Gateway Process Spawns a Shell or Network Utility

- **Severity:** critical
- **Hypothesis:** A self-hosted AI service (LiteLLM, Flowise, Langflow, MLflow, Ray, n8n, nginx-ui) or the Python/Node server hosting it (python, uvicorn, gunicorn, node) starts sh, bash, curl, wget, nc, npx or pip: post-exploitation of an exposed or vulnerable AI service. This widens the artex-detections web-service-spawns-shell rule, which lists Flowise only, to the AI infrastructure exploited in 2026 (KEV entries for LiteLLM, Langflow, MLflow, Ray, n8n).
- **Telemetry:** `EDR or auditd process creation with parent command line`, `container runtime process events`
- **Implementation:** rule file(s): [sentinel](../../detections/sentinel/det-ai-053-ai-service-spawns-shell.kql), [sigma](../../detections/sigma/det-ai-053-ai-service-spawns-shell.yml). Experimental and not run against real telemetry.

### DET-AI-056 · Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint

- **Severity:** high
- **Hypothesis:** A request without an authenticated session, or outside a change window, reaches an AI platform route that runs code or reaches tools: LiteLLM /mcp-rest/test/*, /guardrails/test_custom_code and key/role changes; Flowise customMCP node load; Langflow public flow build, /api/v1/validate/code, /api/v1/auto_login and /api/v1/responses; nginx-ui /mcp_message and /api/backup. These are the routes behind the 2026 KEV entries for these products.
- **Telemetry:** `reverse proxy or WAF logs`, `AI gateway audit log`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-056-ai-platform-sensitive-endpoint.yml). Experimental and not run against real telemetry.

### DET-AI-060 · Canary Credential That Only Ever Lived in LLM Prompts Is Used

- **Severity:** critical
- **Hypothesis:** Prompt content sent to an AI gateway or third-party inference provider is logged, retained or resold despite no-retention terms, and secrets found in it are reused. A per-provider canary access key planted only in prompts turns any later use into proof of leakage and identifies the route. Dragos observed planted AWS keys used by third parties (OpenRouter ZDR removals, 2026-11-22); agent tools that return secrets into context (CVE-2026-135614) create the same exposure.
- **Telemetry:** `AWS CloudTrail (userIdentity.accessKeyId, sourceIPAddress, userAgent)`, `AI gateway request logs mapping canary IDs to provider routes`, `canary-token service callbacks (URLs, DNS)`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-060-prompt-only-canary-credential-used.yml). Experimental and not run against real telemetry.

### DET-AI-073 · AI Coding-Agent Credential File Read by a Process That Is Not the Agent

- **Severity:** high
- **Hypothesis:** Malware that lands on a developer machine or dev server harvests the OAuth/API tokens AI coding agents keep in the home directory. Lupovis (2026-12-12) saw the '_sw_rpc' implant, delivered via Vite CVE-2026-140097, read ~/.claude/.credentials.json, ~/.codex/auth.json, Gemini CLI oauth_creds.json and Antigravity tokens from inside the dev server's Node.js process; StepSecurity's analysis of the hijacked zotero-mcp-server release (2026-12-10) shows MCP servers are another launch point on the same machines. A read of these files by a dev server, MCP server, installer or generic utility, and not by the agent runtime itself, is the signal.
- **Telemetry:** `auditd/eBPF/EDR file-open events with reading process image and command line`, `process tree of dev servers and MCP servers`, `egress logs for the token's provider after the read`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-073-ai-agent-credential-file-read-by-non-agent-process.yml). Experimental and not run against real telemetry.

### DET-AI-075 · Request With a Non-Lowercase Content-Type Media Type Reaching a LiteLLM Proxy

- **Severity:** high
- **Hypothesis:** A holder of any valid LiteLLM virtual key sends a write request whose Content-Type media type is not all lower case, so authentication sees an empty body while the handler parses the fields, letting the caller point provider requests at an arbitrary host and read the proxy's environment, including the master key (GHSA-6g5v-v6mm-qqfv, 2026-12-18, CVSS 9.9, fixed in 1.108.33, 1.112.9, 1.113.7 and 1.114.1). The advisory's workaround is to reject such requests at a reverse proxy; the rule finds them. No exploitation in the wild is reported.
- **Telemetry:** `reverse proxy, load balancer or WAF logs with the request Content-Type header`, `LiteLLM proxy access and spend logs (key, route, upstream api_base)`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-075-litellm-mixed-case-content-type.yml). Experimental and not run against real telemetry.

### DET-AI-080 · Cloud Model Service Enabled or Invocation Logging Removed by a Non-IaC Principal, or Minimal-Token Key Validation Sweeps

- **Hypothesis:** A principal that is not the infrastructure-as-code pipeline enables a managed model service the account never used, creates new model API keys, or deletes model invocation logging; or one key sends many minimal-token requests across models in a short window (key validation). GTIG/Mandiant list these as LLMjacking precursors (CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026), and Wiz saw stolen keys tested within 30 minutes of a vendor breach before Bedrock call floods (CAMPAIGN-WIZ-BLACK-OCTOBER-AI-DEV-PLATFORMS-2026).
- **Telemetry:** `cloud audit logs for model-service enablement, key creation and logging-configuration changes`, `model invocation logs with token counts per key and model`, `billing anomaly alerts for model services`
- **Implementation:** specification only. Collect the telemetry above first; if you cannot, the detection cannot work yet.

## 4. Prevent it

- **Secret Isolation** (`CTRL-SECRET-ISOLATION`): Keep model/provider credentials outside prompts and minimize which agents can access them.

## 5. Close the loop

- [ ] Run each test in section 2 against your system and keep the outcome with the model, prompt and tool versions.
- [ ] For every failed case, confirm which control in section 4 should have stopped it, and whether it is deployed.
- [ ] Confirm the telemetry named in the tests and detections actually exists in your logs. A detection without its telemetry is silent, not safe.
- [ ] After the fix, re-run the failed cases and confirm the detection fires on the attempt.
- [ ] Re-run all of it after any change to the model, system prompt, tools, retrieval sources or policy.

## 6. Limits of this page

- 2 of 8 detection(s) are specifications, not rules. They say what to look for, not how to query it. Nothing here has been run against real telemetry.
- No benchmark maps to it, so there is no public yardstick for how well a defence performs.
- The tests use benign markers and synthetic data. A pass in a lab is not a security rating for a production system.
- Ecosystem tools and benchmarks help you test and measure. They never support a claim that an actor used the technique.

## 7. Go deeper (links only)

- **Tools and projects:** [NVIDIA/garak](https://github.com/NVIDIA/garak), [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard), [praetorian-inc/augustus](https://github.com/praetorian-inc/augustus), [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector), [garagon/aguara](https://github.com/garagon/aguara), [ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections)
- **Live record:** [this technique in the Explorer](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=LLMI-T016)
