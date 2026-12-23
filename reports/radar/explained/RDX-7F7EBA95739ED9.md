# CVE-2026-102288: fastCRW is a fast, lightweight Rust web scraper, crawler, and search API with an MCP server for AI agents. Prior to 0.26.1, crw-server appli

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://nvd.nist.gov/vuln/detail/CVE-2026-102288>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-7F7EBA95739ED9` · 74 pontos |
| Publicado / coletado | 2026-12-11 / 2026-12-21 |
| Publicadores | NIST |
| Tipo | vulnerability |
| Admiralty | A2 |
| Status de evidência | reported |
| Confiança automática | low |
| Técnicas (automático) | LLMI-T008, LLMI-T024, LLMI-T016 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_7F7EBA95739ED9(["CVE-2026-102288: fastCRW is a fast, lightweight Rust web scr"])
  nPUB_NIST["NIST (A)"]
  nID_CVE_2026_102288>"CVE-2026-102288"]
  nLLMI_T008{{"LLMI-T008 Agent Tool Misuse"}}
  nFW_ASI02_2026["OWASP Agentic Top 10 ASI02:2026"]
  nFW_AML_T0053["MITRE ATLAS AML.T0053"]
  nLLMI_T024{{"LLMI-T024 Exposed or Misconfigured AI Services"}}
  nFW_AML_T0132["MITRE ATLAS AML.T0132"]
  nLLMI_T016{{"LLMI-T016 AI Gateway Credential Compromise"}}
  nDET_AI_056[["DET-AI-056 Unauthenticated or Unexpected Call to an AI Platf"]]
  nDET_AI_053[["DET-AI-053 AI Service or Gateway Process Spawns a Shell or N"]]
  nDET_AI_074[["DET-AI-074 MCP HTTP Endpoint Reached With a Loopback Host Fr"]]
  nDET_AI_075[["DET-AI-075 Request With a Non-Lowercase Content-Type Media T"]]
  nDET_AI_059[["DET-AI-059 Python sitecustomize or usercustomize Written Out"]]
  nDET_AI_060[["DET-AI-060 Canary Credential That Only Ever Lived in LLM Pro"]]
  nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026("CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026 LLMjacking ")
  nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08("INCIDENT-MSFT-AI-WORKLOAD-COMPROMISES-2026-08 Microsoft inve")
  nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08("INCIDENT-WIZ-AI-HONEYPOT-90D-2026-08 Wiz honeypots over 90 d")
  nINCIDENT_SYMANTEC_MOONCRACK_AI_GATEWAY_PROBE_2026_10("INCIDENT-SYMANTEC-MOONCRACK-AI-GATEWAY-PROBE-2026-10 Mooncra")
  nCTRL_AI_INVENTORY[("CTRL-AI-INVENTORY AI Asset and Service Inventory")]
  nCTRL_AI_SERVICE_EXPOSURE[("CTRL-AI-SERVICE-EXPOSURE AI Service Exposure Management")]
  nCTRL_CONTEXTUAL_AUTHZ[("CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization")]
  nCTRL_SECRET_ISOLATION[("CTRL-SECRET-ISOLATION Secret Isolation")]
  nFCAT_SNYK_AGENT_SCAN["Snyk Agent Scan (ex-mcp-scan)"]
  nFCAT_CISCO_MCP_SCANNER["Cisco MCP Scanner"]
  nFCAT_NVIDIA_SKILLSPECTOR["NVIDIA/SkillSpector"]
  nPUB_NIST -->|publica| nRDX_7F7EBA95739ED9
  nRDX_7F7EBA95739ED9 -->|cita| nID_CVE_2026_102288
  nRDX_7F7EBA95739ED9 -->|relacionada (automática)| nLLMI_T008
  nLLMI_T008 -->|mapeia para| nFW_ASI02_2026
  nLLMI_T008 -->|mapeia para| nFW_AML_T0053
  nRDX_7F7EBA95739ED9 -->|relacionada (automática)| nLLMI_T024
  nLLMI_T024 -->|mapeia para| nFW_AML_T0132
  nRDX_7F7EBA95739ED9 -->|relacionada (automática)| nLLMI_T016
  nDET_AI_056 -->|detecta| nLLMI_T008
  nDET_AI_056 -->|detecta| nLLMI_T016
  nDET_AI_056 -->|detecta| nLLMI_T024
  nDET_AI_053 -->|detecta| nLLMI_T016
  nDET_AI_053 -->|detecta| nLLMI_T024
  nDET_AI_074 -->|detecta| nLLMI_T008
  nDET_AI_074 -->|detecta| nLLMI_T024
  nDET_AI_075 -->|detecta| nLLMI_T016
  nDET_AI_075 -->|detecta| nLLMI_T024
  nDET_AI_059 -->|detecta| nLLMI_T024
  nDET_AI_060 -->|detecta| nLLMI_T016
  nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026 -->|demonstra| nLLMI_T016
  nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026 -->|demonstra| nLLMI_T024
  nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08 -->|demonstra| nLLMI_T016
  nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08 -->|demonstra| nLLMI_T024
  nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08 -->|demonstra| nLLMI_T016
  nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08 -->|demonstra| nLLMI_T024
  nINCIDENT_SYMANTEC_MOONCRACK_AI_GATEWAY_PROBE_2026_10 -->|demonstra| nLLMI_T016
  nINCIDENT_SYMANTEC_MOONCRACK_AI_GATEWAY_PROBE_2026_10 -->|demonstra| nLLMI_T024
  nLLMI_T024 -->|mitigada por| nCTRL_AI_INVENTORY
  nLLMI_T024 -->|mitigada por| nCTRL_AI_SERVICE_EXPOSURE
  nLLMI_T008 -->|mitigada por| nCTRL_CONTEXTUAL_AUTHZ
  nLLMI_T016 -->|mitigada por| nCTRL_SECRET_ISOLATION
  nFCAT_SNYK_AGENT_SCAN -->|testa| nRDX_7F7EBA95739ED9
  nFCAT_CISCO_MCP_SCANNER -->|testa| nRDX_7F7EBA95739ED9
  nFCAT_NVIDIA_SKILLSPECTOR -->|testa| nRDX_7F7EBA95739ED9
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_7F7EBA95739ED9 lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T008,nLLMI_T024,nLLMI_T016 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_056,nDET_AI_053,nDET_AI_074,nDET_AI_075,nDET_AI_059,nDET_AI_060 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026,nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08,nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08,nINCIDENT_SYMANTEC_MOONCRACK_AI_GATEWAY_PROBE_2026_10 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_AI_INVENTORY,nCTRL_AI_SERVICE_EXPOSURE,nCTRL_CONTEXTUAL_AUTHZ,nCTRL_SECRET_ISOLATION control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_NIST source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_ASI02_2026,nFW_AML_T0053,nFW_AML_T0132 framework
  classDef identifier fill:#ffecec,stroke:#a02d2d
  class nID_CVE_2026_102288 identifier
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_SNYK_AGENT_SCAN,nFCAT_CISCO_MCP_SCANNER,nFCAT_NVIDIA_SKILLSPECTOR tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “fastCRW is a fast, lightweight Rust web scraper, crawler, and search API with an MCP server for AI agents. Prior to 0.26.1, crw-server applies API-key authentication only to the API router, leaving POST /admin/breakers/reset, GET /metrics, and GET /metrics/renderer-breakers on the unauthenticated base router even when API keys are configured. An unauthenticated caller can reset renderer circuit breakers and read internal telemetry, causing availability tampering and information disclosure. A pe…”
- Publicado em 2026-12-11 por NIST; coletado pelo radar em 2026-12-21.

