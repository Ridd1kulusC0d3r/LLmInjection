# How to detect and defend against ARTEX AI agent activity in your AWS environment

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://aws.amazon.com/blogs/security/how-to-detect-and-defend-against-artex-ai-agent-activity-in-your-aws-environment/>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-8BE162E3DAE6DD` · 83 pontos |
| Publicado / coletado | 2026-12-19 / 2026-12-31 |
| Publicadores | Amazon Web Services, LLMInjection |
| Tipo | research |
| Admiralty | A1 |
| Status de evidência | reported |
| Confiança automática | moderate |
| Técnicas (automático) | LLMI-T015, LLMI-T021 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_8BE162E3DAE6DD(["How to detect and defend against ARTEX AI agent activity in "])
  nPUB_Amazon_Web_Services["Amazon Web Services (A)"]
  nPUB_LLMInjection["LLMInjection (C)"]
  nLLMI_T015{{"LLMI-T015 Agentic Attack Orchestration"}}
  nFW_AML_T0124["MITRE ATLAS AML.T0124"]
  nLLMI_T021{{"LLMI-T021 Agent Tool Poisoning and Rug Pull"}}
  nFW_AML_T0110["MITRE ATLAS AML.T0110"]
  nDET_AI_032[["DET-AI-032 Agent Runtime Launched in Unattended Auto-Approve"]]
  nDET_AI_048[["DET-AI-048 Agentic Offensive Framework Fingerprints (User Ag"]]
  nDET_AI_058[["DET-AI-058 Internal Scanner or Asset Platform Hands Targets "]]
  nDET_AI_059[["DET-AI-059 Python sitecustomize or usercustomize Written Out"]]
  nDET_AI_066[["DET-AI-066 CyberStrikeAI WebShell Host Artifacts (OSPROBE Fi"]]
  nDET_AI_082[["DET-AI-082 MCP Tool Name Outside a Plain Identifier Allowlis"]]
  nINCIDENT_AWS_MADPOT_MCP_AGENT_2026("INCIDENT-AWS-MADPOT-MCP-AGENT-2026 Suspected autonomous agen")
  nCAMPAIGN_GTG_10007("CAMPAIGN-GTG-10007 GTG-10007 exploit foundry and autonomous ")
  nCAMPAIGN_GTG_20006("CAMPAIGN-GTG-20006 GTG-20006 Claude-driven espionage operati")
  nCAMPAIGN_GTG1002_AI_ESPIONAGE("CAMPAIGN-GTG1002-AI-ESPIONAGE GTG-1002 AI-orchestrated espio")
  nCTRL_AGENT_TELEMETRY[("CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry")]
  nCTRL_HUMAN_CHECKPOINT[("CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actio")]
  nCTRL_MCP_CONSENT[("CTRL-MCP-CONSENT MCP Explicit User Consent")]
  nCTRL_MCP_TOOL_PINNING[("CTRL-MCP-TOOL-PINNING Tool Definition Pinning")]
  nFCAT_AI_THREAT_WATCH["AI Threat Watch (aithreat.io)"]
  nFCAT_AI_RISK_EXPLORER["AI Risk Explorer (Threat Watch e Agentic Incidents Monitor)"]
  nFCAT_THREATDEFENCE_AGENTIC_ATTACK_DETECTIONS["ThreatDefence/agentic-attack-detections"]
  nPUB_Amazon_Web_Services -->|publica| nRDX_8BE162E3DAE6DD
  nPUB_LLMInjection -->|publica| nRDX_8BE162E3DAE6DD
  nRDX_8BE162E3DAE6DD -->|relacionada (automática)| nLLMI_T015
  nLLMI_T015 -->|mapeia para| nFW_AML_T0124
  nRDX_8BE162E3DAE6DD -->|relacionada (automática)| nLLMI_T021
  nLLMI_T021 -->|mapeia para| nFW_AML_T0110
  nDET_AI_032 -->|detecta| nLLMI_T015
  nDET_AI_048 -->|detecta| nLLMI_T015
  nDET_AI_058 -->|detecta| nLLMI_T015
  nDET_AI_059 -->|detecta| nLLMI_T015
  nDET_AI_066 -->|detecta| nLLMI_T015
  nDET_AI_082 -->|detecta| nLLMI_T021
  nINCIDENT_AWS_MADPOT_MCP_AGENT_2026 -->|demonstra| nLLMI_T015
  nINCIDENT_AWS_MADPOT_MCP_AGENT_2026 -->|demonstra| nLLMI_T021
  nCAMPAIGN_GTG_10007 -->|demonstra| nLLMI_T015
  nCAMPAIGN_GTG_20006 -->|demonstra| nLLMI_T015
  nCAMPAIGN_GTG1002_AI_ESPIONAGE -->|demonstra| nLLMI_T015
  nLLMI_T015 -->|mitigada por| nCTRL_AGENT_TELEMETRY
  nLLMI_T015 -->|mitigada por| nCTRL_HUMAN_CHECKPOINT
  nLLMI_T021 -->|mitigada por| nCTRL_MCP_CONSENT
  nLLMI_T021 -->|mitigada por| nCTRL_MCP_TOOL_PINNING
  nFCAT_AI_THREAT_WATCH -->|testa| nRDX_8BE162E3DAE6DD
  nFCAT_AI_RISK_EXPLORER -->|testa| nRDX_8BE162E3DAE6DD
  nFCAT_THREATDEFENCE_AGENTIC_ATTACK_DETECTIONS -->|testa| nRDX_8BE162E3DAE6DD
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_8BE162E3DAE6DD lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T015,nLLMI_T021 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_032,nDET_AI_048,nDET_AI_058,nDET_AI_059,nDET_AI_066,nDET_AI_082 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nINCIDENT_AWS_MADPOT_MCP_AGENT_2026,nCAMPAIGN_GTG_10007,nCAMPAIGN_GTG_20006,nCAMPAIGN_GTG1002_AI_ESPIONAGE record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_AGENT_TELEMETRY,nCTRL_HUMAN_CHECKPOINT,nCTRL_MCP_CONSENT,nCTRL_MCP_TOOL_PINNING control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_Amazon_Web_Services,nPUB_LLMInjection source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_AML_T0124,nFW_AML_T0110 framework
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_AI_THREAT_WATCH,nFCAT_AI_RISK_EXPLORER,nFCAT_THREATDEFENCE_AGENTIC_ATTACK_DETECTIONS tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “Threat actors, including state-linked and financially motivated groups, need far less hands-on skill at the keyboard. They pass the intrusion to an orchestrator; a control layer that plans, routes and governs tasks across a team of AI agents and their tools. A planner agent decides what to try next, and worker agents run offensive tools […]”
- Publicado em 2026-12-19 por Amazon Web Services, LLMInjection; coletado pelo radar em 2026-12-31.

