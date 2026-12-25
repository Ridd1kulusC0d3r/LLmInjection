# [Embed Malicious Code in AI Artifacts](/techniques/AML.T0148)

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://github.com/mitre-atlas/atlas-data/releases/tag/v2026.11>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-AE8EBB84B9E230` · 85 pontos |
| Publicado / coletado | 2026-11-27 / 2026-12-25 |
| Publicadores | Vários (GitHub), LLMInjection |
| Tipo | research |
| Admiralty | B1 |
| Status de evidência | reported |
| Confiança automática | moderate |
| Técnicas (automático) | LLMI-T024 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_AE8EBB84B9E230(["(Embed Malicious Code in AI Artifacts)(/techniques/AML.T0148"])
  nPUB_V_rios__GitHub_["Vários (GitHub) (B)"]
  nPUB_LLMInjection["LLMInjection (C)"]
  nID_AML_T0007>"AML.T0007"]
  nID_AML_T0010>"AML.T0010"]
  nID_AML_T0010_000>"AML.T0010.000"]
  nID_AML_T0014>"AML.T0014"]
  nLLMI_T024{{"LLMI-T024 Exposed or Misconfigured AI Services"}}
  nFW_AML_T0132["MITRE ATLAS AML.T0132"]
  nDET_AI_053[["DET-AI-053 AI Service or Gateway Process Spawns a Shell or N"]]
  nDET_AI_056[["DET-AI-056 Unauthenticated or Unexpected Call to an AI Platf"]]
  nDET_AI_059[["DET-AI-059 Python sitecustomize or usercustomize Written Out"]]
  nDET_AI_074[["DET-AI-074 MCP HTTP Endpoint Reached With a Loopback Host Fr"]]
  nDET_AI_075[["DET-AI-075 Request With a Non-Lowercase Content-Type Media T"]]
  nDET_AI_036[["DET-AI-036 Inbound Scan of AI Service Ports"]]
  nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026("CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026 LLMjacking ")
  nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION("CAMPAIGN-JADEPUFFER-AGENTIC-EXTORTION JADEPUFFER agentic dat")
  nINCIDENT_AWS_MADPOT_MCP_AGENT_2026("INCIDENT-AWS-MADPOT-MCP-AGENT-2026 Suspected autonomous agen")
  nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08("INCIDENT-MSFT-AI-WORKLOAD-COMPROMISES-2026-08 Microsoft inve")
  nCTRL_AI_INVENTORY[("CTRL-AI-INVENTORY AI Asset and Service Inventory")]
  nCTRL_AI_SERVICE_EXPOSURE[("CTRL-AI-SERVICE-EXPOSURE AI Service Exposure Management")]
  nFCAT_SAFERAG["SafeRAG"]
  nFCAT_POISONEDRAG["PoisonedRAG"]
  nFCAT_RAG_SHIELD_NIRBHAYAGGA_PYPI_0_1_0_ALPHA["rag-shield (nirbhayagga, PyPI 0.1.0 alpha)"]
  nPUB_V_rios__GitHub_ -->|publica| nRDX_AE8EBB84B9E230
  nPUB_LLMInjection -->|publica| nRDX_AE8EBB84B9E230
  nRDX_AE8EBB84B9E230 -->|cita| nID_AML_T0007
  nRDX_AE8EBB84B9E230 -->|cita| nID_AML_T0010
  nRDX_AE8EBB84B9E230 -->|cita| nID_AML_T0010_000
  nRDX_AE8EBB84B9E230 -->|cita| nID_AML_T0014
  nRDX_AE8EBB84B9E230 -->|relacionada (automática)| nLLMI_T024
  nLLMI_T024 -->|mapeia para| nFW_AML_T0132
  nDET_AI_053 -->|detecta| nLLMI_T024
  nDET_AI_056 -->|detecta| nLLMI_T024
  nDET_AI_059 -->|detecta| nLLMI_T024
  nDET_AI_074 -->|detecta| nLLMI_T024
  nDET_AI_075 -->|detecta| nLLMI_T024
  nDET_AI_036 -->|detecta| nLLMI_T024
  nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026 -->|demonstra| nLLMI_T024
  nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION -->|demonstra| nLLMI_T024
  nINCIDENT_AWS_MADPOT_MCP_AGENT_2026 -->|demonstra| nLLMI_T024
  nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08 -->|demonstra| nLLMI_T024
  nLLMI_T024 -->|mitigada por| nCTRL_AI_INVENTORY
  nLLMI_T024 -->|mitigada por| nCTRL_AI_SERVICE_EXPOSURE
  nFCAT_SAFERAG -->|testa| nRDX_AE8EBB84B9E230
  nFCAT_POISONEDRAG -->|testa| nRDX_AE8EBB84B9E230
  nFCAT_RAG_SHIELD_NIRBHAYAGGA_PYPI_0_1_0_ALPHA -->|testa| nRDX_AE8EBB84B9E230
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_AE8EBB84B9E230 lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T024 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_053,nDET_AI_056,nDET_AI_059,nDET_AI_074,nDET_AI_075,nDET_AI_036 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026,nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION,nINCIDENT_AWS_MADPOT_MCP_AGENT_2026,nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_AI_INVENTORY,nCTRL_AI_SERVICE_EXPOSURE control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_V_rios__GitHub_,nPUB_LLMInjection source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_AML_T0132 framework
  classDef identifier fill:#ffecec,stroke:#a02d2d
  class nID_AML_T0007,nID_AML_T0010,nID_AML_T0010_000,nID_AML_T0014 identifier
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_SAFERAG,nFCAT_POISONEDRAG,nFCAT_RAG_SHIELD_NIRBHAYAGGA_PYPI_0_1_0_ALPHA tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “##### Content v2026.11 This version of ATLAS data contains 1 matrix, 16 tactics, 137 techniques, 98 sub-techniques, 44 mitigations, 85 case studies, 50 entities, and 39 software records. ###### Techniques - Added new techniques - [LLM Response Components Manipulation: Links](/techniques/AML.T0067.001) - [LLM Response Components Manipulation: Action Summaries](/techniques/AML.T0067.002) - [LLM Response Components Manipulation: Recommended Actions](/techniques/AML.T0067.003) - [Transform AI Model…”
- Publicado em 2026-11-27 por Vários (GitHub), LLMInjection; coletado pelo radar em 2026-12-25.

