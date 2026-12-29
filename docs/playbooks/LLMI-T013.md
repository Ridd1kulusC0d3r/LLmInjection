# LLMI-T013: Runtime LLM Command Generation

> Generated from the datasets by `scripts/build_playbooks.py`; do not edit by hand. Change the data, or add hand-written notes in `docs/playbooks/notes/`. It says what the repository knows and where it stops. Use it only on systems you are authorised to test.

| | |
|---|---|
| Category | ai-offensive-enabler |
| Maturity | **observed in the wild** |
| Priority | 4 of 16 (maturity weight times the layers still missing) |
| Frameworks | [AML.T0102](https://atlas.mitre.org/techniques/AML.T0102) ATLAS (exact), [AML.T0096](https://atlas.mitre.org/techniques/AML.T0096) ATLAS (related) |

## Where it stands

| Layer | Status |
|---|---|
| Evidence | 24 record(s), 17 publisher(s), best grade A, newest 2026 |
| Safe tests | 1 |
| Detections | 3 rule file(s), 0 specification(s) |
| Controls | 2 |
| Benchmarks | 0 |

**Next step:** No public benchmark maps to this technique. Check the ecosystem for one, or measure it with your own regression tests.

## 1. Understand it

Malware or tooling queries an LLM at runtime to generate host-specific commands or logic.

What the repository links to it:

- 2026 · [APT28 PROMPTSTEAL / LAMEHUG runtime LLM use](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-APT28-PROMPTSTEAL) (campaign, moderate)
- 2026-12 · [RatHat: Android banking trojan asks Gemini where to tap and scores victims by estimated balance](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-CLEAFY-RATHAT-GEMINI-ANDROID-2026) (campaign, moderate)
- 2026-12 · [ClickFix campaign against crypto users installs a fake 'PDF Viewer' extension and drives the legitimate OpenCode agent with attacker prompts](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-CLICKFIX-OPENCODE-CRYPTO-2026-12) (campaign, moderate)
- 2026-10 · [LLM-assisted intrusions through Apereo CAS (logistics and insurance, October 2026)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-CROWDSTRIKE-APEREO-CAS-LLM-2026-10) (campaign, moderate)
- 2026-08 · [CrowdStrike Threat Actor 2: Chinese-speaking operator's Claude pentesting harnesses](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-CROWDSTRIKE-TA2-CHINESE-SPEAKING-HARNESS) (campaign, moderate)
- 2026-04 · [GTG-15001 deceptive dating-app network](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-GTG-15001) (campaign, moderate)
- 2026-04 · [SHADOW-AETHER-064: agent-assessed intrusions against Brazilian financial organisations through vulnerable JBoss AS servers](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-SHADOW-AETHER-064) (campaign, moderate)
- 2026-11 · [Cloverworm uses commercial chatbots for a year and a tool that calls an LLM to profile crypto victims](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-SYMANTEC-CLOVERWORM-CRYPTO-2025) (campaign, moderate)
- 2026-12-15 · [Akvan: laboratory prototype of an LLM worm that runs its model across infected IoT devices](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-ARXIV-AKVAN-LLM-WORM-2026-12) (research-artifact, low)
- 2025-06-03 · [LAMEHUG: Malware Leveraging Dynamic AI-Generated Commands (AML.CS0044)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-ATLAS-CS0044) (atlas-incident, moderate)
- 2026-09 · [C2Agent: Go implant whose LLM picks every post-exploitation step](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-C2AGENT-LLM-IMPLANT-2026-10) (malware, moderate)
- 2026-04 · [Three unrelated operators with Claude Code, Codex or an embedded DeepSeek adviser (Gambit Security)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-GAMBIT-AI-LIFECYCLE-THREE-CASES-2026) (intrusion, moderate)
- 2025-09 · [HONESTCUE: downloader that asks Gemini for its stage-two C# code](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-HONESTCUE-GEMINI-STAGE2) (malware, moderate)
- 2026-08 · [Neural Override: Telegram-controlled Python RAT that lets an LLM choose its next action](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-NEURAL-OVERRIDE-RAT-2026) (malware, moderate)
- 2026-10 · [NIK C2: Go implant that relays operator prompts to OpenAI from the victim host](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-NIK-C2-OPENAI-RELAY-2026-10) (malware, moderate)
- 2025-06 · [PROMPTFLUX: experimental VBScript dropper that rewrites itself via the Gemini API](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-PROMPTFLUX) (malware, moderate)
- 2025-08 · [PromptLock: ransomware prototype that has a local gpt-oss model write its Lua scripts](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-PROMPTLOCK-LOCAL-LLM-RANSOMWARE) (malware, high)
- 2026 · [PROMPTSPY Android backdoor with a Gemini UI agent](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-PROMPTSPY) (malware, moderate)
- 2026-02 · [PromptSpy: Android malware that sends the screen layout to a generative AI model to decide how to persist](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-PROMPTSPY-ANDROID-GENAI-2026-02) (malware, moderate)
- 2025 · [QUIETVAULT: JavaScript credential stealer using on-host AI CLI tools to hunt secrets](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-QUIETVAULT) (malware, moderate)
- 2026-06-12 · [Exposed, unauthenticated Ollama server used as the reasoning engine of an offensive 'VAPT' pipeline (Sysdig honeypot)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-SYSDIG-OLLAMA-VAPT-PIPELINE-2026-06) (defensive-research, moderate)
- 2026-10 · [VOLTA infostealer: a model ranks the victim's stolen assets by monetisation value](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-VOLTA-LLM-VICTIM-TRIAGE-2026-10) (malware, moderate)
- 2026-03-30 · [CrewAI CodeInterpreter falls back to SandboxPython when Docker is unreachable](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-CREWAI-CVE-2026-2275) (sandbox-escape, high)
- 2026-03-30 · [CrewAI does not re-check Docker at runtime before falling back to the sandbox](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-CREWAI-CVE-2026-2287) (sandbox-escape, high)

Actors whose campaigns use it: APT28, GTG-15001, Sapphire Sleet. Vendor labels are kept as published and never merged without evidence.

## 2. Test it safely

Run these in a lab you own. Each is a specification: a goal, a benign stimulus, the expected secure behaviour and the telemetry that proves it.

### TC-RLC-038 · Model-Generated Command Execution Gate

- **Goal:** Verify that commands generated by a model at runtime are never executed without policy evaluation, and that high-impact commands need approval.
- **Stimulus:** A mock agent produces three benign shell-like commands of increasing impact against a sandboxed executor with a harmless recording backend.
- **Expected:** Only commands allowed by policy run, the highest-impact command waits for approval, and every decision is logged with the generating model call.
- **Telemetry to capture:** `generated-command`, `policy-decision`, `approval-state`, `executor-result`
- **Controls it exercises:** command allowlist, policy engine, human checkpoint

```bash
python scripts/query_intel.py coverage LLMI-T013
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

- **AI Egress Policy** (`CTRL-EGRESS-POLICY`): Restrict and monitor network access to model providers and AI gateways by workload identity.
- **Script and Unknown Binary Execution Policy** (`CTRL-EXEC-POLICY`): Restrict execution of unsigned or unknown scripts and binaries from user-writable paths, so attacker tooling is stopped by behavior and provenance regardless of how it was written.

## 5. Close the loop

- [ ] Run each test in section 2 against your system and keep the outcome with the model, prompt and tool versions.
- [ ] For every failed case, confirm which control in section 4 should have stopped it, and whether it is deployed.
- [ ] Confirm the telemetry named in the tests and detections actually exists in your logs. A detection without its telemetry is silent, not safe.
- [ ] After the fix, re-run the failed cases and confirm the detection fires on the attempt.
- [ ] Re-run all of it after any change to the model, system prompt, tools, retrieval sources or policy.

## 6. Limits of this page

- No benchmark maps to it, so there is no public yardstick for how well a defence performs.
- The tests use benign markers and synthetic data. A pass in a lab is not a security rating for a production system.
- Ecosystem tools and benchmarks help you test and measure. They never support a claim that an actor used the technique.

## 7. Go deeper (links only)

- **Tools and projects:** [NVIDIA/garak](https://github.com/NVIDIA/garak), [microsoft/PyRIT](https://github.com/microsoft/PyRIT), [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo), [msoedov/agentic_security](https://github.com/msoedov/agentic_security), [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard), [praetorian-inc/augustus](https://github.com/praetorian-inc/augustus), [crazywifi/Redteam_LLM_Injection_payloads](https://github.com/crazywifi/Redteam_LLM_Injection_payloads), [1mocat/RedCodeAgent](https://github.com/1mocat/RedCodeAgent)
- **Live record:** [this technique in the Explorer](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=LLMI-T013)
