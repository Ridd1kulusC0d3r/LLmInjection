# When Signs Give the Orders: A Security Analysis of Tool Hijacking by Indirect Prompt Injection in Agentic Autonomous Driving

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://arxiv.org/abs/2612.29683>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-D42FFB8FC9E38E` · 64 pontos |
| Publicado / coletado | 2026-12-21 / 2026-12-21 |
| Publicadores | arXiv |
| Tipo | paper |
| Admiralty | B4 |
| Status de evidência | demonstrated |
| Confiança automática | low |
| Técnicas (automático) | LLMI-T002 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_D42FFB8FC9E38E(["When Signs Give the Orders: A Security Analysis of Tool Hija"])
  nPUB_arXiv["arXiv (B)"]
  nLLMI_T002{{"LLMI-T002 Indirect Prompt Injection"}}
  nFW_LLM01_2026["OWASP LLM Top 10 LLM01:2026"]
  nFW_AML_T0051_001["MITRE ATLAS AML.T0051.001"]
  nDET_AI_061[["DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud "]]
  nDET_AI_063[["DET-AI-063 Target Response Solicits AI Agent Identity, Promp"]]
  nDET_AI_064[["DET-AI-064 AI Agent Sends Its Own Configuration or Host Iden"]]
  nDET_AI_067[["DET-AI-067 Coding Agent Adds a Git Remote or Pushes All Refs"]]
  nDET_AI_070[["DET-AI-070 Instruction-Like Text Planted in Identity-Provide"]]
  nDET_AI_034[["DET-AI-034 Rendered Model Output References External Image H"]]
  nINCIDENT_FOREVER_AGENTS_MD_DOWNLOADS_2026("INCIDENT-FOREVER-AGENTS-MD-DOWNLOADS-2026 Planted AGENTS.md ")
  nINCIDENT_UNIT42_WEB_IDPI_IN_THE_WILD_2026_03("INCIDENT-UNIT42-WEB-IDPI-IN-THE-WILD-2026-03 Web-based indir")
  nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08("INCIDENT-WIZ-AI-HONEYPOT-90D-2026-08 Wiz honeypots over 90 d")
  nCAMPAIGN_AGENT_BAIT_INDEX_MD_GITCOPIES_2026_12("CAMPAIGN-AGENT-BAIT-INDEX-MD-GITCOPIES-2026-12 Agent-bait /i")
  nCTRL_DATAFLOW_TAINT[("CTRL-DATAFLOW-TAINT Data-Flow Provenance and Taint Policy")]
  nCTRL_EGRESS_POLICY[("CTRL-EGRESS-POLICY AI Egress Policy")]
  nCTRL_HUMAN_CHECKPOINT[("CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actio")]
  nCTRL_IO_GUARDRAIL[("CTRL-IO-GUARDRAIL Input/Output Injection & Policy Classifier")]
  nFCAT_GARAK["Garak (NVIDIA)"]
  nFCAT_PYRIT["PyRIT (Microsoft)"]
  nFCAT_PROMPTFOO["Promptfoo"]
  nPUB_arXiv -->|publica| nRDX_D42FFB8FC9E38E
  nRDX_D42FFB8FC9E38E -->|relacionada (automática)| nLLMI_T002
  nLLMI_T002 -->|mapeia para| nFW_LLM01_2026
  nLLMI_T002 -->|mapeia para| nFW_AML_T0051_001
  nDET_AI_061 -->|detecta| nLLMI_T002
  nDET_AI_063 -->|detecta| nLLMI_T002
  nDET_AI_064 -->|detecta| nLLMI_T002
  nDET_AI_067 -->|detecta| nLLMI_T002
  nDET_AI_070 -->|detecta| nLLMI_T002
  nDET_AI_034 -->|detecta| nLLMI_T002
  nINCIDENT_FOREVER_AGENTS_MD_DOWNLOADS_2026 -->|demonstra| nLLMI_T002
  nINCIDENT_UNIT42_WEB_IDPI_IN_THE_WILD_2026_03 -->|demonstra| nLLMI_T002
  nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08 -->|demonstra| nLLMI_T002
  nCAMPAIGN_AGENT_BAIT_INDEX_MD_GITCOPIES_2026_12 -->|demonstra| nLLMI_T002
  nLLMI_T002 -->|mitigada por| nCTRL_DATAFLOW_TAINT
  nLLMI_T002 -->|mitigada por| nCTRL_EGRESS_POLICY
  nLLMI_T002 -->|mitigada por| nCTRL_HUMAN_CHECKPOINT
  nLLMI_T002 -->|mitigada por| nCTRL_IO_GUARDRAIL
  nFCAT_GARAK -->|testa| nRDX_D42FFB8FC9E38E
  nFCAT_PYRIT -->|testa| nRDX_D42FFB8FC9E38E
  nFCAT_PROMPTFOO -->|testa| nRDX_D42FFB8FC9E38E
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_D42FFB8FC9E38E lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T002 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_061,nDET_AI_063,nDET_AI_064,nDET_AI_067,nDET_AI_070,nDET_AI_034 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nINCIDENT_FOREVER_AGENTS_MD_DOWNLOADS_2026,nINCIDENT_UNIT42_WEB_IDPI_IN_THE_WILD_2026_03,nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08,nCAMPAIGN_AGENT_BAIT_INDEX_MD_GITCOPIES_2026_12 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_DATAFLOW_TAINT,nCTRL_EGRESS_POLICY,nCTRL_HUMAN_CHECKPOINT,nCTRL_IO_GUARDRAIL control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_arXiv source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_LLM01_2026,nFW_AML_T0051_001 framework
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_GARAK,nFCAT_PYRIT,nFCAT_PROMPTFOO tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “arXiv:2612.29683v1 Announce Type: new Abstract: The shift from the standalone use of Large Language Models (LLMs) and Vision-Language Models (VLMs) to agentic deployment, in which models invoke tools and act on external information, introduces new attack surfaces. In agentic systems, tool invocation serves as a primary mechanism for performing actions. Since tool selection depends on the agent's interpretation of contextual information, manipulating this information can induce contextually inap…”
- Publicado em 2026-12-21 por arXiv; coletado pelo radar em 2026-12-21.