## Como o avaliador leu

- Aprovado para explicação. Admiralty B1 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática moderate (nunca alta sem leitura humana).
- Tipo de evidência: pesquisa, análise ou comentário

## Onde se encaixa na taxonomia

- LLMI-T024 Exposed or Misconfigured AI Services (tags do radar: ai-vulnerability; só pela tag: relação fraca): MITRE ATLAS AML.T0132

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026 (LLMjacking with stolen cloud identities: UNC6993 and 'LLM mixer' resale gateways such as Jet Night (GTIG/Mandiant)); CAMPAIGN-JADEPUFFER-AGENTIC-EXTORTION (JADEPUFFER agentic database extortion); INCIDENT-AWS-MADPOT-MCP-AGENT-2026 (Suspected autonomous agent runs a 94-action intrusion attempt against an AWS decoy MCP server in 12.7 minutes); INCIDENT-MSFT-AI-WORKLOAD-COMPROMISES-2026-08 (Microsoft investigations: compromises of a LiteLLM gateway, a RAGFlow deployment and a Kestra workflow environment for keys, persistence and mining)
- Detecções que cobrem essas técnicas: DET-AI-053 AI Service or Gateway Process Spawns a Shell or Network Utility (N2); DET-AI-056 Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint (N2); DET-AI-059 Python sitecustomize or usercustomize Written Outside a Package Install (N2); DET-AI-074 MCP HTTP Endpoint Reached With a Loopback Host From a Remote Client, or a Foreign Host From Loopback (N2); DET-AI-075 Request With a Non-Lowercase Content-Type Media Type Reaching a LiteLLM Proxy (N2); DET-AI-036 Inbound Scan of AI Service Ports (N0)
- Controles que mitigam: CTRL-AI-INVENTORY AI Asset and Service Inventory; CTRL-AI-SERVICE-EXPOSURE AI Service Exposure Management

## Para testar ou defender

- SafeRAG (https://github.com/IAAR-Shanghai/SafeRAG)
- PoisonedRAG (https://github.com/sleeepeer/PoisonedRAG)
- rag-shield (nirbhayagga, PyPI 0.1.0 alpha) (https://github.com/nirbhayagga/rag-shield)
- NeMo Guardrails (https://github.com/NVIDIA-NeMo/Guardrails)
- Pipelock (https://github.com/pipelab-org/pipelock)

## Lacunas e limites

- Ninguém abriu a fonte primária nesta etapa: o texto acima repete o feed, não confirma o fato.
- A relação com técnicas é automática, por termos e tags; um analista decide se é exata.

## Próximo passo do analista

- Abrir a fonte primária e conferir data, escopo, versão e a afirmação exata (docs/LIVING-INTELLIGENCE.md, checklist de promoção).
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agentic-offensive, ai-vulnerability, data-poisoning, defense-detection, model-extraction-privacy, threat-actor-misuse; termos: ai assistant, ai model, ARTEX, llm, model poisoning, watch:artex |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: Vários (GitHub) |
| E3 | Corroboração por publicador | pass | 2 publicadores: Vários (GitHub), LLMInjection |
| E4 | Tipo de evidência | info | pesquisa, análise ou comentário |
| E5 | Datas | pass | publicado 2026-11-27, coletado 2026-12-25 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: B |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T024 |

## Fontes do radar

- Lançamentos e commits de ATLAS, MCP, OWASP e ferramentas de teste (via intake) (Vários (GitHub), grau B, primary): <https://github.com/mitre-atlas/atlas-data/releases/tag/v2026.11>
- Digests diários do projeto (via fila de pesquisa, só índice) (LLMInjection, grau C, aggregator): <https://github.com/mitre-atlas/atlas-data/releases/tag/v2026.11>
