# Ivanti takes ITSM cloud offline after automated attack using AI tools

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://cyberscoop.com/ivanti-itsm-cloud-offline-artex-ai-attack-storm-3429/>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-902E560AA9EA1F` · 75 pontos |
| Publicado / coletado | 2026-12-22 / 2026-12-27 |
| Publicadores | CyberScoop, Responsible AI Collaborative |
| Tipo | incident |
| Admiralty | B1 |
| Status de evidência | reported |
| Confiança automática | moderate |
| Técnicas (automático) | LLMI-T015 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_902E560AA9EA1F(["Ivanti takes ITSM cloud offline after automated attack using"])
  nPUB_CyberScoop["CyberScoop (B)"]
  nPUB_Responsible_AI_Collaborative["Responsible AI Collaborative (B)"]
  nLLMI_T015{{"LLMI-T015 Agentic Attack Orchestration"}}
  nFW_AML_T0124["MITRE ATLAS AML.T0124"]
  nDET_AI_032[["DET-AI-032 Agent Runtime Launched in Unattended Auto-Approve"]]
  nDET_AI_048[["DET-AI-048 Agentic Offensive Framework Fingerprints (User Ag"]]
  nDET_AI_058[["DET-AI-058 Internal Scanner or Asset Platform Hands Targets "]]
  nDET_AI_059[["DET-AI-059 Python sitecustomize or usercustomize Written Out"]]
  nDET_AI_066[["DET-AI-066 CyberStrikeAI WebShell Host Artifacts (OSPROBE Fi"]]
  nDET_AI_046[["DET-AI-046 Sub-Second Permission Probing With Cloud Credenti"]]
  nCAMPAIGN_GTG_10007("CAMPAIGN-GTG-10007 GTG-10007 exploit foundry and autonomous ")
  nCAMPAIGN_GTG_20006("CAMPAIGN-GTG-20006 GTG-20006 Claude-driven espionage operati")
  nCAMPAIGN_GTG1002_AI_ESPIONAGE("CAMPAIGN-GTG1002-AI-ESPIONAGE GTG-1002 AI-orchestrated espio")
  nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION("CAMPAIGN-JADEPUFFER-AGENTIC-EXTORTION JADEPUFFER agentic dat")
  nCTRL_AGENT_TELEMETRY[("CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry")]
  nCTRL_HUMAN_CHECKPOINT[("CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actio")]
  nFCAT_AI_THREAT_WATCH["AI Threat Watch (aithreat.io)"]
  nFCAT_AI_RISK_EXPLORER["AI Risk Explorer (Threat Watch e Agentic Incidents Monitor)"]
  nFCAT_THREATDEFENCE_AGENTIC_ATTACK_DETECTIONS["ThreatDefence/agentic-attack-detections"]
  nPUB_CyberScoop -->|publica| nRDX_902E560AA9EA1F
  nPUB_Responsible_AI_Collaborative -->|publica| nRDX_902E560AA9EA1F
  nRDX_902E560AA9EA1F -->|relacionada (automática)| nLLMI_T015
  nLLMI_T015 -->|mapeia para| nFW_AML_T0124
  nDET_AI_032 -->|detecta| nLLMI_T015
  nDET_AI_048 -->|detecta| nLLMI_T015
  nDET_AI_058 -->|detecta| nLLMI_T015
  nDET_AI_059 -->|detecta| nLLMI_T015
  nDET_AI_066 -->|detecta| nLLMI_T015
  nDET_AI_046 -->|detecta| nLLMI_T015
  nCAMPAIGN_GTG_10007 -->|demonstra| nLLMI_T015
  nCAMPAIGN_GTG_20006 -->|demonstra| nLLMI_T015
  nCAMPAIGN_GTG1002_AI_ESPIONAGE -->|demonstra| nLLMI_T015
  nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION -->|demonstra| nLLMI_T015
  nLLMI_T015 -->|mitigada por| nCTRL_AGENT_TELEMETRY
  nLLMI_T015 -->|mitigada por| nCTRL_HUMAN_CHECKPOINT
  nFCAT_AI_THREAT_WATCH -->|testa| nRDX_902E560AA9EA1F
  nFCAT_AI_RISK_EXPLORER -->|testa| nRDX_902E560AA9EA1F
  nFCAT_THREATDEFENCE_AGENTIC_ATTACK_DETECTIONS -->|testa| nRDX_902E560AA9EA1F
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_902E560AA9EA1F lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T015 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_032,nDET_AI_048,nDET_AI_058,nDET_AI_059,nDET_AI_066,nDET_AI_046 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nCAMPAIGN_GTG_10007,nCAMPAIGN_GTG_20006,nCAMPAIGN_GTG1002_AI_ESPIONAGE,nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_AGENT_TELEMETRY,nCTRL_HUMAN_CHECKPOINT control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_CyberScoop,nPUB_Responsible_AI_Collaborative source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_AML_T0124 framework
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_AI_THREAT_WATCH,nFCAT_AI_RISK_EXPLORER,nFCAT_THREATDEFENCE_AGENTIC_ATTACK_DETECTIONS tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “Security software company Ivanti suspended all of its IT Service Management (ITSM) cloud environments after an automated attack powered by ARTEX was used to abuse the platform’s legitimate functions. The company took the systems offline to ... (https://incidentdatabase.ai/cite/1912#8781)”
- Publicado em 2026-12-22 por CyberScoop, Responsible AI Collaborative; coletado pelo radar em 2026-12-27.

## Como o avaliador leu

- Aprovado para explicação. Admiralty B1 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática moderate (nunca alta sem leitura humana).
- Proximidade da fonte: só imprensa ou agregador; links citados para buscar a fonte primária: https://incidentdatabase.ai/cite/1912#8781
- Tipo de evidência: pesquisa, análise ou comentário
- Ressalvas do catálogo: Agregador: serve para descobrir; cite a fonte primária de cada caso.

## Onde se encaixa na taxonomia

- LLMI-T015 Agentic Attack Orchestration (termos: artex; tags do radar: threat-actor-misuse): MITRE ATLAS AML.T0124

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: CAMPAIGN-GTG-10007 (GTG-10007 exploit foundry and autonomous attack frameworks); CAMPAIGN-GTG-20006 (GTG-20006 Claude-driven espionage operation lifecycle); CAMPAIGN-GTG1002-AI-ESPIONAGE (GTG-1002 AI-orchestrated espionage); CAMPAIGN-JADEPUFFER-AGENTIC-EXTORTION (JADEPUFFER agentic database extortion)
- Detecções que cobrem essas técnicas: DET-AI-032 Agent Runtime Launched in Unattended Auto-Approve Mode (N2); DET-AI-048 Agentic Offensive Framework Fingerprints (User Agents, Probe Artifacts, Callback Services) (N2); DET-AI-058 Internal Scanner or Asset Platform Hands Targets to an Agentic Offensive Framework (N2); DET-AI-059 Python sitecustomize or usercustomize Written Outside a Package Install (N2); DET-AI-066 CyberStrikeAI WebShell Host Artifacts (OSPROBE Fingerprint and SystemUpdate Persistence) (N2); DET-AI-046 Sub-Second Permission Probing With Cloud Credentials (N1)
- Controles que mitigam: CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry; CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actions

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
| E1 | Relevância para IA | pass | tags: agentic-offensive, agents-mcp, incident, threat-actor-misuse; termos: agentic, agentic offensive, ARTEX, artificial intelligence, offensive framework, watch:artex |
| E2 | Proximidade da fonte | warn | só imprensa ou agregador; links citados para buscar a fonte primária: https://incidentdatabase.ai/cite/1912#8781 |
| E3 | Corroboração por publicador | pass | 2 publicadores: CyberScoop, Responsible AI Collaborative |
| E4 | Tipo de evidência | info | pesquisa, análise ou comentário |
| E5 | Datas | pass | publicado 2026-12-22, coletado 2026-12-27 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E9 | Ressalvas do catálogo | warn | Agregador: serve para descobrir; cite a fonte primária de cada caso. |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: B |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T015 |

## Fontes do radar

- CyberScoop (CyberScoop, grau B, secondary): <https://cyberscoop.com/ivanti-itsm-cloud-offline-artex-ai-attack-storm-3429/>
- AI Incident Database (novos relatos) (Responsible AI Collaborative, grau B, aggregator): <https://cyberscoop.com/ivanti-itsm-cloud-offline-artex-ai-attack-storm-3429/>

Links citados no resumo (candidatos a fonte primária):

- <https://incidentdatabase.ai/cite/1912#8781>
