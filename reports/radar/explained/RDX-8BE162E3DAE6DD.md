# How to detect and defend against ARTEX AI agent activity in your AWS environment

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://aws.amazon.com/blogs/security/how-to-detect-and-defend-against-artex-ai-agent-activity-in-your-aws-environment/>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-8BE162E3DAE6DD` · 91 pontos |
| Publicado / coletado | 2026-12-19 / 2026-12-25 |
| Publicadores | Amazon Web Services, Sekoia, LLMInjection |
| Tipo | incident |
| Admiralty | A1 |
| Status de evidência | reported |
| Confiança automática | moderate |
| Técnicas (automático) | LLMI-T024, LLMI-T015, LLMI-T016 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_8BE162E3DAE6DD(["How to detect and defend against ARTEX AI agent activity in "])
  nPUB_Amazon_Web_Services["Amazon Web Services (A)"]
  nPUB_Sekoia["Sekoia (B)"]
  nPUB_LLMInjection["LLMInjection (C)"]
  nLLMI_T024{{"LLMI-T024 Exposed or Misconfigured AI Services"}}
  nFW_AML_T0132["MITRE ATLAS AML.T0132"]
  nLLMI_T015{{"LLMI-T015 Agentic Attack Orchestration"}}
  nFW_AML_T0124["MITRE ATLAS AML.T0124"]
  nLLMI_T016{{"LLMI-T016 AI Gateway Credential Compromise"}}
  nDET_AI_053[["DET-AI-053 AI Service or Gateway Process Spawns a Shell or N"]]
  nDET_AI_056[["DET-AI-056 Unauthenticated or Unexpected Call to an AI Platf"]]
  nDET_AI_059[["DET-AI-059 Python sitecustomize or usercustomize Written Out"]]
  nDET_AI_075[["DET-AI-075 Request With a Non-Lowercase Content-Type Media T"]]
  nDET_AI_047[["DET-AI-047 Denied-Call Burst Across Services Followed by a S"]]
  nDET_AI_032[["DET-AI-032 Agent Runtime Launched in Unattended Auto-Approve"]]
  nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026("CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026 LLMjacking ")
  nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION("CAMPAIGN-JADEPUFFER-AGENTIC-EXTORTION JADEPUFFER agentic dat")
  nINCIDENT_AWS_MADPOT_MCP_AGENT_2026("INCIDENT-AWS-MADPOT-MCP-AGENT-2026 Suspected autonomous agen")
  nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08("INCIDENT-MSFT-AI-WORKLOAD-COMPROMISES-2026-08 Microsoft inve")
  nCTRL_AGENT_TELEMETRY[("CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry")]
  nCTRL_AI_INVENTORY[("CTRL-AI-INVENTORY AI Asset and Service Inventory")]
  nCTRL_AI_SERVICE_EXPOSURE[("CTRL-AI-SERVICE-EXPOSURE AI Service Exposure Management")]
  nCTRL_HUMAN_CHECKPOINT[("CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actio")]
  nFCAT_AI_THREAT_WATCH["AI Threat Watch (aithreat.io)"]
  nFCAT_AI_RISK_EXPLORER["AI Risk Explorer (Threat Watch e Agentic Incidents Monitor)"]
  nFCAT_THREATDEFENCE_AGENTIC_ATTACK_DETECTIONS["ThreatDefence/agentic-attack-detections"]
  nPUB_Amazon_Web_Services -->|publica| nRDX_8BE162E3DAE6DD
  nPUB_Sekoia -->|publica| nRDX_8BE162E3DAE6DD
  nPUB_LLMInjection -->|publica| nRDX_8BE162E3DAE6DD
  nRDX_8BE162E3DAE6DD -->|relacionada (automática)| nLLMI_T024
  nLLMI_T024 -->|mapeia para| nFW_AML_T0132
  nRDX_8BE162E3DAE6DD -->|relacionada (automática)| nLLMI_T015
  nLLMI_T015 -->|mapeia para| nFW_AML_T0124
  nRDX_8BE162E3DAE6DD -->|relacionada (automática)| nLLMI_T016
  nDET_AI_053 -->|detecta| nLLMI_T016
  nDET_AI_053 -->|detecta| nLLMI_T024
  nDET_AI_056 -->|detecta| nLLMI_T016
  nDET_AI_056 -->|detecta| nLLMI_T024
  nDET_AI_059 -->|detecta| nLLMI_T015
  nDET_AI_059 -->|detecta| nLLMI_T024
  nDET_AI_075 -->|detecta| nLLMI_T016
  nDET_AI_075 -->|detecta| nLLMI_T024
  nDET_AI_047 -->|detecta| nLLMI_T015
  nDET_AI_047 -->|detecta| nLLMI_T016
  nDET_AI_032 -->|detecta| nLLMI_T015
  nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026 -->|demonstra| nLLMI_T016
  nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026 -->|demonstra| nLLMI_T024
  nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION -->|demonstra| nLLMI_T015
  nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION -->|demonstra| nLLMI_T024
  nINCIDENT_AWS_MADPOT_MCP_AGENT_2026 -->|demonstra| nLLMI_T015
  nINCIDENT_AWS_MADPOT_MCP_AGENT_2026 -->|demonstra| nLLMI_T024
  nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08 -->|demonstra| nLLMI_T016
  nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08 -->|demonstra| nLLMI_T024
  nLLMI_T015 -->|mitigada por| nCTRL_AGENT_TELEMETRY
  nLLMI_T024 -->|mitigada por| nCTRL_AI_INVENTORY
  nLLMI_T024 -->|mitigada por| nCTRL_AI_SERVICE_EXPOSURE
  nLLMI_T015 -->|mitigada por| nCTRL_HUMAN_CHECKPOINT
  nFCAT_AI_THREAT_WATCH -->|testa| nRDX_8BE162E3DAE6DD
  nFCAT_AI_RISK_EXPLORER -->|testa| nRDX_8BE162E3DAE6DD
  nFCAT_THREATDEFENCE_AGENTIC_ATTACK_DETECTIONS -->|testa| nRDX_8BE162E3DAE6DD
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_8BE162E3DAE6DD lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T024,nLLMI_T015,nLLMI_T016 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_053,nDET_AI_056,nDET_AI_059,nDET_AI_075,nDET_AI_047,nDET_AI_032 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026,nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION,nINCIDENT_AWS_MADPOT_MCP_AGENT_2026,nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_AGENT_TELEMETRY,nCTRL_AI_INVENTORY,nCTRL_AI_SERVICE_EXPOSURE,nCTRL_HUMAN_CHECKPOINT control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_Amazon_Web_Services,nPUB_Sekoia,nPUB_LLMInjection source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_AML_T0132,nFW_AML_T0124 framework
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_AI_THREAT_WATCH,nFCAT_AI_RISK_EXPLORER,nFCAT_THREATDEFENCE_AGENTIC_ATTACK_DETECTIONS tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “Attackers are using agentic offensive frameworks such as ARTEX, where a planner agent directs worker agents running offensive tools, to break into AWS environments. AWS CIRT cases show most intrusions began with exposed long-lived keys, IMDSv1 credential theft or unpatched internet-facing apps. The post maps these behaviors to GuardDuty detections and edge controls. AI-Enabled (Attackers using AI) | Source: AWS Security Blog | Malware: ARTEX, Cairn, CyberStrike, CyberStrike AI, HexStrike, PentA…”
- Publicado em 2026-12-19 por Amazon Web Services, Sekoia, LLMInjection; coletado pelo radar em 2026-12-25.

