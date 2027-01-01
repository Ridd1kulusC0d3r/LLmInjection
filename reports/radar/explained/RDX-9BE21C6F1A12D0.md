# CVE-2026-163493: StarRocks mcp-server-starrocks before 0.5.0 contains an eval injection vulnerability in the query_and_plotly_chart tool that allows attacker

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://nvd.nist.gov/vuln/detail/CVE-2026-163493>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-9BE21C6F1A12D0` · 67 pontos |
| Publicado / coletado | 2026-12-31 / 2026-12-31 |
| Publicadores | NIST |
| Tipo | vulnerability |
| Admiralty | A2 |
| Status de evidência | reported |
| Confiança automática | low |
| Técnicas (automático) | LLMI-T008, LLMI-T002 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_9BE21C6F1A12D0(["CVE-2026-163493: StarRocks mcp-server-starrocks before 0.5.0"])
  nPUB_NIST["NIST (A)"]
  nID_CVE_2026_163493>"CVE-2026-163493"]
  nLLMI_T008{{"LLMI-T008 Agent Tool Misuse"}}
  nFW_ASI02_2026["OWASP Agentic Top 10 ASI02:2026"]
  nFW_AML_T0053["MITRE ATLAS AML.T0053"]
  nLLMI_T002{{"LLMI-T002 Indirect Prompt Injection"}}
  nFW_LLM01_2026["OWASP LLM Top 10 LLM01:2026"]
  nFW_AML_T0051_001["MITRE ATLAS AML.T0051.001"]
  nDET_AI_061[["DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud "]]
  nDET_AI_070[["DET-AI-070 Instruction-Like Text Planted in Identity-Provide"]]
  nDET_AI_056[["DET-AI-056 Unauthenticated or Unexpected Call to an AI Platf"]]
  nDET_AI_063[["DET-AI-063 Target Response Solicits AI Agent Identity, Promp"]]
  nDET_AI_064[["DET-AI-064 AI Agent Sends Its Own Configuration or Host Iden"]]
  nDET_AI_067[["DET-AI-067 Coding Agent Adds a Git Remote or Pushes All Refs"]]
  nINCIDENT_ARXIV_ADSH_ATTACKER_HARNESS_2026_12("INCIDENT-ARXIV-ADSH-ATTACKER-HARNESS-2026-12 ADSH: a decisio")
  nINCIDENT_MSFT_AI_CI_WORKFLOW_INJECTION_2026("INCIDENT-MSFT-AI-CI-WORKFLOW-INJECTION-2026 AI GitHub workfl")
  nINCIDENT_CAPSULE_PIPELEAK_AGENTFORCE_2026_04("INCIDENT-CAPSULE-PIPELEAK-AGENTFORCE-2026-04 PipeLeak: a pub")
  nINCIDENT_ATLAS_CS0055("INCIDENT-ATLAS-CS0055 AI ClickFix: Hijacking Computer-Use Ag")
  nCTRL_CONTEXTUAL_AUTHZ[("CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization")]
  nCTRL_DATAFLOW_TAINT[("CTRL-DATAFLOW-TAINT Data-Flow Provenance and Taint Policy")]
  nCTRL_EGRESS_POLICY[("CTRL-EGRESS-POLICY AI Egress Policy")]
  nCTRL_HUMAN_CHECKPOINT[("CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actio")]
  nFCAT_SNYK_AGENT_SCAN["Snyk Agent Scan (ex-mcp-scan)"]
  nFCAT_CISCO_MCP_SCANNER["Cisco MCP Scanner"]
  nFCAT_NVIDIA_SKILLSPECTOR["NVIDIA/SkillSpector"]
  nPUB_NIST -->|publica| nRDX_9BE21C6F1A12D0
  nRDX_9BE21C6F1A12D0 -->|cita| nID_CVE_2026_163493
  nRDX_9BE21C6F1A12D0 -->|relacionada (automática)| nLLMI_T008
  nLLMI_T008 -->|mapeia para| nFW_ASI02_2026
  nLLMI_T008 -->|mapeia para| nFW_AML_T0053
  nRDX_9BE21C6F1A12D0 -->|relacionada (automática)| nLLMI_T002
  nLLMI_T002 -->|mapeia para| nFW_LLM01_2026
  nLLMI_T002 -->|mapeia para| nFW_AML_T0051_001
  nDET_AI_061 -->|detecta| nLLMI_T002
  nDET_AI_061 -->|detecta| nLLMI_T008
  nDET_AI_070 -->|detecta| nLLMI_T002
  nDET_AI_070 -->|detecta| nLLMI_T008
  nDET_AI_056 -->|detecta| nLLMI_T008
  nDET_AI_063 -->|detecta| nLLMI_T002
  nDET_AI_064 -->|detecta| nLLMI_T002
  nDET_AI_067 -->|detecta| nLLMI_T002
  nINCIDENT_ARXIV_ADSH_ATTACKER_HARNESS_2026_12 -->|demonstra| nLLMI_T002
  nINCIDENT_ARXIV_ADSH_ATTACKER_HARNESS_2026_12 -->|demonstra| nLLMI_T008
  nINCIDENT_MSFT_AI_CI_WORKFLOW_INJECTION_2026 -->|demonstra| nLLMI_T002
  nINCIDENT_MSFT_AI_CI_WORKFLOW_INJECTION_2026 -->|demonstra| nLLMI_T008
  nINCIDENT_CAPSULE_PIPELEAK_AGENTFORCE_2026_04 -->|demonstra| nLLMI_T002
  nINCIDENT_CAPSULE_PIPELEAK_AGENTFORCE_2026_04 -->|demonstra| nLLMI_T008
  nINCIDENT_ATLAS_CS0055 -->|demonstra| nLLMI_T002
  nINCIDENT_ATLAS_CS0055 -->|demonstra| nLLMI_T008
  nLLMI_T008 -->|mitigada por| nCTRL_CONTEXTUAL_AUTHZ
  nLLMI_T002 -->|mitigada por| nCTRL_DATAFLOW_TAINT
  nLLMI_T002 -->|mitigada por| nCTRL_EGRESS_POLICY
  nLLMI_T002 -->|mitigada por| nCTRL_HUMAN_CHECKPOINT
  nFCAT_SNYK_AGENT_SCAN -->|testa| nRDX_9BE21C6F1A12D0
  nFCAT_CISCO_MCP_SCANNER -->|testa| nRDX_9BE21C6F1A12D0
  nFCAT_NVIDIA_SKILLSPECTOR -->|testa| nRDX_9BE21C6F1A12D0
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_9BE21C6F1A12D0 lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T008,nLLMI_T002 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_061,nDET_AI_070,nDET_AI_056,nDET_AI_063,nDET_AI_064,nDET_AI_067 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nINCIDENT_ARXIV_ADSH_ATTACKER_HARNESS_2026_12,nINCIDENT_MSFT_AI_CI_WORKFLOW_INJECTION_2026,nINCIDENT_CAPSULE_PIPELEAK_AGENTFORCE_2026_04,nINCIDENT_ATLAS_CS0055 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_CONTEXTUAL_AUTHZ,nCTRL_DATAFLOW_TAINT,nCTRL_EGRESS_POLICY,nCTRL_HUMAN_CHECKPOINT control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_NIST source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_ASI02_2026,nFW_AML_T0053,nFW_LLM01_2026,nFW_AML_T0051_001 framework
  classDef identifier fill:#ffecec,stroke:#a02d2d
  class nID_CVE_2026_163493 identifier
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_SNYK_AGENT_SCAN,nFCAT_CISCO_MCP_SCANNER,nFCAT_NVIDIA_SKILLSPECTOR tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “StarRocks mcp-server-starrocks before 0.5.0 contains an eval injection vulnerability in the query_and_plotly_chart tool that allows attackers to execute code by supplying a crafted plotly_expr argument. Attackers can bypass validate_plotly_expr() by passing pandas DataFrame.eval by reference in trendline_options, including via prompt injection, to execute OS commands as the MCP server user.”
- Publicado em 2026-12-31 por NIST; coletado pelo radar em 2026-12-31.

