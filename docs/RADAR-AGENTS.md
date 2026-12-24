# Radar agents: collector → CTI evaluator → explainer

The [source radar](SOURCE-RADAR.md) collects leads. These three agents decide which leads are fit to publish and
explain them in context, with a graph, on the site and in the repository. They follow the rule of the
[living-intelligence pipeline](LIVING-INTELLIGENCE.md): collection and explanation are automated, **promotion is not**.

```text
data/radar.json ─► 1 collector ─► 2 CTI evaluator ─┬─ approved ─► 3 explainer ─► data/radar-pipeline.json
                   (no fetching)   (E1–E11 checks)  ├─ hold: an analyst reads it first      reports/radar/explained/RDX-*.md
data/feed-catalog.json                              └─ rejected                            site: static/radar-explained.html
data/ techniques, detections, relationships, sources, research queue, vulnerabilities
```

```bash
make radar-agents                                  # run the three agents on data/radar.json and regenerate the Markdown
python scripts/radar_pipeline.py --dry-run         # counts only
python scripts/radar_pipeline.py --reevaluate      # judge every case again (after changing the rules or the catalog)
python scripts/radar_pipeline.py --render          # only rebuild Markdown from data/radar-pipeline.json
python scripts/radar_pipeline.py --check           # part of make check: catalog schema, state invariants, stale Markdown
```

The daily workflow `.github/workflows/source-radar.yml` runs the agents right after the radar and puts both in the same
review PR. All three are deterministic and Python standard library only.

## The consultation catalog

[`data/feed-catalog.json`](../data/feed-catalog.json), rendered as [FEED-CATALOG.md](FEED-CATALOG.md) and
`static/feed-catalog.html`, is the base of sources the agents consult: taxonomies, incident databases, agent-artifact
intelligence, red-team tools, benchmarks, defenses, labs, curated lists and research blogs. It was built from the
dossiers and the two pasted spreadsheets sent on 2026-12-23, and **every address was checked before it went in**:

- `verification` says when and how (`github-search` through the GitHub search API, `reader` for a page read through
  the external reader, `repo-record` when `data/sources.json` already had it, `search`, or `none`).
- `status` is one of `verified`, `corrected`, `archived`, `duplicate`, `ambiguous`, `not-found`, `unverified`.
  `corrected` entries keep what the document said in `listed_as` and the fix in `correction`.
- `caveats` carry reading rules the evaluator applies (a proprietary score is not CVSS; the aithreat.io wire is not
  verified by its own publisher; a lab evaluation rate is not prevalence; a jailbreak repository may be a lure).
- `ambiguous_names` lists names that identify no single project (RAG-Shield, AgentXploit, ShieldAgent, AgentLAB).

Being in the catalog does not make a source citable. Citation still needs `data/sources.json` and the grading in
[SOURCE-GRADING.md](SOURCE-GRADING.md). Edit the JSON, then run `python scripts/radar_pipeline.py --render`.

