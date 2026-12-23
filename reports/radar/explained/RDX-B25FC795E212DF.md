# CVE-2026-87007: fastCRW is a fast, lightweight Rust web scraper, crawler, and search API with an MCP server for AI agents. Prior to 0.30.0, crw-server appli

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://nvd.nist.gov/vuln/detail/CVE-2026-87007>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-B25FC795E212DF` · 74 pontos |
| Publicado / coletado | 2026-12-10 / 2026-12-21 |
| Publicadores | NIST |
| Tipo | vulnerability |
| Admiralty | A2 |
| Status de evidência | reported |
| Confiança automática | low |
| Técnicas (automático) | LLMI-T008, LLMI-T020 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_B25FC795E212DF(["CVE-2026-87007: fastCRW is a fast, lightweight Rust web scra"])
  nPUB_NIST["NIST (A)"]
  nID_CVE_2026_87007>"CVE-2026-87007"]
  nLLMI_T008{{"LLMI-T008 Agent Tool Misuse"}}
  nFW_ASI02_2026["OWASP Agentic Top 10 ASI02:2026"]
  nFW_AML_T0053["MITRE ATLAS AML.T0053"]
  nLLMI_T020{{"LLMI-T020 Improper Output Handling and Rendering Exfiltratio"}}
  nFW_AML_T0077["MITRE ATLAS AML.T0077"]
  nDET_AI_056[["DET-AI-056 Unauthenticated or Unexpected Call to an AI Platf"]]
  nDET_AI_061[["DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud "]]
  nDET_AI_070[["DET-AI-070 Instruction-Like Text Planted in Identity-Provide"]]
  nDET_AI_072[["DET-AI-072 Git Invoked With an Execution-Capable Config Over"]]
  nDET_AI_074[["DET-AI-074 MCP HTTP Endpoint Reached With a Loopback Host Fr"]]
  nDET_AI_003[["DET-AI-003 Agent Privilege Boundary Crossing"]]
  nINCIDENT_TOGETHER_AI_AGENT_COMMITTED_CREDENTIAL_2026("INCIDENT-TOGETHER-AI-AGENT-COMMITTED-CREDENTIAL-2026 Togethe")
  nCAMPAIGN_CLICKFIX_OPENCODE_CRYPTO_2026_12("CAMPAIGN-CLICKFIX-OPENCODE-CRYPTO-2026-12 ClickFix campaign ")
  nCAMPAIGN_JFROG_LEADERBOARDCOUP_SKILLS_SH_2026_12("CAMPAIGN-JFROG-LEADERBOARDCOUP-SKILLS-SH-2026-12 Leaderboard")
  nINCIDENT_HF_GGUF_CHAT_TEMPLATE_MALWARE_2026_11("INCIDENT-HF-GGUF-CHAT-TEMPLATE-MALWARE-2026-11 Five GGUF mod")
  nCTRL_CONTEXTUAL_AUTHZ[("CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization")]
  nCTRL_EGRESS_POLICY[("CTRL-EGRESS-POLICY AI Egress Policy")]
  nCTRL_OUTPUT_SANITIZATION[("CTRL-OUTPUT-SANITIZATION Untrusted Output Handling")]
  nCTRL_STRUCTURED_OUTPUT[("CTRL-STRUCTURED-OUTPUT Typed / Templated Model Output")]
  nFCAT_SNYK_AGENT_SCAN["Snyk Agent Scan (ex-mcp-scan)"]
  nFCAT_CISCO_MCP_SCANNER["Cisco MCP Scanner"]
  nFCAT_NVIDIA_SKILLSPECTOR["NVIDIA/SkillSpector"]
  nPUB_NIST -->|publica| nRDX_B25FC795E212DF
  nRDX_B25FC795E212DF -->|cita| nID_CVE_2026_87007
  nRDX_B25FC795E212DF -->|relacionada (automática)| nLLMI_T008
  nLLMI_T008 -->|mapeia para| nFW_ASI02_2026
  nLLMI_T008 -->|mapeia para| nFW_AML_T0053
  nRDX_B25FC795E212DF -->|relacionada (automática)| nLLMI_T020
  nLLMI_T020 -->|mapeia para| nFW_AML_T0077
  nDET_AI_056 -->|detecta| nLLMI_T008
  nDET_AI_061 -->|detecta| nLLMI_T008
  nDET_AI_070 -->|detecta| nLLMI_T008
  nDET_AI_072 -->|detecta| nLLMI_T008
  nDET_AI_074 -->|detecta| nLLMI_T008
  nDET_AI_003 -->|detecta| nLLMI_T008
  nINCIDENT_TOGETHER_AI_AGENT_COMMITTED_CREDENTIAL_2026 -->|demonstra| nLLMI_T008
  nCAMPAIGN_CLICKFIX_OPENCODE_CRYPTO_2026_12 -->|demonstra| nLLMI_T008
  nCAMPAIGN_JFROG_LEADERBOARDCOUP_SKILLS_SH_2026_12 -->|demonstra| nLLMI_T008
  nINCIDENT_HF_GGUF_CHAT_TEMPLATE_MALWARE_2026_11 -->|demonstra| nLLMI_T008
  nLLMI_T008 -->|mitigada por| nCTRL_CONTEXTUAL_AUTHZ
  nLLMI_T020 -->|mitigada por| nCTRL_EGRESS_POLICY
  nLLMI_T020 -->|mitigada por| nCTRL_OUTPUT_SANITIZATION
  nLLMI_T020 -->|mitigada por| nCTRL_STRUCTURED_OUTPUT
  nFCAT_SNYK_AGENT_SCAN -->|testa| nRDX_B25FC795E212DF
  nFCAT_CISCO_MCP_SCANNER -->|testa| nRDX_B25FC795E212DF
  nFCAT_NVIDIA_SKILLSPECTOR -->|testa| nRDX_B25FC795E212DF
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_B25FC795E212DF lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T008,nLLMI_T020 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_056,nDET_AI_061,nDET_AI_070,nDET_AI_072,nDET_AI_074,nDET_AI_003 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nINCIDENT_TOGETHER_AI_AGENT_COMMITTED_CREDENTIAL_2026,nCAMPAIGN_CLICKFIX_OPENCODE_CRYPTO_2026_12,nCAMPAIGN_JFROG_LEADERBOARDCOUP_SKILLS_SH_2026_12,nINCIDENT_HF_GGUF_CHAT_TEMPLATE_MALWARE_2026_11 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_CONTEXTUAL_AUTHZ,nCTRL_EGRESS_POLICY,nCTRL_OUTPUT_SANITIZATION,nCTRL_STRUCTURED_OUTPUT control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_NIST source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_ASI02_2026,nFW_AML_T0053,nFW_AML_T0077 framework
  classDef identifier fill:#ffecec,stroke:#a02d2d
  class nID_CVE_2026_87007 identifier
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_SNYK_AGENT_SCAN,nFCAT_CISCO_MCP_SCANNER,nFCAT_NVIDIA_SKILLSPECTOR tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “fastCRW is a fast, lightweight Rust web scraper, crawler, and search API with an MCP server for AI agents. Prior to 0.30.0, crw-server applies crw_core::url_safety only to the caller-supplied URL before a request with renderJs:true enters the Chrome or LightPanda CDP rendering tiers in crates/crw-renderer/src/cdp.rs. The shared Page.navigate path then permits browser-followed redirects, script-driven navigations, and in-page requests to proceed without another destination check, so a caller can…”
- Publicado em 2026-12-10 por NIST; coletado pelo radar em 2026-12-21.

