# AgentBridged Sandbox: Multi-Agent Isolation for Secure AI Workflows

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://arxiv.org/abs/2612.38059>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-ADE2E09F50A45D` · 63 pontos |
| Publicado / coletado | 2026-12-24 / 2026-12-24 |
| Publicadores | arXiv |
| Tipo | paper |
| Admiralty | B4 |
| Status de evidência | demonstrated |
| Confiança automática | low |
| Técnicas (automático) | LLMI-T008, LLMI-T026, LLMI-T010 |
| Ainda no radar | não |

## Grafo

```mermaid
graph LR
  nRDX_ADE2E09F50A45D(["AgentBridged Sandbox: Multi-Agent Isolation for Secure AI Wo"])
  nPUB_arXiv["arXiv (B)"]
  nLLMI_T008{{"LLMI-T008 Agent Tool Misuse"}}
  nFW_ASI02_2026["OWASP Agentic Top 10 ASI02:2026"]
  nFW_AML_T0053["MITRE ATLAS AML.T0053"]
  nLLMI_T026{{"LLMI-T026 Inter-Agent Instruction Propagation"}}
  nLLMI_T010{{"LLMI-T010 Model Source Tampering"}}
  nFW_AML_T0010_003["MITRE ATLAS AML.T0010.003"]
  nDET_AI_056[["DET-AI-056 Unauthenticated or Unexpected Call to an AI Platf"]]
  nDET_AI_061[["DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud "]]
  nDET_AI_062[["DET-AI-062 PowerShell Reads Raw Bytes From a GGUF Model File"]]
  nDET_AI_070[["DET-AI-070 Instruction-Like Text Planted in Identity-Provide"]]
  nDET_AI_072[["DET-AI-072 Git Invoked With an Execution-Capable Config Over"]]
  nDET_AI_074[["DET-AI-074 MCP HTTP Endpoint Reached With a Loopback Host Fr"]]
  nINCIDENT_HF_GGUF_CHAT_TEMPLATE_MALWARE_2026_11("INCIDENT-HF-GGUF-CHAT-TEMPLATE-MALWARE-2026-11 Five GGUF mod")
  nINCIDENT_KASPERSKY_HF_PICKLE_2026_12("INCIDENT-KASPERSKY-HF-PICKLE-2026-12 Kaspersky: Hugging Face")
  nINCIDENT_TOGETHER_AI_AGENT_COMMITTED_CREDENTIAL_2026("INCIDENT-TOGETHER-AI-AGENT-COMMITTED-CREDENTIAL-2026 Togethe")
  nCAMPAIGN_CLICKFIX_OPENCODE_CRYPTO_2026_12("CAMPAIGN-CLICKFIX-OPENCODE-CRYPTO-2026-12 ClickFix campaign ")
  nCTRL_CONTEXTUAL_AUTHZ[("CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization")]
  nCTRL_AGENT_TELEMETRY[("CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry")]
  nCTRL_ARTIFACT_PINNING[("CTRL-ARTIFACT-PINNING Artifact Digest Pinning")]
  nCTRL_PRIVILEGE_SEPARATED_LLM[("CTRL-PRIVILEGE-SEPARATED-LLM Privileged / Quarantined LLM Se")]
  nFCAT_SNYK_AGENT_SCAN["Snyk Agent Scan (ex-mcp-scan)"]
  nFCAT_CISCO_MCP_SCANNER["Cisco MCP Scanner"]
  nFCAT_NVIDIA_SKILLSPECTOR["NVIDIA/SkillSpector"]
  nPUB_arXiv -->|publica| nRDX_ADE2E09F50A45D
  nRDX_ADE2E09F50A45D -->|relacionada (automática)| nLLMI_T008
  nLLMI_T008 -->|mapeia para| nFW_ASI02_2026
  nLLMI_T008 -->|mapeia para| nFW_AML_T0053
  nRDX_ADE2E09F50A45D -->|relacionada (automática)| nLLMI_T026
  nRDX_ADE2E09F50A45D -->|relacionada (automática)| nLLMI_T010
  nLLMI_T010 -->|mapeia para| nFW_AML_T0010_003
  nDET_AI_056 -->|detecta| nLLMI_T008
  nDET_AI_061 -->|detecta| nLLMI_T008
  nDET_AI_062 -->|detecta| nLLMI_T010
  nDET_AI_070 -->|detecta| nLLMI_T008
  nDET_AI_072 -->|detecta| nLLMI_T008
  nDET_AI_074 -->|detecta| nLLMI_T008
  nINCIDENT_HF_GGUF_CHAT_TEMPLATE_MALWARE_2026_11 -->|demonstra| nLLMI_T008
  nINCIDENT_HF_GGUF_CHAT_TEMPLATE_MALWARE_2026_11 -->|demonstra| nLLMI_T010
  nINCIDENT_KASPERSKY_HF_PICKLE_2026_12 -->|demonstra| nLLMI_T010
  nINCIDENT_TOGETHER_AI_AGENT_COMMITTED_CREDENTIAL_2026 -->|demonstra| nLLMI_T008
  nCAMPAIGN_CLICKFIX_OPENCODE_CRYPTO_2026_12 -->|demonstra| nLLMI_T008
  nLLMI_T008 -->|mitigada por| nCTRL_CONTEXTUAL_AUTHZ
  nLLMI_T026 -->|mitigada por| nCTRL_CONTEXTUAL_AUTHZ
  nLLMI_T026 -->|mitigada por| nCTRL_AGENT_TELEMETRY
  nLLMI_T010 -->|mitigada por| nCTRL_ARTIFACT_PINNING
  nLLMI_T026 -->|mitigada por| nCTRL_PRIVILEGE_SEPARATED_LLM
  nFCAT_SNYK_AGENT_SCAN -->|testa| nRDX_ADE2E09F50A45D
  nFCAT_CISCO_MCP_SCANNER -->|testa| nRDX_ADE2E09F50A45D
  nFCAT_NVIDIA_SKILLSPECTOR -->|testa| nRDX_ADE2E09F50A45D
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_ADE2E09F50A45D lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T008,nLLMI_T026,nLLMI_T010 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_056,nDET_AI_061,nDET_AI_062,nDET_AI_070,nDET_AI_072,nDET_AI_074 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nINCIDENT_HF_GGUF_CHAT_TEMPLATE_MALWARE_2026_11,nINCIDENT_KASPERSKY_HF_PICKLE_2026_12,nINCIDENT_TOGETHER_AI_AGENT_COMMITTED_CREDENTIAL_2026,nCAMPAIGN_CLICKFIX_OPENCODE_CRYPTO_2026_12 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_CONTEXTUAL_AUTHZ,nCTRL_AGENT_TELEMETRY,nCTRL_ARTIFACT_PINNING,nCTRL_PRIVILEGE_SEPARATED_LLM control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_arXiv source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_ASI02_2026,nFW_AML_T0053,nFW_AML_T0010_003 framework
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_SNYK_AGENT_SCAN,nFCAT_CISCO_MCP_SCANNER,nFCAT_NVIDIA_SKILLSPECTOR tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “arXiv:2612.38059v1 Announce Type: new Abstract: Containerization constrains where an AI agent executes but does not, by itself, prevent misuse of files, credentials, or network access legitimately available within its environment. Recent reporting on coordinated AI-agent activity involving Hugging Face highlights the need to consider risks arising not only from individual agents, but also from interactions among agents. This paper presents AgentBridged Sandbox, an implemented and evaluated mult…”
- Publicado em 2026-12-24 por arXiv; coletado pelo radar em 2026-12-24.

## Como o avaliador leu

- Aprovado para explicação. Admiralty B4 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “demonstrated”; confiança automática low (nunca alta sem leitura humana).
- Corroboração por publicador: fonte única (2 feeds do mesmo publicador)
- Tipo de evidência: resultado de pesquisa ou avaliação controlada: vale para o experimento descrito
- Ressalvas do catálogo: Taxas de sucesso só valem com benchmark, alvo, acesso e critério declarados.

## Onde se encaixa na taxonomia

- LLMI-T008 Agent Tool Misuse (termos: agent executes; tags do radar: agents-mcp): OWASP Agentic Top 10 2026 ASI02:2026, MITRE ATLAS AML.T0053
- LLMI-T026 Inter-Agent Instruction Propagation (termos: multi-agent; tags do radar: agents-mcp)
- LLMI-T010 Model Source Tampering (termos: hugging face): MITRE ATLAS AML.T0010.003

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: INCIDENT-HF-GGUF-CHAT-TEMPLATE-MALWARE-2026-11 (Five GGUF models on Hugging Face carry chat templates that make agents run PowerShell (Mir2k and timdedid uploads)); INCIDENT-KASPERSKY-HF-PICKLE-2026-12 (Kaspersky: Hugging Face models and PyInstaller bundles carrying malicious pickle payloads; 7,587 pickle detections in 2026); INCIDENT-TOGETHER-AI-AGENT-COMMITTED-CREDENTIAL-2026 (Together AI: a coding agent committed a credential that let a third party download stored customer prompt samples); CAMPAIGN-CLICKFIX-OPENCODE-CRYPTO-2026-12 (ClickFix campaign against crypto users installs a fake 'PDF Viewer' extension and drives the legitimate OpenCode agent with attacker prompts)
- Detecções que cobrem essas técnicas: DET-AI-056 Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint (N2); DET-AI-061 MCP Server or Agent Fetch Tool Connects to Cloud Metadata, Link-Local or Site-Local Address (N2); DET-AI-062 PowerShell Reads Raw Bytes From a GGUF Model File (N2); DET-AI-070 Instruction-Like Text Planted in Identity-Provider Log Fields Read by AI Agents (N2); DET-AI-072 Git Invoked With an Execution-Capable Config Override by an MCP Server or AI Agent (N2); DET-AI-074 MCP HTTP Endpoint Reached With a Loopback Host From a Remote Client, or a Foreign Host From Loopback (N2)
- Controles que mitigam: CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization; CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry; CTRL-ARTIFACT-PINNING Artifact Digest Pinning; CTRL-PRIVILEGE-SEPARATED-LLM Privileged / Quarantined LLM Separation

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
- Lacuna de detecção N2+ para LLMI-T026.

## Próximo passo do analista

- Abrir a fonte primária e conferir data, escopo, versão e a afirmação exata (docs/LIVING-INTELLIGENCE.md, checklist de promoção).
- Propor detecção para LLMI-T026 com ID provisório DET-AI-PROV-AAAAMMDD-NN.
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agents-mcp, ai-supply-chain, threat-actor-misuse; termos: ai agent, hugging face |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: arXiv, arXiv |
| E3 | Corroboração por publicador | info | fonte única (2 feeds do mesmo publicador) |
| E4 | Tipo de evidência | info | resultado de pesquisa ou avaliação controlada: vale para o experimento descrito |
| E5 | Datas | pass | publicado 2026-12-24, coletado 2026-12-24 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E9 | Ressalvas do catálogo | warn | Taxas de sucesso só valem com benchmark, alvo, acesso e critério declarados. |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: B |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T008, LLMI-T026, LLMI-T010 |

## Fontes do radar

- arXiv cs.CR (lista diária) (arXiv, grau B, primary): <https://arxiv.org/abs/2612.38059>
- arXiv API: cs.CR e cs.AI com termos de segurança de LLM (arXiv, grau B, primary): <https://arxiv.org/abs/2612.38059v1>
