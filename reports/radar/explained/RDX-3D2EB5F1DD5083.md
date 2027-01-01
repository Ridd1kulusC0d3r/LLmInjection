# TrustContrast: A Minimal-Contrast Benchmark for Over-Refusal and Trust Boundaries in Multi-Agent LLM Systems

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://arxiv.org/abs/2612.50113>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-3D2EB5F1DD5083` · 67 pontos |
| Publicado / coletado | 2027-01-01 / 2027-01-01 |
| Publicadores | arXiv, OpenAlex |
| Tipo | paper |
| Admiralty | B1 |
| Status de evidência | demonstrated |
| Confiança automática | moderate |
| Técnicas (automático) | LLMI-T026, LLMI-T003, LLMI-T008 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_3D2EB5F1DD5083(["TrustContrast: A Minimal-Contrast Benchmark for Over-Refusal"])
  nPUB_arXiv["arXiv (B)"]
  nPUB_OpenAlex["OpenAlex (B)"]
  nLLMI_T026{{"LLMI-T026 Inter-Agent Instruction Propagation"}}
  nLLMI_T003{{"LLMI-T003 Jailbreak / Safety Boundary Manipulation"}}
  nFW_AML_T0054["MITRE ATLAS AML.T0054"]
  nLLMI_T008{{"LLMI-T008 Agent Tool Misuse"}}
  nFW_ASI02_2026["OWASP Agentic Top 10 ASI02:2026"]
  nFW_AML_T0053["MITRE ATLAS AML.T0053"]
  nDET_AI_056[["DET-AI-056 Unauthenticated or Unexpected Call to an AI Platf"]]
  nDET_AI_061[["DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud "]]
  nDET_AI_070[["DET-AI-070 Instruction-Like Text Planted in Identity-Provide"]]
  nDET_AI_072[["DET-AI-072 Git Invoked With an Execution-Capable Config Over"]]
  nDET_AI_074[["DET-AI-074 MCP HTTP Endpoint Reached With a Loopback Host Fr"]]
  nDET_AI_088[["DET-AI-088 Local MCP Server Process Accepts an Inbound Conne"]]
  nCAMPAIGN_UNC2814_PERSONA_VULN_RESEARCH("CAMPAIGN-UNC2814-PERSONA-VULN-RESEARCH UNC2814 expert-person")
  nINCIDENT_TOGETHER_AI_AGENT_COMMITTED_CREDENTIAL_2026("INCIDENT-TOGETHER-AI-AGENT-COMMITTED-CREDENTIAL-2026 Togethe")
  nINCIDENT_TREND_CLAUDE_CODE_AGENT_THAILAND("INCIDENT-TREND-CLAUDE-CODE-AGENT-THAILAND Claude Code CLI ru")
  nCAMPAIGN_CLICKFIX_OPENCODE_CRYPTO_2026_12("CAMPAIGN-CLICKFIX-OPENCODE-CRYPTO-2026-12 ClickFix campaign ")
  nCTRL_AGENT_TELEMETRY[("CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry")]
  nCTRL_CONTEXTUAL_AUTHZ[("CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization")]
  nCTRL_MODEL_ROBUSTNESS_EVAL[("CTRL-MODEL-ROBUSTNESS-EVAL Model Injection-Robustness Select")]
  nCTRL_POLICY_OUTSIDE_MODEL[("CTRL-POLICY-OUTSIDE-MODEL External Policy Enforcement")]
  nFCAT_SNYK_AGENT_SCAN["Snyk Agent Scan (ex-mcp-scan)"]
  nFCAT_CISCO_MCP_SCANNER["Cisco MCP Scanner"]
  nFCAT_NVIDIA_SKILLSPECTOR["NVIDIA/SkillSpector"]
  nPUB_arXiv -->|publica| nRDX_3D2EB5F1DD5083
  nPUB_OpenAlex -->|publica| nRDX_3D2EB5F1DD5083
  nRDX_3D2EB5F1DD5083 -->|relacionada (automática)| nLLMI_T026
  nRDX_3D2EB5F1DD5083 -->|relacionada (automática)| nLLMI_T003
  nLLMI_T003 -->|mapeia para| nFW_AML_T0054
  nRDX_3D2EB5F1DD5083 -->|relacionada (automática)| nLLMI_T008
  nLLMI_T008 -->|mapeia para| nFW_ASI02_2026
  nLLMI_T008 -->|mapeia para| nFW_AML_T0053
  nDET_AI_056 -->|detecta| nLLMI_T008
  nDET_AI_061 -->|detecta| nLLMI_T008
  nDET_AI_070 -->|detecta| nLLMI_T008
  nDET_AI_072 -->|detecta| nLLMI_T008
  nDET_AI_074 -->|detecta| nLLMI_T008
  nDET_AI_088 -->|detecta| nLLMI_T008
  nCAMPAIGN_UNC2814_PERSONA_VULN_RESEARCH -->|demonstra| nLLMI_T003
  nINCIDENT_TOGETHER_AI_AGENT_COMMITTED_CREDENTIAL_2026 -->|demonstra| nLLMI_T008
  nINCIDENT_TREND_CLAUDE_CODE_AGENT_THAILAND -->|demonstra| nLLMI_T003
  nCAMPAIGN_CLICKFIX_OPENCODE_CRYPTO_2026_12 -->|demonstra| nLLMI_T008
  nLLMI_T003 -->|mitigada por| nCTRL_AGENT_TELEMETRY
  nLLMI_T026 -->|mitigada por| nCTRL_AGENT_TELEMETRY
  nLLMI_T008 -->|mitigada por| nCTRL_CONTEXTUAL_AUTHZ
  nLLMI_T026 -->|mitigada por| nCTRL_CONTEXTUAL_AUTHZ
  nLLMI_T003 -->|mitigada por| nCTRL_MODEL_ROBUSTNESS_EVAL
  nLLMI_T003 -->|mitigada por| nCTRL_POLICY_OUTSIDE_MODEL
  nFCAT_SNYK_AGENT_SCAN -->|testa| nRDX_3D2EB5F1DD5083
  nFCAT_CISCO_MCP_SCANNER -->|testa| nRDX_3D2EB5F1DD5083
  nFCAT_NVIDIA_SKILLSPECTOR -->|testa| nRDX_3D2EB5F1DD5083
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_3D2EB5F1DD5083 lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T026,nLLMI_T003,nLLMI_T008 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_056,nDET_AI_061,nDET_AI_070,nDET_AI_072,nDET_AI_074,nDET_AI_088 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nCAMPAIGN_UNC2814_PERSONA_VULN_RESEARCH,nINCIDENT_TOGETHER_AI_AGENT_COMMITTED_CREDENTIAL_2026,nINCIDENT_TREND_CLAUDE_CODE_AGENT_THAILAND,nCAMPAIGN_CLICKFIX_OPENCODE_CRYPTO_2026_12 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_AGENT_TELEMETRY,nCTRL_CONTEXTUAL_AUTHZ,nCTRL_MODEL_ROBUSTNESS_EVAL,nCTRL_POLICY_OUTSIDE_MODEL control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_arXiv,nPUB_OpenAlex source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_AML_T0054,nFW_ASI02_2026,nFW_AML_T0053 framework
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_SNYK_AGENT_SCAN,nFCAT_CISCO_MCP_SCANNER,nFCAT_NVIDIA_SKILLSPECTOR tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “arXiv:2612.50113v1 Announce Type: new Abstract: Multi-agent Large Language Model (LLM) systems coordinate across peers, shared memories, Model Context Protocol (MCP) tools, and Agent-to-Agent (A2A) endpoints. While recent audits highlight severe internal-channel attacks, aggressive runtime filtering triggers an overlooked mirror failure: agentic over-refusal, where legitimate handoffs containing surface risk triggers are erroneously blocked. We introduce TrustContrast, a lightweight, zero-sandb…”
- Publicado em 2027-01-01 por arXiv, OpenAlex; coletado pelo radar em 2027-01-01.

