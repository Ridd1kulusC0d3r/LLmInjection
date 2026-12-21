# Data quality

`scripts/data_quality.py` measures the intelligence datasets (actors, campaigns, incidents, tools, vulnerabilities)
and writes `data/quality.json`. `make check` runs it with `--check`, which fails only when the file is stale, a
record cites a source id that is not in `data/sources.json`, or an indicator past `valid_until` is still marked
active. The other numbers are measurements, not gates: they say where the collection is thin.

| Measure | Field in `data/quality.json` | How it is counted |
| --- | --- | --- |
| Single source | `datasets.<name>.single_source`, `summary.single_source_share` | Records with at most one source (`source_ids`, or the inline `sources` of actors matched to ids by URL) |
| Single publisher | `single_publisher`, `summary.single_publisher_share` | Records whose sources all have the same publisher: two posts by one vendor are not corroboration |
| Publisher concentration | `publisher_concentration` | Share of all record-to-source citations held by the top five publishers (`summary.top5_publisher_share`), plus the Herfindahl index (`hhi`) |
| Verification age | `verification_age.sources`, `verification_age.actors` | Days from `last_verified` to the repository date (`data/stats.json`), in buckets 0-90, 91-180, 181-365, >365 |
| Orphans | `orphans`, `orphan_ids` | Records that appear in no relationship as source or target |
| Missing evidence fields | `missing_evidence_records` | Records without the fields their dataset requires (`required_evidence_fields`; see [TRADECRAFT](TRADECRAFT.md)) |
| IOC validity | `iocs` | Indicators past `valid_until` ([IOC lifecycle](IOC-LIFECYCLE.md)); `past_valid_until_still_active` must be 0 |

Id lists are cut at 25 per dataset; the counts are complete.

## Reading the numbers (2026-12-21)

633 records. About 69% rest on one source and 70% on one publisher, so most records are single-reported: read
their `evidence_status` and `confidence` before relying on them. Publisher concentration is low (top five hold
26% of 962 citations; Google Threat Intelligence Group leads with 8%). Orphans are mostly vulnerabilities (146 of
214) and tools (34 of 43): they are catalogued but not yet linked to campaigns or incidents. Two tools (ANTIFOX,
SCOPESENTRY) have no `malicious_use_evidence` because they are not offensive frameworks. Seven indicators are
expired; none is still marked active.
