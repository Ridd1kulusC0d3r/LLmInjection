# Source Grading & Analytic Confidence

AI threat reporting is noisy. LLMInjection uses two separate dimensions: **source quality** and **analytic confidence**.

## Source grades (Admiralty, two dimensions)

Every source in `data/sources.json` carries two Admiralty ratings, derived by rule (`scripts/tradecraft.py`; rules in
[TRADECRAFT.md](TRADECRAFT.md#4-admiralty-grading-reliability-credibility)):

- `reliability` (A to F): how far the source can be trusted, from its role. A is a system of record or a first-party
  disclosure (frameworks, vulnerability databases, registries, security advisories, incident disclosures); B is
  established primary research and government reporting; C is secondary or commercial-interest reporting; D is
  self-published, community or aggregator material; F cannot be judged. A legacy grade lower than the role's letter is
  kept as a floor. An aggregator is never above D.
- `credibility` (1 to 6): how far the information is likely true. 1 when every record that cites the source also cites
  another publisher; 2 for first-hand reporting; 3 for relayed reporting; 4 for vendor demonstrations; 6 for
  aggregators and unclassified roles.

The legacy single-letter `grade` is kept for backward compatibility and is no longer recalibrated:

| Grade | Source class | Examples |
|---|---|---|
| A | Primary / authoritative | original vendor investigation, government advisory, project security notice, original paper |
| B | Strong secondary | established security research reproducing or independently analyzing primary evidence |
| C | Reputable journalism | professional reporting with named sources and clear attribution |
| D | Community / aggregator | blog, repository, forum or list compiling third-party claims |
| E | Unknown / unsupported | unattributed claims, screenshots without provenance, circular citations |

A lower-grade source is not automatically false. It simply carries less evidentiary weight.

## Evidence status and analytic confidence

Records carry two fields ([TRADECRAFT.md](TRADECRAFT.md)): `evidence_status` (observed, demonstrated, reported,
claimed, assessed, disputed) says what kind of evidence exists; `confidence` (ICD 203: high, moderate, low) says how
sure the judgment is. A record whose sources come from a single publisher cannot be `high` without a
`confidence_basis`.

## Claim language

Use language that exposes uncertainty:

- **Observed:** the source directly reports the behavior.
- **Assessed:** the source makes an analytic judgment.
- **Linked:** evidence indicates an association, but not necessarily identity.
- **Overlaps with:** behavior/infrastructure/naming intersects with another cluster.
- **Unverified:** no adequate primary/independent support found.

Avoid converting vendor tracking labels into universal aliases without evidence.

## Time

Every record must include `last_verified`. AI security changes quickly; a correct 2024 statement may be misleading in 2026.

## Citation hierarchy

When several sources exist, prefer:

1. incident owner / affected project advisory;
2. primary threat-intelligence report;
3. government or standards body;
4. independent technical reproduction;
5. reputable journalism;
6. community summary.

## Research note

The initial repository corpus includes user-supplied 2025–2026 notes describing multiple APT/AI cases. Those notes are treated as leads, not as self-authenticating evidence. Claims are promoted into the tracker only after source validation.
