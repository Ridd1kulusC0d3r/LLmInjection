# Panorama de ameaças em IA 2026 — conflitos entre fontes

Registro dos pontos em que o memorando "Panorama de ameaças em IA 2026" e as fontes que ele cita divergem entre si, levantados na ingestão de 2026-12-22.
Cada linha separa o que foi lido no original (✔) do que só foi visto em relay ou não pôde ser aberto (✘). A resolução indica o valor adotado nos dados.

## Tabela do memorando e novos conflitos (verificados contra primárias)

### CVE-2026-50549 (Cursor): which research it belongs to

- ✘ GhostApproval (Wiz) — <https://theregister.com/security/2026/07/08/bug-in-top-ai-coding-agents-shows-that-unix-era-security-headaches-never-really-die/5268025>
- ✘ DuneSlide (Cato) — <https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/07/CSA_research_note_ai_coding_agent_sandbox_escapes_20260722-csa-styled.pdf>
- ✔ Advisory GHSA-3v8f-48vw-3mjx (published 2026-06-05) credits Cato AI Labs; NVD lists only that GHSA as reference — <https://github.com/cursor/cursor/security/advisories/GHSA-3v8f-48vw-3mjx>

**Resolução:** Partly resolved: the vendor advisory credits Cato AI Labs, which supports the Cato attribution; neither campaign name appears in the advisory. Credit Cato for the CVE; do not link it to GhostApproval without a Wiz primary.

### CVSS: vendor/CNA vs NVD

- ✔ CVE-2026-54316: GHSA CVSS 4.0 6.0 vs NVD CVSS 3.1 9.1 — <https://nvd.nist.gov/vuln/detail/CVE-2026-54316>
- ✔ CVE-2026-26268: GHSA CVSS 3.1 8.0 vs NVD CVSS 3.1 9.9 — <https://nvd.nist.gov/vuln/detail/CVE-2026-26268>
- ✔ CVE-2026-33017: GHSA CVSS 4.0 9.3 vs NVD CVSS 3.1 9.8 — <https://nvd.nist.gov/vuln/detail/CVE-2026-33017>
- ✘ SearchLeak 6.5 vs 7.5 — <https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/06/CSA_research_note_m365-copilot-searchleak-ai-data-exfil_20260616-csa-styled.pdf>

**Resolução:** Verified in the NVD API on 2026-12-22 for the three CVEs: both scores exist (GitHub as Secondary, NVD as Primary). Two of the vendor scores are CVSS 4.0 and the NVD ones 3.1, so they are not the same scale. Record both with origin and version. SearchLeak not checked (MSRC advisory not opened).

### Reprompt disclosure date

- ✘ January 2026 — <https://thehackernews.com/2026/01/researchers-reveal-reprompt-attack.html>
- ✘ March 2026 — <https://labs.cloudsecurityalliance.org/research/csa-research-note-m365-copilot-cve-2026-24299-20260505-csa-s>

**Resolução:** Not resolved by group 4 (CVE front). The THN URL is itself dated 2026/01; use January and note the divergence until the researcher's or MSRC primary is read.

### KEV date for CVE-2026-9198 (Langflow)

- ✘ 2026-08-04 (The Register, per memo) — (sem URL no memorando)
- ✘ 2026-08-05 (The Hacker News and CSA, per memo) — <https://thehackernews.com/2026/08/cisa-flags-langflow-rce-tomcat-and-n.html>
- ✔ dateAdded 2026-08-04 (vendorProject IBM, product Langflow) — <https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json>

**Resolução:** Resolved: the official KEV JSON (catalog version 2026.12.18) lists dateAdded 2026-08-04. The memo attributes 04/08 to The Register and 05/08 to THN and CSA; those secondary pages were not opened by group 4.

### Number of AI-product entries in CISA KEV

- ✘ At least five confirmed in the CVE sources — <https://thehackernews.com/2026/09/cisa-adds-seven-exploited-flaws-as.html>
- ✘ 13, including Ray and MLflow — <https://host0.ai/blog/state-of-ai-agent-security-2026>

**Resolução:** Not resolved: depends on what counts as an AI product. The KEV JSON was downloaded (1,861 entries, 2026-12-18) and lists Langflow CVE-2026-9198 and CVE-2026-33017 and BeyondTrust CVE-2026-1731, but a definitive AI-product count needs an agreed product list; left to the CVE group or the lead.