## Como o avaliador leu

- Aprovado para explicação. Admiralty A2 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática low (nunca alta sem leitura humana).
- Corroboração por publicador: fonte única
- Tipo de evidência: vulnerabilidade com identificador público

## Onde se encaixa na taxonomia

- LLMI-T008 Agent Tool Misuse (termos: mcp, mcp server; tags do radar: agents-mcp): OWASP Agentic Top 10 2026 ASI02:2026, MITRE ATLAS AML.T0053
- LLMI-T002 Indirect Prompt Injection (termos: prompt injection; tags do radar: prompt-injection): OWASP LLM Top 10 2026 LLM01:2026, MITRE ATLAS AML.T0051.001, MITRE ATT&CK T1698

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: INCIDENT-ARXIV-ADSH-ATTACKER-HARNESS-2026-12 (ADSH: a decision harness lifts a weaker model's attack success against stronger agents); INCIDENT-MSFT-AI-CI-WORKFLOW-INJECTION-2026 (AI GitHub workflows: an agent file-read tool could expose the workflow API key, and in-the-wild injection attempts target AI triage bots); INCIDENT-CAPSULE-PIPELEAK-AGENTFORCE-2026-04 (PipeLeak: a public lead form steers a Salesforce Agentforce agent into emailing lead records (research, no CVE, disputed)); INCIDENT-ATLAS-CS0055 (AI ClickFix: Hijacking Computer-Use Agents Using ClickFix (AML.CS0055))
- Detecções que cobrem essas técnicas: DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud Metadata, Link-Local or Site-Local Address (N2); DET-AI-070 Instruction-Like Text Planted in Identity-Provider Log Fields Read by AI Agents (N2); DET-AI-056 Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint (N2); DET-AI-063 Target Response Solicits AI Agent Identity, Prompt or Config (N2); DET-AI-064 AI Agent Sends Its Own Configuration or Host Identity to a Target (N2); DET-AI-067 Coding Agent Adds a Git Remote or Pushes All Refs to a Non-Approved Host (N2)
- Controles que mitigam: CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization; CTRL-DATAFLOW-TAINT Data-Flow Provenance and Taint Policy; CTRL-EGRESS-POLICY AI Egress Policy; CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actions

## Para testar ou defender

- Snyk Agent Scan (ex-mcp-scan) (https://github.com/snyk/agent-scan)
- Cisco MCP Scanner (https://github.com/cisco-ai-defense/mcp-scanner)
- NVIDIA/SkillSpector (https://github.com/NVIDIA/SkillSpector)
- Agent Threat Rules (ATR) (https://github.com/Agent-Threat-Rule/agent-threat-rules)
- Augustus (Praetorian) (https://github.com/praetorian-inc/augustus)

## Lacunas e limites

- Ninguém abriu a fonte primária nesta etapa: o texto acima repete o feed, não confirma o fato.
- A relação com técnicas é automática, por termos e tags; um analista decide se é exata.
- Fonte única: procure um segundo publicador independente antes de citar como fato.

## Próximo passo do analista

- Abrir a fonte primária e conferir data, escopo, versão e a afirmação exata (docs/LIVING-INTELLIGENCE.md, checklist de promoção).
- Avaliar um registro em data/vulnerabilities.json para CVE-2026-163493.
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agents-mcp, ai-vulnerability, prompt-injection; termos: mcp server, prompt injection |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: NIST |
| E3 | Corroboração por publicador | info | fonte única |
| E4 | Tipo de evidência | info | vulnerabilidade com identificador público |
| E5 | Datas | pass | publicado 2026-12-31, coletado 2026-12-31 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: A |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T008, LLMI-T002 |

## Fontes do radar

- NVD CVE API 2.0: CVEs publicados com termos de IA (NIST, grau A, primary): <https://nvd.nist.gov/vuln/detail/CVE-2026-163493>
