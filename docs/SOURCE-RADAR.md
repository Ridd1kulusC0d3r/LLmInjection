# Source radar

The source radar widens the [living-intelligence intake](LIVING-INTELLIGENCE.md). The intake watches GitHub advisories,
CISA KEV, MITRE ATLAS, OWASP and tool releases. The radar adds vendor and lab blogs, security news, arXiv, OpenAlex,
NVD, Hacker News and newly created GitHub repositories, and it points out sources that items cite but the project has
not registered yet. Manual in Portuguese: [docs/radar/manual.html](radar/manual.html) · [COMECE-AQUI](radar/COMECE-AQUI.md).

```text
data/radar-feeds.json ──► scripts/source_radar.py ──► data/radar.json ──► site: static/radar.html, radar.json, radar.xml
  51 enabled feeds          fetch · AI gate · dedupe      rolling 45 days       review PR first (automation/source-radar)
  13 parked feeds           tags · score · discovery      reports/intake/radar-latest.md
```

Leads with 45+ points then go through three agents (collector, CTI evaluator, explainer) that decide which are fit to
publish and explain them with techniques, detections, related cases and a graph: [RADAR-AGENTS.md](RADAR-AGENTS.md).
The sources they consult are in the [consultation catalog](FEED-CATALOG.md).

## What it collects

