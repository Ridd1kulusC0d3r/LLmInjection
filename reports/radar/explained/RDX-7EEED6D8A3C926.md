# CVE-2027-1972: Postiz offers an MCP server that accepts the same API key as the public API and exposes the Postiz tools and the AI agent to MCP clients. Th

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://nvd.nist.gov/vuln/detail/CVE-2027-1972>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-7EEED6D8A3C926` · 68 pontos |
| Publicado / coletado | 2027-01-01 / 2027-01-01 |
| Publicadores | NIST |
| Tipo | vulnerability |
| Admiralty | A2 |
| Status de evidência | reported |
| Confiança automática | low |
| Técnicas (automático) | LLMI-T008, LLMI-T016 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_7EEED6D8A3C926(["CVE-2027-1972: Postiz offers an MCP server that accepts the "])
  nPUB_NIST["NIST (A)"]
  nID_CVE_2027_1972>"CVE-2027-1972"]
  nLLMI_T008{{"LLMI-T008 Agent Tool Misuse"}}
  nFW_ASI02_2026["OWASP Agentic Top 10 ASI02:2026"]
  nFW_AML_T0053["MITRE ATLAS AML.T0053"]
  nLLMI_T016{{"LLMI-T016 AI Gateway Credential Compromise"}}
  nDET_AI_056[["DET-AI-056 Unauthenticated or Unexpected Call to an AI Platf"]]
  nDET_AI_053[["DET-AI-053 AI Service or Gateway Process Spawns a Shell or N"]]
  nDET_AI_060[["DET-AI-060 Canary Credential That Only Ever Lived in LLM Pro"]]
  nDET_AI_061[["DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud "]]
  nDET_AI_070[["DET-AI-070 Instruction-Like Text Planted in Identity-Provide"]]
  nDET_AI_072[["DET-AI-072 Git Invoked With an Execution-Capable Config Over"]]
  nINCIDENT_RED_SECURITY_ARTEX_DECEIVES_CORPORATE_AGENT_2026_12("INCIDENT-RED-SECURITY-ARTEX-DECEIVES-CORPORATE-AGENT-2026-12")
  nINCIDENT_SALT_MCP_OAUTH_ACCOUNT_TAKEOVER_2026_12("INCIDENT-SALT-MCP-OAUTH-ACCOUNT-TAKEOVER-2026-12 One-click a")
  nINCIDENT_MITTWALD_MCP_SERVER_2026_10("INCIDENT-MITTWALD-MCP-SERVER-2026-10 Shell injection in the ")
  nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026("CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026 LLMjacking ")
  nCTRL_CONTEXTUAL_AUTHZ[("CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization")]
  nCTRL_SECRET_ISOLATION[("CTRL-SECRET-ISOLATION Secret Isolation")]
  nFCAT_SNYK_AGENT_SCAN["Snyk Agent Scan (ex-mcp-scan)"]
  nFCAT_CISCO_MCP_SCANNER["Cisco MCP Scanner"]
  nFCAT_NVIDIA_SKILLSPECTOR["NVIDIA/SkillSpector"]
  nPUB_NIST -->|publica| nRDX_7EEED6D8A3C926
  nRDX_7EEED6D8A3C926 -->|cita| nID_CVE_2027_1972
  nRDX_7EEED6D8A3C926 -->|relacionada (automática)| nLLMI_T008
  nLLMI_T008 -->|mapeia para| nFW_ASI02_2026
  nLLMI_T008 -->|mapeia para| nFW_AML_T0053
  nRDX_7EEED6D8A3C926 -->|relacionada (automática)| nLLMI_T016
  nDET_AI_056 -->|detecta| nLLMI_T008
  nDET_AI_056 -->|detecta| nLLMI_T016
  nDET_AI_053 -->|detecta| nLLMI_T016
  nDET_AI_060 -->|detecta| nLLMI_T016
  nDET_AI_061 -->|detecta| nLLMI_T008
  nDET_AI_070 -->|detecta| nLLMI_T008
  nDET_AI_072 -->|detecta| nLLMI_T008
  nINCIDENT_RED_SECURITY_ARTEX_DECEIVES_CORPORATE_AGENT_2026_12 -->|demonstra| nLLMI_T008
  nINCIDENT_RED_SECURITY_ARTEX_DECEIVES_CORPORATE_AGENT_2026_12 -->|demonstra| nLLMI_T016
  nINCIDENT_SALT_MCP_OAUTH_ACCOUNT_TAKEOVER_2026_12 -->|demonstra| nLLMI_T008
  nINCIDENT_SALT_MCP_OAUTH_ACCOUNT_TAKEOVER_2026_12 -->|demonstra| nLLMI_T016
  nINCIDENT_MITTWALD_MCP_SERVER_2026_10 -->|demonstra| nLLMI_T008
  nINCIDENT_MITTWALD_MCP_SERVER_2026_10 -->|demonstra| nLLMI_T016
  nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026 -->|demonstra| nLLMI_T016
  nLLMI_T008 -->|mitigada por| nCTRL_CONTEXTUAL_AUTHZ
  nLLMI_T016 -->|mitigada por| nCTRL_SECRET_ISOLATION
  nFCAT_SNYK_AGENT_SCAN -->|testa| nRDX_7EEED6D8A3C926
  nFCAT_CISCO_MCP_SCANNER -->|testa| nRDX_7EEED6D8A3C926
  nFCAT_NVIDIA_SKILLSPECTOR -->|testa| nRDX_7EEED6D8A3C926
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_7EEED6D8A3C926 lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T008,nLLMI_T016 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_056,nDET_AI_053,nDET_AI_060,nDET_AI_061,nDET_AI_070,nDET_AI_072 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nINCIDENT_RED_SECURITY_ARTEX_DECEIVES_CORPORATE_AGENT_2026_12,nINCIDENT_SALT_MCP_OAUTH_ACCOUNT_TAKEOVER_2026_12,nINCIDENT_MITTWALD_MCP_SERVER_2026_10,nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_CONTEXTUAL_AUTHZ,nCTRL_SECRET_ISOLATION control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_NIST source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_ASI02_2026,nFW_AML_T0053 framework
  classDef identifier fill:#ffecec,stroke:#a02d2d
  class nID_CVE_2027_1972 identifier
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_SNYK_AGENT_SCAN,nFCAT_CISCO_MCP_SCANNER,nFCAT_NVIDIA_SKILLSPECTOR tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “Postiz offers an MCP server that accepts the same API key as the public API and exposes the Postiz tools and the AI agent to MCP clients. The public API refuses an organization without a subscription, and the web interface makes the AI agent available on paid plans only. The MCP endpoints that sign in with an API key did not check for a subscription, so an organization without one could connect and call the agent, and each call ran the configured language model at the operator's expense. No cre…”
- Publicado em 2027-01-01 por NIST; coletado pelo radar em 2027-01-01.

