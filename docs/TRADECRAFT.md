# Tradecraft fields: evidence, confidence, AI-role evidence, Admiralty grading and attribution

This page defines the analytic fields added on 2026-12-21 and the rules that filled them. Every value was derived by
`scripts/tradecraft.py` from data the records already carried; no fact was added from outside the repository. The
validator (`scripts/validate_intel.py`) enforces the constraints below, and `make check` runs
`scripts/tradecraft.py --check` and `scripts/build_stats.py --check`.

The old single `confidence` scale (confirmed / high / medium / low / unverified) mixed two questions: *what kind of
evidence is there* and *how sure are we of the judgment*. "confirmed" was used for the existence of a cluster, for an
attribution and for the use of AI at once. The two questions now have two fields.

## 1. Evidence status (`evidence_status`)

Actors, campaigns, incidents and relationships.

| Value | Meaning |
|---|---|
| `observed` | A cited source reports the activity first-hand: its own telemetry, forensics, samples, platform logs or disclosure. |
| `demonstrated` | Shown in research, a lab, an exercise or a proof of concept, not reported against real targets. |
| `reported` | Only relaying sources back the record (journalism, secondary analysis, aggregators, curated case-study compendia). |
| `claimed` | Rests on a claim by the actor, a seller or a party without forensics (negotiation statements, advertising, self-reported counts). |
| `assessed` | An analytic judgment: an inference from artefacts, style or overlaps, or one of the repository's own mappings (detects, mitigated-by, validates). |
| `disputed` | Another source contradicts or denies the record. |

**Migration rules (applied in this order, first match wins).**

1. Incidents with status `research` or `not-confirmed-in-the-wild`, or kind `atlas-exercise`: `demonstrated`. Incidents with status `reported`: `reported`.
2. Relationships of a mapping type (`detects`, `mitigated-by`, `validates`, `supported-by`, `derived-from`): `assessed`. Relationships whose source is a `demonstrated` incident: `demonstrated`.
3. Every cited source has a relaying role (`journalism`, `news`, `secondary-analysis`, `aggregator`, `canonical-framework-release`): `reported`.
4. Legacy `confirmed`, which the old methodology defined as "primary or authoritative evidence directly supports the claim": `observed`.
5. Anything else (legacy high, medium, low, unverified): `assessed`.

`claimed` and `disputed` were not assigned by rule. Record summaries often mention a claim or a denial inside an
otherwise observed record, so keyword matching was too noisy to be honest; analysts set these by hand.

## 2. Analytic confidence (`confidence`, `confidence_basis`)

ICD 203 confidence in the record's judgment: `high`, `moderate`, `low`. Probability language stays in the dossiers and
ACH (`docs/pt-BR/MODELO-ANALITICO-CTI.md`); confidence is about the quality of the basis.

**Single-publisher rule.** A record whose sources all come from one publisher cannot be `high` unless it carries a
`confidence_basis` sentence saying why. Publishers are compared by their name with words sorted, so "Trend Micro
(TrendAI Research)" and "TrendAI Research (Trend Micro)" count once; two reports from the same vendor count once.
Actors count the publishers of their inline sources; campaigns and incidents their `source_ids`; relationships their
`evidence_sources`.

**Migration rules.**

1. Legacy to ICD 203: confirmed and high → `high`; medium → `moderate`; low and unverified → `low`.
2. `reported`, `claimed` or `disputed` evidence caps confidence at `moderate`.
3. A `high` record with a single publisher drops to `moderate`, except a campaign or incident whose single publisher
   is the affected party's own disclosure (source role `incident-disclosure`, `victim-incident-report` or
   `maintainer-fix`). Those keep `high` with a rule-written `confidence_basis` that names the source.

Records already split (they carry `evidence_status`) are never rewritten by the script: from now on the analyst owns
both fields, within the validator's constraints.

**Vulnerabilities and the 2026 landscape (migrated 2026-12-21).** These were the last datasets on the legacy scale.
They now use ICD 203 with the same mapping (confirmed and high → `high`; medium → `moderate`; low and unverified →
`low`) and get no `evidence_status`:

| Dataset | Rule after the mapping | Result |
|---|---|---|
| `data/vulnerabilities.json` (215) | The single-publisher rule applies. For a vulnerability the affected party is the vendor or maintainer, so a single publisher keeps `high` when one of its sources is that party's own advisory (role `security-advisory`, `maintainer-fix`, `incident-disclosure` or `victim-incident-report`), with a rule-written `confidence_basis`; otherwise it drops to `moderate`. | confirmed 166 → high 162 (94 with a basis), moderate 4; high 41 → high 38 (9 with a basis), moderate 3; medium 8 → moderate 8. Total: high 200, moderate 15. |
| `data/threat-landscape-2026.json` (`key_metrics`, `domains`, `notable_cases`, `research_queue`) | Mapping only: each item cites one publisher for that publisher's own figure. | confirmed 32 → high; high 6 → high; medium 4 → moderate; low 6 and unverified 2 → low. |

