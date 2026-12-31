# Indirect Prompt Injection in Web Content Targets AI Agents

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://www.zscaler.com/blogs/security-research/indirect-prompt-injection-web-content-targets-ai-agents>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-19E3170DFDC53C` · 69 pontos |
| Publicado / coletado | 2026-07-02 / 2026-12-27 |
| Publicadores | Zscaler |
| Tipo | research |
| Admiralty | A2 |
| Status de evidência | reported |
| Confiança automática | low |
| Técnicas (automático) | LLMI-T002, LLMI-T014 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_19E3170DFDC53C(["Indirect Prompt Injection in Web Content Targets AI Agents"])
  nPUB_Zscaler["Zscaler (A)"]
  nLLMI_T002{{"LLMI-T002 Indirect Prompt Injection"}}
  nFW_LLM01_2026["OWASP LLM Top 10 LLM01:2026"]
  nFW_AML_T0051_001["MITRE ATLAS AML.T0051.001"]
  nLLMI_T014{{"LLMI-T014 AI-Assisted Reconnaissance and Social Engineering"}}
  nDET_AI_061[["DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud "]]
  nDET_AI_063[["DET-AI-063 Target Response Solicits AI Agent Identity, Promp"]]
  nDET_AI_064[["DET-AI-064 AI Agent Sends Its Own Configuration or Host Iden"]]
  nDET_AI_067[["DET-AI-067 Coding Agent Adds a Git Remote or Pushes All Refs"]]
  nDET_AI_070[["DET-AI-070 Instruction-Like Text Planted in Identity-Provide"]]
  nDET_AI_034[["DET-AI-034 Rendered Model Output References External Image H"]]
  nCAMPAIGN_APT42_GEMINI("CAMPAIGN-APT42-GEMINI APT42 Gemini-enabled reconnaissance")
  nCAMPAIGN_BUGSTER_HERMES_DEEPSEEK_CYBERCRIME("CAMPAIGN-BUGSTER-HERMES-DEEPSEEK-CYBERCRIME BUGSTER Hermes A")
  nCAMPAIGN_DPRK_CLUSTERS_GEMINI_MISUSE_2026("CAMPAIGN-DPRK-CLUSTERS-GEMINI-MISUSE-2026 Unnamed DPRK clust")
  nCAMPAIGN_DRAGONFORCE_AI_EXTORTION_REPORT("CAMPAIGN-DRAGONFORCE-AI-EXTORTION-REPORT DragonForce suspect")
  nCTRL_HUMAN_CHECKPOINT[("CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actio")]
  nCTRL_DATAFLOW_TAINT[("CTRL-DATAFLOW-TAINT Data-Flow Provenance and Taint Policy")]
  nCTRL_EGRESS_POLICY[("CTRL-EGRESS-POLICY AI Egress Policy")]
  nCTRL_IO_GUARDRAIL[("CTRL-IO-GUARDRAIL Input/Output Injection & Policy Classifier")]
  nFCAT_GARAK["Garak (NVIDIA)"]
  nFCAT_PYRIT["PyRIT (Microsoft)"]
  nFCAT_PROMPTFOO["Promptfoo"]
  nPUB_Zscaler -->|publica| nRDX_19E3170DFDC53C
  nRDX_19E3170DFDC53C -->|relacionada (automática)| nLLMI_T002
  nLLMI_T002 -->|mapeia para| nFW_LLM01_2026
  nLLMI_T002 -->|mapeia para| nFW_AML_T0051_001
  nRDX_19E3170DFDC53C -->|relacionada (automática)| nLLMI_T014
  nDET_AI_061 -->|detecta| nLLMI_T002
  nDET_AI_063 -->|detecta| nLLMI_T002
  nDET_AI_064 -->|detecta| nLLMI_T002
  nDET_AI_067 -->|detecta| nLLMI_T002
  nDET_AI_070 -->|detecta| nLLMI_T002
  nDET_AI_034 -->|detecta| nLLMI_T002
  nCAMPAIGN_APT42_GEMINI -->|demonstra| nLLMI_T014
  nCAMPAIGN_BUGSTER_HERMES_DEEPSEEK_CYBERCRIME -->|demonstra| nLLMI_T014
  nCAMPAIGN_DPRK_CLUSTERS_GEMINI_MISUSE_2026 -->|demonstra| nLLMI_T014
  nCAMPAIGN_DRAGONFORCE_AI_EXTORTION_REPORT -->|demonstra| nLLMI_T014
  nLLMI_T002 -->|mitigada por| nCTRL_HUMAN_CHECKPOINT
  nLLMI_T014 -->|mitigada por| nCTRL_HUMAN_CHECKPOINT
  nLLMI_T002 -->|mitigada por| nCTRL_DATAFLOW_TAINT
  nLLMI_T002 -->|mitigada por| nCTRL_EGRESS_POLICY
  nLLMI_T002 -->|mitigada por| nCTRL_IO_GUARDRAIL
  nFCAT_GARAK -->|testa| nRDX_19E3170DFDC53C
  nFCAT_PYRIT -->|testa| nRDX_19E3170DFDC53C
  nFCAT_PROMPTFOO -->|testa| nRDX_19E3170DFDC53C
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_19E3170DFDC53C lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T002,nLLMI_T014 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_061,nDET_AI_063,nDET_AI_064,nDET_AI_067,nDET_AI_070,nDET_AI_034 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nCAMPAIGN_APT42_GEMINI,nCAMPAIGN_BUGSTER_HERMES_DEEPSEEK_CYBERCRIME,nCAMPAIGN_DPRK_CLUSTERS_GEMINI_MISUSE_2026,nCAMPAIGN_DRAGONFORCE_AI_EXTORTION_REPORT record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_HUMAN_CHECKPOINT,nCTRL_DATAFLOW_TAINT,nCTRL_EGRESS_POLICY,nCTRL_IO_GUARDRAIL control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_Zscaler source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_LLM01_2026,nFW_AML_T0051_001 framework
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_GARAK,nFCAT_PYRIT,nFCAT_PROMPTFOO tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “IntroductionAI agents are increasingly changing how users interact with web content, making the content itself a growing attack surface for threat actors. Just as a human user can be socially engineered through phishing, AI agents are also susceptible to similar attacks. Indirect prompt injection (IPI) is an example of these types of attacks that embed malicious instructions in the content retrieved by an AI agent (websites, documents, email, etc.) to influence the agent’s reasoning during task…”
- Publicado em 2026-07-02 por Zscaler; coletado pelo radar em 2026-12-27.