## Como o avaliador leu

- Aprovado para explicação. Admiralty A1 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática moderate (nunca alta sem leitura humana).
- Tipo de evidência: atividade relatada pela fonte; confirmação não verificada aqui

## Onde se encaixa na taxonomia

- LLMI-T024 Exposed or Misconfigured AI Services (termos: exposed, internet-facing): MITRE ATLAS AML.T0132
- LLMI-T015 Agentic Attack Orchestration (termos: artex; tags do radar: threat-actor-misuse): MITRE ATLAS AML.T0124
- LLMI-T016 AI Gateway Credential Compromise (termos: credential)

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026 (LLMjacking with stolen cloud identities: UNC6993 and 'LLM mixer' resale gateways such as Jet Night (GTIG/Mandiant)); CAMPAIGN-JADEPUFFER-AGENTIC-EXTORTION (JADEPUFFER agentic database extortion); INCIDENT-AWS-MADPOT-MCP-AGENT-2026 (Suspected autonomous agent runs a 94-action intrusion attempt against an AWS decoy MCP server in 12.7 minutes); INCIDENT-MSFT-AI-WORKLOAD-COMPROMISES-2026-08 (Microsoft investigations: compromises of a LiteLLM gateway, a RAGFlow deployment and a Kestra workflow environment for keys, persistence and mining)
- Detecções que cobrem essas técnicas: DET-AI-053 AI Service or Gateway Process Spawns a Shell or Network Utility (N2); DET-AI-056 Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint (N2); DET-AI-059 Python sitecustomize or usercustomize Written Outside a Package Install (N2); DET-AI-075 Request With a Non-Lowercase Content-Type Media Type Reaching a LiteLLM Proxy (N2); DET-AI-047 Denied-Call Burst Across Services Followed by a Success (N1); DET-AI-032 Agent Runtime Launched in Unattended Auto-Approve Mode (N2)
- Controles que mitigam: CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry; CTRL-AI-INVENTORY AI Asset and Service Inventory; CTRL-AI-SERVICE-EXPOSURE AI Service Exposure Management; CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actions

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
| E1 | Relevância para IA | pass | tags: agentic-offensive, agents-mcp, defense-detection, incident, threat-actor-misuse; termos: agentic, agentic offensive, ai agent, ai agents, ARTEX, CAIRN |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: Amazon Web Services |
| E3 | Corroboração por publicador | pass | 3 publicadores: Amazon Web Services, Sekoia, LLMInjection |
| E4 | Tipo de evidência | info | atividade relatada pela fonte; confirmação não verificada aqui |
| E5 | Datas | pass | publicado 2026-12-19, coletado 2026-12-25 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: A |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T024, LLMI-T015, LLMI-T016 |

## Fontes do radar

- AWS Security Blog (Amazon Web Services, grau A, primary): <https://aws.amazon.com/blogs/security/how-to-detect-and-defend-against-artex-ai-agent-activity-in-your-aws-environment/>
- AI Threat Watch (Sekoia) (Sekoia, grau B, aggregator): <https://aws.amazon.com/blogs/security/how-to-detect-and-defend-against-artex-ai-agent-activity-in-your-aws-environment/>
- Digests diários do projeto (via fila de pesquisa, só índice) (LLMInjection, grau C, aggregator): <https://aws.amazon.com/blogs/security/how-to-detect-and-defend-against-artex-ai-agent-activity-in-your-aws-environment>
