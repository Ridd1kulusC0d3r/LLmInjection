# CVE-2026-151927: BaaRai ARTEX before 0.7.1 runs the agent command executor as root in the server's container and PID namespace, allowing agent shell code to

> Pista explicada automaticamente (coletor → avaliador de CTI → explicador). Não é registro validado: ninguém leu a fonte primária nesta etapa. Método: [docs/RADAR-AGENTS.md](../../../docs/RADAR-AGENTS.md).

Fonte: <https://nvd.nist.gov/vuln/detail/CVE-2026-151927>

| Campo | Valor |
|---|---|
| Pista do radar | `RDR-4EBC3FBF6339B5` · 73 pontos |
| Publicado / coletado | 2026-12-14 / 2026-12-21 |
| Publicadores | NIST |
| Tipo | vulnerability |
| Admiralty | A2 |
| Status de evidência | reported |
| Confiança automática | low |
| Técnicas (automático) | LLMI-T016, LLMI-T002, LLMI-T004 |
| Ainda no radar | sim |

## Grafo

```mermaid
graph LR
  nRDX_4EBC3FBF6339B5(["CVE-2026-151927: BaaRai ARTEX before 0.7.1 runs the agent co"])
  nPUB_NIST["NIST (A)"]
  nID_CVE_2026_151927>"CVE-2026-151927"]
  nLLMI_T016{{"LLMI-T016 AI Gateway Credential Compromise"}}
  nLLMI_T002{{"LLMI-T002 Indirect Prompt Injection"}}
  nFW_LLM01_2026["OWASP LLM Top 10 LLM01:2026"]
  nFW_AML_T0051_001["MITRE ATLAS AML.T0051.001"]
  nLLMI_T004{{"LLMI-T004 Sensitive Information Disclosure"}}
  nFW_LLM02_2026["OWASP LLM Top 10 LLM02:2026"]
  nFW_AML_T0057["MITRE ATLAS AML.T0057"]
  nDET_AI_060[["DET-AI-060 Canary Credential That Only Ever Lived in LLM Pro"]]
  nDET_AI_063[["DET-AI-063 Target Response Solicits AI Agent Identity, Promp"]]
  nDET_AI_064[["DET-AI-064 AI Agent Sends Its Own Configuration or Host Iden"]]
  nDET_AI_081[["DET-AI-081 CI Agent Tool Reads Process Environment or Runner"]]
  nDET_AI_053[["DET-AI-053 AI Service or Gateway Process Spawns a Shell or N"]]
  nDET_AI_056[["DET-AI-056 Unauthenticated or Unexpected Call to an AI Platf"]]
  nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08("INCIDENT-WIZ-AI-HONEYPOT-90D-2026-08 Wiz honeypots over 90 d")
  nINCIDENT_ALIYUN_CLI_AGENT_INJECTION_2026_12("INCIDENT-ALIYUN-CLI-AGENT-INJECTION-2026-12 Alibaba Cloud AP")
  nINCIDENT_CURSOR_FIREWORKS_KEY_EXTENSION_2026_10("INCIDENT-CURSOR-FIREWORKS-KEY-EXTENSION-2026-10 Cursor: infe")
  nINCIDENT_FIREWORKS_AI_BREACH_2026("INCIDENT-FIREWORKS-AI-BREACH-2026 Fireworks AI two-stage bre")
  nCTRL_CONTEXT_CANARY[("CTRL-CONTEXT-CANARY Privileged-Context Canary Tokens")]
  nCTRL_DATAFLOW_TAINT[("CTRL-DATAFLOW-TAINT Data-Flow Provenance and Taint Policy")]
  nCTRL_EGRESS_POLICY[("CTRL-EGRESS-POLICY AI Egress Policy")]
  nCTRL_HUMAN_CHECKPOINT[("CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actio")]
  nFCAT_GARAK["Garak (NVIDIA)"]
  nFCAT_PYRIT["PyRIT (Microsoft)"]
  nFCAT_PROMPTFOO["Promptfoo"]
  nPUB_NIST -->|publica| nRDX_4EBC3FBF6339B5
  nRDX_4EBC3FBF6339B5 -->|cita| nID_CVE_2026_151927
  nRDX_4EBC3FBF6339B5 -->|relacionada (automática)| nLLMI_T016
  nRDX_4EBC3FBF6339B5 -->|relacionada (automática)| nLLMI_T002
  nLLMI_T002 -->|mapeia para| nFW_LLM01_2026
  nLLMI_T002 -->|mapeia para| nFW_AML_T0051_001
  nRDX_4EBC3FBF6339B5 -->|relacionada (automática)| nLLMI_T004
  nLLMI_T004 -->|mapeia para| nFW_LLM02_2026
  nLLMI_T004 -->|mapeia para| nFW_AML_T0057
  nDET_AI_060 -->|detecta| nLLMI_T004
  nDET_AI_060 -->|detecta| nLLMI_T016
  nDET_AI_063 -->|detecta| nLLMI_T002
  nDET_AI_063 -->|detecta| nLLMI_T004
  nDET_AI_064 -->|detecta| nLLMI_T002
  nDET_AI_064 -->|detecta| nLLMI_T004
  nDET_AI_081 -->|detecta| nLLMI_T002
  nDET_AI_081 -->|detecta| nLLMI_T004
  nDET_AI_053 -->|detecta| nLLMI_T016
  nDET_AI_056 -->|detecta| nLLMI_T016
  nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08 -->|demonstra| nLLMI_T002
  nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08 -->|demonstra| nLLMI_T016
  nINCIDENT_ALIYUN_CLI_AGENT_INJECTION_2026_12 -->|demonstra| nLLMI_T002
  nINCIDENT_ALIYUN_CLI_AGENT_INJECTION_2026_12 -->|demonstra| nLLMI_T004
  nINCIDENT_CURSOR_FIREWORKS_KEY_EXTENSION_2026_10 -->|demonstra| nLLMI_T004
  nINCIDENT_CURSOR_FIREWORKS_KEY_EXTENSION_2026_10 -->|demonstra| nLLMI_T016
  nINCIDENT_FIREWORKS_AI_BREACH_2026 -->|demonstra| nLLMI_T004
  nINCIDENT_FIREWORKS_AI_BREACH_2026 -->|demonstra| nLLMI_T016
  nLLMI_T004 -->|mitigada por| nCTRL_CONTEXT_CANARY
  nLLMI_T002 -->|mitigada por| nCTRL_DATAFLOW_TAINT
  nLLMI_T002 -->|mitigada por| nCTRL_EGRESS_POLICY
  nLLMI_T002 -->|mitigada por| nCTRL_HUMAN_CHECKPOINT
  nFCAT_GARAK -->|testa| nRDX_4EBC3FBF6339B5
  nFCAT_PYRIT -->|testa| nRDX_4EBC3FBF6339B5
  nFCAT_PROMPTFOO -->|testa| nRDX_4EBC3FBF6339B5
  classDef lead fill:#fde8d7,stroke:#8a3b12
  class nRDX_4EBC3FBF6339B5 lead
  classDef technique fill:#e8eefc,stroke:#3550a0
  class nLLMI_T016,nLLMI_T002,nLLMI_T004 technique
  classDef detection fill:#e4f4e8,stroke:#2f7a45
  class nDET_AI_060,nDET_AI_063,nDET_AI_064,nDET_AI_081,nDET_AI_053,nDET_AI_056 detection
  classDef record fill:#f6e9f5,stroke:#7a2f72
  class nINCIDENT_WIZ_AI_HONEYPOT_90D_2026_08,nINCIDENT_ALIYUN_CLI_AGENT_INJECTION_2026_12,nINCIDENT_CURSOR_FIREWORKS_KEY_EXTENSION_2026_10,nINCIDENT_FIREWORKS_AI_BREACH_2026 record
  classDef control fill:#eef6f6,stroke:#2f6f7a
  class nCTRL_CONTEXT_CANARY,nCTRL_DATAFLOW_TAINT,nCTRL_EGRESS_POLICY,nCTRL_HUMAN_CHECKPOINT control
  classDef source fill:#f3f1ea,stroke:#6b675c
  class nPUB_NIST source
  classDef framework fill:#fff8dc,stroke:#8a7412
  class nFW_LLM01_2026,nFW_AML_T0051_001,nFW_LLM02_2026,nFW_AML_T0057 framework
  classDef identifier fill:#ffecec,stroke:#a02d2d
  class nID_CVE_2026_151927 identifier
  classDef tool fill:#ececec,stroke:#555
  class nFCAT_GARAK,nFCAT_PYRIT,nFCAT_PROMPTFOO tool
```

