# CVE-2026-102651: DelphiMVCFramework is an open-source framework for building RESTful services, JSON-RPC APIs, web applications and MCP servers with Delphi. I

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://nvd.nist.gov/vuln/detail/CVE-2026-102651>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-C2321EA5C5AC27` · 62 pontos |
| Publicado / coletado | 2026-12-22 / 2026-12-23 |
| Publicadores | NIST |
| Tipo | vulnerability |
| Admiralty | A2 |
| Status de evidência | reported |
| Confiança automática | low |
| Técnicas (automático) | LLMI-T008, LLMI-T024 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_C2321EA5C5AC27(["CVE-2026-102651: DelphiMVCFramework is an open-source framew"])
  nPUB_NIST["NIST (A)"]
  nID_CVE_2026_102651>"CVE-2026-102651"]
  nLLMI_T008{{"LLMI-T008 Agent Tool Misuse"}}
  nFW_ASI02_2026["OWASP Agentic Top 10 ASI02:2026"]
  nFW_AML_T0053["MITRE ATLAS AML.T0053"]
  nLLMI_T024{{"LLMI-T024 Exposed or Misconfigured AI Services"}}
  nFW_AML_T0132["MITRE ATLAS AML.T0132"]
  nDET_AI_056[["DET-AI-056 Unauthenticated or Unexpected Call to an AI Platf"]]
  nDET_AI_074[["DET-AI-074 MCP HTTP Endpoint Reached With a Loopback Host Fr"]]
  nDET_AI_053[["DET-AI-053 AI Service or Gateway Process Spawns a Shell or N"]]
  nDET_AI_059[["DET-AI-059 Python sitecustomize or usercustomize Written Out"]]
  nDET_AI_061[["DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud "]]
  nDET_AI_070[["DET-AI-070 Instruction-Like Text Planted in Identity-Provide"]]
  nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026("CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026 LLMjacking ")
  nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION("CAMPAIGN-JADEPUFFER-AGENTIC-EXTORTION JADEPUFFER agentic dat")
  nINCIDENT_AWS_MADPOT_MCP_AGENT_2026("INCIDENT-AWS-MADPOT-MCP-AGENT-2026 Suspected autonomous agen")
  nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08("INCIDENT-MSFT-AI-WORKLOAD-COMPROMISES-2026-08 Microsoft inve")
  nCTRL_AI_INVENTORY[("CTRL-AI-INVENTORY AI Asset and Service Inventory")]
  nCTRL_AI_SERVICE_EXPOSURE[("CTRL-AI-SERVICE-EXPOSURE AI Service Exposure Management")]
  nCTRL_CONTEXTUAL_AUTHZ[("CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization")]
  nFCAT_SNYK_AGENT_SCAN["Snyk Agent Scan (ex-mcp-scan)"]
  nFCAT_CISCO_MCP_SCANNER["Cisco MCP Scanner"]
  nFCAT_NVIDIA_SKILLSPECTOR["NVIDIA/SkillSpector"]
  nPUB_NIST -->|publica| nRDX_C2321EA5C5AC27
  nRDX_C2321EA5C5AC27 -->|cita| nID_CVE_2026_102651
  nRDX_C2321EA5C5AC27 -->|relacionada (automática)| nLLMI_T008
  nLLMI_T008 -->|mapeia para| nFW_ASI02_2026
  nLLMI_T008 -->|mapeia para| nFW_AML_T0053
  nRDX_C2321EA5C5AC27 -->|relacionada (automática)| nLLMI_T024
  nLLMI_T024 -->|mapeia para| nFW_AML_T0132
  nDET_AI_056 -->|detecta| nLLMI_T008
  nDET_AI_056 -->|detecta| nLLMI_T024
  nDET_AI_074 -->|detecta| nLLMI_T008
  nDET_AI_074 -->|detecta| nLLMI_T024
  nDET_AI_053 -->|detecta| nLLMI_T024
  nDET_AI_059 -->|detecta| nLLMI_T024
  nDET_AI_061 -->|detecta| nLLMI_T008
  nDET_AI_070 -->|detecta| nLLMI_T008
  nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026 -->|demonstra| nLLMI_T024
  nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION -->|demonstra| nLLMI_T024
  nINCIDENT_AWS_MADPOT_MCP_AGENT_2026 -->|demonstra| nLLMI_T024
  nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08 -->|demonstra| nLLMI_T024
  nLLMI_T024 -->|mitigada por| nCTRL_AI_INVENTORY
  nLLMI_T024 -->|mitigada por| nCTRL_AI_SERVICE_EXPOSURE
  nLLMI_T008 -->|mitigada por| nCTRL_CONTEXTUAL_AUTHZ
  nFCAT_SNYK_AGENT_SCAN -->|testa| nRDX_C2321EA5C5AC27
  nFCAT_CISCO_MCP_SCANNER -->|testa| nRDX_C2321EA5C5AC27
  nFCAT_NVIDIA_SKILLSPECTOR -->|testa| nRDX_C2321EA5C5AC27
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_C2321EA5C5AC27 lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T008,nLLMI_T024 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_056,nDET_AI_074,nDET_AI_053,nDET_AI_059,nDET_AI_061,nDET_AI_070 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026,nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION,nINCIDENT_AWS_MADPOT_MCP_AGENT_2026,nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_AI_INVENTORY,nCTRL_AI_SERVICE_EXPOSURE,nCTRL_CONTEXTUAL_AUTHZ control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_NIST source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_ASI02_2026,nFW_AML_T0053,nFW_AML_T0132 framework
  classDef identifier fill:#ffecec,stroke:#a02d2d
  class nID_CVE_2026_102651 identifier
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_SNYK_AGENT_SCAN,nFCAT_CISCO_MCP_SCANNER,nFCAT_NVIDIA_SKILLSPECTOR tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “DelphiMVCFramework is an open-source framework for building RESTful services, JSON-RPC APIs, web applications and MCP servers with Delphi. In versions 3.5.0-silicon-rc4 and earlier, the JWT middleware uses a publicly known signing secret when an application enables it without providing its own secret. An unauthenticated remote attacker can forge a token accepted by those deployments and impersonate users or assume their roles. The default is present in the middleware's convenience API as well a…”
- Publicado em 2026-12-22 por NIST; coletado pelo radar em 2026-12-23.

