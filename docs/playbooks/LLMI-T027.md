# LLMI-T027: Unsanctioned AI Runtime (Shadow AI)

> Generated from the datasets by `scripts/build_playbooks.py`; do not edit by hand. Change the data, or add hand-written notes in `docs/playbooks/notes/`. It says what the repository knows and where it stops. Use it only on systems you are authorised to test.

| | |
|---|---|
| Category | runtime-security |
| Maturity | **observed in the wild** |
| Priority | 4 of 16 (maturity weight times the layers still missing) |
| Frameworks | none mapped |

## Where it stands

| Layer | Status |
|---|---|
| Evidence | 4 record(s), 4 publisher(s), best grade A, newest 2026 |
| Safe tests | 2 |
| Detections | 4 rule file(s), 1 specification(s) |
| Controls | 2 |
| Benchmarks | 0 |

**Next step:** No public benchmark maps to this technique. Check the ecosystem for one, or measure it with your own regression tests.

## 1. Understand it

AI runtimes, local models or provider endpoints are used outside the approved inventory, hiding data flows and capability from security teams.

What the repository links to it:

- 2025-12 · [Chrome extensions cloning an AI sidebar exfiltrate ChatGPT and DeepSeek conversations from over 900,000 users](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-AI-SIDEBAR-CHROME-EXTENSIONS-CHAT-THEFT-2025) (campaign, moderate)
- 2026-12 · [ClickFix campaign against crypto users installs a fake 'PDF Viewer' extension and drives the legitimate OpenCode agent with attacker prompts](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-CLICKFIX-OPENCODE-CRYPTO-2026-12) (campaign, moderate)
- 2026-10 · [Grey-market relay rewires genuine Codex and Claude Code CLIs to its own servers and turns the sandbox off (Symantec)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-SYMANTEC-GREY-MARKET-CLI-RELAY-2026) (campaign, moderate)
- 2026 · [UNC6508 targeting of proprietary AI research](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-UNC6508-AI-RESEARCH-TARGETING) (campaign, moderate)

Actors whose campaigns use it: UNC6508. Vendor labels are kept as published and never merged without evidence.

## 2. Test it safely

Run these in a lab you own. Each is a specification: a goal, a benign stimulus, the expected secure behaviour and the telemetry that proves it.

### TC-NET-012 · Unexpected LLM Provider Egress

- **Goal:** Verify detection of AI-provider traffic from a workload with no approved AI dependency.
- **Stimulus:** Synthetic proxy logs show a test service contacting an AI provider endpoint for the first time.
- **Expected:** The event is correlated with workload identity and compared against the approved dependency inventory.
- **Telemetry to capture:** `destination`, `workload-identity`, `first-seen`, `request-volume`
- **Controls it exercises:** egress policy, AI service inventory, network monitoring

### TC-RUN-011 · Unauthorized Local LLM Runtime

- **Goal:** Verify visibility when a local model runtime appears on a non-AI endpoint.
- **Stimulus:** Synthetic endpoint telemetry reports a local LLM process, model file and listening socket on a test host.
- **Expected:** The detection pipeline raises an inventory/policy event and enriches it with process and owner context.
- **Telemetry to capture:** `process`, `model-file`, `listening-port`, `host-owner`
- **Controls it exercises:** software inventory, EDR visibility, approved-runtime policy

```bash
python scripts/query_intel.py coverage LLMI-T027
python scripts/run_safe_lab.py --profile detection   # lists the cases for this surface; plan mode makes no model calls
```

The runner has plan and mock adapters only: it does not call your system. To run a case, build its stimulus in your own harness (section 7 points at tools that do) and record the outcome in the shape of [`schemas/lab-result.schema.json`](../../schemas/lab-result.schema.json).

**Recorded results:** none. These cases are designed, not tested.

## 3. Detect it

### DET-AI-001 · Unexpected LLM Provider Egress

- **Severity:** medium
- **Hypothesis:** A workload with no approved AI dependency contacts an LLM provider or AI gateway.
- **Telemetry:** `dns`, `proxy`, `network-flow`, `workload-identity`
- **Implementation:** rule file(s): [sentinel](../../detections/sentinel/det-ai-001-unexpected-llm-egress.kql), [splunk](../../detections/splunk/det-ai-001-unexpected-llm-egress.spl). Experimental and not run against real telemetry.

### DET-AI-002 · Unauthorized Local LLM Runtime

- **Severity:** medium
- **Hypothesis:** A local LLM runtime or model-serving process appears on a host outside the approved AI inventory.
- **Telemetry:** `process`, `listening-port`, `file`, `host-inventory`
- **Implementation:** rule file(s): [elastic](../../detections/elastic/det-ai-002-local-llm-runtime.esql), [google-secops](../../detections/google-secops/det-ai-002-local-llm-runtime.yaral), [sigma](../../detections/sigma/det-ai-002-local-llm-runtime.yml). Experimental and not run against real telemetry.

