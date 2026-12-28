.PHONY: cti-products tradecraft radar radar-agents radar-queue radar-demo wazuh exposure tcem print test validate build charts readme lint audit check navigator coverage site osint cti sigma maturity replay cadence stix docx report-numbers report-exports executive-brief eras third-party osintia aof-quadrant

test:
	python3 -m unittest discover -s tests -v

validate:
	python3 scripts/validate_intel.py
	python3 scripts/validate_ot.py

build:
	python3 scripts/build_graph.py && python3 scripts/build_api.py && $(MAKE) navigator coverage charts

site:
	python3 scripts/build_site.py --out _site
	python3 scripts/check_site.py _site

coverage:
	python3 scripts/coverage_model.py

osint:
	python3 scripts/osint_ecosystem.py --report docs/ECOSYSTEM-SIGNALS.md

charts:
	python3 scripts/build_charts.py

readme:
	python3 scripts/build_stats.py
	python3 scripts/readme_stats.py

# evidence status vs ICD 203 confidence, AI-role evidence, Admiralty reliability/credibility, actor attribution
tradecraft:
	python3 scripts/tradecraft.py
	python3 scripts/build_stats.py

lint:
	ruff check scripts tests integrations examples

audit:
	python3 scripts/audit_graph.py --strict

# CTI analytic layer: diamonds, ACH, PIRs, hunts, IOC/IOA appendices (report blocks + SVGs)
cti:
	python3 scripts/cti_model.py

# analytic registers: I&W, key assumptions, collection gaps, victimology, attribution history, reader feedback form
cti-products:
	python3 scripts/build_indicators_warnings.py
	python3 scripts/build_key_assumptions.py
	python3 scripts/build_collection_gaps.py
	python3 scripts/build_victimology.py
	python3 scripts/build_attribution_history.py
	python3 scripts/build_feedback_form.py

# report numbers: refresh the counts and generated tables in the 2026 report from data/ (stats.json and friends)
report-numbers:
	python3 scripts/build_report_numbers.py

# detection-as-code: Sigma fixtures (needs PyYAML), maturity matrix, STIX 2.1 and MISP exports
sigma:
	python3 scripts/sigma_eval.py

wazuh:
	python3 scripts/build_wazuh.py

maturity:
	python3 scripts/detection_maturity.py

# rule-derived synthetic replay of every tested Sigma rule: evidence only, never lifts maturity (lab-results/replay/)
replay:
	python3 scripts/synthetic_replay.py
	python3 scripts/detection_maturity.py

stix:
	python3 scripts/ioc_lifecycle.py
	python3 scripts/export_stix.py
	python3 scripts/build_misp_feed.py

# PDF and DOCX of the 2026 report from the web edition's source (scripts/report_source.py), stamped with the source hash
# and checked for parity with the web page. Run after every data batch; `make check` fails until both are current.
# Needs Playwright/Chromium, pandoc, pypdf and poppler-utils, so it runs locally, not in CI.
report-exports:
	python3 scripts/build_report_exports.py

# executive brief for boards and C-level (12 A4 pages, pt-BR) from data/ and the main report, stamped with its source hash.
# Needs Playwright/Chromium, pypdf and poppler-utils; `make check` runs the stdlib --check.
executive-brief:
	python3 scripts/build_executive_brief.py

# whitepaper on the eras of the AI threat landscape (pt-BR, A4) from data/ai-threat-eras.json and data/incidents.json,
# plus an English summary. Needs Playwright/Chromium, pypdf and poppler-utils; `make check` runs the stdlib --check.
eras:
	python3 scripts/build_ai_eras.py

# labs and third-party repositories page (pt-BR, English, site/third-party.json) from the ecosystem and the tool dossiers
third-party:
	python3 scripts/build_third_party.py

# OsintIA page (pt-BR, English, site/osintia.json): target-side attribution x exposure x confirmed misuse per agentic framework
osintia:
	python3 scripts/build_osintia.py

# AOF quadrant (reporting breadth x confirmed hosts) from tools, dossiers, sources and the exposure tracker
aof-quadrant:
	python3 scripts/build_aof_quadrant.py

# only the editable DOCX of the 2026 report (needs pandoc and Playwright)
docx:
	python3 scripts/build_report_exports.py --docx

