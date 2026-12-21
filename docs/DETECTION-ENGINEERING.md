# Detection Engineering for AI / LLM Systems

The goal is not to detect the word "AI". The goal is to detect **unexpected capability use, trust-boundary crossings and changes in behavior** around AI systems.

## Telemetry map

| Telemetry | What it can reveal |
|---|---|
| Endpoint / EDR | local model runtimes, unexpected agent processes, tool execution, file changes |
| Network / proxy | AI-provider egress, model gateways, unusual destinations, abnormal request patterns |
| Identity / IAM | service-account misuse, token abuse, privilege escalation, unusual tool authorization |
| AI gateway | model/provider, caller, token usage, latency, prompt class metadata, policy decisions |
| Agent runtime | tool calls, capability requests, memory changes, planner/action transitions |
| RAG / vector store | ingestion source, document provenance, index changes, deletion/replacement events |
| CI/CD | package publication, dependency changes, provenance, build-token access, unexpected release path |
| Model registry | model source, digest, signature/provenance, version drift |
| Application | authorization failures, unsafe output handling, policy bypass attempts |
| Cloud | secret access, workload identity, unusual compute/model-serving activity |

## High-value detection hypotheses

### 1. AI egress from the wrong place

**Hypothesis:** a workload with no documented AI dependency begins contacting public model providers or model gateways.

Collect:
- process/workload identity;
- destination/provider;
- request volume;
- first-seen time;
- owning service/team.

Signal quality rises when AI egress appears alongside discovery, credential access, archive creation or unusual scripting.

### 2. Local model runtime where none is expected

**Hypothesis:** local LLM runtimes or model files appear on servers that are not designated AI/ML systems.

Useful evidence:
- newly installed runtime/application;
- new model-weight files;
- new local listening service;
- unexpected GPU/CPU usage;
- process lineage and user identity.

Do not treat the presence of a legitimate runtime alone as malicious. Context determines whether it is expected.

### 3. Agent moves from text to privileged action

**Hypothesis:** an agent requests or executes a tool capability that is inconsistent with the user's intent, the workflow or its normal baseline.

Prioritize transitions such as:
- read-only → write;
- user data → external send;
- low-privilege → privileged API;
- retrieved content → executable action;
- single-agent task → cross-agent delegation.

### 4. RAG or memory integrity change

**Hypothesis:** the knowledge layer receives content from an untrusted or newly introduced source and later drives sensitive actions.

Collect:
- source URI/repository;
- uploader/identity;
- content hash;
- ingestion timestamp;
- retrieval hits;
- downstream tool/action correlation.

### 5. Model or package provenance drift

**Hypothesis:** a model, package, agent extension or gateway release reaches production through an unexpected path.

Watch for:
- unsigned/unverified artifact;
- digest mismatch;
- new publisher identity;
- package version not associated with the project's normal release pipeline;
- dependency added by automation without review;
- CI secrets accessed by security tooling or third-party actions unexpectedly.

### 6. AI gateway credential concentration

AI gateways can hold credentials for many upstream providers. Treat them as high-value identity infrastructure.

Monitor:
- provider key reads;
- configuration exports;
- environment-variable access;
- unexpected admin API calls;
- sudden multi-provider traffic;
- changes to routing or fallback configuration.

## Behavioral chaining

Single events are often weak. Detection improves when chained:

```text
unexpected AI egress
  + host discovery / scripting
  + credential or secret access
  + archive/data staging
  + external transfer
= high-priority investigation
```

Likewise for agentic systems:

```text
untrusted retrieved content
  -> agent interprets instruction
  -> privileged tool request
  -> policy exception
  -> external side effect
= likely trust-boundary failure
```

## Replay: false positives and evasions before production

Fixtures (N2) show a rule matches what it was written for. `scripts/replay_eval.py` runs the rules over a large labelled stream and reports, per rule, which attack variants were caught, which were missed, and which ordinary activity raised alerts.

- **Synthetic** (`--synthetic SEED`): about 20,000 ordinary events (git work by people and by agents, Python environments, PowerShell, web servers spawning shells). It includes the hard negatives each rule documents, plus 16 attack variants, some of them evasions. It is deterministic for a seed. **It does not raise any rule to N3.** The false-positive rates depend on the mix chosen for the corpus. What carries over is which kinds of activity fire and which variants are missed.
- **Real** (`--corpus your-events.jsonl --kind real`): your own EDR, Sysmon or auditd export, one event per line with the Sigma field names. Mark events from a known exercise with `"_label": "malicious"`. Only this replay can back a `validation` entry and so N3.

Synthetic replay of 2026-12-12 (`lab-results/replay/synthetic-2026-12-12.json`, seed 20261212):

| Detection | Variants caught | Missed | Ordinary activity that fires | What to do |
|---|---|---|---|---|
| DET-AI-059 | 4/4 | — | `setup.py install` and coverage helpers writing `sitecustomize`/`usercustomize` | Allowlist build users and image builds. The replay showed `.pth` hooks were missed, so the rule now covers them. |
| DET-AI-062 | 4/4 | — | A model engineer reading a GGUF header with `OpenRead` | Scope by user or host group, and page only with a following child process or new outbound connection. |
| DET-AI-066 | 2/3 | Renamed markers (not `:OSPROBE_`) | none | A known gap: the rule matches CyberStrikeAI's markers, not the technique. Pair it with HUNT-001 (shell bursts under web processes). |
| DET-AI-067 | 5/5 | — | An agent pushing release tags to `origin`, or adding an `upstream` on GitHub when asked | Put your own forges in `filter_approved_hosts` before deploying, because it ships with placeholders. The replay showed the wildcard refspec push (`refs/heads/*`) was missed, so the rule now covers it. |

### Rule-derived synthetic replay (every tested Sigma rule)

`scripts/synthetic_replay.py` (`make replay`, checked by `make check`) covers all the rules with fixtures, not only the four in `replay_eval.py`. For each rule it reads the detection block and builds benign events from the rule's own strings: one positive per satisfiable combination of selections, and boundary negatives one selection away from a positive (a required selection made false, or a filter made true). It then replays the ordinary-activity part of the `replay_eval.py` corpus and every documented false positive in `tests/sigma/` of the same log source. Results go to `lab-results/replay/synthetic-rules.json`, and each detection gets `replay_validated` and `replay_evidence` in `data/detections.json`.

`replay_validated` is true when every positive fires, no negative fires, every selection is reachable, and no benign background event of the rule's log source fires (informational building blocks may fire on background). It is false when the rule has no benign background to replay, which is a gap in the corpus rather than in the rule. **It never changes `maturity_level`**: events built from a rule's strings show that the logic is reachable and that filters work. They cannot show that the rule sees what an attacker does in your logs, which is what N3 requires. `make check` fails only when the logic fails (a generated positive does not fire, a negative fires, or a selection is unreachable) or when the file is stale. Background false positives are reported, with their source, so that the allowlist can be written.

## Detection content roadmap

Future releases should add vendor-neutral analytic specifications first, followed by mappings for:

- Sigma;
- Microsoft Sentinel KQL;
- Splunk SPL;
- Elastic ES|QL;
- Chronicle / Google SecOps YARA-L;
- cloud-native detections.

Each detection should link back to an intelligence record and framework mapping.