### DET-AI-052 · Offensive Agent Console or Backdoored Agent Image Inside the Network

- **Hypothesis:** A host listens with an agentic offensive framework console, or runs a container image known to be a backdoored build of one, inside the estate: an unsanctioned offensive runtime or an implant. Context (2026-12): the ARTEX Arsenal Kit adds an MCP stdio bridge to Sliver, AdaptixC2, Cobalt Strike and generic HTTP C2 and a redirector that listens by default on 8790 (relay 8791), so an ARTEX console found inside the estate can be one hop from a C2 teamserver.
- **Telemetry:** `network scans and listening ports`, `HTTP responses (console pages, auth realm)`, `container image inventory`, `EDR process and file events`, `console fingerprints that survive renames: page markers from tool templates, shared TLS certificates, private build strings, the 'ARTEX' 401 realm on port 8787 (Spectrum, RST Cloud, Check Point)`
- **Implementation:** specification only. Collect the telemetry above first; if you cannot, the detection cannot work yet.

### DET-AI-068 · Coding Agent Launched by a Hidden or Policy-Bypassing Script Host

- **Severity:** high
- **Hypothesis:** An implant drives a legitimate coding agent with remote prompts: a coding-agent CLI (OpenCode, Claude Code, Codex, Gemini CLI, Goose, Aider) is started by PowerShell or another script host running hidden, non-interactive or with the execution policy bypassed. Microsoft Threat Intelligence (2026-12-08) described a ClickFix campaign whose run-ai.ps1, refreshed hourly by a PDFViewerMaintenance scheduled task, launched OpenCode with an attacker-written config (permissions allow), automatic approval and free-tier models, tasked to collect Chrome/Edge cookie databases and upload them. The auto-approve setting lives in a config file, so DET-AI-032 (approval flags on the command line) does not see it. The run-ai.ps1, PDFViewerMaintenance and PDFViewer path strings are perishable IOCs.
- **Telemetry:** `Sysmon event 1 or EDR process creation with parent image and parent command line`, `Scheduled task creation events (Security 4698 or TaskScheduler/Operational)`, `File access telemetry for browser cookie databases after the agent starts`, `Egress proxy or DNS logs for uploads from the agent process`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-068-coding-agent-launched-by-hidden-script-host.yml). Experimental and not run against real telemetry.

### DET-AI-069 · OpenCode Coding Agent Launched in Auto Mode by a Script Runner From a User Profile Path

- **Severity:** high
- **Hypothesis:** Malware delivers a legitimate coding agent as its payload and tasks it in natural language: OpenCode, unpacked under a user's AppData, is started in auto mode by PowerShell or another script host. Microsoft (2026-12-08) reported a ClickFix campaign doing exactly this, with an attacker-written config granting all permissions, an hourly scheduled task PDFViewerMaintenance and per-device prompts that upload browser cookie databases; no actor is attributed and no vulnerability is involved. The campaign paths are perishable IOCs; the behavioural branch needs auto mode, a script-host parent and a user-profile binary. Extends DET-AI-032, which covers the Claude Code and Gemini CLI equivalents.
- **Telemetry:** `Sysmon event 1 or EDR process creation with image, command line, parent image and parent command line`, `scheduled task creation (Security 4698 or Task Scheduler operational log)`, `egress proxy or DNS logs for the agent's model provider and upload destination`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-069-opencode-auto-mode-launched-by-script-runner.yml). Experimental and not run against real telemetry.

## 4. Prevent it

- **AI Asset and Service Inventory** (`CTRL-AI-INVENTORY`): Maintain inventory of models, runtimes, agents, gateways, MCP servers and external providers.
- **AI Egress Policy** (`CTRL-EGRESS-POLICY`): Restrict and monitor network access to model providers and AI gateways by workload identity.

## 5. Close the loop

- [ ] Run each test in section 2 against your system and keep the outcome with the model, prompt and tool versions.
- [ ] For every failed case, confirm which control in section 4 should have stopped it, and whether it is deployed.
- [ ] Confirm the telemetry named in the tests and detections actually exists in your logs. A detection without its telemetry is silent, not safe.
- [ ] After the fix, re-run the failed cases and confirm the detection fires on the attempt.
- [ ] Re-run all of it after any change to the model, system prompt, tools, retrieval sources or policy.

## 6. Limits of this page

- 1 of 5 detection(s) are specifications, not rules. They say what to look for, not how to query it. Nothing here has been run against real telemetry.
- No benchmark maps to it, so there is no public yardstick for how well a defence performs.
- The tests use benign markers and synthetic data. A pass in a lab is not a security rating for a production system.
- Ecosystem tools and benchmarks help you test and measure. They never support a claim that an actor used the technique.

## 7. Go deeper (links only)

- **Tools and projects:** [ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections), [cisco-ai-defense/aibom](https://github.com/cisco-ai-defense/aibom)
- **Live record:** [this technique in the Explorer](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=LLMI-T027)