## Como o avaliador leu

- Aprovado para explicação. Admiralty A2 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática low (nunca alta sem leitura humana).
- Corroboração por publicador: fonte única
- Tipo de evidência: vulnerabilidade com identificador público

## Onde se encaixa na taxonomia

- LLMI-T008 Agent Tool Misuse (termos: mcp, mcp server; tags do radar: agents-mcp): OWASP Agentic Top 10 2026 ASI02:2026, MITRE ATLAS AML.T0053
- LLMI-T024 Exposed or Misconfigured AI Services (termos: unauthenticated; tags do radar: ai-vulnerability): MITRE ATLAS AML.T0132

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026 (LLMjacking with stolen cloud identities: UNC6993 and 'LLM mixer' resale gateways such as Jet Night (GTIG/Mandiant)); CAMPAIGN-JADEPUFFER-AGENTIC-EXTORTION (JADEPUFFER agentic database extortion); INCIDENT-AWS-MADPOT-MCP-AGENT-2026 (Suspected autonomous agent runs a 94-action intrusion attempt against an AWS decoy MCP server in 12.7 minutes); INCIDENT-MSFT-AI-WORKLOAD-COMPROMISES-2026-08 (Microsoft investigations: compromises of a LiteLLM gateway, a RAGFlow deployment and a Kestra workflow environment for keys, persistence and mining)
- Detecções que cobrem essas técnicas: DET-AI-056 Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint (N2); DET-AI-074 MCP HTTP Endpoint Reached With a Loopback Host From a Remote Client, or a Foreign Host From Loopback (N2); DET-AI-053 AI Service or Gateway Process Spawns a Shell or Network Utility (N2); DET-AI-059 Python sitecustomize or usercustomize Written Outside a Package Install (N2); DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud Metadata, Link-Local or Site-Local Address (N2); DET-AI-070 Instruction-Like Text Planted in Identity-Provider Log Fields Read by AI Agents (N2)
- Controles que mitigam: CTRL-AI-INVENTORY AI Asset and Service Inventory; CTRL-AI-SERVICE-EXPOSURE AI Service Exposure Management; CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization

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
- Avaliar um registro em data/vulnerabilities.json para CVE-2026-102651.
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agents-mcp, ai-vulnerability; termos: mcp server, mcp servers |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: NIST |
| E3 | Corroboração por publicador | info | fonte única |
| E4 | Tipo de evidência | info | vulnerabilidade com identificador público |
| E5 | Datas | pass | publicado 2026-12-22, coletado 2026-12-23 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: A |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T008, LLMI-T024 |

## Fontes do radar

- NVD CVE API 2.0: CVEs publicados com termos de IA (NIST, grau A, primary): <https://nvd.nist.gov/vuln/detail/CVE-2026-102651>