## Como o avaliador leu

- Aprovado para explicação. Admiralty A1 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática moderate (nunca alta sem leitura humana).
- Tipo de evidência: pesquisa, análise ou comentário

## Onde se encaixa na taxonomia

- LLMI-T015 Agentic Attack Orchestration (termos: artex, orchestrat; tags do radar: threat-actor-misuse): MITRE ATLAS AML.T0124
- LLMI-T021 Agent Tool Poisoning and Rug Pull (termos: skill; tags do radar: agents-mcp): MITRE ATLAS AML.T0110

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: INCIDENT-AWS-MADPOT-MCP-AGENT-2026 (Suspected autonomous agent runs a 94-action intrusion attempt against an AWS decoy MCP server in 12.7 minutes); CAMPAIGN-GTG-10007 (GTG-10007 exploit foundry and autonomous attack frameworks); CAMPAIGN-GTG-20006 (GTG-20006 Claude-driven espionage operation lifecycle); CAMPAIGN-GTG1002-AI-ESPIONAGE (GTG-1002 AI-orchestrated espionage)
- Detecções que cobrem essas técnicas: DET-AI-032 Agent Runtime Launched in Unattended Auto-Approve Mode (N2); DET-AI-048 Agentic Offensive Framework Fingerprints (User Agents, Probe Artifacts, Callback Services) (N2); DET-AI-058 Internal Scanner or Asset Platform Hands Targets to an Agentic Offensive Framework (N2); DET-AI-059 Python sitecustomize or usercustomize Written Outside a Package Install (N2); DET-AI-066 CyberStrikeAI WebShell Host Artifacts (OSPROBE Fingerprint and SystemUpdate Persistence) (N2); DET-AI-082 MCP Tool Name Outside a Plain Identifier Allowlist (Template or Format Characters) (N2)
- Controles que mitigam: CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry; CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actions; CTRL-MCP-CONSENT MCP Explicit User Consent; CTRL-MCP-TOOL-PINNING Tool Definition Pinning

## Para testar ou defender

- AI Threat Watch (aithreat.io) (https://aithreat.io/)
- AI Risk Explorer (Threat Watch e Agentic Incidents Monitor) (https://www.airiskexplorer.com/methodology/threat-watch)
- ThreatDefence/agentic-attack-detections (https://github.com/ThreatDefence/agentic-attack-detections)
- Snyk Agent Scan (ex-mcp-scan) (https://github.com/snyk/agent-scan)
- Cisco MCP Scanner (https://github.com/cisco-ai-defense/mcp-scanner)

## Lacunas e limites

- Ninguém abriu a fonte primária nesta etapa: o texto acima repete o feed, não confirma o fato.
- A relação com técnicas é automática, por termos e tags; um analista decide se é exata.

## Próximo passo do analista

- Abrir a fonte primária e conferir data, escopo, versão e a afirmação exata (docs/LIVING-INTELLIGENCE.md, checklist de promoção).
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agentic-offensive, agents-mcp, defense-detection, threat-actor-misuse; termos: ai agent, ai agents, ARTEX, watch:artex |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: Amazon Web Services |
| E3 | Corroboração por publicador | pass | 2 publicadores: Amazon Web Services, LLMInjection |
| E4 | Tipo de evidência | info | pesquisa, análise ou comentário |
| E5 | Datas | pass | publicado 2026-12-19, coletado 2026-12-31 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: A |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T015, LLMI-T021 |

## Fontes do radar

- AWS Security Blog (Amazon Web Services, grau A, primary): <https://aws.amazon.com/blogs/security/how-to-detect-and-defend-against-artex-ai-agent-activity-in-your-aws-environment/>
- Digests diários do projeto (via fila de pesquisa, só índice) (LLMInjection, grau C, aggregator): <https://aws.amazon.com/blogs/security/how-to-detect-and-defend-against-artex-ai-agent-activity-in-your-aws-environment>
