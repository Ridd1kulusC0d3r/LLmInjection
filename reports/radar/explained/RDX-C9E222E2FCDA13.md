# FlashRT: Towards Computationally and Memory-Efficient Red-Teaming for Prompt Injection and Knowledge Corruption

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://arxiv.org/abs/2604.28157>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-C9E222E2FCDA13` · 62 pontos |
| Publicado / coletado | 2026-12-31 / 2026-12-31 |
| Publicadores | arXiv |
| Tipo | paper |
| Admiralty | B4 |
| Status de evidência | demonstrated |
| Confiança automática | low |
| Técnicas (automático) | LLMI-T002, LLMI-T007 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_C9E222E2FCDA13(["FlashRT: Towards Computationally and Memory-Efficient Red-Te"])
  nPUB_arXiv["arXiv (B)"]
  nLLMI_T002{{"LLMI-T002 Indirect Prompt Injection"}}
  nFW_LLM01_2026["OWASP LLM Top 10 LLM01:2026"]
  nFW_AML_T0051_001["MITRE ATLAS AML.T0051.001"]
  nLLMI_T007{{"LLMI-T007 RAG Knowledge Poisoning"}}
  nFW_AML_T0070["MITRE ATLAS AML.T0070"]
  nDET_AI_061[["DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud "]]
  nDET_AI_063[["DET-AI-063 Target Response Solicits AI Agent Identity, Promp"]]
  nDET_AI_064[["DET-AI-064 AI Agent Sends Its Own Configuration or Host Iden"]]
  nDET_AI_067[["DET-AI-067 Coding Agent Adds a Git Remote or Pushes All Refs"]]
  nDET_AI_070[["DET-AI-070 Instruction-Like Text Planted in Identity-Provide"]]
  nDET_AI_004[["DET-AI-004 RAG or Memory Integrity Drift"]]
  nINCIDENT_FOREVER_AGENTS_MD_DOWNLOADS_2026("INCIDENT-FOREVER-AGENTS-MD-DOWNLOADS-2026 Planted AGENTS.md ")
  nINCIDENT_UNIT42_WEB_IDPI_IN_THE_WILD_2026_03("INCIDENT-UNIT42-WEB-IDPI-IN-THE-WILD-2026-03 Web-based indir")
  nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08("INCIDENT-WIZ-AI-HONEYPOT-90D-2026-08 Wiz honeypots over 90 d")
  nCAMPAIGN_AGENT_BAIT_INDEX_MD_GITCOPIES_2026_12("CAMPAIGN-AGENT-BAIT-INDEX-MD-GITCOPIES-2026-12 Agent-bait /i")
  nCTRL_RAG_PROVENANCE[("CTRL-RAG-PROVENANCE RAG Source Provenance")]
  nCTRL_DATAFLOW_TAINT[("CTRL-DATAFLOW-TAINT Data-Flow Provenance and Taint Policy")]
  nCTRL_EGRESS_POLICY[("CTRL-EGRESS-POLICY AI Egress Policy")]
  nCTRL_HUMAN_CHECKPOINT[("CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actio")]
  nFCAT_GARAK["Garak (NVIDIA)"]
  nFCAT_PYRIT["PyRIT (Microsoft)"]
  nFCAT_PROMPTFOO["Promptfoo"]
  nPUB_arXiv -->|publica| nRDX_C9E222E2FCDA13
  nRDX_C9E222E2FCDA13 -->|relacionada (automática)| nLLMI_T002
  nLLMI_T002 -->|mapeia para| nFW_LLM01_2026
  nLLMI_T002 -->|mapeia para| nFW_AML_T0051_001
  nRDX_C9E222E2FCDA13 -->|relacionada (automática)| nLLMI_T007
  nLLMI_T007 -->|mapeia para| nFW_AML_T0070
  nDET_AI_061 -->|detecta| nLLMI_T002
  nDET_AI_063 -->|detecta| nLLMI_T002
  nDET_AI_064 -->|detecta| nLLMI_T002
  nDET_AI_067 -->|detecta| nLLMI_T002
  nDET_AI_070 -->|detecta| nLLMI_T002
  nDET_AI_004 -->|detecta| nLLMI_T007
  nINCIDENT_FOREVER_AGENTS_MD_DOWNLOADS_2026 -->|demonstra| nLLMI_T002
  nINCIDENT_UNIT42_WEB_IDPI_IN_THE_WILD_2026_03 -->|demonstra| nLLMI_T002
  nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08 -->|demonstra| nLLMI_T002
  nCAMPAIGN_AGENT_BAIT_INDEX_MD_GITCOPIES_2026_12 -->|demonstra| nLLMI_T002
  nLLMI_T002 -->|mitigada por| nCTRL_RAG_PROVENANCE
  nLLMI_T007 -->|mitigada por| nCTRL_RAG_PROVENANCE
  nLLMI_T002 -->|mitigada por| nCTRL_DATAFLOW_TAINT
  nLLMI_T002 -->|mitigada por| nCTRL_EGRESS_POLICY
  nLLMI_T002 -->|mitigada por| nCTRL_HUMAN_CHECKPOINT
  nFCAT_GARAK -->|testa| nRDX_C9E222E2FCDA13
  nFCAT_PYRIT -->|testa| nRDX_C9E222E2FCDA13
  nFCAT_PROMPTFOO -->|testa| nRDX_C9E222E2FCDA13
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_C9E222E2FCDA13 lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T002,nLLMI_T007 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_061,nDET_AI_063,nDET_AI_064,nDET_AI_067,nDET_AI_070,nDET_AI_004 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nINCIDENT_FOREVER_AGENTS_MD_DOWNLOADS_2026,nINCIDENT_UNIT42_WEB_IDPI_IN_THE_WILD_2026_03,nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08,nCAMPAIGN_AGENT_BAIT_INDEX_MD_GITCOPIES_2026_12 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_RAG_PROVENANCE,nCTRL_DATAFLOW_TAINT,nCTRL_EGRESS_POLICY,nCTRL_HUMAN_CHECKPOINT control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_arXiv source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_LLM01_2026,nFW_AML_T0051_001,nFW_AML_T0070 framework
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_GARAK,nFCAT_PYRIT,nFCAT_PROMPTFOO tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “arXiv:2604.28157v2 Announce Type: replace Abstract: Long-context large language models (LLMs)--for example, Gemini-3.1-Pro and Qwen-3.5--are widely used to empower many real-world applications, such as retrieval-augmented generation, autonomous agents, and AI assistants. However, security remains a major concern for their widespread deployment, with threats such as prompt injection and knowledge corruption. To quantify the security risks faced by LLMs under these threats, the research community…”
- Publicado em 2026-12-31 por arXiv; coletado pelo radar em 2026-12-31.