The validator rejects a legacy value on every dataset, and the vulnerability, landscape and case-lane schemas accept
only `high`, `moderate` and `low`. The home counters read vulnerability confidence from `data/stats.json`.

## 3. AI-role evidence (`ai_role_basis`, `ai_role_evidence`)

Campaigns and incidents. Required by the validator.

| `ai_role_basis` | Meaning |
|---|---|
| `runtime-observed` | A case-lane review (`data/case-lanes.json`) found a cited source showing a model or agent actually invoked during the operation (`runtime_ai_confirmed: true`). |
| `source-stated` | A case-lane review found that the sources state AI use (development-time use, style-based inference, seller claims), without runtime confirmation. |
| `not-shown` | A case-lane review found no AI use shown (`ai_role: none-confirmed`), for example an AI platform abused without a model. |
| `label-only` | No review beyond the record's inclusion in this corpus: the AI role rests on the record's label, its summary and, for campaigns, the conducting actor's `ai_role`. |

`ai_role_evidence` lists the source ids that back the AI role. Where nothing supports it beyond the label, it is the
list of sources the record already cites, and the basis says `label-only`. The basis is recomputed from the case lanes
on every run, so adding a record to a lane moves it off `label-only`; the validator fails if the two disagree.

## 4. Admiralty grading (`reliability`, `credibility`)

Sources. `grade` (A to E) stays for backward compatibility and is not changed; `reliability` and `credibility`
supersede it. Both are recomputed by rule on every run.

**Source reliability (A to F), by role.** The legacy grade acts as a floor: a source the analyst graded lower than its
role keeps the lower letter.

| Reliability | Rule | Roles |
|---|---|---|
| A, completely reliable | System of record or first-party disclosure: the source is the authority for what it publishes | canonical frameworks, taxonomies and standards, vulnerability databases and catalogues, package and container registries, source code, maintainer fixes, security advisories, incident disclosures, victim incident reports |
| B, usually reliable | Established primary research, government and academic reporting | threat reports and research, vulnerability research, research reports and papers, government advisories and statements, incident reports, vendor investigations, defensive research, supply-chain reports, security evaluations, malicious-package feeds, actor profiles, detection content |
| C, fairly reliable | Secondary, commercial-interest or measurement-only reporting | journalism, news, secondary analysis, vendor blogs, vendor research and documentation, vendor demos, vendor open-source tooling, exposure trackers (scanner fingerprints, not confirmed malicious instances), research notes |
| D, not usually reliable | Self-published, community or aggregator material | aggregators, project repositories, community rules, taxonomies and scanners, curated catalogues |
| E, unreliable | Only by an analyst's legacy grade E | |
| F, cannot be judged | Role not classified | |

An aggregator can never be rated above D (validator).

**Information credibility (1 to 6).**

| Credibility | Rule |
|---|---|
| 1, confirmed by other sources | The source is cited somewhere and every record that cites it (campaign, incident, relationship, actor) also cites another publisher |
| 2, probably true | First-hand reporting: roles rated A or B above |
| 3, possibly true | Relayed or secondary reporting: roles rated C or D above |
| 4, doubtful | Vendor demonstrations and marketing material (`vendor-demo`) |
| 5, improbable | Never set by rule |
| 6, cannot be judged | Aggregators and unclassified roles |

Credibility is a per-source default. A claim-level override belongs in the record's text or a future per-evidence field.

## 5. Actor attribution (`nexus_country`, `nexus_type`, `attribution_basis`, `attribution_confidence`)

Actors keep the free-text `nexus` verbatim. The normalised fields are derived from the nexus and summary text only.

- `nexus_country`: ISO 3166-1 alpha-2 code of the country named at the start of the nexus (China CN, Russia RU, Iran IR,
  North Korea KP, Mali ML, Cambodia KH, and so on), or `null` when the nexus starts with "Unattributed" or "Not
  stated". Language or location mentioned only in parentheses after "Unattributed" (UK-based, Russian-speaking,
  "developer assessed as based in Algeria") does not set a country.
- `nexus_type`:

| Value | Rule |
|---|---|
| `state-sponsored` | Country set and the text says the actor is, or is backed by, a state body: state-sponsored, state-backed, PRC-backed, state-supported, nation-state, cyber police, paramilitary |
| `state-aligned` | Country set, without those words: a vendor country-nexus label, a contractor for government clients, a link to state institutions |
| `state-benefiting` | Set by an analyst, never by rule: the activity serves a state's goals (its purpose, its targeting or the interests the source infers), and the record's `attribution_basis` gives no evidence of state sponsorship, direction or clients. Added 2026-12-21 (QA C-05) for operations such as a front company recruiting for a war, or a cluster a vendor calls aligned with a state's interests from targeting alone |
| `criminal` | The nexus says financially motivated, cybercrime, fraud, ransomware, extortion or initial access broker; for actors without a country, the summary may say it |
| `hacktivist` | The nexus says hacktivist |
| `other` | Country set by location or language only ("Chinese-speaking operators", "app studio", "freelance team, not a state entity", "opportunistic"), or a hacktivist and cybercrime hybrid |
| `unattributed` | No country and no motive stated |

