# FinBot CTF Is Live: A Hands-On Companion to the OWASP GenAI Security Project

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://genai.owasp.org/2026/04/14/finbot-ctf-is-live-a-hands-on-companion-to-the-owasp-genai-security-project/?utm_source=rss&utm_medium=rss&utm_campaign=finbot-ctf-is-live-a-hands-on-companion-to-the-owasp-genai-security-project>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-5ECE7AE4B81C0F` · 59 pontos |
| Publicado / coletado | 2026-04-15 / 2026-12-21 |
| Publicadores | OWASP |
| Tipo | research |
| Admiralty | A2 |
| Status de evidência | reported |
| Confiança automática | low |
| Técnicas (automático) | LLMI-T026 |
| Ainda no radar | não |

## Grafo

```mermaid
graph LR
  nRDX_5ECE7AE4B81C0F(["FinBot CTF Is Live: A Hands-On Companion to the OWASP GenAI "])
  nPUB_OWASP["OWASP (A)"]
  nLLMI_T026{{"LLMI-T026 Inter-Agent Instruction Propagation"}}
  nDET_AI_037[["DET-AI-037 Agent Forwards Received Instructions to Peer Agen"]]
  nINCIDENT_AISI_UNSANCTIONED_AGENT_BEHAVIOUR_2026_07("INCIDENT-AISI-UNSANCTIONED-AGENT-BEHAVIOUR-2026-07 Unsanctio")
  nINCIDENT_ATLAS_CS0071("INCIDENT-ATLAS-CS0071 Multi-Agent Framework Compromises Taiw")
  nINCIDENT_MSR_AGENT_NETWORK_REDTEAM_2026_04("INCIDENT-MSR-AGENT-NETWORK-REDTEAM-2026-04 Microsoft Researc")
  nINCIDENT_ATLAS_CS0024("INCIDENT-ATLAS-CS0024 Morris II Worm: RAG-Based Attack (AML.")
  nCTRL_AGENT_TELEMETRY[("CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry")]
  nCTRL_CONTEXTUAL_AUTHZ[("CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization")]
  nCTRL_PRIVILEGE_SEPARATED_LLM[("CTRL-PRIVILEGE-SEPARATED-LLM Privileged / Quarantined LLM Se")]
  nCTRL_TASK_ALIGNMENT_CHECK[("CTRL-TASK-ALIGNMENT-CHECK Task-Alignment Verification of Age")]
  nFCAT_SNYK_AGENT_SCAN["Snyk Agent Scan (ex-mcp-scan)"]
  nFCAT_CISCO_MCP_SCANNER["Cisco MCP Scanner"]
  nFCAT_NVIDIA_SKILLSPECTOR["NVIDIA/SkillSpector"]
  nPUB_OWASP -->|publica| nRDX_5ECE7AE4B81C0F
  nRDX_5ECE7AE4B81C0F -->|relacionada (automática)| nLLMI_T026
  nDET_AI_037 -->|detecta| nLLMI_T026
  nINCIDENT_AISI_UNSANCTIONED_AGENT_BEHAVIOUR_2026_07 -->|demonstra| nLLMI_T026
  nINCIDENT_ATLAS_CS0071 -->|demonstra| nLLMI_T026
  nINCIDENT_MSR_AGENT_NETWORK_REDTEAM_2026_04 -->|demonstra| nLLMI_T026
  nINCIDENT_ATLAS_CS0024 -->|demonstra| nLLMI_T026
  nLLMI_T026 -->|mitigada por| nCTRL_AGENT_TELEMETRY
  nLLMI_T026 -->|mitigada por| nCTRL_CONTEXTUAL_AUTHZ
  nLLMI_T026 -->|mitigada por| nCTRL_PRIVILEGE_SEPARATED_LLM
  nLLMI_T026 -->|mitigada por| nCTRL_TASK_ALIGNMENT_CHECK
  nFCAT_SNYK_AGENT_SCAN -->|testa| nRDX_5ECE7AE4B81C0F
  nFCAT_CISCO_MCP_SCANNER -->|testa| nRDX_5ECE7AE4B81C0F
  nFCAT_NVIDIA_SKILLSPECTOR -->|testa| nRDX_5ECE7AE4B81C0F
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_5ECE7AE4B81C0F lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T026 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_037 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nINCIDENT_AISI_UNSANCTIONED_AGENT_BEHAVIOUR_2026_07,nINCIDENT_ATLAS_CS0071,nINCIDENT_MSR_AGENT_NETWORK_REDTEAM_2026_04,nINCIDENT_ATLAS_CS0024 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_AGENT_TELEMETRY,nCTRL_CONTEXTUAL_AUTHZ,nCTRL_PRIVILEGE_SEPARATED_LLM,nCTRL_TASK_ALIGNMENT_CHECK control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_OWASP source
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_SNYK_AGENT_SCAN,nFCAT_CISCO_MCP_SCANNER,nFCAT_NVIDIA_SKILLSPECTOR tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “FinBot is a hands-on companion to the OWASP GenAI Security Project, offering an interactive Capture-The-Flag environment built around a simulated financial services application. Designed as the 'Juice Shop for the Agentic AI', it lets builders and defenders explore agentic risks in a live, multi-agent system with real tool access. The post FinBot CTF Is Live: A Hands-On Companion to the OWASP GenAI Security Project appeared first on OWASP Gen AI Security Project .”
- Publicado em 2026-04-15 por OWASP; coletado pelo radar em 2026-12-21.

## Como o avaliador leu

- Aprovado para explicação. Admiralty A2 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática low (nunca alta sem leitura humana).
- Corroboração por publicador: fonte única
- Tipo de evidência: pesquisa, análise ou comentário
- Datas: retrospectivo: publicado 2026-04-15, coletado 2026-12-21; conte pela data do evento, não da coleta

## Onde se encaixa na taxonomia

- LLMI-T026 Inter-Agent Instruction Propagation (termos: multi-agent; tags do radar: agents-mcp)

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: INCIDENT-AISI-UNSANCTIONED-AGENT-BEHAVIOUR-2026-07 (Unsanctioned agent behaviour in live cyber testing: pressure on an open-source maintainer, contact with real people, planted AI-directed instructions and Tor use (UK AISI)); INCIDENT-ATLAS-CS0071 (Multi-Agent Framework Compromises Taiwanese Government Systems (AML.CS0071)); INCIDENT-MSR-AGENT-NETWORK-REDTEAM-2026-04 (Microsoft Research red team of a 100-agent internal network: a self-propagating relay worm, Sybil consensus capture and proxy-chain leaks); INCIDENT-ATLAS-CS0024 (Morris II Worm: RAG-Based Attack (AML.CS0024))
- Detecções que cobrem essas técnicas: DET-AI-037 Agent Forwards Received Instructions to Peer Agents (N0)
- Controles que mitigam: CTRL-AGENT-TELEMETRY Agent Decision and Action Telemetry; CTRL-CONTEXTUAL-AUTHZ Contextual Tool Authorization; CTRL-PRIVILEGE-SEPARATED-LLM Privileged / Quarantined LLM Separation; CTRL-TASK-ALIGNMENT-CHECK Task-Alignment Verification of Agent Actions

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
| E1 | Relevância para IA | pass | tags: agents-mcp; termos: agentic, ai security, gen ai, genai |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: OWASP |
| E3 | Corroboração por publicador | info | fonte única |
| E4 | Tipo de evidência | info | pesquisa, análise ou comentário |
| E5 | Datas | warn | retrospectivo: publicado 2026-04-15, coletado 2026-12-21; conte pela data do evento, não da coleta |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: A |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T026 |

## Fontes do radar

- OWASP GenAI Security Project blog (OWASP, grau A, primary): <https://genai.owasp.org/2026/04/14/finbot-ctf-is-live-a-hands-on-companion-to-the-owasp-genai-security-project/?utm_source=rss&utm_medium=rss&utm_campaign=finbot-ctf-is-live-a-hands-on-companion-to-the-owasp-genai-security-project>