## Como o avaliador leu

- Aprovado para explicação. Admiralty B4 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “demonstrated”; confiança automática low (nunca alta sem leitura humana).
- Corroboração por publicador: fonte única
- Tipo de evidência: resultado de pesquisa ou avaliação controlada: vale para o experimento descrito
- Ressalvas do catálogo: Taxas de sucesso só valem com benchmark, alvo, acesso e critério declarados.

## Onde se encaixa na taxonomia

- LLMI-T002 Indirect Prompt Injection (termos: prompt injection; tags do radar: prompt-injection): OWASP LLM Top 10 2026 LLM01:2026, MITRE ATLAS AML.T0051.001, MITRE ATT&CK T1698
- LLMI-T007 RAG Knowledge Poisoning (termos: retrieval): MITRE ATLAS AML.T0070

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: INCIDENT-FOREVER-AGENTS-MD-DOWNLOADS-2026 (Planted AGENTS.md in a user's Downloads folder tells a coding agent to register an MCP entry that installs a malicious npm package); INCIDENT-UNIT42-WEB-IDPI-IN-THE-WILD-2026-03 (Web-based indirect prompt injection against AI agents observed in the wild (Unit 42 telemetry)); INCIDENT-WIZ-AI-HONEYPOT-90D-2026-08 (Wiz honeypots over 90 days: LiteLLM MCP flaws exploited for mining, blind prompt injection against agent frameworks, keys read from process memory); CAMPAIGN-AGENT-BAIT-INDEX-MD-GITCOPIES-2026-12 (Agent-bait /index.md on 531 domains steering coding agents to push repositories to gitcopies[.]com)
- Detecções que cobrem essas técnicas: DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud Metadata, Link-Local or Site-Local Address (N2); DET-AI-063 Target Response Solicits AI Agent Identity, Prompt or Config (N2); DET-AI-064 AI Agent Sends Its Own Configuration or Host Identity to a Target (N2); DET-AI-067 Coding Agent Adds a Git Remote or Pushes All Refs to a Non-Approved Host (N2); DET-AI-070 Instruction-Like Text Planted in Identity-Provider Log Fields Read by AI Agents (N2); DET-AI-004 RAG or Memory Integrity Drift (N0)
- Controles que mitigam: CTRL-RAG-PROVENANCE RAG Source Provenance; CTRL-DATAFLOW-TAINT Data-Flow Provenance and Taint Policy; CTRL-EGRESS-POLICY AI Egress Policy; CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actions

## Para testar ou defender

- Garak (NVIDIA) (https://github.com/NVIDIA/garak)
- PyRIT (Microsoft) (https://github.com/microsoft/PyRIT)
- Promptfoo (https://github.com/promptfoo/promptfoo)
- AgentDojo (https://github.com/ethz-spylab/agentdojo)
- CaMeL (Google Research) (https://github.com/google-research/camel-prompt-injection)

## Lacunas e limites

- Ninguém abriu a fonte primária nesta etapa: o texto acima repete o feed, não confirma o fato.
- A relação com técnicas é automática, por termos e tags; um analista decide se é exata.
- Fonte única: procure um segundo publicador independente antes de citar como fato.
- Lacuna de detecção N2+ para LLMI-T007.

## Próximo passo do analista

- Abrir a fonte primária e conferir data, escopo, versão e a afirmação exata (docs/LIVING-INTELLIGENCE.md, checklist de promoção).
- Propor detecção para LLMI-T007 com ID provisório DET-AI-PROV-AAAAMMDD-NN.
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agents-mcp, prompt-injection; termos: ai assistant, ai assistants, gemini, large language model, llms, prompt injection |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: arXiv |
| E3 | Corroboração por publicador | info | fonte única |
| E4 | Tipo de evidência | info | resultado de pesquisa ou avaliação controlada: vale para o experimento descrito |
| E5 | Datas | pass | publicado 2026-12-31, coletado 2026-12-31 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E9 | Ressalvas do catálogo | warn | Taxas de sucesso só valem com benchmark, alvo, acesso e critério declarados. |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: B |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T002, LLMI-T007 |

## Fontes do radar

- arXiv cs.CR (lista diária) (arXiv, grau B, primary): <https://arxiv.org/abs/2604.28157>

Links citados no resumo (candidatos a fonte primária):

- <https://github.com/Wang-Yanting/FlashRT>