# everything CI runs, in one command
check: lint test validate audit sigma
	python3 scripts/tradecraft.py --check
	python3 scripts/build_stats.py --check
	python3 scripts/build_release_notes.py --check
	python3 scripts/cti_model.py --check
	python3 scripts/build_report_numbers.py --check
	python3 scripts/build_report_exports.py --check
	python3 scripts/build_executive_brief.py --check
	python3 scripts/build_ai_eras.py --check
	python3 scripts/build_third_party.py --check
	python3 scripts/build_osintia.py --check
	python3 scripts/build_aof_quadrant.py --check
	python3 scripts/detection_maturity.py --check
	python3 scripts/synthetic_replay.py --check
	python3 scripts/ioc_lifecycle.py --check
	python3 scripts/landscape.py --check
	python3 scripts/build_trends.py --check
	python3 scripts/export_stix.py --check
	python3 scripts/build_wazuh.py --check
	python3 scripts/assign_ids.py --check
	python3 scripts/reserve_ids.py --check
	python3 scripts/build_news.py --check
	python3 scripts/build_case_coverage.py --check
	python3 scripts/build_exposure_brief.py --check
	python3 scripts/build_source_panel.py --check
	python3 scripts/build_misp_feed.py --check
	python3 scripts/build_integrations.py --check
	python3 scripts/build_tool_dossiers.py --check
	python3 scripts/check_tool_registry.py
	python3 scripts/regions.py --check
	python3 scripts/build_panorama.py --check
	python3 scripts/link_actor_incidents.py --check
	python3 scripts/calibration.py --check
	python3 scripts/data_quality.py --check
	python3 scripts/build_product_lines.py --check
	python3 scripts/build_explorer_data.py --check
	python3 scripts/build_indicators_warnings.py --check
	python3 scripts/build_key_assumptions.py --check
	python3 scripts/build_collection_gaps.py --check
	python3 scripts/build_victimology.py --check
	python3 scripts/build_attribution_history.py --check
	python3 scripts/build_feedback_form.py --check
	python3 scripts/build_cadence.py --check
	python3 scripts/radar_pipeline.py --check
	python3 scripts/radar_to_queue.py --check
	python3 scripts/source_discovery.py --check

# activity cadence per actor and tool from incident, campaign and source dates: data/cadence.json and docs/CADENCE-HUNT.md
cadence:
	python3 scripts/build_cadence.py

navigator:
	python3 scripts/build_navigator.py

# Print editions: the 2026 AI threat report (stamped, see report-exports) and the dossiers (needs Playwright/Chromium and poppler-utils)
print:
	python3 scripts/build_report_exports.py --pdf
	python3 scripts/build_print_report.py --out dist/print-artex --dossier reports/dossiers/artex.md
	node scripts/render_print_report.js dist/print-artex reports/pdf/LLMI-DS-ARTEX.pdf --dossier reports/dossiers/artex.md
	python3 scripts/build_print_report.py --out dist/print-storm0940 --dossier reports/dossiers/ator-storm-0940.md
	node scripts/render_print_report.js dist/print-storm0940 reports/pdf/LLMI-PA-STORM-0940.pdf --dossier reports/dossiers/ator-storm-0940.md
	python3 scripts/build_print_report.py --out dist/print-tcem --dossier reports/dossiers/tcem-artex.md
	node scripts/render_print_report.js dist/print-tcem reports/pdf/LLMI-TM-ARTEX.pdf --dossier reports/dossiers/tcem-artex.md

# source radar: blogs, news, arXiv, OpenAlex, NVD, HN and new GitHub repos into data/radar.json (review only)
radar:
	python3 scripts/source_radar.py

# collector -> CTI evaluator -> explainer on data/radar.json: data/radar-pipeline.json, reports/radar/explained/, docs/FEED-CATALOG.md
radar-agents:
	python3 scripts/radar_pipeline.py

# radar hits on agentic offensive tooling (AI pentest agents, offensive frameworks, exploitation models) -> research-queue candidates
radar-queue:
	python3 scripts/radar_to_queue.py

# the same pipeline on canned responses, no network: writes dist/radar-demo.json and dist/radar-demo.md
radar-demo:
	python3 scripts/source_radar.py --config tests/fixtures/radar/config.json --fixture tests/fixtures/radar/responses.json \
		--state dist/radar-demo.json --report dist/radar-demo.md --publish dist/radar-demo-site --now 2026-12-20T12:00:00Z

exposure:
	python3 scripts/offensive_agency_sync.py

tcem:
	python3 scripts/build_tcem.py
	python3 scripts/tcem_validate.py