### OX Security MCP advisory: number of CVEs

- ✘ 10 CVEs (page metadata) — <https://www.ox.security/blog/mcp-supply-chain-advisory-rce-vulnerabilities-across-the-ai-ecosystem>
- ✘ 14 CVEs (body list) — <https://www.ox.security/blog/mcp-supply-chain-advisory-rce-vulnerabilities-across-the-ai-ecosystem>

**Resolução:** Not resolved by group 4 (source SRC-OX-MCP-STDIO already held; CVE front). Memo recommends the body list.

### AI-related CVEs in 2025

- ✔ 2,130 (TrendAI, includes GPU and AI hardware; +34.6% from 1,583) — <https://www.trendmicro.com/vinfo/us/security/news/threat-landscape/fault-lines-in-the-ai-ecosystem-trendai-state-of-ai-security-report>
- ✔ 874 (Barracuda, classifier-based software scope, NVD/EPSS snapshot 2026-06-10) — <https://blog.barracuda.com/2026/08/12/ai-related-software-vulnerabilities--2025-2026>

**Resolução:** Both read in the original. Different scopes (hardware included vs software classifier); not a contradiction. Always cite with source and scope; do not chart together.

### Projected total CVEs for 2026

- ✘ ~96,000 (CISA framework of 22 Sep 2026, via CSO Online) — <https://www.csoonline.com/article/4230247/ai-accelerates-n-day-attacks-as-flaw-disclosures-and-exploits-double.html>
- ✘ ~72,000 (MDDR 2026, via Help Net Security) — <https://www.helpnetsecurity.com/2026/10/02/ai-cybersecurity-threats-microsoft-report/>

**Resolução:** Not resolved. Both relays read; neither primary opened (MDDR summary blog has no figures; the CISA framework not located). GTIG's primary gives no full-year projection. Queue items open for both primaries.

### 'Time to exploit'

- ✔ Mean -7 days (estimated), M-Trends 2026 — <https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026>
- ✘ Median 80 days from CVE publication to confirmed exploitation in H1 2026 (120 in 2025), VulnCheck via CSO Online — <https://www.csoonline.com/article/4230247/ai-accelerates-n-day-attacks-as-flaw-disclosures-and-exploits-double.html>

**Resolução:** Different metrics (mean pulled by zero-days, from patch release; median from CVE publication). Do not merge. M-Trends value verified in the original; VulnCheck value only via CSO Online.

### JADEPUFFER (Sysdig) vs GTIG on autonomous pipelines

- ✘ Sysdig (Jul 2026): LLM agent ran the extortion chain end to end — <https://sysdig.com/blog/jadepuffer-first-agentic-ransomware/>
- ✘ GTIG (Sep 2026): fully autonomous pipelines against real targets not yet observed — <https://www.helpnetsecurity.com/2026/09/08/ai-agents-cyberattacks-automation-google-research/>

**Resolução:** Not resolved by group 4 (offensive-AI front). Probable difference of definition and visibility; date each statement when cited.

### Clinejection date

- ✘ February 2026 (9 or 17 Feb) — (sem URL no memorando)
- ✘ March 2026 — (sem URL no memorando)

**Resolução:** Not resolved by group 4. Check the Cline post-mortem. Memo gives no per-version URL (source_url null).

### TeamPCP campaign details

- ✘ Variant A: trivy-action tags 76/77; LiteLLM exposure ~40 min; initial access 28 Feb; LAPSUS$ partnership 'reportedly' (SANS) — <https://www.sans.org/blog/when-security-scanner-became-weapon-inside-teampcp-supply-chain-campaign>
- ✘ Variant B: tags 75/76; exposure ~3 h; access before 19 Mar; RaaS Vect (CSA) — (sem URL no memorando)

**Resolução:** Not resolved by group 4 (supply-chain front). The memo pairs each value with SANS or CSA without per-value URLs except SANS; record by source once read.

### Mastra (npm) attribution and counts

- ✘ Sapphire Sleet (Microsoft); 131 packages — (sem URL no memorando)
- ✘ STARDUST CHOLLIMA (CrowdStrike); 144/145 packages — (sem URL no memorando)

**Resolução:** Not resolved by group 4. Do not merge aliases without a MITRE or Malpedia citation. Memo gives no URLs for this row; publisher blog roots used as placeholders. Memo gives no per-version URL (source_url null).

### Distillation: lab lists, volume and advisory ID

