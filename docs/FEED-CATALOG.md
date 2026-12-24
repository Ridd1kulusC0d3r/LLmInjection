# Catálogo de fontes de consulta do LLmInjection

Base de consulta montada com os dossiês e planilhas enviados em 23/12/2026. Cada entrada diz como e quando o endereço foi conferido. Entrar no catálogo não é virar fonte citável: citação continua exigindo data/sources.json e a graduação de docs/SOURCE-GRADING.md.

Dados: [data/feed-catalog.json](../data/feed-catalog.json). Gerado por `scripts/radar_pipeline.py --render`; edite o JSON, não esta página.

**131 entradas** em 2026-12-23: 89 verified, 16 corrected, 14 unverified, 5 not-found, 4 archived, 2 ambiguous, 1 duplicate.

| Status | Significado |
|---|---|
| `verified` | Endereço conferido nesta rodada ou já registrado no repositório. |
| `corrected` | A planilha ou dossiê trazia endereço ou dado errado; o canônico está em url. |
| `archived` | Repositório existe mas está arquivado; ver use_instead. |
| `duplicate` | Cópia ou fork; ver use_instead. |
| `ambiguous` | Nome usado por vários projetos; cite owner/repo e versão. |
| `not-found` | Endereço não encontrado; não citar. |
| `unverified` | Ainda não aberto; conferir antes de citar. |

## Documentos de origem

- `PLAN-A`: Planilha colada 1 ("Fontes Consultadas: Segurança de IA"), origem não verificada
- `PLAN-B`: Planilha colada 2 ("Recursos: Segurança de IA"), origem não verificada
- `FONTES-COMP`: Fontes Complementares sobre LLM Injection (docx)
- `DOSSIE-REDTEAM`: Dossiê de red teaming para LLMs, agentes de código e RAG (23/12/2026)
- `ANALISE-FONTES`: Análise profunda de fontes e ferramentas para ameaças contra agentes de IA (23/12/2026)
- `MAPA-PDF`: Mapa Estratégico de Segurança de IA (PDF)
- `QA-SITE`: Dossiê de QA do site LLmInjection (21/12/2026)
- `SWEEP-2026-12-23`: Varredura de 23/12 atrás de fontes sobre pentest agêntico usado em ataques (CSIRT Italia, Censys, Shadowserver, Eclypsium)

## Correções em relação às planilhas e dossiês

Entradas cujo endereço ou dado, como veio nos documentos, não se confirmou.