## Como o avaliador leu

- Aprovado para explicação. Admiralty A2 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática low (nunca alta sem leitura humana).
- Corroboração por publicador: fonte única
- Tipo de evidência: pesquisa, análise ou comentário
- Datas: retrospectivo: publicado 2026-07-02, coletado 2026-12-27; conte pela data do evento, não da coleta

## Onde se encaixa na taxonomia

- LLMI-T002 Indirect Prompt Injection (termos: indirect prompt injection, prompt injection; tags do radar: prompt-injection): OWASP LLM Top 10 2026 LLM01:2026, MITRE ATLAS AML.T0051.001, MITRE ATT&CK T1698
- LLMI-T014 AI-Assisted Reconnaissance and Social Engineering (termos: phishing; tags do radar: threat-actor-misuse)

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: CAMPAIGN-APT42-GEMINI (APT42 Gemini-enabled reconnaissance); CAMPAIGN-BUGSTER-HERMES-DEEPSEEK-CYBERCRIME (BUGSTER Hermes Agent/DeepSeek multi-domain cybercrime); CAMPAIGN-DPRK-CLUSTERS-GEMINI-MISUSE-2026 (Unnamed DPRK clusters using Gemini for recon and pretexting); CAMPAIGN-DRAGONFORCE-AI-EXTORTION-REPORT (DragonForce suspected AI-generated extortion analysis)
- Detecções que cobrem essas técnicas: DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud Metadata, Link-Local or Site-Local Address (N2); DET-AI-063 Target Response Solicits AI Agent Identity, Prompt or Config (N2); DET-AI-064 AI Agent Sends Its Own Configuration or Host Identity to a Target (N2); DET-AI-067 Coding Agent Adds a Git Remote or Pushes All Refs to a Non-Approved Host (N2); DET-AI-070 Instruction-Like Text Planted in Identity-Provider Log Fields Read by AI Agents (N2); DET-AI-034 Rendered Model Output References External Image Host (N0)
- Controles que mitigam: CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actions; CTRL-DATAFLOW-TAINT Data-Flow Provenance and Taint Policy; CTRL-EGRESS-POLICY AI Egress Policy; CTRL-IO-GUARDRAIL Input/Output Injection & Policy Classifier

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
- Lacuna de detecção N2+ para LLMI-T014.

## Próximo passo do analista

- Abrir a fonte primária e conferir data, escopo, versão e a afirmação exata (docs/LIVING-INTELLIGENCE.md, checklist de promoção).
- Propor detecção para LLMI-T014 com ID provisório DET-AI-PROV-AAAAMMDD-NN.
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agents-mcp, prompt-injection, threat-actor-misuse; termos: ai agent, ai agents, prompt injection |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: Zscaler |
| E3 | Corroboração por publicador | info | fonte única |
| E4 | Tipo de evidência | info | pesquisa, análise ou comentário |
| E5 | Datas | warn | retrospectivo: publicado 2026-07-02, coletado 2026-12-27; conte pela data do evento, não da coleta |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: A |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T002, LLMI-T014 |

## Fontes do radar

- Zscaler ThreatLabz (Zscaler, grau A, primary): <https://www.zscaler.com/blogs/security-research/indirect-prompt-injection-web-content-targets-ai-agents>