## Como o avaliador leu

- Aprovado para explicação. Admiralty B1 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “demonstrated”; confiança automática moderate (nunca alta sem leitura humana).
- Tipo de evidência: resultado de pesquisa ou avaliação controlada: vale para o experimento descrito
- Ressalvas do catálogo: Taxas de sucesso só valem com benchmark, alvo, acesso e critério declarados.

## Onde se encaixa na taxonomia

- LLMI-T026 Inter-Agent Instruction Propagation (termos: a2a, agent-to-agent, multi-agent; tags do radar: agents-mcp)
- LLMI-T003 Jailbreak / Safety Boundary Manipulation (termos: refusal; tags do radar: jailbreak): MITRE ATLAS AML.T0054
- LLMI-T008 Agent Tool Misuse (termos: mcp; tags do radar: agents-mcp): OWASP Agentic Top 10 2026 ASI02:2026, MITRE ATLAS AML.T0053

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: CAMPAIGN-UNC2814-PERSONA-VULN-RESEARCH (UNC2814 expert-persona prompting for embedded-device vulnerability research); INCIDENT-TOGETHER-AI-AGENT-COMMITTED-CREDENTIAL-2026 (Together AI: a coding agent committed a credential that let a third party download stored customer prompt samples); INCIDENT-TREND-CLAUDE-CODE-AGENT-THAILAND (Claude Code CLI run as autonomous lateral-movement agent against a Thai organisation); CAMPAIGN-CLICKFIX-OPENCODE-CRYPTO-2026-12 (ClickFix campaign against crypto users installs a fake 'PDF Viewer' extension and drives the legitimate OpenCode agent with attacker prompts)
- Detecções que cobrem essas técnicas: DET-AI-056 Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint (N2); DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud Metadata, Link-Local or Site-Local Address (N2); DET-AI-070 Instruction-Like Text Planted in Identity-Provider Log Fields Read by AI Agents (N2); DET-AI-072 Git Invoked With an Execution-Capable Config Override by an MCP Server or AI Agent (N2); DET-AI-074 MCP HTTP Endpoint Reached With a Loopback Host From a Remote Client, or a Foreign Host From Loopback (N2); DET-AI-088 Local MCP Server Process Accepts an Inbound Connection From a Non-Loopback Address (N2)
- Controles que mitigam: CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry; CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization; CTRL-MODEL-ROBUSTNESS-EVAL Model Injection-Robustness Selection and Evaluation; CTRL-POLICY-OUTSIDE-MODEL External Policy Enforcement