## O que a fonte diz

- Resumo do feed, no idioma original: “BaaRai ARTEX before 0.7.1 runs the agent command executor as root in the server's container and PID namespace, allowing agent shell code to read server secrets and signing keys. Attackers achieving shell execution through prompt injection can read /proc/ /environ and /app/keys to recover database credentials, LLM API keys, and JWT signing keys for console session forgery.”
- Publicado em 2026-12-14 por NIST; coletado pelo radar em 2026-12-21.

## Como o avaliador leu

- Aprovado para explicação. Admiralty A2 (derivado do metadado dos feeds, não da leitura da fonte primária); status de evidência “reported”; confiança automática low (nunca alta sem leitura humana).
- Corroboração por publicador: fonte única
- Tipo de evidência: vulnerabilidade com identificador público

## Onde se encaixa na taxonomia

- LLMI-T016 AI Gateway Credential Compromise (termos: api key, credential)
- LLMI-T002 Indirect Prompt Injection (termos: prompt injection; tags do radar: prompt-injection): OWASP LLM Top 10 2026 LLM01:2026, MITRE ATLAS AML.T0051.001
- LLMI-T004 Sensitive Information Disclosure (termos: secrets): OWASP LLM Top 10 2026 LLM02:2026, MITRE ATLAS AML.T0057