## Como o avaliador leu

- Aprovado para explicação. Admiralty A2 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática low (nunca alta sem leitura humana).
- Corroboração por publicador: fonte única
- Tipo de evidência: vulnerabilidade com identificador público

## Onde se encaixa na taxonomia

- LLMI-T008 Agent Tool Misuse (termos: mcp, mcp server; tags do radar: agents-mcp): OWASP Agentic Top 10 2026 ASI02:2026, MITRE ATLAS AML.T0053
- LLMI-T024 Exposed or Misconfigured AI Services (termos: unauthenticated; tags do radar: ai-vulnerability): MITRE ATLAS AML.T0132
- LLMI-T016 AI Gateway Credential Compromise (termos: api key)

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026 (LLMjacking with stolen cloud identities: UNC6993 and 'LLM mixer' resale gateways such as Jet Night (GTIG/Mandiant)); INCIDENT-MSFT-AI-WORKLOAD-COMPROMISES-2026-08 (Microsoft investigations: compromises of a LiteLLM gateway, a RAGFlow deployment and a Kestra workflow environment for keys, persistence and mining); INCIDENT-WIZ-AI-HONEYPOT-90D-2026-08 (Wiz honeypots over 90 days: LiteLLM MCP flaws exploited for mining, blind prompt injection against agent frameworks, keys read from process memory); INCIDENT-SYMANTEC-MOONCRACK-AI-GATEWAY-PROBE-2026-10 (Mooncrack: one source sends 267 requests at a LiteLLM and MCP honeypot hunting gateway keys, metadata SSRF and MCP code injection (Symantec))
- Detecções que cobrem essas técnicas: DET-AI-056 Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint (N2); DET-AI-053 AI Service or Gateway Process Spawns a Shell or Network Utility (N2); DET-AI-074 MCP HTTP Endpoint Reached With a Loopback Host From a Remote Client, or a Foreign Host From Loopback (N2); DET-AI-075 Request With a Non-Lowercase Content-Type Media Type Reaching a LiteLLM Proxy (N2); DET-AI-059 Python sitecustomize or usercustomize Written Outside a Package Install (N2); DET-AI-060 Canary Credential That Only Ever Lived in LLM Prompts Is Used (N2)
- Controles que mitigam: CTRL-AI-INVENTORY AI Asset and Service Inventory; CTRL-AI-SERVICE-EXPOSURE AI Service Exposure Management; CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization; CTRL-SECRET-ISOLATION Secret Isolation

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
- Avaliar um registro em data/vulnerabilities.json para CVE-2026-102288.
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agents-mcp, ai-vulnerability; termos: ai agent, ai agents, mcp server |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: NIST |
| E3 | Corroboração por publicador | info | fonte única |
| E4 | Tipo de evidência | info | vulnerabilidade com identificador público |
| E5 | Datas | pass | publicado 2026-12-11, coletado 2026-12-21 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: A |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T008, LLMI-T024, LLMI-T016 |

## Fontes do radar

- NVD CVE API 2.0: CVEs publicados com termos de IA (NIST, grau A, primary): <https://nvd.nist.gov/vuln/detail/CVE-2026-102288>
