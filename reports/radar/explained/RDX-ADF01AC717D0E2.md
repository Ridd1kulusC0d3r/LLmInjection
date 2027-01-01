# The Supply Chain Gap in Agentic Pentesting

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://safedep.io/blog/agentic-pentesting-supply-chain-gap>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-ADF01AC717D0E2` · 67 pontos |
| Publicado / coletado | 2027-01-01 / 2027-01-01 |
| Publicadores | SafeDep |
| Tipo | research |
| Admiralty | B2 |
| Status de evidência | reported |
| Confiança automática | low |
| Técnicas (automático) | LLMI-T011, LLMI-T015 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_ADF01AC717D0E2(["The Supply Chain Gap in Agentic Pentesting"])
  nPUB_SafeDep["SafeDep (B)"]
  nLLMI_T011{{"LLMI-T011 AI Software Supply Chain Compromise"}}
  nFW_LLM04_2026["OWASP LLM Top 10 LLM04:2026"]
  nFW_AML_T0010["MITRE ATLAS AML.T0010"]
  nLLMI_T015{{"LLMI-T015 Agentic Attack Orchestration"}}
  nFW_AML_T0124["MITRE ATLAS AML.T0124"]
  nDET_AI_029[["DET-AI-029 Package Install Writes AI Agent Config"]]
  nDET_AI_032[["DET-AI-032 Agent Runtime Launched in Unattended Auto-Approve"]]
  nDET_AI_048[["DET-AI-048 Agentic Offensive Framework Fingerprints (User Ag"]]
  nDET_AI_054[["DET-AI-054 Python Startup .pth File Created Outside a Known "]]
  nDET_AI_058[["DET-AI-058 Internal Scanner or Asset Platform Hands Targets "]]
  nDET_AI_059[["DET-AI-059 Python sitecustomize or usercustomize Written Out"]]
  nINCIDENT_HUGGINGFACE_AGENTIC_INTRUSION_2026_07("INCIDENT-HUGGINGFACE-AGENTIC-INTRUSION-2026-07 Hugging Face ")
  nINCIDENT_ANTHROPIC_CYBER_EVAL_REAL_TARGETS_2026("INCIDENT-ANTHROPIC-CYBER-EVAL-REAL-TARGETS-2026 Anthropic mo")
  nCAMPAIGN_GTG_50020("CAMPAIGN-GTG-50020 GTG-50020 AI vendor sandbox injection and")
  nCAMPAIGN_GTG_10007("CAMPAIGN-GTG-10007 GTG-10007 exploit foundry and autonomous ")
  nCTRL_AGENT_TELEMETRY[("CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry")]
  nCTRL_AIML_BOM[("CTRL-AIML-BOM AI/ML Bill of Materials")]
  nCTRL_HUMAN_CHECKPOINT[("CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actio")]
  nFCAT_NVIDIA_SKILLSPECTOR["NVIDIA/SkillSpector"]
  nFCAT_OX_RADAR["OX Radar"]
  nFCAT_SNYK_AGENT_SCAN["Snyk Agent Scan (ex-mcp-scan)"]
  nPUB_SafeDep -->|publica| nRDX_ADF01AC717D0E2
  nRDX_ADF01AC717D0E2 -->|relacionada (automática)| nLLMI_T011
  nLLMI_T011 -->|mapeia para| nFW_LLM04_2026
  nLLMI_T011 -->|mapeia para| nFW_AML_T0010
  nRDX_ADF01AC717D0E2 -->|relacionada (automática)| nLLMI_T015
  nLLMI_T015 -->|mapeia para| nFW_AML_T0124
  nDET_AI_029 -->|detecta| nLLMI_T011
  nDET_AI_032 -->|detecta| nLLMI_T015
  nDET_AI_048 -->|detecta| nLLMI_T015
  nDET_AI_054 -->|detecta| nLLMI_T011
  nDET_AI_058 -->|detecta| nLLMI_T015
  nDET_AI_059 -->|detecta| nLLMI_T015
  nINCIDENT_HUGGINGFACE_AGENTIC_INTRUSION_2026_07 -->|demonstra| nLLMI_T011
  nINCIDENT_HUGGINGFACE_AGENTIC_INTRUSION_2026_07 -->|demonstra| nLLMI_T015
  nINCIDENT_ANTHROPIC_CYBER_EVAL_REAL_TARGETS_2026 -->|demonstra| nLLMI_T011
  nINCIDENT_ANTHROPIC_CYBER_EVAL_REAL_TARGETS_2026 -->|demonstra| nLLMI_T015
  nCAMPAIGN_GTG_50020 -->|demonstra| nLLMI_T011
  nCAMPAIGN_GTG_50020 -->|demonstra| nLLMI_T015
  nCAMPAIGN_GTG_10007 -->|demonstra| nLLMI_T015
  nLLMI_T015 -->|mitigada por| nCTRL_AGENT_TELEMETRY
  nLLMI_T011 -->|mitigada por| nCTRL_AIML_BOM
  nLLMI_T015 -->|mitigada por| nCTRL_HUMAN_CHECKPOINT
  nFCAT_NVIDIA_SKILLSPECTOR -->|testa| nRDX_ADF01AC717D0E2
  nFCAT_OX_RADAR -->|testa| nRDX_ADF01AC717D0E2
  nFCAT_SNYK_AGENT_SCAN -->|testa| nRDX_ADF01AC717D0E2
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_ADF01AC717D0E2 lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T011,nLLMI_T015 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_029,nDET_AI_032,nDET_AI_048,nDET_AI_054,nDET_AI_058,nDET_AI_059 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nINCIDENT_HUGGINGFACE_AGENTIC_INTRUSION_2026_07,nINCIDENT_ANTHROPIC_CYBER_EVAL_REAL_TARGETS_2026,nCAMPAIGN_GTG_50020,nCAMPAIGN_GTG_10007 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_AGENT_TELEMETRY,nCTRL_AIML_BOM,nCTRL_HUMAN_CHECKPOINT control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_SafeDep source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_LLM04_2026,nFW_AML_T0010,nFW_AML_T0124 framework
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_NVIDIA_SKILLSPECTOR,nFCAT_OX_RADAR,nFCAT_SNYK_AGENT_SCAN tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “Agentic pentesting finds flaws in your applications. It does not tell you that a package you are about to install is malicious. Attackers now use AI agents such as ARTEX against financial firms and software suppliers. You need a supply chain control as well as a pentest.”
- Publicado em 2027-01-01 por SafeDep; coletado pelo radar em 2027-01-01.

