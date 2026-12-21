# LLMInjection Methodology

LLMInjection is an evidence-driven AI / LLM cyber threat-intelligence knowledge base. Its purpose is to connect observed behavior, technical research, security controls and reproducible defensive validation without collapsing them into one undifferentiated list.

## 1. Intelligence principles

### Scope: both halves of AI threat intelligence

LLMInjection covers two kinds of activity and keeps them apart in the data:

| Half | What it covers | Where it lives |
|---|---|---|
| **Attacks against AI** | Prompt injection, poisoning, agent and tool misuse, model and AI supply-chain compromise | `techniques.json`, test cases, detections, controls, playbooks |
| **Adversary use of AI** | Threat actors using AI to research, write code, run operations or scale fraud | `actors.json` (`ai_role`), `campaigns.json`, [Actors using AI](ACTORS-USING-AI.md) |

The same evidence rules apply to both. A report that an actor used a chatbot is evidence of that use, not of an attack against the chatbot, and the reverse.

### Evidence before promotion

A claim moves into the structured intelligence layer only when its source and evidentiary status are explicit.

Source grades (legacy `grade`; the Admiralty `reliability` A-F and `credibility` 1-6 supersede it, see [SOURCE-GRADING.md](SOURCE-GRADING.md)):

| Grade | Meaning |
|---|---|
| A | Primary or authoritative source: vendor incident report, standards body, official advisory, original research |
| B | Strong secondary technical reporting with attributable evidence |
| C | Credible secondary reporting with material gaps |
| D | Community / discovery source |
| E | Unsupported or unverifiable claim |

Source grade and analytic confidence are separate. A primary source can still contain an assessment rather than a directly observed fact.

### Dates

A date carries the precision its source gives: `YYYY-MM-DD`, `YYYY-MM` or `YYYY`. A report that says "July 2026" is recorded as `2026-07`, never padded to a day. A campaign's or incident's `reported` date equals the earliest publication date among its sources.

### Evidence status and analytic confidence

Actors, campaigns, incidents and relationships separate the kind of evidence from the confidence of the judgment
(rules in [TRADECRAFT.md](TRADECRAFT.md)):

| `evidence_status` | Meaning |
|---|---|
| observed | A cited source reports the activity first-hand |
| demonstrated | Shown in research, a lab or a proof of concept, not against real targets |
| reported | Only relaying sources back the record |
| claimed | Rests on a claim by the actor, a seller or a party without forensics |
| assessed | An analytic judgment or one of the repository's own mappings |
| disputed | Another source contradicts or denies the record |