- ✘ Anthropic lab lists (Feb and Sep 2026) — <https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks>
- ✘ US advisory AA26-251A named in one note and not found by another; ~200 million exchanges per TechCrunch — <https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-251a>

**Resolução:** Not resolved by group 4 (actor front). Open the official advisory.

### OpenAI -> Hugging Face evaluation incident

- ✘ Activity 9-13 Jul; Hub production database not reached — <https://huggingface.co/blog/agent-intrusion-technical-timeline>
- ✘ Activity 11-12 Jul; one reading mentions production database data — <https://openai.com/index/hugging-face-incident-and-the-road-ahead/>
- ✘ 'more than 100 organisations' vs 'dozens' — (sem URL no memorando)

**Resolução:** Not resolved by group 4 (incident front). Read both primaries side by side.

### Exposed OpenClaw panels

- ✘ 21,639 (Censys, via aggregator) — <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-skill-supply-chain-attacks-20260624-csa/>
- ✘ 135,000 / 40,000 / 28,000 in press headlines — (sem URL no memorando)

**Resolução:** Not resolved. Different dates and methods; read the primary studies.

### Open-weight model lag behind the frontier

- ✔ 4-6 months — <https://www.ncsc.gov.uk/blogs/major-step-change-in-ais-offensive-cyber-capability-demands-response>
- ✘ ~7 months in attack orchestration (MDDR 2026) — <https://www.helpnetsecurity.com/2026/10/02/ai-cybersecurity-threats-microsoft-report/>
- ✘ 4-7 months (AISI, Jul 2026) and 4-8 (AISI trends report) — <https://www.aisi.gov.uk/blog/5-key-findings-from-our-first-frontier-ai-trends-report>

**Resolução:** NCSC 4-6 months verified in the original (1 Dec 2026 blog). Microsoft value only via Help Net Security; AISI values not checked by group 4. Convergent: cite the range with each source.

### 'Careful Adoption of Agentic AI Services': date and risk categories

- ✘ 30 Apr 2026 (PDF) — <https://www.cyber.gov.au/sites/default/files/2026-05/careful_adoption_of_agentic_ai_services.pdf>
- ✔ 1 May 2026; five categories (privilege, design and configuration, behavior, structural, accountability); 30 pages — <https://www.mayerbrown.com/en/insights/publications/2026/06/multi-agency-guidance-on-securing-agentic-ai-systems>
- ✔ Revision 2026-12-11; six categories (privilege, identity, design, behavioral, structural, accountability); authors ASD's ACSC, CISA, NSA and international partners — <https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services>

**Resolução:** Partly resolved. Release 1 May 2026 is supported by Mayer Brown and a cyber.gov.au search snippet; the PDF date (30 Apr) not checked (cyber.gov.au did not answer). New conflict found: the memo's 'five categories' matches the May version; the CISA page for the 11 Dec 2026 revision lists six (adds identity). Cite the version and date.

### Vote on the urgency request for PL 2.338/2023 (16 Dec 2026)

- ✔ 298-154 — <https://www.tabnews.com.br/xiits/a-camara-acelerou-o-marco-legal-da-ia-mas-lei-aprovada-ainda-nao-existe>
- ✔ 298-145 (headline attributed to Valor Econômico; brapi.dev itself follows 298-154 with 2 abstentions) — <https://brapi.dev/news/camara-aprova-urgencia-do-pl-de-ia-por-298-a-145-e-7ab81d71>
- ✔ Sim 298, Não 154, Abstenção 2, total 454 (votação 2665839-7, REQ 4689/2026) — <https://dadosabertos.camara.leg.br/api/v2/votacoes/2665839-7>

**Resolução:** Resolved in the Câmara's official open data: 298 yes, 154 no, 2 abstentions. 298-145 is an error in one outlet's headline. Merit still not voted as of 21/12/2026 (Câmara ficha de tramitação).

### OWASP Top 10 for LLM 2026 release date

- ✔ 3 Aug 2026 (OWASP resource page; memo) — <https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/>
- ✘ 2026-08-04 (repo FRAMEWORK-OWASP-LLM-2026.release_date) — <https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/>
- ✔ Press release dated 1-2 Sep 2026 announcing the edition — <https://genai.owasp.org/2026/09/01/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/>

**Resolução:** New conflict found by group 4. The OWASP resource page says August 3, 2026; patch proposed for the repo value. The September item is a later announcement, not the release.