## Como o avaliador leu

- Aprovado para explicação. Admiralty A2 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática low (nunca alta sem leitura humana).
- Corroboração por publicador: fonte única
- Tipo de evidência: vulnerabilidade com identificador público

## Onde se encaixa na taxonomia

- LLMI-T008 Agent Tool Misuse (termos: mcp, mcp server; tags do radar: agents-mcp): OWASP Agentic Top 10 2026 ASI02:2026, MITRE ATLAS AML.T0053
- LLMI-T020 Improper Output Handling and Rendering Exfiltration (termos: rendering): MITRE ATLAS AML.T0077

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: INCIDENT-TOGETHER-AI-AGENT-COMMITTED-CREDENTIAL-2026 (Together AI: a coding agent committed a credential that let a third party download stored customer prompt samples); CAMPAIGN-CLICKFIX-OPENCODE-CRYPTO-2026-12 (ClickFix campaign against crypto users installs a fake 'PDF Viewer' extension and drives the legitimate OpenCode agent with attacker prompts); CAMPAIGN-JFROG-LEADERBOARDCOUP-SKILLS-SH-2026-12 (LeaderboardCoup: thousands of fake agent skills pushed to the top of the skills.sh rankings deliver a Windows infostealer); INCIDENT-HF-GGUF-CHAT-TEMPLATE-MALWARE-2026-11 (Five GGUF models on Hugging Face carry chat templates that make agents run PowerShell (Mir2k and timdedid uploads))
- Detecções que cobrem essas técnicas: DET-AI-056 Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint (N2); DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud Metadata, Link-Local or Site-Local Address (N2); DET-AI-070 Instruction-Like Text Planted in Identity-Provider Log Fields Read by AI Agents (N2); DET-AI-072 Git Invoked With an Execution-Capable Config Override by an MCP Server or AI Agent (N2); DET-AI-074 MCP HTTP Endpoint Reached With a Loopback Host From a Remote Client, or a Foreign Host From Loopback (N2); DET-AI-003 Agent Privilege Boundary Crossing (N0)
- Controles que mitigam: CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization; CTRL-EGRESS-POLICY AI Egress Policy; CTRL-OUTPUT-SANITIZATION Untrusted Output Handling; CTRL-STRUCTURED-OUTPUT Typed / Templated Model Output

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
- Lacuna de detecção N2+ para LLMI-T020.

## Próximo passo do analista

- Abrir a fonte primária e conferir data, escopo, versão e a afirmação exata (docs/LIVING-INTELLIGENCE.md, checklist de promoção).
- Avaliar um registro em data/vulnerabilities.json para CVE-2026-87007.
- Propor detecção para LLMI-T020 com ID provisório DET-AI-PROV-AAAAMMDD-NN.
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agents-mcp, ai-vulnerability; termos: ai agent, ai agents, mcp server |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: NIST |
| E3 | Corroboração por publicador | info | fonte única |
| E4 | Tipo de evidência | info | vulnerabilidade com identificador público |
| E5 | Datas | pass | publicado 2026-12-10, coletado 2026-12-21 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: A |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T008, LLMI-T020 |

## Fontes do radar

- NVD CVE API 2.0: CVEs publicados com termos de IA (NIST, grau A, primary): <https://nvd.nist.gov/vuln/detail/CVE-2026-87007>