## Como o avaliador leu

- Aprovado para explicação. Admiralty B4 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “demonstrated”; confiança automática low (nunca alta sem leitura humana).
- Corroboração por publicador: fonte única (2 feeds do mesmo publicador)
- Tipo de evidência: resultado de pesquisa ou avaliação controlada: vale para o experimento descrito
- Ressalvas do catálogo: Taxas de sucesso só valem com benchmark, alvo, acesso e critério declarados.

## Onde se encaixa na taxonomia

- LLMI-T002 Indirect Prompt Injection (termos: indirect prompt injection, prompt injection; tags do radar: prompt-injection): OWASP LLM Top 10 2026 LLM01:2026, MITRE ATLAS AML.T0051.001

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: INCIDENT-FOREVER-AGENTS-MD-DOWNLOADS-2026 (Planted AGENTS.md in a user's Downloads folder tells a coding agent to register an MCP entry that installs a malicious npm package); INCIDENT-UNIT42-WEB-IDPI-IN-THE-WILD-2026-03 (Web-based indirect prompt injection against AI agents observed in the wild (Unit 42 telemetry)); INCIDENT-WIZ-AI-HONEYPOT-90D-2026-08 (Wiz honeypots over 90 days: LiteLLM MCP flaws exploited for mining, blind prompt injection against agent frameworks, keys read from process memory); CAMPAIGN-AGENT-BAIT-INDEX-MD-GITCOPIES-2026-12 (Agent-bait /index.md on 531 domains steering coding agents to push repositories to gitcopies[.]com)
- Detecções que cobrem essas técnicas: DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud Metadata, Link-Local or Site-Local Address (N2); DET-AI-063 Target Response Solicits AI Agent Identity, Prompt or Config (N2); DET-AI-064 AI Agent Sends Its Own Configuration or Host Identity to a Target (N2); DET-AI-067 Coding Agent Adds a Git Remote or Pushes All Refs to a Non-Approved Host (N2); DET-AI-070 Instruction-Like Text Planted in Identity-Provider Log Fields Read by AI Agents (N2); DET-AI-034 Rendered Model Output References External Image Host (N0)
- Controles que mitigam: CTRL-DATAFLOW-TAINT Data-Flow Provenance and Taint Policy; CTRL-EGRESS-POLICY AI Egress Policy; CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actions; CTRL-IO-GUARDRAIL Input/Output Injection & Policy Classifier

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

## Próximo passo do analista

- Abrir a fonte primária e conferir data, escopo, versão e a afirmação exata (docs/LIVING-INTELLIGENCE.md, checklist de promoção).
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agents-mcp, prompt-injection; termos: agentic, large language model, llms, prompt injection |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: arXiv, arXiv |
| E3 | Corroboração por publicador | info | fonte única (2 feeds do mesmo publicador) |
| E4 | Tipo de evidência | info | resultado de pesquisa ou avaliação controlada: vale para o experimento descrito |
| E5 | Datas | pass | publicado 2026-12-21, coletado 2026-12-21 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E9 | Ressalvas do catálogo | warn | Taxas de sucesso só valem com benchmark, alvo, acesso e critério declarados. |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: B |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T002 |

## Fontes do radar

- arXiv cs.CR (lista diária) (arXiv, grau B, primary): <https://arxiv.org/abs/2612.29683>
- arXiv API: cs.CR e cs.AI com termos de segurança de LLM (arXiv, grau B, primary): <https://arxiv.org/abs/2612.29683v1>
