# CVE-2026-162811: BaaRai ARTEX from 0.7.1 before 0.7.3 contains a sandbox network isolation flaw that allows code in a sandboxed worker to reach Docker-host s

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://nvd.nist.gov/vuln/detail/CVE-2026-162811>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-62A3A7DBCD69F5` · 67 pontos |
| Publicado / coletado | 2026-12-31 / 2026-12-31 |
| Publicadores | NIST |
| Tipo | vulnerability |
| Admiralty | A2 |
| Status de evidência | reported |
| Confiança automática | low |
| Técnicas (automático) | LLMI-T024, LLMI-T015, LLMI-T016 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_62A3A7DBCD69F5(["CVE-2026-162811: BaaRai ARTEX from 0.7.1 before 0.7.3 contai"])
  nPUB_NIST["NIST (A)"]
  nID_CVE_2026_162811>"CVE-2026-162811"]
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
  nFCAT_SNYK_AGENT_SCAN["Snyk Agent Scan (ex-mcp-scan)"]
  nFCAT_CISCO_MCP_SCANNER["Cisco MCP Scanner"]
  nFCAT_NVIDIA_SKILLSPECTOR["NVIDIA/SkillSpector"]
  nPUB_NIST -->|publica| nRDX_62A3A7DBCD69F5
  nRDX_62A3A7DBCD69F5 -->|cita| nID_CVE_2026_162811
  nRDX_62A3A7DBCD69F5 -->|relacionada (automática)| nLLMI_T024
  nLLMI_T024 -->|mapeia para| nFW_AML_T0132
  nRDX_62A3A7DBCD69F5 -->|relacionada (automática)| nLLMI_T015
  nLLMI_T015 -->|mapeia para| nFW_AML_T0124
  nRDX_62A3A7DBCD69F5 -->|relacionada (automática)| nLLMI_T016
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
  nFCAT_SNYK_AGENT_SCAN -->|testa| nRDX_62A3A7DBCD69F5
  nFCAT_CISCO_MCP_SCANNER -->|testa| nRDX_62A3A7DBCD69F5
  nFCAT_NVIDIA_SKILLSPECTOR -->|testa| nRDX_62A3A7DBCD69F5
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_62A3A7DBCD69F5 lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T024,nLLMI_T015,nLLMI_T016 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_053,nDET_AI_056,nDET_AI_059,nDET_AI_075,nDET_AI_047,nDET_AI_032 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nCAMPAIGN_GTIG_LLMJACKING_UNC6993_LLM_MIXERS_2026,nCAMPAIGN_JADEPUFFER_AGENTIC_EXTORTION,nINCIDENT_AWS_MADPOT_MCP_AGENT_2026,nINCIDENT_MSFT_AI_WORKLOAD_COMPROMISES_2026_08 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_AGENT_TELEMETRY,nCTRL_AI_INVENTORY,nCTRL_AI_SERVICE_EXPOSURE,nCTRL_HUMAN_CHECKPOINT control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_NIST source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_AML_T0132,nFW_AML_T0124 framework
  classDef identifier fill:#ffecec,stroke:#a02d2d
  class nID_CVE_2026_162811 identifier
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_SNYK_AGENT_SCAN,nFCAT_CISCO_MCP_SCANNER,nFCAT_NVIDIA_SKILLSPECTOR tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “BaaRai ARTEX from 0.7.1 before 0.7.3 contains a sandbox network isolation flaw that allows code in a sandboxed worker to reach Docker-host services through the task network gateway. Attackers can connect directly to host services bound to 0.0.0.0, bypassing the egress proxy, never-list and audit log, for example to rewrite a host Ollama prompt template and inject instructions into agents.”
- Publicado em 2026-12-31 por NIST; coletado pelo radar em 2026-12-31.

## Como o avaliador leu

- Aprovado para explicação. Admiralty A2 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática low (nunca alta sem leitura humana).
- Corroboração por publicador: fonte única
- Tipo de evidência: vulnerabilidade com identificador público

## Onde se encaixa na taxonomia

- LLMI-T024 Exposed or Misconfigured AI Services (termos: ollama; tags do radar: ai-vulnerability): MITRE ATLAS AML.T0132
- LLMI-T015 Agentic Attack Orchestration (termos: artex): MITRE ATLAS AML.T0124
- LLMI-T016 AI Gateway Credential Compromise (termos: gateway)

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026 (LLMjacking with stolen cloud identities: UNC6993 and 'LLM mixer' resale gateways such as Jet Night (GTIG/Mandiant)); CAMPAIGN-JADEPUFFER-AGENTIC-EXTORTION (JADEPUFFER agentic database extortion); INCIDENT-AWS-MADPOT-MCP-AGENT-2026 (Suspected autonomous agent runs a 94-action intrusion attempt against an AWS decoy MCP server in 12.7 minutes); INCIDENT-MSFT-AI-WORKLOAD-COMPROMISES-2026-08 (Microsoft investigations: compromises of a LiteLLM gateway, a RAGFlow deployment and a Kestra workflow environment for keys, persistence and mining)
- Detecções que cobrem essas técnicas: DET-AI-053 AI Service or Gateway Process Spawns a Shell or Network Utility (N2); DET-AI-056 Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint (N2); DET-AI-059 Python sitecustomize or usercustomize Written Outside a Package Install (N2); DET-AI-075 Request With a Non-Lowercase Content-Type Media Type Reaching a LiteLLM Proxy (N2); DET-AI-047 Denied-Call Burst Across Services Followed by a Success (N1); DET-AI-032 Agent Runtime Launched in Unattended Auto-Approve Mode (N2)
- Controles que mitigam: CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry; CTRL-AI-INVENTORY AI Asset and Service Inventory; CTRL-AI-SERVICE-EXPOSURE AI Service Exposure Management; CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actions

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
- Avaliar um registro em data/vulnerabilities.json para CVE-2026-162811.
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agentic-offensive, agents-mcp, ai-vulnerability; termos: ARTEX, ollama |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: NIST |
| E3 | Corroboração por publicador | info | fonte única |
| E4 | Tipo de evidência | info | vulnerabilidade com identificador público |
| E5 | Datas | pass | publicado 2026-12-31, coletado 2026-12-31 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: A |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T024, LLMI-T015, LLMI-T016 |

## Fontes do radar

- NVD CVE API 2.0: CVEs publicados com termos de IA (NIST, grau A, primary): <https://nvd.nist.gov/vuln/detail/CVE-2026-162811>