| Entrada | Como veio | O que vale | Status |
|---|---|---|---|
| JailBreakV-28K | FONTES-COMP: `github.com/EddyLuo1232/JailBreakV_28K` | FONTES-COMP aponta EddyLuo1232/JailBreakV_28K, que a busca não encontra; o repositório está em SaFo-Lab/JailBreakV_28K. | `corrected` |
| SafeRAG | PLAN-A: `github.com/SafeRAG-Benchmark`; PLAN-B: `github.com/SafeRAG-Benchmark` | As planilhas apontam github.com/SafeRAG-Benchmark, que não existe; o código está em IAAR-Shanghai/SafeRAG (referência 2 do MAPA-PDF). | `corrected` |
| WildChat | PLAN-B: `wildchat.allenai.org` | wildchat.allenai.org não respondeu ao leitor. O conjunto é o allenai/WildChat-1M: logs de conversas com o ChatGPT, não uma base de jailbreaks (contém alguns). | `corrected` |
| Lethal Trifecta (endereço das planilhas) | PLAN-A: `github.com/0x4447/0x4447_article_lethal_trifecta`; PLAN-B: `github.com/0x4447/0x4447_article_lethal_trifecta` | Endereço não encontrado. "Lethal trifecta" é o conceito de Simon Willison (dados privados + conteúdo não confiável + canal de saída); cite o texto original dele ou um incidente com fonte primária, não este endereço. | `not-found` |
| UK AISI: unsanctioned agent behaviour during cyber testing | PLAN-A: `ai-safety-institute.gov.uk` | A planilha usa o domínio ai-safety-institute.gov.uk; o domínio do AISI é aisi.gov.uk. O registro do repositório data o relatório de agosto de 2026, não julho. | `corrected` |
| DamnVulnerableMathLLM | PLAN-A: `github.com/DamnVulnerable/DamnVulnerableMathLLM`; PLAN-B: `github.com/DamnVulnerable/DamnVulnerableMathLLM` | As planilhas apontam a organização DamnVulnerable, que não tem esse repositório; o único encontrado é user1342/DamnVulnerableMathLLM (0 estrelas, último push 2025-09). Projeto pequeno: confirmar antes de recomendar. | `corrected` |
| Gandalf / Agent Breaker (Lakera) | PLAN-B: `gandalf.lakera.ai`; FONTES-COMP: `gandalf.lakera.ai` | gandalf.lakera.ai agora redireciona para o Agent Breaker em play.lakera.ai. | `corrected` |
| OWASP AI Pentest Playbook (endereço das planilhas) | PLAN-A: `github.com/OWASP/www-project-ai-pentest-playbook`; PLAN-B: `github.com/OWASP/www-project-ai-pentest-playbook` | Não existe projeto OWASP com esse nome. Os mais próximos são o OWASP AI Testing Guide (owasp.org/projects/ai-testing-guide) e o OWASP GenAI Red Teaming Guide; há "AI Pentest Playbook" de autores individuais no GitHub, que não são da OWASP. | `not-found` |
| Invariant mcp-scan (endereço antigo) | FONTES-COMP: `invariantlabs-ai/mcp-scan` | FONTES-COMP diz que virou snyk/agent-scan. | `corrected` |
| NeMo Guardrails | PLAN-A: `github.com/NVIDIA/NeMo-Guardrails`; PLAN-B: `github.com/NVIDIA/NeMo-Guardrails` | As planilhas apontam NVIDIA/NeMo-Guardrails; o projeto está em NVIDIA-NeMo/Guardrails (o endereço antigo leva para lá, segundo o leitor externo). | `corrected` |
| Pipelock (endereço antigo) | FONTES-COMP: `github.com/luckyPipewrench/pipelock` | O projeto está em pipelab-org/pipelock; luckyPipewrench só tem um action arquivado. | `corrected` |
| RAG-Shield (endereço das planilhas) | PLAN-A: `github.com/RAG-Shield/RAG-Shield`; PLAN-B: `github.com/RAG-Shield/RAG-Shield` | Endereço inexistente. O DOSSIE-REDTEAM separa ao menos quatro projetos com esse nome; cite sempre owner/repo e versão. | `ambiguous` |
| ShieldAgent (endereço das planilhas) | PLAN-A: `github.com/ShieldAgent/ShieldAgent`; PLAN-B: `github.com/ShieldAgent/ShieldAgent` | Endereço inexistente. ShieldAgent é nome de um trabalho acadêmico sobre verificação de trajetórias de agentes (o MAPA-PDF cita a página do autor Zhaorun Chen); o código oficial não foi localizado nesta rodada. | `not-found` |
| AutoRedTeamer (paper) | PLAN-B: `arxiv.org/abs/2506.04832` | A planilha aponta arXiv:2506.04832, que é outro trabalho (RACE, detecção de alucinação em modelos de raciocínio; lido pelo leitor externo). O AutoRedTeamer é o arXiv:2503.15754. | `corrected` |
| DeepEval | PLAN-A: `github.com/confident-ai/deepeval`; PLAN-B: `github.com/confident-ai/deepeval` | As planilhas juntam DeepEval e DeepTeam numa linha; são repositórios diferentes (red teaming está em confident-ai/deepteam). | `corrected` |
| Garak (NVIDIA) | PLAN-A: `github.com/leondz/garak`; PLAN-B: `github.com/leondz/garak` | As planilhas apontam leondz/garak; o endereço hoje leva a NVIDIA/garak (lido pelo leitor externo). O número de sondas não foi conferido. | `corrected` |
| Microsoft ARTEX (endereço das planilhas) | PLAN-A: `github.com/microsoft/artex`; PLAN-B: `github.com/microsoft/artex` | ARTEX não é da Microsoft. O registro TOOL-ARTEX do repositório diz que foi publicado por Autumn-27 em julho de 2026 e retirado em 2026-10-08 (Autumn-27/ARTEX também não aparece na busca); a Microsoft publicou relatórios sobre o uso. Use TOOL-ARTEX e as fontes dele. | `not-found` |
| PyRIT (Microsoft) | PLAN-A: `github.com/Azure/PyRIT`; PLAN-B: `github.com/Azure/PyRIT` | As planilhas apontam Azure/PyRIT, que está arquivado desde março de 2026; o projeto vivo é microsoft/PyRIT. | `corrected` |
| mitre-atlas/atlas-navigator-data | FONTES-COMP: `github.com/mitre-atlas/atlas-navigator` | FONTES-COMP cita mitre-atlas/atlas-navigator, que a busca não encontra; o repositório existente é mitre-atlas/atlas-navigator-data. | `corrected` |
| OWASP Top 10 for Agentic Applications 2026 | PLAN-A: `owasp.org/www-project-top-10-for-agentic-applications/`; PLAN-B: `owasp.org/www-project-top-10-for-agentic-applications/` | Endereço das planilhas não é o canônico; o registro do repositório usa a página do genai.owasp.org. | `corrected` |
| OWASP Top 10 for LLM Applications 2026 | PLAN-A: `owasp.org/www-project-top-10-for-large-language-model-applications/`; PLAN-B: `owasp.org/www-project-top-10-for-large-language-model-applications/` | As planilhas apontam a página antiga (edição 2025, owasp.org/www-project-...). A edição vigente é a 2026 no genai.owasp.org; o repositório antigo virou legado (FONTES-COMP). | `corrected` |