What the check of the spreadsheets found (2026-12-23): `Azure/PyRIT` is archived (`microsoft/PyRIT`), `leondz/garak`
moved to `NVIDIA/garak`, `NVIDIA/NeMo-Guardrails` to `NVIDIA-NeMo/Guardrails`, SafeRAG lives at `IAAR-Shanghai/SafeRAG`,
AutoRedTeamer is arXiv 2503.15754 (not 2506.04832), the AISI domain is `aisi.gov.uk`, and `microsoft/artex`,
`RAG-Shield/RAG-Shield`, `ShieldAgent/ShieldAgent`, `0x4447/0x4447_article_lethal_trifecta` and
`OWASP/www-project-ai-pentest-playbook` do not exist. ARTEX is not a Microsoft project: see `TOOL-ARTEX` in
`data/tools.json`. The full list is in [FEED-CATALOG.md](FEED-CATALOG.md#correções-em-relação-às-planilhas-e-dossiês).

## Agent 1: collector (`scripts/agent_collector.py`)

Starts from `data/radar.json`; it never fetches. It takes leads with 45+ radar points, highest first, up to 40 per run
with a quota per kind (12 vulnerabilities, 8 papers, 4 repositories, 8 news, 14 research, 6 incidents, 2 regulation),
so one busy NVD day does not crowd out reports. For each lead it records publishers (two feeds of one publisher count
once), each source's proximity to the fact (primary, secondary, aggregator, discovery), catalog entries the lead or
its cited links point to, what `data/` already knows (registered source, queued or rejected candidate, vulnerability
with the same identifier) and a kind guess. A lead whose radar entry did not change keeps its earlier case.

## Agent 2: CTI evaluator (`scripts/agent_cti_evaluator.py`)

Judges whether a case is fit to be explained and published as a contextualised lead. It reads only feed metadata, so
it never says a fact is confirmed. The checks come from SOURCE-GRADING.md, TRADECRAFT.md and the dossiers' rules
(QA C-01, C-02, C-07; the agent-source analysis, section 7):

| Check | Holds or rejects when |
|---|---|
| E1 relevance | only the acronym AI (rejected); AI topic with no attack, abuse or defense (hold) |
| E2 proximity | only press or aggregator with no primary link cited; only a discovery feed (hold) |
| E3 corroboration | counted by publisher; one publisher is recorded, not penalised |
| E4 evidence class | survey or perception metric (hold); claim, PoC, benchmark, proprietary score are labelled |
| E5 dates | publication date in the future (hold); retrospective items are flagged; event and ingestion dates kept apart |
| E6 identity | ambiguous project name without owner/repo (hold); link to an address the catalog marks not-found (rejected) |
| E7 lure risk | new jailbreak, PoC or exploit repository (hold: read in a sandbox, never run) |
| E8 already known | URL already a registered source, or a vulnerability already recorded (hold: enrich instead); rejected in the research queue (rejected) |
| E9 catalog caveats | unverified wire (hold); other caveats are attached as warnings |
| E10 grade | single publisher below grade B (hold) |
| E11 taxonomy fit | no LLMI-T technique matches (hold: maybe a new technique candidate) |

The verdict is `approved`, `hold` (with reasons) or `rejected`. It also writes an Admiralty code derived from the feed
metadata (aggregator and discovery feeds never above D; credibility 1 only with two independent publishers), an
`evidence_status` (reported, claimed, demonstrated) and an automatic ICD 203 confidence that is `low`, or `moderate`
when two or more publishers of grade A or B agree. It is never `high`.

## Agent 3: explainer (`scripts/agent_explainer.py`)

Runs only on approved cases. It relates the lead to up to three LLMI-T techniques (terms in the title and summary
first; a radar tag alone adds at most one technique and is marked as a weak relation; always `related (automatic)`,
never `exact`), then pulls what the repository already has: exact ATLAS and OWASP mappings, detections and their
maturity, incidents and campaigns that demonstrate the technique, mitigating controls, records sharing an identifier,
and verified catalog entries to test or defend. It writes seven sections in Portuguese (what the source says, how the
evaluator read it, where it fits, what the repository has, what to test with, gaps and limits, the analyst's next
step) and a graph rendered as Mermaid in `reports/radar/explained/` and as SVG on `static/radar-explained.html`.

## Offensive-agent watch and daily source discovery

Added on 2026-12-23, after the radar missed two items about agentic offensive tooling: the CSIRT Italia bulletin that
CISA cited for 15 of the 22 KEV additions of 16 Dec, and the Censys ARC post of 22 Dec on an operator who used a
"PentestCode" to swap downloads for malware.

- **Why they were missed.** CSIRT Italia publishes no feed the radar can read (its site refused the reader on
  2026-12-23). Censys's `/feed/` was last built on 18 Dec and never listed the 22 Dec post, so the enabled
  `RADAR-CENSYS` feed could not see it. Neither gap is a filter problem.
- **Watchlist (`scripts/offensive_watch.py`).** The names and aliases of every framework with a dossier in
  `data/tool-dossiers/` (85 today). A name counts only when the same text also has an attack word (pentest, exploit,
  red team, C2, malware...), because many names are ordinary words. The list grows with each new dossier.
- **Radar.** With `relevance.offensive_watch` on, a named framework is a strong relevance term and adds the tag
  `agentic-offensive`, so a post such as Censys's is kept even when it says none of the AI terms.
- **Pipeline.** `radar_pipeline.py` writes `watch` into `data/radar-pipeline.json` and
  `reports/radar/offensive-agent-watch.md`: dossiers with a lead newer than their `as_of`, and hosts that wrote about a
  watched framework and are not read by the radar.
- **Daily discovery (`scripts/source_discovery.py`, 12:00 in Brasília).** Takes those hosts, the radar's discovered
  sources that name a watched framework, Hacker News stories on frameworks with reported or confirmed malicious use,
  and new GitHub repositories on agentic pentest topics. For up to 25 hosts per run it honours `robots.txt`, reads the
  home page's feed links, then tries a few usual feed paths. A feed counts only when it parses and has dated entries.
  Results go to `data/source-candidates.json` and `reports/radar/source-candidates.md` in a review PR. It never edits
  `data/radar-feeds.json`; mark a host `rejected` or `added` so it is not proposed again.

## What the agents cannot do

They cannot create or change actors, campaigns, incidents, vulnerabilities, techniques, relationships or sources, and
they do not read primary sources. An explained case is still a lead: promote it with the checklist in
LIVING-INTELLIGENCE.md, provisional IDs and `scripts/merge_promotions.py`.

## Optional LLM layer (proposal, not built)

The explainer is template-based because the repository has no LLM pattern and its scripts are stdlib-only. An LLM
could rewrite the "what the source says" section after reading the primary page and draft the promotion. Cost at
first-party API list prices (2026-12), for about 25 approved cases a day at 6k input and 1.5k output tokens each,
before thinking tokens (billed as output, and on by default on these models):

| Model | Per day | Per month (30 days) | With the Batch API (-50%) |
|---|---:|---:|---:|
| Claude Haiku 5.5 ($0.10 / $0.50 per MTok) | about US$ 0.03 | about US$ 1 | about US$ 0.50 |
| Claude Sonnet 5.6 ($2 / $10) | about US$ 0.68 | about US$ 20 | about US$ 10 |
| Claude Opus 5.6 ($4 / $20) | about US$ 1.35 | about US$ 41 | about US$ 20 |

It would need an API key as a repository secret, a stage that fetches the primary page (today only the radar
fetches), and the same rule as now: model output stays a lead, cites the page it read and never sets confidence high.

## Known limits

- Corroboration is counted by publisher name. A publisher that only relays another (a blog quoting a researcher's
  post) still counts as a second publisher; the analyst checks independence before citing.
- Technique matching is lexical. It can miss a technique described in other words and can over-match generic terms;
  every relation stays `related (automatic)` until an analyst sets it.
- A case keeps its verdict while its radar entry does not change. After editing the rules or the catalog, run
  `--reevaluate`.