| Kind | Feeds | Gate |
|---|---|---|
| `rss` (RSS 2.0, RSS 1.0, Atom) | Embrace The Red, Simon Willison (prompt-injection tag), OWASP GenAI, AI Incident Database, Google GTIG, Google Online Security, Microsoft Security, OpenAI News, Unit 42, Talos, Check Point Research, Securelist, ESET, Trail of Bits, PortSwigger Research, Wiz, Snyk, Hugging Face, NCSC UK, The Hacker News, BleepingComputer, SecurityWeek, Dark Reading, Schneier, arXiv cs.CR, arXiv API query, Sysdig, SentinelLABS, Datadog Security Labs, VulnCheck, OX Security, Censys, GreyNoise, NCSC UK blog and news, NIST news (CAISI), MITRE CTID, Epoch AI, CSA Labs (index only, half score), CERT.br, RNP, ecuCERT and Banco Central do Brasil | AI-specialist feeds pass everything; the rest need an AI/LLM/agent term |
| `nvd` | NVD CVE API 2.0, CVEs published in the last 14 days matching AI terms | AI terms |
| `openalex` | Papers from the last 30 days on prompt injection, jailbreaks, LLM agents, MCP | query |
| `hn` | Hacker News stories from the last 7 days (grade D: discovery, not evidence) | AI terms |
| `github-search-repos` | Repositories created in the last 30 days under AI-security topics, 5+ stars (grade D) | query |
| `research-queue` | CISA KEV and GitHub Advisory Database (reviewed and malware) candidates that `intel_intake.py` already collected, read from the committed `data/research-queue.json` with no second download. Rejected and duplicate rows are skipped; KEV rows point to the CVE's NVD page and merge with the NVD item | AI terms |
| `camara-tramitacoes` | Câmara dos Deputados open-data API: each new step of PL 2.338/2023 (Brazil's AI bill, proposição 2487262) in the last 60 days | all |

Each feed in `data/radar-feeds.json` records when and how it was verified. Feeds that failed verification, moved,
went stale or block crawlers stay in the file with `enabled: false` and the reason, so nobody re-adds them blindly.

## Pipeline

1. **Fetch** with a fixed user agent, 30 s timeout, one retry, 6 MB cap, gzip; feeds that declare XML entities are refused.
2. **AI gate**: a strong term (prompt injection, LLM, MCP server, agentic, deepfake…) anywhere, or the bare acronym
   "AI" in the title *and* a taxonomy tag. This keeps "AI phishing kit" and drops a ransomware story that mentions AI in passing.
3. **Deduplicate** by canonical URL (no tracking parameters, `www.`, fragment or trailing slash; arXiv versions folded),
   then by normalised title, so the same story from two outlets becomes one item with two `sources` (corroboration).
4. **Tag** with the radar taxonomy (prompt-injection, jailbreak, agents-mcp, ai-supply-chain, ai-vulnerability,
   data-poisoning, model-extraction-privacy, threat-actor-misuse, deepfake-fraud, defense-detection, incident).
5. **Score** 0–100: source grade (A 30 · B 22 · C 14 · D 8) + matched terms (6 each, max 30) + identifiers
   (CVE, GHSA, ATLAS, OWASP; 10) + priority tags (5 each, max 15) + corroboration (8 per extra source, max 24).
   A feed can carry `score_weight` (CSA Labs: 0.5, its notes are AI-assisted and serve as an index to primary
   sources); the highest weight among an item's sources applies, so a corroborated lead gets its full score.
6. **Discover sources**: the item URL and up to eight outbound links cited in its summary are reduced to a host
   (or `github.com/owner/repo`, `medium.com/@author`…). Anything not in `data/sources.json`, the AI and OT source
   registries, `data/source-feeds.json` or the radar feeds is listed in `discovered_sources`, split into sites and repositories.
7. **Keep** a rolling window: items not seen for `window_days` (45) drop out; at most `max_items` (900) are kept.

## Running it

```bash
make radar                       # live run: updates data/radar.json and reports/intake/radar-latest.md
make radar-demo                  # canned responses, no network: dist/radar-demo.*
python scripts/source_radar.py --only RADAR-NVD,RADAR-WIZ --dry-run
python scripts/source_radar.py --publish _site --no-collect     # what build_site.py does
```

Optional environment: `GITHUB_TOKEN` (search rate limit), `NVD_API_KEY` (NVD allows 5 requests per 30 s without one;
the radar waits 7 s between NVD queries), `OPENALEX_MAILTO` (OpenAlex polite pool).

The workflow `.github/workflows/source-radar.yml` reads every enabled source daily, to be ready by 07:30 in
Brasília (10:30 UTC). GitHub started the runs of 25 and 26 December 2026 six to seven hours after the time asked for, so
the schedule now asks for 03:37 UTC; on a day without delay the reading happens at 00:37 in Brasília. It opens or refreshes a review PR on
`automation/source-radar`. With the same margin (09:07 UTC, for 12:00 in Brasília) `.github/workflows/source-discovery.yml` looks for new sources
about agentic offensive tooling and proposes them in its own review PR (see [RADAR-AGENTS.md](RADAR-AGENTS.md)). Merging that PR publishes the leads on
`static/radar.html` and in `radar.xml`, labelled as unvalidated leads.

## What the radar cannot do

It cannot create or change actors, campaigns, incidents, vulnerabilities, relationships or framework mappings, and it
cannot add a source to `data/sources.json`. A discovered source is a candidate: grade it with
[Source grading](SOURCE-GRADING.md) before it is cited. New GitHub repositories are not vetted; several "jailbreak"
repositories are known malware lures, so read them in a sandbox, never run them.

## Brazil and Latin America feeds

Five feeds cover Brazil and Latin America (F3-19, verified 2026-12-21): CERT.br news, Banco Central do Brasil news
and press notes, EcuCERT and RNP. They publish in Portuguese or Spanish and mostly on topics other than AI, so each
carries its own `keywords` list (Portuguese or Spanish terms such as "inteligência artificial", "deepfake",
"golpe com IA"), which replaces the English strong terms for that feed. RNP uses a narrower list without the bare
acronym "IA", because the wide list let funding calls and supercomputer news through.

National CERTs and authorities with no working feed on that date (CTIR Gov, ANPD, Febraban, CSIRT Chile, ColCERT,
CERTuy, CERT-MX, CERT.ar, PeCERT, CERT-PY, CSIRT Panamá) are in `data/research-queue.json` as `source-candidate`
items `RQ-LATAM-FEED-20261221-*`, with `original_read: false` and the probe result in the summary. Retry them
before adding a feed. None of these feeds creates intelligence records; items still go through review.

## Adding a feed

Add an object to `feeds` in `data/radar-feeds.json` with `id` (`RADAR-…`), `name`, `publisher`, `kind`, `url`
(https), `source_grade`, `category`, `enabled`, `relevance_mode` (`all` for AI-specialist feeds, `keywords` otherwise),
`max_items` and `verified` (`date`, `result`). API kinds also take `queries` and `lookback_days`. Run
`python -m unittest tests.test_source_radar` and `python scripts/source_radar.py --only <ID> --dry-run`.