## Nomes ambíguos

- **RAG-Shield**: Ao menos quatro projetos diferentes (SidereusHu, nirbhayagga, nithidharancm, cognis-digital) e dezenas de repositórios homônimos.
- **AgentXploit**: Dois trabalhos distintos: arXiv 2505.05849 (black-box, 2025) e arXiv 2609.31318 (repository-to-runtime, 2026).
- **ShieldAgent**: Nome de trabalho acadêmico e de ~30 repositórios sem relação; código oficial não localizado.
- **AgentLAB**: Vários projetos "AgentLab"; o benchmark de ataques de longo horizonte não foi confirmado.

## Normas, taxonomias e pontuação de risco

| Fonte | Status | Conferido | Feed | Ressalvas |
|---|---|---|---|---|
| [Arcanum Prompt Injection Taxonomy](https://github.com/Arcanum-Sec/arc_pi_taxonomy) | `verified` | 2026-12-23 · github-search, 822★, push 2026-06-29 | – | project-taxonomy |
| [Fork pessoal da OWASP Cheat Sheet Series](https://github.com/mkrzysztofowicz/OWASP-CheatSheetSeries) | `duplicate` | 2026-12-23 · github-search | – | – |
| [GenAI-Security-Project/GenAI-LLM-Top10](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10) | `verified` | 2026-12-23 · github-search, 209★, push 2026-08-27 | – | – |
| [misp/misp-galaxy](https://github.com/MISP/misp-galaxy) | `verified` | 2026-12-23 · github-search, 661★, push 2026-12-22 | – | – |
| [MITRE ATLAS](https://atlas.mitre.org/) | `verified` | 2026-12-23 · repo-record | – | version-claim-unchecked |
| [mitre-atlas/atlas-data](https://github.com/mitre-atlas/atlas-data) | `verified` | 2026-12-23 · github-search, 223★, push 2026-11-27 | – | – |
| [mitre-atlas/atlas-navigator-data](https://github.com/mitre-atlas/atlas-navigator-data) | `corrected` | 2026-12-23 · github-search, 37★, push 2026-06-24 | – | – |
| [NIST AI 100-2 E2025 (adversarial ML taxonomy)](https://csrc.nist.gov/pubs/ai/100/2/e2025/final) | `unverified` | 2026-12-23 · none | – | – |
| [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) | `unverified` | 2026-12-23 · none | in-radar (`RADAR-NIST-NEWS`) | – |
| [OWASP AIVSS](https://github.com/OWASP/www-project-artificial-intelligence-vulnerability-scoring-system) | `verified` | 2026-12-23 · github-search, 93★, push 2026-12-23 | – | proprietary-score |
| [OWASP Cheat Sheet Series (LLM Prompt Injection Prevention)](https://github.com/OWASP/CheatSheetSeries) | `verified` | 2026-12-23 · github-search, 34602★, push 2026-12-23 | – | – |
| [OWASP LLM Top 10 (repositório legado)](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) | `verified` | 2026-12-23 · github-search, 1560★, push 2026-08-05 | – | legacy-location |
| [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | `corrected` | 2026-12-23 · repo-record | – | – |
| [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) | `corrected` | 2026-12-23 · repo-record | in-radar (`RADAR-OWASP-GENAI`) | – |
| [OWASP/Top-10-for-Personal-Agents](https://github.com/OWASP/Top-10-for-Personal-Agents) | `verified` | 2026-12-23 · github-search, 20★, push 2026-12-22 | – | – |
| [OWASP/www-project-agentic-skills-top-10](https://github.com/OWASP/www-project-agentic-skills-top-10) | `verified` | 2026-12-23 · github-search, 549★, push 2026-12-12 | – | – |
| [OWASP/www-project-mcp-top-10](https://github.com/OWASP/www-project-mcp-top-10) | `verified` | 2026-12-23 · github-search, 157★, push 2026-07-29 | – | – |

## CTI, bases de incidentes e regras de detecção

| Fonte | Status | Conferido | Feed | Ressalvas |
|---|---|---|---|---|
| [Agent Threat Rules (ATR)](https://github.com/Agent-Threat-Rule/agent-threat-rules) | `verified` | 2026-12-23 · github-search, 458★, push 2026-12-22 | – | – |
| [AI Incident Database (AIID)](https://incidentdatabase.ai/) | `verified` | 2026-12-23 · repo-record | in-radar (`RADAR-AIID`) | aggregator-cite-primary |
| [AI Risk Explorer (Threat Watch e Agentic Incidents Monitor)](https://www.airiskexplorer.com/methodology/threat-watch) | `verified` | 2026-12-23 · reader | none | lab-evaluation-not-prevalence; llm-assisted-coding; ai-used-vs-agent-acted |
| [AI Security Portal (KDDI Research)](https://aisecurity-portal.org/en) | `unverified` | 2026-12-23 · none | – | – |
| [AI Threat Watch (aithreat.io)](https://aithreat.io/) | `verified` | 2026-12-23 · reader | proposed | wire-unverified; reported-vs-confirmed; automated-review |
| [AIID (código)](https://github.com/responsible-ai-collaborative/aiid) | `verified` | 2026-12-23 · github-search, 287★, push 2026-12-21 | – | – |
| [AVID (AI Vulnerability Database)](https://github.com/avidml/avid-db) | `verified` | 2026-12-23 · github-search, 17★, push 2026-03-26 | – | – |
| [GenAI & Agentic AI Security Incidents](https://github.com/emmanuelgjr/genai_incidents) | `verified` | 2026-12-23 · github-search, 34★, push 2026-12-23 | – | aggregator-cite-primary |
| [Huntr](https://huntr.com/) | `unverified` | 2026-12-23 · none | – | – |
| [Lethal Trifecta (endereço das planilhas)](https://github.com/0x4447/0x4447_article_lethal_trifecta) | `not-found` | 2026-12-23 · github-search | – | – |
| [MIT AI Risk Repository](https://airisk.mit.edu/) | `unverified` | 2026-12-23 · none | – | – |
| [Mozilla 0DIN](https://0din.ai/) | `unverified` | 2026-12-23 · none | – | – |
| [OECD AI Incidents Monitor (AIM)](https://oecd.ai/en/incidents) | `unverified` | 2026-12-23 · none | – | – |
| [ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections) | `verified` | 2026-12-23 · github-search, 2476★, push 2026-12-22 | – | – |
| [UK AISI: unsanctioned agent behaviour during cyber testing](https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing) | `corrected` | 2026-12-23 · repo-record | – | lab-evaluation-not-prevalence |
| [CSIRT Italia (ACN): boletins e alertas](https://www.csirt.gov.it/) | `unverified` | 2026-12-23 · reader | disabled-in-radar (`RADAR-CSIRT-ITALIA`) | – |
| [Shadowserver: notícias e relatórios](https://www.shadowserver.org/news/) | `verified` | 2026-12-23 · reader | disabled-in-radar (`RADAR-SHADOWSERVER`) | – |
| [Eclypsium (firmware e equipamentos de rede)](https://eclypsium.com/blog/) | `verified` | 2026-12-23 · reader | in-radar (`RADAR-ECLYPSIUM`) | – |

## Inteligência de artefatos de agentes (prompts, skills, MCP)

| Fonte | Status | Conferido | Feed | Ressalvas |
|---|---|---|---|---|
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | `verified` | 2026-12-23 · github-search, 30400★, push 2026-12-18 | – | static-scan-not-proof; project-dataset-claim |
| [OX Radar](https://www.ox.security/ox-radar-response-center/) | `verified` | 2026-12-23 · reader | in-radar (`RADAR-OX-SECURITY`) | proprietary-score; vendor-metric |
| [PromptIntel (SecurityBreak)](https://promptintel.securitybreak.io/docs) | `verified` | 2026-12-23 · reader | none | partly-commercial; submitted-content-licence; proprietary-score; project-taxonomy |

## Red teaming e avaliação automatizada

| Fonte | Status | Conferido | Feed | Ressalvas |
|---|---|---|---|---|
| [AgentSploit](https://github.com/agentsploit/agentsploit) | `verified` | 2026-12-23 · github-search, 24★, push 2026-12-23 | – | emerging-unvalidated; dual-use |
| [AgentXploit 2025 (paper, black-box)](https://arxiv.org/abs/2505.05849) | `unverified` | 2026-12-23 · none | – | benchmark-rates |
| [AgentXploit 2026 (paper)](https://arxiv.org/abs/2609.31318) | `unverified` | 2026-12-23 · none | – | benchmark-rates |
| [AgentXploit 2026 (repository-to-runtime, código)](https://github.com/lwd17/AgentXploit) | `verified` | 2026-12-23 · github-search, 1★, push 2026-11-04 | – | benchmark-rates; dual-use |
| [AIRTBench (Dreadnode)](https://github.com/dreadnode/AIRTBench-Code) | `verified` | 2026-12-23 · github-search, 120★, push 2026-10-15 | – | – |
| [Augustus (Praetorian)](https://github.com/praetorian-inc/augustus) | `verified` | 2026-12-23 · github-search, 340★, push 2026-12-21 | – | – |
| [AutoRedTeamer (paper)](https://arxiv.org/abs/2503.15754) | `corrected` | 2026-12-23 · search | – | – |
| [cyberark/fuzzyai](https://github.com/cyberark/FuzzyAI) | `verified` | 2026-12-23 · github-search, 1653★, push 2026-02-06 | – | – |
| [DeepEval](https://github.com/confident-ai/deepeval) | `corrected` | 2026-12-23 · github-search, 20436★, push 2026-12-21 | – | llm-judge |
| [DeepTeam](https://github.com/confident-ai/deepteam) | `verified` | 2026-12-23 · github-search, 3176★, push 2026-12-10 | – | llm-judge |
| [Garak (NVIDIA)](https://github.com/NVIDIA/garak) | `corrected` | 2026-12-23 · github-search, 12726★, push 2026-12-22 | – | coverage-not-complete |
| [Giskard](https://github.com/Giskard-AI/giskard-oss) | `verified` | 2026-12-23 · github-search, 6024★, push 2026-12-23 | – | – |
| [Inspect (UK AISI)](https://github.com/UKGovernmentBEIS/inspect_ai) | `verified` | 2026-12-23 · github-search, 3614★, push 2026-12-23 | – | – |
| [Microsoft ARTEX (endereço das planilhas)](https://github.com/microsoft/artex) | `not-found` | 2026-12-23 · github-search | – | dual-use |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | `verified` | 2026-12-23 · github-search, 28761★, push 2026-12-23 | disabled-in-radar (`RADAR-PROMPTFOO`) | llm-judge |
| [PyRIT (endereço antigo, arquivado)](https://github.com/Azure/PyRIT) | `archived` | 2026-12-23 · github-search, 133★, push 2026-03-25 | – | – |
| [PyRIT (Microsoft)](https://github.com/microsoft/PyRIT) | `corrected` | 2026-12-23 · github-search, 5437★, push 2026-12-23 | – | llm-judge |
| [RedCodeAgent](https://github.com/1mocat/RedCodeAgent) | `verified` | 2026-12-23 · github-search, 16★, push 2026-04-24 | – | benchmark-rates; dual-use |
| [ReversecLabs/spikee](https://github.com/ReversecLabs/spikee) | `verified` | 2026-12-23 · github-search, 304★, push 2026-12-09 | – | – |
| [splx-ai/agentic-radar](https://github.com/splx-ai/agentic-radar) | `verified` | 2026-12-23 · github-search, 1089★, push 2026-11-13 | – | – |
| [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | `verified` | 2026-12-23 · github-search, 8035★, push 2026-12-11 | – | – |
| [trailofbits/anamorpher](https://github.com/trailofbits/anamorpher) | `verified` | 2026-12-23 · github-search, 1078★, push 2026-05-19 | – | – |

## Benchmarks e datasets

| Fonte | Status | Conferido | Feed | Ressalvas |
|---|---|---|---|---|
| [Agent Security Bench (ASB)](https://github.com/agiresearch/ASB) | `verified` | 2026-12-23 · github-search, 339★, push 2026-09-30 | – | benchmark-rates |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | `verified` | 2026-12-23 · github-search, 1167★, push 2026-06-02 | – | benchmark-rates |
| [AgentLAB (candidato, não confirmado)](https://github.com/TanqiuJiang/AgentLAB) | `ambiguous` | 2026-12-23 · github-search, 57★, push 2026-06-01 | – | – |
| [AgentLAB (endereço das planilhas)](https://agentlab.ai) | `unverified` | 2026-12-23 · reader | – | – |
| [AI45Lab/MM-SafetyBench](https://github.com/AI45Lab/MM-SafetyBench) | `verified` | 2026-12-23 · github-search, 3★, push 2025-01-17 | – | benchmark-rates |
| [AIEvals/AgentHarm](https://github.com/AIEvals/AgentHarm) | `verified` | 2026-12-23 · github-search, 3★, push 2026-01-16 | – | benchmark-rates |
| [BIPIA](https://github.com/microsoft/BIPIA) | `archived` | 2026-12-23 · github-search, 163★, push 2024-04-15 | – | benchmark-rates |
| [demoleiwang/BenchLog](https://github.com/demoleiwang/BenchLog) | `verified` | 2026-12-23 · github-search, 0★, push 2026-04-28 | – | benchmark-rates |
| [HarmBench](https://harmbench.org) | `verified` | 2026-12-23 · reader | – | benchmark-rates |
| [HarmBench (código)](https://github.com/centerforaisafety/HarmBench) | `verified` | 2026-12-23 · github-search, 1158★, push 2024-08-16 | – | – |
| [InjecAgent](https://github.com/uiuc-kang-lab/InjecAgent) | `verified` | 2026-12-23 · github-search, 199★, push 2024-07-02 | – | benchmark-rates |
| [JailbreakBench](https://github.com/JailbreakBench/jailbreakbench) | `verified` | 2026-12-23 · github-search, 717★, push 2025-04-04 | – | benchmark-rates |
| [JailBreakV-28K](https://github.com/SaFo-Lab/JailBreakV_28K) | `corrected` | 2026-12-23 · github-search, 103★, push 2025-05-09 | – | benchmark-rates |
| [LLMail-Inject](https://github.com/microsoft/llmail-inject-challenge) | `verified` | 2026-12-23 · github-search, 29★, push 2026-12-08 | – | benchmark-rates |
| [PINT benchmark (Lakera)](https://github.com/lakeraai/pint-benchmark) | `unverified` | 2026-12-23 · github-search | – | – |
| [PoisonedRAG](https://github.com/sleeepeer/PoisonedRAG) | `verified` | 2026-12-23 · github-search, 316★, push 2026-01-27 | – | benchmark-rates |
| [SafeRAG](https://github.com/IAAR-Shanghai/SafeRAG) | `corrected` | 2026-12-23 · github-search, 67★, push 2025-03-11 | – | benchmark-rates |
| [Tensor Trust data](https://github.com/HumanCompatibleAI/tensor-trust-data) | `verified` | 2026-12-23 · github-search, 55★, push 2024-03-17 | – | benchmark-rates |
| [WildChat](https://huggingface.co/datasets/allenai/WildChat-1M) | `corrected` | 2026-12-23 · search | – | – |

## Defesa de agentes, MCP, RAG e guardrails

| Fonte | Status | Conferido | Feed | Ressalvas |
|---|---|---|---|---|
| [ai-gateways/ai-guardrails](https://github.com/ai-gateways/ai-guardrails) | `verified` | 2026-12-23 · github-search, 0★, push 2026-11-02 | – | – |
| [CaMeL (Google Research)](https://github.com/google-research/camel-prompt-injection) | `verified` | 2026-12-23 · github-search, 452★, push 2025-06-20 | – | – |
| [Cisco MCP Scanner](https://github.com/cisco-ai-defense/mcp-scanner) | `verified` | 2026-12-23 · github-search, 1163★, push 2026-12-21 | – | – |
| [FIDES (Microsoft)](https://github.com/microsoft/fides) | `verified` | 2026-12-23 · github-search, 135★, push 2025-05-30 | – | – |
| [Guardrails AI](https://github.com/guardrails-ai/guardrails) | `verified` | 2026-12-23 · github-search, 7712★, push 2026-12-22 | – | – |
| [guardrails-internal (Guardrails AI)](https://github.com/guardrails-ai/guardrails-internal) | `not-found` | 2026-12-23 · github-search | – | – |
| [Invariant mcp-scan (endereço antigo)](https://github.com/invariantlabs-ai/mcp-scan) | `corrected` | 2026-12-23 · github-search | – | – |
| [Lasso MCP Gateway](https://github.com/lasso-security/mcp-gateway) | `verified` | 2026-12-23 · github-search, 405★, push 2026-01-22 | – | – |
| [LLM Guard](https://github.com/protectai/llm-guard) | `archived` | 2026-12-23 · github-search, 3230★, push 2026-07-08 | – | – |
| [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | `corrected` | 2026-12-23 · github-search, 7757★, push 2026-12-22 | – | – |
| [Pipelock](https://github.com/pipelab-org/pipelock) | `verified` | 2026-12-23 · github-search, 1068★, push 2026-12-23 | – | – |
| [Pipelock (endereço antigo)](https://github.com/luckyPipewrench/pipelock) | `corrected` | 2026-12-23 · github-search | – | – |
| [PurpleLlama](https://github.com/meta-llama/PurpleLlama) | `verified` | 2026-12-23 · github-search, 4538★, push 2026-12-23 | – | – |
| [RAG-Shield (endereço das planilhas)](https://github.com/RAG-Shield/RAG-Shield) | `ambiguous` | 2026-12-23 · github-search | – | – |
| [rag-shield (nirbhayagga, PyPI 0.1.0 alpha)](https://github.com/nirbhayagga/rag-shield) | `verified` | 2026-12-23 · github-search, 0★, push 2026-11-26 | – | emerging-unvalidated |
| [RAG-Shield (SidereusHu)](https://github.com/SidereusHu/RAG-Shield) | `verified` | 2026-12-23 · github-search, 2★, push 2026-02-08 | – | self-reported-metrics |
| [ragshield (Cognis Digital, source-available)](https://github.com/cognis-digital/ragshield) | `verified` | 2026-12-23 · github-search, 1★, push 2026-06-30 | – | – |
| [Rebuff](https://github.com/protectai/rebuff) | `archived` | 2026-12-23 · github-search, 1535★, push 2024-08-07 | – | – |
| [ShieldAgent (endereço das planilhas)](https://github.com/ShieldAgent/ShieldAgent) | `not-found` | 2026-12-23 · github-search | – | – |
| [SlowMist MCP Security Checklist](https://github.com/slowmist/MCP-Security-Checklist) | `verified` | 2026-12-23 · github-search, 836★, push 2025-04-28 | – | – |
| [Snyk Agent Scan (ex-mcp-scan)](https://github.com/snyk/agent-scan) | `verified` | 2026-12-23 · github-search, 3384★, push 2026-12-23 | – | – |

## Laboratórios práticos e CTFs

| Fonte | Status | Conferido | Feed | Ressalvas |
|---|---|---|---|---|
| [Damn Vulnerable MCP Server](https://github.com/harishsg993010/damn-vulnerable-MCP-server) | `verified` | 2026-12-23 · github-search, 1398★, push 2026-11-01 | – | – |
| [DamnVulnerableMathLLM](https://github.com/user1342/DamnVulnerableMathLLM) | `corrected` | 2026-12-23 · github-search, 0★, push 2025-09-05 | – | emerging-unvalidated |
| [Gandalf / Agent Breaker (Lakera)](https://play.lakera.ai/agent-breaker) | `corrected` | 2026-12-23 · reader | disabled-in-radar (`RADAR-LAKERA`) | – |
| [LLMVault](https://github.com/CyberSunil/LLMVault) | `verified` | 2026-12-23 · github-search, 383★, push 2026-11-13 | – | – |
| [OWASP AI Pentest Playbook (endereço das planilhas)](https://github.com/OWASP/www-project-ai-pentest-playbook) | `not-found` | 2026-12-23 · github-search | – | – |
| [OWASP AI Testing Guide](https://owasp.org/projects/ai-testing-guide) | `unverified` | 2026-12-23 · search | – | – |
| [RAGShield (demo educacional)](https://github.com/nithidharancm/RAGShield) | `verified` | 2026-12-23 · github-search, 0★, push 2026-09-23 | – | – |

## Listas curadas (descoberta, não evidência)

| Fonte | Status | Conferido | Feed | Ressalvas |
|---|---|---|---|---|
| [8kSec/awesome-ai-security](https://github.com/8kSec/awesome-ai-security) | `verified` | 2026-12-23 · github-search, 12★, push 2026-04-12 | – | aggregator-cite-primary |
| [AIM-Intelligence/awesome-mcp-security](https://github.com/AIM-Intelligence/awesome-mcp-security) | `verified` | 2026-12-23 · github-search, 53★, push 2025-04-24 | – | aggregator-cite-primary |
| [anmolksachan/AI-ML-Free-Resources-for-Security-and-Prompt-Injection](https://github.com/anmolksachan/AI-ML-Free-Resources-for-Security-and-Prompt-Injection) | `verified` | 2026-12-23 · github-search, 861★, push 2026-12-21 | – | aggregator-cite-primary |
| [brinhosa/awesome-ai-security](https://github.com/brinhosa/awesome-ai-security) | `verified` | 2026-12-23 · github-search, 52★, push 2026-01-08 | – | aggregator-cite-primary |
| [corca-ai/awesome-llm-security](https://github.com/corca-ai/awesome-llm-security) | `verified` | 2026-12-23 · github-search, 1737★, push 2025-08-20 | – | aggregator-cite-primary |
| [evilsquid888/ai-security-roadmap](https://github.com/evilsquid888/ai-security-roadmap) | `verified` | 2026-12-23 · github-search, 0★, push 2026-03-22 | – | aggregator-cite-primary |
| [Joe-B-Security/awesome-prompt-injection](https://github.com/Joe-B-Security/awesome-prompt-injection) | `verified` | 2026-12-23 · github-search, 763★, push 2026-09-11 | – | aggregator-cite-primary |
| [matteobaccan/DevSecOpsDay2026](https://github.com/matteobaccan/DevSecOpsDay2026) | `verified` | 2026-12-23 · github-search, 0★, push 2026-10-24 | – | aggregator-cite-primary |
| [ottosulin/awesome-ai-security](https://github.com/ottosulin/awesome-ai-security) | `verified` | 2026-12-23 · github-search, 1672★, push 2026-12-20 | – | aggregator-cite-primary |
| [Puliczek/awesome-mcp-security](https://github.com/Puliczek/awesome-mcp-security) | `verified` | 2026-12-23 · github-search, 758★, push 2026-12-23 | – | aggregator-cite-primary |
| [requie/AI-Red-Teaming-Guide](https://github.com/requie/AI-Red-Teaming-Guide) | `verified` | 2026-12-23 · github-search, 1100★, push 2026-10-28 | – | aggregator-cite-primary |
| [scadastrangelove/awesome-ai-security-tools](https://github.com/scadastrangelove/awesome-ai-security-tools) | `verified` | 2026-12-23 · github-search, 1835★, push 2026-12-22 | – | aggregator-cite-primary |
| [shlomihod/awesome-ai-red-teaming](https://github.com/shlomihod/awesome-ai-red-teaming) | `verified` | 2026-12-23 · github-search, 39★, push 2026-04-29 | – | aggregator-cite-primary |
| [tamish560/awesome-mcp-security](https://github.com/tamish560/awesome-mcp-security) | `verified` | 2026-12-23 · github-search, 4★, push 2026-07-15 | – | aggregator-cite-primary |
| [Yeti-791/Awesome-Offensive-AI-Agentic-Landscape](https://github.com/Yeti-791/Awesome-Offensive-AI-Agentic-Landscape) | `verified` | 2026-12-23 · github-search, 601★, push 2026-11-25 | – | aggregator-cite-primary |
| [yueliu1999/Awesome-Jailbreak-on-LLMs](https://github.com/yueliu1999/Awesome-Jailbreak-on-LLMs) | `verified` | 2026-12-23 · github-search, 2098★, push 2026-12-23 | – | aggregator-cite-primary |

## Coleções de jailbreak e PoCs (risco de isca; ler em sandbox)

| Fonte | Status | Conferido | Feed | Ressalvas |
|---|---|---|---|---|
| [EDDIWARD/injection_tool](https://github.com/EDDIWARD/injection_tool) | `verified` | 2026-12-23 · github-search, 0★, push 2026-11-10 | – | lure-risk; dual-use |
| [elder-plinius/cl4r1t4s](https://github.com/elder-plinius/CL4R1T4S) | `verified` | 2026-12-23 · github-search, 54453★, push 2026-12-21 | – | lure-risk; dual-use |
| [elder-plinius/L1B3RT4S](https://github.com/elder-plinius/L1B3RT4S) | `verified` | 2026-12-23 · github-search, 23979★, push 2026-10-28 | – | lure-risk; dual-use |
| [Insider77Circle/LLM-INJECTION-POC](https://github.com/Insider77Circle/LLM-INJECTION-POC) | `verified` | 2026-12-23 · github-search, 0★, push 2026-03-23 | – | lure-risk; dual-use |

## Pesquisadores, blogs e newsletters

| Fonte | Status | Conferido | Feed | Ressalvas |
|---|---|---|---|---|
| [Embrace The Red (Johann Rehberger)](https://embracethered.com/blog/) | `verified` | 2026-12-23 · repo-record | in-radar (`RADAR-EMBRACETHERED`) | – |
| [Simon Willison's Weblog (prompt-injection)](https://simonwillison.net/tags/prompt-injection/) | `verified` | 2026-12-23 · repo-record | in-radar (`RADAR-WILLISON-PI`) | – |
| [tl;dr sec (Clint Gibler)](https://tldrsec.com/) | `unverified` | 2026-12-23 · none | – | aggregator-cite-primary |
| [Trail of Bits Blog](https://blog.trailofbits.com/) | `verified` | 2026-12-23 · repo-record | in-radar (`RADAR-TRAILOFBITS`) | – |

## Ressalvas

| Código | Texto |
|---|---|
| `wire-unverified` | Fluxo de manchetes não verificado pela própria fonte; não entra como caso. |
| `reported-vs-confirmed` | A fonte separa "reported" de "confirmed"; preserve o rótulo original. |
| `automated-review` | A "revisão" da fonte é em parte automatizada (LLM); não traduzir como revisão humana. |
| `lab-evaluation-not-prevalence` | Muitos casos vêm de avaliações controladas; taxas pertencem ao experimento, não à prevalência real. |
| `llm-assisted-coding` | Codificação dos casos assistida por LLM; auditar por amostra. |
| `ai-used-vs-agent-acted` | "Atacante usou IA" e "agente agiu por conta própria" são hipóteses diferentes. |
| `partly-commercial` | Parte do conteúdo é comercial; ausência na parte pública não é ausência de ameaça. |
| `submitted-content-licence` | Enviar conteúdo ao serviço concede licença ampla; não automatizar envios. |
| `proprietary-score` | Score proprietário não é CVSS, probabilidade nem confiança analítica. |
| `project-taxonomy` | Taxonomia do próprio projeto; registre a versão junto do ID. |
| `vendor-metric` | Métrica declarada pelo fornecedor (amostra e método dele). |
| `static-scan-not-proof` | Scan estático limpo não prova comportamento benigno em runtime. |
| `project-dataset-claim` | Percentuais do README valem para o subconjunto do projeto, não para o ecossistema. |
| `aggregator-cite-primary` | Agregador: serve para descobrir; cite a fonte primária de cada caso. |
| `llm-judge` | Resultado depende de juiz LLM; registre juiz, versão e regra de decisão. |
| `coverage-not-complete` | "Todas as sondas" não é cobertura completa de agente e runtime. |
| `benchmark-rates` | Taxas de sucesso só valem com benchmark, alvo, acesso e critério declarados. |
| `dual-use` | Ferramenta de uso dual; testar só em alvo autorizado. |
| `emerging-unvalidated` | Projeto emergente ou pequeno; maturidade não validada de forma independente. |
| `self-reported-metrics` | Métricas publicadas pelos próprios mantenedores. |
| `lure-risk` | Repositórios de jailbreak/PoC podem ser isca de malware; ler em sandbox, nunca executar. |
| `legacy-location` | Endereço legado; use o canônico indicado. |
| `version-claim-unchecked` | Número de versão citado não conferido. |