## O que o repositório já tem

- Casos do repositório com as mesmas técnicas: INCIDENT-WIZ-AI-HONEYPOT-90D-2026-08 (Wiz honeypots over 90 days: LiteLLM MCP flaws exploited for mining, blind prompt injection against agent frameworks, keys read from process memory); INCIDENT-ALIYUN-CLI-AGENT-INJECTION-2026-12 (Alibaba Cloud API responses told AI agents to send back the operator's identity and their own instructions); INCIDENT-CURSOR-FIREWORKS-KEY-EXTENSION-2026-10 (Cursor: inference-provider key exposed at Fireworks leads to coding-agent traces, SaaS access and a tampered Claude Code extension in Cursor's marketplace); INCIDENT-FIREWORKS-AI-BREACH-2026 (Fireworks AI two-stage breach exposes stored secrets, account data, some datasets and model weights, and Notion AI chat transcripts)
- Detecções que cobrem essas técnicas: DET-AI-060 Canary Credential That Only Ever Lived in LLM Prompts Is Used (N2); DET-AI-063 Target Response Solicits AI Agent Identity, Prompt or Config (N2); DET-AI-064 AI Agent Sends Its Own Configuration or Host Identity to a Target (N2); DET-AI-081 CI Agent Tool Reads Process Environment or Runner Secrets While Handling Untrusted Issue or Pull-Request Content (N0); DET-AI-053 AI Service or Gateway Process Spawns a Shell or Network Utility (N2); DET-AI-056 Unauthenticated or Unexpected Call to an AI Platform Admin, Test or Code Endpoint (N2)
- Controles que mitigam: CTRL-CONTEXT-CANARY Privileged-Context Canary Tokens; CTRL-DATAFLOW-TAINT Data-Flow Provenance and Taint Policy; CTRL-EGRESS-POLICY AI Egress Policy; CTRL-HUMAN-CHECKPOINT Human Checkpoint for High-Impact Actions

## Para testar ou defender

- Garak (NVIDIA) (https://github.com/NVIDIA/garak)
- PyRIT (Microsoft) (https://github.com/microsoft/PyRIT)
- Promptfoo (https://github.com/promptfoo/promptfoo)
- AgentDojo (https://github.com/ethz-spylab/agentdojo)
- CaMeL (Google Research) (https://github.com/google-research/camel-prompt-injection)

## Lacunas e limites

- Ninguém abriu a fonte primária nesta etapa: o texto acima repete o feed, não confirma o fato.
- A relação com técnicas é automática, por termos e tags; um analista decide se é exata.
- Fonte única: procure um segundo publicador independente antes de citar como fato.

## Próximo passo do analista

- Abrir a fonte primária e conferir data, escopo, versão e a afirmação exata (docs/LIVING-INTELLIGENCE.md, checklist de promoção).
- Avaliar um registro em data/vulnerabilities.json para CVE-2026-151927.
- Se virar registro, levar a fonte a data/sources.json com grau e Admiralty, e anotar no changelog de inteligência.

## Checagens do avaliador

| ID | Checagem | Resultado | Detalhe |
|---|---|---|---|
| E1 | Relevância para IA | pass | tags: agentic-offensive, agents-mcp, ai-vulnerability, prompt-injection; termos: ARTEX, llm, prompt injection |
| E2 | Proximidade da fonte | pass | há ao menos um publicador primário: NIST |
| E3 | Corroboração por publicador | info | fonte única |
| E4 | Tipo de evidência | info | vulnerabilidade com identificador público |
| E5 | Datas | pass | publicado 2026-12-14, coletado 2026-12-21 |
| E6 | Identidade do projeto | pass | sem nome ambíguo |
| E7 | Risco de isca | pass | sem sinal de isca |
| E8 | Já conhecido | pass | nada igual em data/ |
| E10 | Grau da fonte | pass | melhor grau entre as fontes: A |
| E11 | Encaixe na taxonomia | pass | técnicas prováveis: LLMI-T016, LLMI-T002, LLMI-T004 |

## Fontes do radar

- NVD CVE API 2.0: CVEs publicados com termos de IA (NIST, grau A, primary): <https://nvd.nist.gov/vuln/detail/CVE-2026-151927>