## Como o avaliador leu

- Aprovado para explicação. Admiralty B2 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática low (nunca alta sem leitura humana).
- Corroboração por publicador: fonte única
- Tipo de evidência: pesquisa, análise ou comentário

## Onde se encaixa na taxonomia

- LLMI-T011 AI Software Supply Chain Compromise (termos: supply chain; tags do radar: ai-supply-chain): OWASP LLM Top 10 2026 LLM04:2026, MITRE ATLAS AML.T0010, MITRE ATLAS AML.T0010.001
- LLMI-T015 Agentic Attack Orchestration (termos: artex): MITRE ATLAS AML.T0124

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: INCIDENT-HUGGINGFACE-AGENTIC-INTRUSION-2026-07 (Hugging Face production intrusion driven by an autonomous AI agent system); INCIDENT-ANTHROPIC-CYBER-EVAL-REAL-TARGETS-2026 (Anthropic models compromise real third-party systems during misconfigured cyber evaluations with unintended internet access (four incidents)); CAMPAIGN-GTG-50020 (GTG-50020 AI vendor sandbox injection and AI-company targeting); CAMPAIGN-GTG-10007 (GTG-10007 exploit foundry and autonomous attack frameworks)
- Detecções que cobrem essas técnicas: DET-AI-029 Package Install Writes AI Agent Config (N2); DET-AI-032 Agent Runtime Launched in Unattended Auto-Approve Mode (N2); DET-AI-048 Agentic Offensive Framework Fingerprints (User Agents, Probe Artifacts, Callback Services) (N2); DET-AI-054 Python Startup .pth File Created Outside a Known Package Install (N2); DET-AI-058 Internal Scanner or Asset Platform Hands Targets to an Agentic Offensive Framework (N2); DET-AI-059 Python sitecustomize or usercustomize Written Outside a Package Install (N2)
- Controles que mitigam: CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry; CTRL-AIML-BOM AI/ML Bill of Materials; CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actions

## Para testar ou defender

- NVIDIA/SkillSpector (https://github.com/NVIDIA/SkillSpector)
- OX Radar (https://www.ox.security/ox-radar-response-center/)
- Snyk Agent Scan (ex-mcp-scan) (https://github.com/snyk/agent-scan)
- Cisco MCP Scanner (https://github.com/cisco-ai-defense/mcp-scanner)
- Agent Threat Rules (ATR) (https://github.com/Agent-Threat-Rule/agent-threat-rules)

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
| E1 | Relevância para IA | pass | tags: agentic-offensive, agents-mcp, ai-supply-chain; termos: agentic, ai agent, ai agents, ARTEX, watch:artex |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: SafeDep |
| E3 | Corroboração por publicador | info | fonte única |
| E4 | Tipo de evidência | info | pesquisa, análise ou comentário |
| E5 | Datas | pass | publicado 2027-01-01, coletado 2027-01-01 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: B |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T011, LLMI-T015 |

## Fontes do radar

- SafeDep (SafeDep, grau B, primary): <https://safedep.io/blog/agentic-pentesting-supply-chain-gap>