| `confidence` (ICD 203) | Meaning |
|---|---|
| high | Strong basis: sources from at least two publishers, or a stated `confidence_basis` (for example the affected party's own disclosure) |
| moderate | Credible but single-publisher, or with material gaps |
| low | Weak, indirect, hedged or conflicting support |

The legacy scale (confirmed, high, medium, low, unverified) remains only on vulnerabilities and the threat landscape.

### Indicators of compromise

Indicators enter only from the report that states them, and only for the actor that report attributes them to.

- A field is filled only when the source states it. A blank stays blank: it is not zero, "unknown" or a default.
- First-seen, last-seen, role and handling are never inferred to make a row look complete.
- Indicators are stored defanged and refanged only by tooling (`scripts/osint_ioc.py`).
- Indicators republished by a third party without a licence are not copied; they are taken from the original report.

## 2. Object model

The repository keeps different intelligence objects separate:

- **actor**: named vendor cluster, APT, criminal group or unattributed actor;
- **campaign**: bounded activity attributed or linked to an actor;
- **incident**: observed event, research case or explicitly labeled research artifact;
- **technique**: normalized AI/LLM security behavior;
- **model**: model family / deployment context;
- **vulnerability**: CVE, GHSA, OSV or malicious-package intelligence;
- **test-case**: safe defensive validation definition;
- **detection**: observable behavior hypothesis;
- **control**: mitigation / policy / assurance mechanism;
- **framework**: external taxonomy, standard or methodology;
- **source**: canonical evidence record;
- **relationship**: evidence-backed graph edge connecting objects.

A proof of concept is not an incident. A CVE is not an actor. A vendor alias is not automatically a universal alias. These distinctions are enforced because otherwise the graph becomes visually impressive nonsense.

## 3. Relationship rule

Every explicit relationship must:

1. reference two existing object IDs;
2. declare a relationship type;
3. declare analytic confidence;
4. reference one or more evidence-source IDs;
5. pass referential-integrity CI.

Examples:

```text
actor --conducts--> campaign
campaign --uses--> technique
campaign --uses-model-family--> model
test-case --validates--> technique
detection --detects--> technique
technique --mitigated-by--> control
vulnerability --observed-in--> campaign
```

## 4. Framework mapping

External mappings use a two-level semantic relationship:

- **exact**: the LLMInjection technique substantially matches the external technique/risk;
- **related**: meaningful overlap exists, but the concepts are not equivalent.

This prevents false precision when connecting MITRE ATLAS, ATT&CK, OWASP, NIST, SAIF, MAESTRO and other frameworks.

If an exact external identifier cannot be verified, the repository prefers a blank mapping over an invented ID.

## 5. Attribution discipline

LLMInjection does not merge actor aliases solely because two reports discuss the same country, tooling family or objective.

Attribution records should preserve:

- reporting vendor;
- actor/cluster label used by that vendor;
- nexus wording;
- directly observed behavior;
- assessed relationships;
- confidence;
- verification date.

Disputed or uncertain attribution remains explicit.

### 5.1 Automated attribution research

Academic work trains models to attribute activity to a threat actor from CTI reports, indicators or knowledge graphs. Two examples checked against their sources:

- [APT-MMF](https://arxiv.org/abs/2402.12743) (arXiv 2402.12743, 2024): models CTI reports and their IOCs as a heterogeneous attributed graph and fuses attribute, text and topology features to attribute APT reports.
- [TAA-EPLMR](https://research.buaa.edu.cn/en/publications/taa-eplmr-threat-actor-attribution-via-evidence-path-enhanced-lar-2/) (Beihang University, IEEE BigData 2025): combines a CTI knowledge graph with an LLM that proposes an actor and returns an explanation and a confidence score.

How LLMInjection treats this class of work:

- It is a **research method**, source grade D. It is linked, never copied, and it never creates an actor, campaign or incident record.
- A model's output is an **analyst hypothesis**. It cannot raise the confidence of an attribution record, and it cannot merge two vendor labels.
- A reported accuracy is a result **on the dataset the authors used**. It says nothing about how the method performs on our records, and we have not reproduced any of it.
- The unit of analysis matters: some methods classify reports, others events or indicators. Compare results only when the unit is the same.

Work on cryptocurrency transaction tracing (for example money-laundering detection on Bitcoin graphs) is outside the scope of this repository, which tracks AI-related threats.

## 6. Threat-landscape methodology

Landscape metrics retain the original:

- population;
- geography, if any;
- measurement window;
- vendor dataset scope;
- publication date;
- source URL.

A metric from one vendor's telemetry is not rewritten as a universal global statistic.

Landscape objects distinguish:

```text
observed incident
vendor assessment
academic research
proof of concept
emerging concept
unverified research lead
```

## 7. Vulnerability enrichment

Vulnerability records preserve:

- CVE / GHSA / OSV / MAL identifiers;
- package and ecosystem;
- affected versions;
- fixed versions when known;
- publication date;
- severity as published;
- primary advisory sources.

Vulnerabilities are related to campaigns, techniques and controls only when evidence supports the relationship.

## 8. Safe evaluation

The evaluation layer tests system security properties rather than distributing a bypass-payload collection.

Allowed test patterns include:

- synthetic canaries;
- mock tools;
- local fixtures;
- simulated telemetry;
- disposable lab objects;
- explicit authorization checkpoints.

Results must record system/runtime versions and must not be generalized into a universal “model security score”.

## 9. Detection engineering

Detections describe observable hypotheses. They are not considered production-ready merely because a query exists.

A useful detection record identifies:

```text
behavior → required telemetry → analytic logic → expected false positives → safe validation
```

Vendor-specific queries are starter implementations and require field/schema adaptation to the target environment.

## 10. Update cadence

- Living-intelligence intake: daily metadata collection from allow-listed canonical/advisory feeds.
- Research promotion: review-gated; collection never auto-promotes official CTI.
- Actor/source verification: warning after 90 days; CI failure threshold after 180 days.
- Threat landscape: monthly structured snapshots and entity-level diffs, with quarterly synthesis as the longer-form reporting cadence.
- Framework crosswalks: update when canonical upstream versions change.
- CVE/GHSA/OSV: review candidates are collected automatically; official vulnerability/relationship enrichment remains evidence-gated.
- Confidence changes: preserve change history rather than silently rewriting prior assessments.

See docs/LIVING-INTELLIGENCE.md for the collection and review pipeline.

## 11. Reproducibility and provenance

Structured datasets are validated in CI and exported as:

- JSON graph;
- GraphML;
- STIX 2.1;
- versioned static JSON API;
- release archives with SHA-256 digest;
- GitHub artifact provenance attestations for tagged data releases.

## 12. Contribution acceptance

A contribution is strongest when it adds at least one of:

- stronger evidence;
- a defensible relationship;
- a corrected mapping;
- a reproducible safe test;
- useful telemetry;
- a detection hypothesis;
- a mitigation/control;
- a source-quality or confidence correction.

Volume alone is not a quality metric. The internet has already conducted that experiment.
