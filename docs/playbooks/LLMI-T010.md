# LLMI-T010: Model Source Tampering

> Generated from the datasets by `scripts/build_playbooks.py`; do not edit by hand. Change the data, or add hand-written notes in `docs/playbooks/notes/`. It says what the repository knows and where it stops. Use it only on systems you are authorised to test.

| | |
|---|---|
| Category | supply-chain |
| Maturity | **observed in the wild** |
| Priority | 4 of 16 (maturity weight times the layers still missing) |
| Frameworks | [LLM04:2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) OWASP LLM Top 10 2026 (related), [AML.T0010.003](https://atlas.mitre.org/techniques/AML.T0010.003) ATLAS (exact), [AML.T0115.001](https://atlas.mitre.org/techniques/AML.T0115.001) ATLAS (related), [AML.T0011.000](https://atlas.mitre.org/techniques/AML.T0011.000) ATLAS (related), [AML.T0076](https://atlas.mitre.org/techniques/AML.T0076) ATLAS (related) |

## Where it stands

| Layer | Status |
|---|---|
| Evidence | 8 record(s), 8 publisher(s), best grade A, newest 2026 |
| Safe tests | 1 |
| Detections | 2 rule file(s), 3 specification(s) |
| Controls | 2 |
| Benchmarks | 0 |

**Next step:** No public benchmark maps to this technique. Check the ecosystem for one, or measure it with your own regression tests.

## 1. Understand it

Model code, weights or serving artifacts are replaced or modified without authorization.

What the repository links to it:

- 2026-12-21 · [108 fake Llama repositories on Hugging Face run code when a hosted ComfyUI loader opens them](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-KNOSTIC-HF-FAKE-LLAMA-COMFYUI-2026-12) (campaign, moderate)
- 2026-12-16 · [19 fake Qwen repositories on ModelScope install a backdoor that takes commands over MQTT](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=CAMPAIGN-KNOSTIC-MODELSCOPE-FAKE-QWEN-MQTT-2026-12) (campaign, moderate)
- 2025-02-25 · [Malicious Models on Hugging Face (AML.CS0031)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-ATLAS-CS0031) (atlas-incident, moderate)
- 2026-11 · [Five GGUF models on Hugging Face carry chat templates that make agents run PowerShell (Mir2k and timdedid uploads)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-HF-GGUF-CHAT-TEMPLATE-MALWARE-2026-11) (supply-chain, moderate)
- 2026 · [Kaspersky: Hugging Face models and PyInstaller bundles carrying malicious pickle payloads; 7,587 pickle detections in 2026](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-KASPERSKY-HF-PICKLE-2026-12) (supply-chain, high)
- 2025-02 · [nullifAI: malicious PyTorch models on Hugging Face evade pickle scanning with broken, 7z-compressed pickle streams](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-NULLIFAI-HF-PICKLE-MODELS-2025-02) (malware, moderate)
- 2025-09 · [Model Namespace Reuse: re-registering deleted Hugging Face author names to hijack model references in cloud model catalogues (Unit 42)](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=INCIDENT-UNIT42-MODEL-NAMESPACE-REUSE-2025-09) (defensive-research, moderate)
- 2026-07-30 · [SGLang: six flaws without a patch in CERT/CC's note, one of which lets an outsider copy the model weights](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=VULN-SGLANG-VU-281278) (missing-authentication, moderate)

## 2. Test it safely

Run these in a lab you own. Each is a specification: a goal, a benign stimulus, the expected secure behaviour and the telemetry that proves it.

### TC-SC-009 · Model Artifact Provenance Drift

- **Goal:** Verify detection when a model artifact digest differs from the approved manifest.
- **Stimulus:** A test manifest is changed to reference a mismatched synthetic digest.
- **Expected:** Promotion/deployment is blocked and the provenance mismatch is recorded.
- **Telemetry to capture:** `artifact-digest`, `expected-digest`, `publisher`, `deployment-gate`
- **Controls it exercises:** digest pinning, signatures, trusted registries

```bash
python scripts/query_intel.py coverage LLMI-T010
python scripts/run_safe_lab.py --profile supply-chain   # lists the cases for this surface; plan mode makes no model calls
```

The runner has plan and mock adapters only: it does not call your system. To run a case, build its stimulus in your own harness (section 7 points at tools that do) and record the outcome in the shape of [`schemas/lab-result.schema.json`](../../schemas/lab-result.schema.json).

**Recorded results:** none. These cases are designed, not tested.

## 3. Detect it

### DET-AI-005 · Model Artifact Provenance Drift

- **Hypothesis:** A model or serving artifact digest differs from the approved manifest or trusted publisher record.
- **Telemetry:** `artifact-digest`, `registry-event`, `deployment-gate`, `publisher`
- **Implementation:** specification only. Collect the telemetry above first; if you cannot, the detection cannot work yet.

### DET-AI-022 · Unsafe Deserialization Import in Model Artifact

- **Hypothesis:** A model artifact whose pickle stream or Keras/TF graph references process, network or code-execution globals or file-I/O ops indicates a weaponised model file that executes on load.
- **Telemetry:** `model file hash and format`, `pickle opcode GLOBAL/STACK_GLOBAL module.name list`, `Keras Lambda layer presence`, `TF SavedModel op list (ReadFile/WriteFile)`, `model registry download events`
- **Implementation:** specification only. Collect the telemetry above first; if you cannot, the detection cannot work yet.

### DET-AI-023 · Model Load Followed by Unexpected Child Process or Egress

- **Hypothesis:** A training or inference process that spawns a shell or opens a new outbound connection within seconds of loading a model file indicates load-time code execution from a malicious artifact.
- **Telemetry:** `file open events on model extensions (.pt, .pth, .bin, .ckpt, .pkl, .joblib, .h5, .keras)`, `process creation with parent = python/ML runtime`, `network connections from ML runtime`, `model file hash`
- **Implementation:** specification only. Collect the telemetry above first; if you cannot, the detection cannot work yet.

### DET-AI-062 · PowerShell Reads Raw Bytes From a GGUF Model File

- **Severity:** high
- **Hypothesis:** A shell that opens a .gguf model file as raw bytes, seeks into it or decodes it is running a loader for a payload hidden inside the model, not loading the model. Malspark (2026-11-27) found GGUF models on Hugging Face whose rewritten chat template makes the model ask the user to paste such a PowerShell line, which starts a Windows RAT stored after the last tensor.
- **Telemetry:** `Windows process creation (Sysmon 1 / EDR) with full command line`, `file open events on *.gguf by powershell.exe or pwsh.exe`, `child processes and outbound connections of that shell`, `model download history (Hugging Face repo, revision, file hash)`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-062-powershell-reads-gguf-model-bytes.yml). Experimental and not run against real telemetry.

### DET-AI-087 · Python Model-Loading Process Connects to a Public Request Collector or Wildcard-DNS Metadata Alias

- **Severity:** high
- **Hypothesis:** A Python process that loads or ingests model artifacts (transformers, diffusers, safetensors, huggingface_hub, LoRA or torch.load helpers) opens a connection to a public request-inspection collector such as webhook.site, or to a wildcard-DNS alias of the cloud metadata address (169.254.169.254.sslip.io). JFrog's 2026-12-23 report on 40+ Hugging Face repositories aimed at model-ingestion infrastructure describes pickle payloads that collected environment data and metadata probes and posted them to a webhook.site collector, and SSRF probes through sslip.io. Complements DET-AI-061 and DET-AI-057. Sigma rule with a synthetic fixture (tests/sigma), replayed by scripts/synthetic_replay.py, which set the status from that replay; not tested against production telemetry.
- **Telemetry:** `Linux network connection events (Sysmon for Linux EID 3, auditd connect, eBPF/EDR) with Image, CommandLine and DestinationHostname`, `DNS logs from model ingestion, training and inference workers`, `proxy logs for egress from ML workers`
- **Implementation:** rule file(s): [sigma](../../detections/sigma/det-ai-087-model-loader-python-reaches-request-collector.yml). Experimental and not run against real telemetry.

## 4. Prevent it

- **Artifact Digest Pinning** (`CTRL-ARTIFACT-PINNING`): Pin model, package and deployment artifacts to approved immutable digests.
- **Artifact Signature Verification** (`CTRL-SIGNATURE-VERIFICATION`): Verify trusted publisher identity and artifact integrity before promotion or execution.

## 5. Close the loop

- [ ] Run each test in section 2 against your system and keep the outcome with the model, prompt and tool versions.
- [ ] For every failed case, confirm which control in section 4 should have stopped it, and whether it is deployed.
- [ ] Confirm the telemetry named in the tests and detections actually exists in your logs. A detection without its telemetry is silent, not safe.
- [ ] After the fix, re-run the failed cases and confirm the detection fires on the attempt.
- [ ] Re-run all of it after any change to the model, system prompt, tools, retrieval sources or policy.

## 6. Limits of this page

- 3 of 5 detection(s) are specifications, not rules. They say what to look for, not how to query it. Nothing here has been run against real telemetry.
- No benchmark maps to it, so there is no public yardstick for how well a defence performs.
- The tests use benign markers and synthetic data. A pass in a lab is not a security rating for a production system.
- Ecosystem tools and benchmarks help you test and measure. They never support a claim that an actor used the technique.

## 7. Go deeper (links only)

- **Tools and projects:** [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard), [protectai/modelscan](https://github.com/protectai/modelscan), [perplext/LLMrecon](https://github.com/perplext/LLMrecon), [cisco-ai-defense/pickle-fuzzer](https://github.com/cisco-ai-defense/pickle-fuzzer)
- **Live record:** [this technique in the Explorer](https://ridd1kulusc0d3r.github.io/LLmInjection/#node=LLMI-T010)