## Como o avaliador leu

- Aprovado para explicação. Admiralty A2 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática low (nunca alta sem leitura humana).
- Corroboração por publicador: fonte única
- Tipo de evidência: vulnerabilidade com identificador público

## Onde se encaixa na taxonomia

- LLMI-T008 Agent Tool Misuse (termos: mcp, mcp server; tags do radar: agents-mcp): OWASP Agentic Top 10 2026 ASI02:2026, MITRE ATLAS AML.T0053
- LLMI-T016 AI Gateway Credential Compromise (termos: api key)

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: INCIDENT-RED-SECURITY-ARTEX-DECEIVES-CORPORATE-AGENT-2026-12 (RED Security says ARTEX submitted a project to a victim's in-house AI-agent service and obtained partner credentials); INCIDENT-SALT-MCP-OAUTH-ACCOUNT-TAKEOVER-2026-12 (One-click account takeover through open client registration in the MCP servers of three unnamed services); INCIDENT-MITTWALD-MCP-SERVER-2026-10 (Shell injection in the hosting provider mittwald's public MCP server exposes customers' OAuth tokens; 56 projects confirmed compromised); CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026 (LLMjacking with stolen cloud identities: UNC6993 and 'LLM mixer' resale gateways such as Jet Night (GTIG/Mandiant))
- Detecções que cobrem essas técnicas: DET-AI-056 Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint (N2); DET-AI-053 AI Service or Gateway Process Spawns a Shell or Network Utility (N2); DET-AI-060 Canary Credential That Only Ever Lived in LLM Prompts Is Used (N2); DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud Metadata, Link-Local or Site-Local Address (N2); DET-AI-070 Instruction-Like Text Planted in Identity-Provider Log Fields Read by AI Agents (N2); DET-AI-072 Git Invoked With an Execution-Capable Config Override by an MCP Server or AI Agent (N2)
- Controles que mitigam: CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization; CTRL-SECRET-ISOLATION Secret Isolation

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
- Avaliar um registro em data/vulnerabilities.json para CVE-2027-1972.
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agents-mcp, ai-vulnerability; termos: ai agent, mcp server |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: NIST |
| E3 | Corroboração por publicador | info | fonte única |
| E4 | Tipo de evidência | info | vulnerabilidade com identificador público |
| E5 | Datas | pass | publicado 2027-01-01, coletado 2027-01-01 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: A |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T008, LLMI-T016 |

## Fontes do radar

- NVD CVE API 2.0: CVEs publicados com termos de IA (NIST, grau A, primary): <https://nvd.nist.gov/vuln/detail/CVE-2027-1972>