### FBI IC3 2025 AI descriptor

- ✔ 22,364 complaints, USD 893 million (SecureWorld) — <https://www.secureworld.io/industry-news/ai-enabled-fraud-topped-893m-fbi>
- ✔ 22,364 complaints, USD 893,346,472 adjusted losses ('more than 22,000' in prose) — <https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf>

**Resolução:** Resolved: the IC3 PDF confirms the figures. Not a conflict, recorded because the memo had only the secondary.

### Verizon DBIR 2026 AI figures

- ✘ 67% of employees use AI via non-corporate accounts; AI-assisted malware <2.5% novel techniques (memo) — <https://www.verizon.com/about/news/breach-industry-wide-dbir-finds>
- ✔ Press release states 15%->45% frequent AI use, shadow AI third non-malicious leakage activity; neither 67% nor 2.5% appears — <https://www.verizon.com/about/news/breach-industry-wide-dbir-finds>

**Resolução:** Not resolved: the memo's figures are not on the page it cites. Queue item open for the full DBIR PDF.

## Outros conflitos encontrados na leitura das primárias

- **CVE-2026-9198 (Langflow), data de entrada no KEV:** catálogo oficial da CISA e The Register dizem 2026-08-04; THN e CSA dizem 08-05. Adotado: 2026-08-04.
- **Contagem do advisory OX (MCP STDIO):** o corpo lista 14 CVEs em quatro famílias; os metadados da página dizem 10.
- **Entradas de plataformas de IA no KEV:** 14 no catálogo 2026.12.18 (Langflow 6, LiteLLM 4, n8n, MLflow, Ray, F5 AI Guardrails); os 13 citados por terceiros correspondem ao catálogo de 2026.11.18, antes do F5.
- **Qilin e LiteLLM:** a Wiz só repassa um vínculo de "pesquisadores externos" sem nome, e a Microsoft não menciona o grupo. Atribuição não sustentada.
- **Kestra:** o "fim de junho de 2026" do THN não está no texto da Microsoft.
- **Ollama, bind padrão:** a Cyera diz 0.0.0.0; o registro CVE diz 127.0.0.1.
- **Versões erradas no advisory OX:** Flowise (correção na 3.1.0, segundo o mantenedor) e LangBot (≤4.10.7, segundo o registro CVE).
- **DeerFlow e Bisheng:** os CVEs citados não têm registro publicado (CVE_RECORD_DNE); ficam na fila.
- **Notas de fornecedor × NVD:** SearchLeak, CoSnitch, Cursor (26268, 54130, 50548/50549), Gemini CLI 12537, BodySnatcher e outros têm pontuação de fornecedor diferente da NVD; parte da diferença é CVSS 4.0 × 3.1. Os registros guardam as duas, com origem.
- **CVE-2025-61260 (Codex CLI):** não pertence ao IDEsaster; a NVD só referencia a pesquisa da Check Point. Versões: Check Point diz corrigido na 0.23.0, NVD diz afetada até 0.23.0.
- **ShareLeak:** a Capsule data a correção em 2026-01-15; o advisory MSRC é de 2026-01-22.
- **Intrusão no Hugging Face:** o HF dá 9–13 de julho e acesso inicial por injeções em dois processadores de datasets; a OpenAI dá 10–12 de julho e 14 credenciais vazadas. O número "100+ organizações" da imprensa não foi verificado.
- **Causa raiz do LiteLLM (out/2026):** o post inicial (21/10) culpa tokens vazados em logs e um assistente de IA; o post canônico (23/10) diz chave admin vazada em commit público.
- **Laboratórios na destilação:** a Anthropic nomeia 7 laboratórios, incluindo Xiaomi e SenseTime; o AA26-251A nomeia a StepFun e omite esses dois.
- **PurpleDelta:** o memorando data em 2026 (via THN); a Recorded Future diz fim de 2024 a início de 2025, publicado em 2025-11-12.
- **C0062:** 27 usos de técnica contados no ATT&CK contra 28 no memorando; a MITRE suaviza a atribuição para "provável nexo China".
- **MAL-2026-2144:** resolvido em 2026-12-23. O OSV mantém um único registro (alias PYSEC-2026-2) para os dois eventos: publicado em 2026-03-24 para 1.82.7/1.82.8 e estendido a 1.107.0. O ID fica nos dois registros.

Impacto regional não demonstrado nas fontes consultadas.