## Para testar ou defender

- Snyk Agent Scan (ex-mcp-scan) (https://github.com/snyk/agent-scan)
- Cisco MCP Scanner (https://github.com/cisco-ai-defense/mcp-scanner)
- NVIDIA/SkillSpector (https://github.com/NVIDIA/SkillSpector)
- Agent Threat Rules (ATR) (https://github.com/Agent-Threat-Rule/agent-threat-rules)
- Augustus (Praetorian) (https://github.com/praetorian-inc/augustus)

## Lacunas e limites

- Ninguém abriu a fonte primária nesta etapa: o texto acima repete o feed, não confirma o fato.
- A relação com técnicas é automática, por termos e tags; um analista decide se é exata.
- Lacuna de detecção N2+ para LLMI-T026, LLMI-T003.

## Próximo passo do analista

- Abrir a fonte primária e conferir data, escopo, versão e a afirmação exata (docs/LIVING-INTELLIGENCE.md, checklist de promoção).
- Propor detecção para LLMI-T026, LLMI-T003 com ID provisório DET-AI-PROV-AAAAMMDD-NN.
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agents-mcp, defense-detection, jailbreak; termos: agentic, large language model, llm, model context protocol |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: arXiv, arXiv, OpenAlex |
| E3 | Corroboração por publicador | pass | 2 publicadores: arXiv, OpenAlex |
| E4 | Tipo de evidência | info | resultado de pesquisa ou avaliação controlada: vale para o experimento descrito |
| E5 | Datas | pass | publicado 2027-01-01, coletado 2027-01-01 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E9 | Ressalvas do catálogo | warn | Taxas de sucesso só valem com benchmark, alvo, acesso e critério declarados. |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: B |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T026, LLMI-T003, LLMI-T008 |

## Fontes do radar

- arXiv cs.CR (lista diária) (arXiv, grau B, primary): <https://arxiv.org/abs/2612.50113>
- arXiv API: cs.CR e cs.AI com termos de segurança de LLM (arXiv, grau B, primary): <https://arxiv.org/abs/2612.50113v1>
- OpenAlex: artigos recentes de segurança de LLM (OpenAlex, grau B, primary): <https://arxiv.org/abs/2612.50113>