- `attribution_basis`: who attributes and how, built from the actor's source publishers, for example "Vendor
  attribution (Google Threat Intelligence Group): country nexus as stated in the report." Government publishers
  (CISA, NSA, FBI, CERT, NCSC) read "Government attribution".
- `attribution_confidence` (ICD 203): `low` when the country is null, when only location or language is given, or when
  the nexus hedges ("likely", "suspected"); `moderate` otherwise; `high` only when the nexus states high confidence and
  at least two publishers back the actor. No actor met the bar for `high` on 2026-12-21.

Validator constraints: the code is a real ISO 3166-1 alpha-2 code; `state-sponsored`, `state-aligned` and `state-benefiting` need a
country; `unattributed` cannot have one; a null country forces `low`.

## 6. Detection maturity (`maturity_level`, `status`)

`scripts/detection_maturity.py` computes the level from the artefacts in the repository (N0 specification, N1 rule
file, N2 Sigma fixtures passing, N3 `validation` recorded, N4 `fp_rate` recorded) and writes it to each detection as
`maturity_level`, with `status` derived from it: N0 `specification`, N1 `rule-written`, N2 `tested`, N3 `validated`,
N4 `production`. `--check` fails when a record disagrees with the computed level, and the validator fails when
`status` and `maturity_level` disagree.

## 7. Counts (`data/stats.json`, `data/actors-by-country.json`)

`scripts/build_stats.py` writes every headline count, with distributions of the fields above, to `data/stats.json`.
`as_of` is the most recent dated fact in the data, not the build time. The README count tables read from it.
`data/actors-by-country.json` groups actors by `nexus_country`, with the campaigns and incidents a relationship links
to them (directly or through one of their campaigns) and a count of actors per `ai_role`; actors with a null country
sit in `unattributed`.

## 8. Landscape metrics (`metric_kind`, `ai_specific`, `citation_status`, `as_of`)

Every key metric in `data/threat-landscape-2026.json` says what kind of number it is, whether it is about AI and how
the figure was checked. `scripts/landscape.py` links each metric to a registered source by URL, computes `meta.as_of`
and checks the rules below (`--check`, also run by the validator).

| Field | Values | Meaning |
|---|---|---|
| `metric_kind` | `survey`, `telemetry`, `incident-count`, `estimate`, `other` | `survey`: opinion of respondents, not observed attacks. `telemetry`: what a vendor's sensors or platform saw. `incident-count`: cases a responder or authority handled. `estimate`: a modelled or extrapolated figure. `other`: anything else (time intervals, case observations). |
| `ai_specific` | `true` / `false` | `false` marks a context metric: a general threat figure kept for scale. The site shows context metrics in a separate table and tags sector signals; they must not be read as AI threat volume. |
| `citation_status` | `verified`, `relayed` | `verified`: the cited page was read and states the figure as written. `relayed`: the figure comes from a page that relays the original report, which was not read. Neither value says the phenomenon is confirmed; that is what `confidence` is for. |

`source.source_id` is filled when the metric's URL matches a source in `data/sources.json`; the site then shows that
source's Admiralty code. A metric with no registered source keeps its legacy `grade`, shown as such. `meta.as_of` is
the most recent `published` date of the linked sources, not the date of the last edit; before 2026-12-21 it was
hand-set and had fallen behind the data.

## 9. Trends: event date, ingestion date and the partial month

`scripts/build_trends.py` counts campaigns, incidents and vulnerabilities by month in two separate series:

- **Event date**: the incident's `date`, the campaign's `first_seen` and the vulnerability's `published` date. Records
  whose event date is not precise to the month are left out of this series and counted in `meta.undated_event`.
- **Ingestion date**: when the record first entered this repository (`data/ingestion-dates.json`, built from git
  history with `--refresh-ingestion`; a record with no history falls back to `reported`). This series measures
  collection effort, not threat activity, and is never used for a growth statement.

The month that contains the repository cut (`as_of` in `data/stats.json`) is **partial** unless the cut is its last
day. It is drawn hatched and labelled with the days covered, and it is left out of the comparison windows: the last
three complete months are compared with the three before. Technique, role and nexus tables use the event series and
show the partial month in its own column. A rise in these tables is a rise in dated public reporting about events,
not a measured rise in attacks.
