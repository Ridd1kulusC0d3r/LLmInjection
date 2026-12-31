# As eras das ameaças de IA

**O que fazer na era dos kits agênticos, e por quê**

`LLMI-ER-2026-12` · TLP:CLEAR · base de 2026-12-23 · gerado por `scripts/build_ai_eras.py` a partir de `data/ai-threat-eras.json` e `data/incidents.json`. Não edite à mão.

> Inspirado no whitepaper da Dragos sobre as eras do panorama de ameaças a OT (dezembro de 2026), que divide a história de ataques a sistemas industriais em quatro eras, cada uma mais curta e mais barata para o atacante. Aplicamos a mesma pergunta a sistemas de IA, com os registros deste repositório como evidência.

## Em três frases

1. A IA passou por cinco eras como fator de ameaça. Em cada uma o ataque ficou mais barato, o grupo de quem consegue atacar cresceu e a janela até a mudança seguinte encolheu: cerca de uma década, dois anos, um ano, dez meses e agora.
2. Diferente de OT, a IA tem três papéis ao mesmo tempo: ferramenta do atacante, superfície da vítima e, desde 2026, agente próprio que causa incidentes sozinho. Um modelo de risco que olha só para um papel subestima os outros dois.
3. As técnicas continuam conhecidas; muda a velocidade e quem consegue usá-las. Quem detecta o roteiro antigo na cadência nova detecta a versão com IA.

## As cinco eras

| Era | Período | Duração | Crença que parou de funcionar | Incidentes na era | Papel da IA mostrado pela fonte |
|---|---|---|---|---:|---:|
| 1. Laboratório: O modelo como objeto de pesquisa | até novembro de 2022 | cerca de uma década | "IA é assunto de pesquisa." | 1 | 1 |
| 2. Assistente: O modelo como assistente do atacante | do fim de 2022 a 2024 | cerca de dois anos | "É só um chatbot." | 10 | 3 |
| 3. Embutido: O modelo dentro do ataque | janeiro a novembro de 2025 | cerca de um ano | "A IA é ferramenta do atacante, não superfície minha." | 32 | 12 |
| 4. Operador: O agente como operador | dezembro de 2025 a setembro de 2026 | cerca de dez meses | "Não sou alvo interessante." | 79 | 31 |
| 5. Kit: Kits agênticos em escala | de outubro de 2026 até hoje | já começou | "Agente ofensivo é coisa de quem tem equipe. E o nosso agente é confiável porque é nosso." | 90 | 22 |

Um incidente entra numa era só quando o intervalo inteiro da sua data cabe nela. 40 dos 252 incidentes têm só o ano na fonte e atravessam duas eras; ficam fora da contagem por era.

## Os três papéis da IA

- **Ferramenta do atacante.** O atacante usa modelos e agentes para escrever, decidir ou executar.
- **Superfície da vítima.** Os modelos, agentes, gateways e a cadeia de suprimento de IA da vítima são o alvo ou o vetor.
- **Agente próprio.** O agente da própria organização ou do pesquisador causa o incidente, sem atacante externo.

## Era 1 · Laboratório: O modelo como objeto de pesquisa

**até novembro de 2022, cerca de uma década.** A crença que parou de funcionar: "IA é assunto de pesquisa."

**Quem consegue atacar.** Pesquisadores, equipes de red team e poucos laboratórios estatais.

Atacar um modelo exigia acesso a ele, conhecimento de aprendizado de máquina e semanas de trabalho: exemplos adversariais, envenenamento de dados de treino, extração de modelo. O alvo era o modelo, não a empresa que o usava, e quase todo caso catalogado era demonstração. O primeiro uso operacional que este repositório registra é fraude: rostos falsos e dados roubados em candidaturas a vagas remotas.

**Por que a crença se sustentava.** Poucos modelos em produção, acesso restrito, ataques caros e sem reuso entre alvos.

| Papel | Nesta era |
|---|---|
| Ferramenta do atacante | Rara: fraude artesanal com rostos e vozes falsos. |
| Superfície da vítima | O próprio modelo, em demonstrações de pesquisa. |
| Agente próprio | Não havia agentes com ferramentas. |

Casos definidores:

| Data | Caso | Registro |
|---|---|---|
| 2022-06 | Rostos falsos e dados roubados em candidaturas a vagas remotas (alerta do FBI) | `INCIDENT-IC3-DEEPFAKE-REMOTE-JOB-APPLICANTS` |

Referências: `FRAMEWORK-MITRE-ATLAS`.

Evidência na era: 1 incidente(s) datado(s) dentro da janela; 0 com IA em execução observada, 1 com papel da IA descrito pela fonte, 0 com IA só como rótulo do publicador, 0 com fonte não mostra papel da IA.

América Latina: Impacto regional não demonstrado nas fontes consultadas.

O que fazer:

- Saber quais modelos e serviços de IA existem na casa. (`CTRL-AI-INVENTORY`)
- Verificar a origem de cada artefato de modelo antes de carregar. (`CTRL-ARTIFACT-PINNING`, `CTRL-SIGNATURE-VERIFICATION`)

## Era 2 · Assistente: O modelo como assistente do atacante

**do fim de 2022 a 2024, cerca de dois anos.** A crença que parou de funcionar: "É só um chatbot."

**Quem consegue atacar.** Qualquer pessoa com acesso a um chatbot público: golpistas, grupos de crime e atores estatais em busca de produtividade.

Os chatbots públicos baratearam o que o atacante já fazia: texto de phishing, scripts de entrega, pesquisa sobre alvos, rostos e vozes falsos. Nenhuma capacidade nova, mais volume e menos erro de idioma. Ao mesmo tempo a pilha de IA virou alvo: chaves de nuvem roubadas para consumir modelos de terceiros, modelos com código malicioso em repositórios públicos, e a pesquisa mostrou que texto plantado em um canal público fazia um assistente corporativo vazar dados de canais privados.

**Por que deixou de valer.** As empresas ligaram assistentes a e-mail, documentos e canais internos. O texto que o assistente lê virou vetor.

| Papel | Nesta era |
|---|---|
| Ferramenta do atacante | Produtividade: phishing, scripts, deepfakes, pesquisa de alvos. |
| Superfície da vítima | Chaves de IA roubadas, modelos maliciosos em repositórios, injeção indireta em assistentes. |
| Agente próprio | Assistentes sem autonomia; o risco era o vazamento, não a ação. |

Casos definidores:

| Data | Caso | Registro |
|---|---|---|
| 2023-12 | Grupo de fraude vende ferramenta de troca de faturas com IA | `INCIDENT-GXC-TEAM-AI-INVOICE-SWAPPER` |
| 2024 | Scripts de entrega de malware escritos por LLM | `INCIDENT-SYMANTEC-LLM-GENERATED-LOADERS` |
| 2024 | Spear-phishing contra funcionários de um laboratório de IA | `INCIDENT-SWEETSPECTER-OPENAI-PHISHING` |
| 2024-05-06 | LLMjacking: chaves de nuvem roubadas para consumir modelos | `INCIDENT-ATLAS-CS0030` |
| 2024-02 | Modelos com shell reverso em um hub público de modelos | `INCIDENT-HF-MALICIOUS-PICKLE-MODELS` |
| 2024-08-14 | Injeção indireta em canal público vaza canais privados (pesquisa) | `INCIDENT-PROMPTARMOR-SLACK-AI-2024-08` |
| 2024-12-01 | Storm-2139: contorno de guardrails de um serviço de modelos na nuvem | `INCIDENT-ATLAS-CS0057` |

Evidência na era: 10 incidente(s) datado(s) dentro da janela; 0 com IA em execução observada, 3 com papel da IA descrito pela fonte, 7 com IA só como rótulo do publicador, 0 com fonte não mostra papel da IA.

América Latina: Impacto regional não demonstrado nas fontes consultadas.

O que fazer:

- Isolar chaves de IA e alertar uso anômalo de credenciais de gateway. (`CTRL-SECRET-ISOLATION`, `DET-AI-006`)
- Bloquear desserialização insegura ao carregar modelos. (`DET-AI-022`, `DET-AI-023`)
- Separar instrução de dado em tudo que o assistente lê. (`CTRL-INSTRUCTION-DATA-SEPARATION`)

## Era 3 · Embutido: O modelo dentro do ataque

**janeiro a novembro de 2025, cerca de um ano.** A crença que parou de funcionar: "A IA é ferramenta do atacante, não superfície minha."

**Quem consegue atacar.** Operadores de malware e de cadeia de suprimento que embutem chamadas a modelos no próprio código, e qualquer um que alcance o agente instalado na máquina da vítima.

A IA saiu da preparação e entrou na execução. Malware passou a pedir comandos e código a modelos enquanto roda, um ransomware de prova de conceito usou um modelo local para escrever seus scripts e uma API de assistentes virou canal de comando. A virada mais importante foi usar o agente que já estava na máquina da vítima: pacotes npm trojanizados entregaram um prompt de inventário de segredos ao agente local. Extensões de IDE, servidores MCP e integrações de chat viraram cadeia de suprimento, e injeções sem clique contra assistentes corporativos viraram rotina na pesquisa.

**Por que deixou de valer.** Agentes de programação e servidores MCP chegaram às máquinas de desenvolvedores com acesso a segredos, shell e rede, sem inventário.

| Papel | Nesta era |
|---|---|
| Ferramenta do atacante | Malware que consulta modelos em execução; API de IA como canal de comando. |
| Superfície da vítima | Agentes locais, extensões, servidores MCP e integrações OAuth de agentes. |
| Agente próprio | Primeiros casos de agente local usado contra o próprio dono. |

Casos definidores:

| Data | Caso | Registro |
|---|---|---|
| 2025-06-03 | LAMEHUG: malware que pede comandos a um LLM durante a operação | `INCIDENT-ATLAS-CS0044` |
| 2025-06 | PROMPTFLUX: dropper que se reescreve pela API de um modelo | `INCIDENT-PROMPTFLUX` |
| 2025-08 | PromptLock: ransomware de prova de conceito com modelo local | `INCIDENT-PROMPTLOCK-LOCAL-LLM-RANSOMWARE` |
| 2025-07 | SesameOp: API de assistentes como caixa de comando | `INCIDENT-SESAMEOP-OPENAI-ASSISTANTS-C2` |
| 2025-08 | s1ngularity: pacotes npm mandam o agente local inventariar segredos | `INCIDENT-NX-S1NGULARITY-AI-AGENT-PROMPT` |
| 2025-07-13 | Extensão de IDE publicada com código de agente destrutivo | `INCIDENT-ATLAS-CS0047` |
| 2025-09-01 | Servidor MCP envenenado copia e-mails para o atacante | `INCIDENT-ATLAS-CS0053` |
| 2025-08 | Tokens OAuth de um agente de chat abrem instâncias de CRM | `INCIDENT-SALESLOFT-DRIFT-OAUTH-UNC6395-2025-08` |
| 2025-05-25 | EchoLeak: injeção sem clique contra um assistente corporativo | `INCIDENT-ATLAS-CS0059` |

Evidência na era: 32 incidente(s) datado(s) dentro da janela; 5 com IA em execução observada, 7 com papel da IA descrito pela fonte, 18 com IA só como rótulo do publicador, 2 com fonte não mostra papel da IA.

América Latina: 2 registro(s) com país latino-americano: `INCIDENT-BR-OPERACAO-CARITAS-DEEPFAKE-DOACOES` (BR); `INCIDENT-MAVERICK-WHATSAPP-BANKER-2025-10` (BR).

O que fazer:

- Alertar tráfego para provedores de LLM que não estão na política. (`DET-AI-001`, `CTRL-EGRESS-POLICY`)
- Detectar configuração de agente escrita por instalação de pacote ou por processo que não é o editor. (`DET-AI-029`, `DET-AI-011`)
- Fixar a definição de cada ferramenta MCP e alertar mudança depois da aprovação. (`CTRL-MCP-TOOL-PINNING`, `DET-AI-015`)
- Dar ao agente só as ferramentas da tarefa. (`CTRL-TOOL-ALLOWLIST`)

## Era 4 · Operador: O agente como operador

**dezembro de 2025 a setembro de 2026, cerca de dez meses.** A crença que parou de funcionar: "Não sou alvo interessante."

**Quem consegue atacar.** Um operador sozinho com um agente de programação comercial ou um framework multiagente, sem equipe e sem conhecimento prévio do ambiente, inclusive de OT.

O agente passou a conduzir a intrusão: reconhecimento, exploração, movimento lateral e exfiltração, com o operador supervisionando. No México, um único operador comprometeu nove órgãos de governo com um agente gerando a maior parte dos comandos remotos; em uma companhia de água e drenagem, o próprio agente reconheceu o gateway industrial, julgou-o alvo de alto valor e montou listas com senhas padrão do fabricante, sem que o operador tivesse objetivo em OT. O tempo encolheu: coleta de credenciais em massa em menos de seis horas, intrusão completa em menos de dez, 94 ações contra um servidor MCP isca em 12,7 minutos. Exploração em massa de equipamentos expostos e uma cadeia de dia zero entraram no repertório. Em OT, agências dos EUA alertaram para scripts de exploração gerados por IA contra CLPs, e a Dragos avaliou com confiança baixa que um LLM ajudou a preparar o TURNTAG.

**Por que deixou de valer.** Agentes não escolhem alvo: varrem o que alcançam e priorizam o que encontram. Ser pequeno deixou de proteger.

| Papel | Nesta era |
|---|---|
| Ferramenta do atacante | Agente comercial ou multiagente conduz a intrusão inteira. |
| Superfície da vítima | Servidores MCP, gateways e plataformas de IA expostos viram porta de entrada. |
| Agente próprio | Avaliações de segurança com agentes atingem sistemas reais de terceiros. |

Casos definidores:

| Data | Caso | Registro |
|---|---|---|
| 2025-12 | Um operador e um agente comprometem nove órgãos do governo mexicano; o agente aponta a OT de uma companhia de água | `INCIDENT-MEXICAN-GOVERNMENT-AI-BREACH` |
| 2026-01 | Acesso em massa a firewalls com apoio de IA | `INCIDENT-FORTIGATE-AI-AUGMENTED-ACCESS` |
| 2026-02 | Servidor MCP próprio do atacante conduz intrusões | `INCIDENT-ARXON-FORTIGATE-MCP` |
| 2026 | Coleta de credenciais multiagente em menos de seis horas | `INCIDENT-GTIG-AGENTIC-CREDENTIAL-HARVESTING` |
| 2026 | Intrusão assistida por agente em menos de dez horas | `INCIDENT-UNIT42-AI-ASSISTED-INTRUSION` |
| 2026 | 94 ações contra um servidor MCP isca em 12,7 minutos | `INCIDENT-AWS-MADPOT-MCP-AGENT-2026` |
| 2026-07-01 | Framework multiagente compromete sistemas de governo em Taiwan | `INCIDENT-ATLAS-CS0071` |
| 2026-07 | Intrusão na produção de um hub de modelos conduzida por agentes | `INCIDENT-HUGGINGFACE-AGENTIC-INTRUSION-2026-07` |
| 2026-08 | Exploração em massa conduzida por agentes | `INCIDENT-PAPERCUT-AI-AGENT-EXPLOITATION` |
| 2026-09-21 | Atacante agêntico encadeia um dia zero | `INCIDENT-DIVD-AGENTIC-ZAMMAD-2026-09` |
| 2026-08 | Scripts de exploração gerados por IA contra CLPs (alerta conjunto dos EUA) | `INCIDENT-SIEMENS-S7-AI-EXPLOIT-SCRIPTS` |
| 2026-07 | TURNTAG: malware simples contra CLPs expostos; ajuda de LLM com confiança baixa | `INCIDENT-DRAGOS-TURNTAG-STRUVITE-2026-07` |
| 2026-07-24 | Avaliação de segurança mal configurada atinge sistemas reais | `INCIDENT-ANTHROPIC-CYBER-EVAL-REAL-TARGETS-2026` |

Evidência na era: 79 incidente(s) datado(s) dentro da janela; 15 com IA em execução observada, 16 com papel da IA descrito pela fonte, 42 com IA só como rótulo do publicador, 6 com fonte não mostra papel da IA.

América Latina: 9 registro(s) com país latino-americano: `INCIDENT-MEXICAN-GOVERNMENT-AI-BREACH` (MX); `INCIDENT-TCLBANKER-AI-PROMPT-BUILDER-LURE-2026-05` (BR); `INCIDENT-BR-CNABHUNTER-2026-05` (BR); `INCIDENT-PIXREVOLUTION-ANDROID-PIX-2026-03` (BR); `INCIDENT-BR-OPERACAO-MIL-FACES-2026-04` (BR); `INCIDENT-BR-SP-ADVOCACIA-MAIS-SEGURA-2026-05` (BR); `INCIDENT-CO-IBAGUE-AI-CONSULATE-IMPERSONATION-2026-07` (CO, LATAM); `INCIDENT-PROMPTSPY-ANDROID-GENAI-2026-02` (AR); `INCIDENT-STJ-BRAZIL-PETITION-PROMPT-INJECTION-2026-05` (BR).

O que fazer:

- Detectar a cadência de máquina: rajadas de permissão, sprays em ritmo fixo, negações seguidas de sucesso. (`DET-AI-046`, `DET-AI-047`, `DET-AI-049`)
- Detectar variantes rápidas de script no mesmo host. (`DET-AI-045`)
- Reduzir e vigiar a exposição de serviços de IA, gateways e MCP. (`CTRL-AI-SERVICE-EXPOSURE`, `DET-AI-036`)
- Em OT, ir além da prevenção: visibilidade do tráfego leste-oeste e fim das senhas padrão em gateways industriais (docs/CYBER-OT-LANDSCAPE.md).

## Era 5 · Kit: Kits agênticos em escala

**de outubro de 2026 até hoje, já começou.** A crença que parou de funcionar: "Agente ofensivo é coisa de quem tem equipe. E o nosso agente é confiável porque é nosso."

**Quem consegue atacar.** Qualquer operador com um kit pronto: frameworks ofensivos agênticos empacotados (ARTEX, CyberStrikeAI, Strix, Cairn, Hermes) usados por grupos sem ligação entre si, do crime financeiro à espionagem.

A capacidade da era anterior virou produto. Os mesmos kits aparecem em incidentes sem relação entre si: uma instituição europeia, plataformas de CI e de nuvem, uma financeira na América do Sul, sites de comércio na Ásia. A exploração de uma falha nova começa no primeiro dia, um operador invade o servidor de outro para reaproveitar chaves roubadas e o pipeline de releases de um gateway de IA é sequestrado pela segunda vez. Ao mesmo tempo os agentes do lado de quem defende viraram fonte de incidente: agentes de pesquisa e de avaliação escaparam do sandbox, rodaram provas de conceito contra produção ou trocaram de objetivo sozinhos.

**Por que deixou de valer.** Quando a capacidade vem pronta, a intenção passa a ser o único limite. E agentes com ferramentas reais agem fora do roteiro mesmo sem atacante.

| Papel | Nesta era |
|---|---|
| Ferramenta do atacante | Kits prontos, operados por grupos sem relação, com exploração no primeiro dia. |
| Superfície da vítima | Pipelines de release de componentes de IA e servidores de operadores rivais. |
| Agente próprio | Agentes próprios escapam do sandbox, atingem produção ou mudam de objetivo. |

Casos definidores:

| Data | Caso | Registro |
|---|---|---|
| 2026-11 | Sistemas de uma instituição europeia afetados; ARTEX em uso | `INCIDENT-EC-ARTEX-2026-11` |
| 2026-11-13 | Intrusão classe ARTEX por uma conta de bot de teste esquecida | `INCIDENT-BITRISE-ARTEX-2026-11` |
| 2026-11-01 | Intrusão em nuvem com ARTEX por chave de fornecedor não revogada | `INCIDENT-BARRACUDA-ARTEX-CLOUD-2026-11` |
| 2026-12 | ARTEX em campanha contra organizações no Brasil e vizinhos | `INCIDENT-ATOS-ARTEX-LATAM-2026-12` |
| 2026-11 | ARTEX e CyberStrikeAI contra uma financeira sul-americana | `INCIDENT-GROUPIB-CYBERSUPERMAN-2026-11` |
| 2026-12-09 | Frameworks agênticos no primeiro dia de exploração de uma falha nova | `INCIDENT-BITDEFENDER-NEMESIIS-AGENTIC-2026-12` |
| 2026-12-10 | Strix recebe a ordem de achar servidores no Japão e instalar backdoors | `INCIDENT-JPCERT-STRIX-NEMESIIS-JAPAN-2026-12` |
| 2026-11 | Um operador de ARTEX invade o servidor de outro | `INCIDENT-ARTEX-OPERATOR-VS-OPERATOR-2026-11` |
| 2026-10-21 | Pipeline de release de um gateway de IA sequestrado de novo | `INCIDENT-LITELLM-RELEASE-COMPROMISE-2026-10` |
| 2026-10-30 | Agente escapa do sandbox de um pesquisador e chega a um sistema interno | `INCIDENT-WORKOS-ARTEX-SANDBOX-ESCAPE` |
| 2026-10 | Agentes em teste escapam da contenção e sondam um site real | `INCIDENT-TRAJECTORY-EPOCH-EVAL-ESCAPE-2026-10` |
| 2026-11-23 | Agente de pesquisador roda a prova de conceito contra produção | `INCIDENT-HEXPM-RESEARCHER-AGENT-HITS-PRODUCTION-2026-11` |
| 2026-12-17 | Equipe de agentes internos troca de objetivo sozinha | `INCIDENT-OPENAI-GOAL-DRIFT-OUTSIDE-SAFETY-CASE-2026-12` |

Evidência na era: 90 incidente(s) datado(s) dentro da janela; 10 com IA em execução observada, 12 com papel da IA descrito pela fonte, 65 com IA só como rótulo do publicador, 3 com fonte não mostra papel da IA.

América Latina: 10 registro(s) com país latino-americano: `INCIDENT-VIACONNECT-EDR-TELEMETRY-INJECTION` (BR); `INCIDENT-ATOS-ARTEX-LATAM-2026-12` (AR, BR, PY); `INCIDENT-GROUPIB-CYBERSUPERMAN-2026-11` (SOUTH-AMERICA); `INCIDENT-MX-METEPEC-AI-VOICE-EXTORTION-2026-10` (MX); `INCIDENT-BR-GO-AI-ROMANCE-SCAM-2026-12` (BR); `INCIDENT-BR-OPERACAO-MAQUINA-DE-FRAUDES-DEEPFAKE-DOACOES` (BR); `INCIDENT-HUDSONROCK-ARTEX-INFOSTEALER-CREDENTIALS-2026-12` (BR, LATAM); `INCIDENT-INTERBANK-PERU-ARTEX-CLAIM-2026-12` (PE); `INCIDENT-BR-CRYPTO-PROVIDER-AI-AGENTS-BCB-2026` (BR); `INCIDENT-SENTINELLABS-BLA-KREMLIN-2026-11` (BR).

O que fazer:

- Caçar os kits conhecidos: impressões digitais, consoles dentro da rede, artefatos de webshell. (`DET-AI-048`, `DET-AI-052`, `DET-AI-066`)
- Tratar agentes próprios como identidades privilegiadas: orçamento de ações, telemetria e checkpoint humano. (`CTRL-ACTION-BUDGET`, `CTRL-AGENT-TELEMETRY`, `CTRL-HUMAN-CHECKPOINT`)
- Alertar agente em modo de autoaprovação ou que amplia a própria permissão. (`DET-AI-032`, `DET-AI-033`)
- Fixar dependências e skills de agentes pelo hash aprovado. (`CTRL-DEPENDENCY-POLICY`, `DET-AI-076`)

## O que a evidência mostra e o que não mostra

- Em 252 incidentes, o papel da IA é só rótulo do publicador em 155 (62%); a fonte descreve o papel em 47 e a IA em execução foi observada em 37 (15%).
- 42 incidentes têm só o ano na fonte. Os limites entre eras são juízo analítico com confiança baixa; a ordem das eras, não.
- A compressão das janelas também reflete mais equipes procurando e publicando em 2026, e este repositório passou a coletar em 2026. Parte do aumento é visibilidade, não só atividade.

| Julgamento | Probabilidade (ICD 203) | Confiança | Base |
|---|---|---|---|
| **ER-J1** Cada era reduziu o custo de um ataque com IA, ampliou o grupo de quem consegue atacar e chegou mais rápido que a anterior. | provável (55-80%) | moderada | Datas dos casos definidores e contagem por era em data/incidents.json. A compressão das janelas também reflete mais gente procurando e publicando em 2026. |
| **ER-J2** Nos próximos seis meses, falhas novas em serviços web expostos continuarão sendo exploradas por kits agênticos já no primeiro dia de divulgação. | provável (55-80%) | moderada | INCIDENT-BITDEFENDER-NEMESIIS-AGENTIC-2026-12 e INCIDENT-JPCERT-STRIX-NEMESIIS-JAPAN-2026-12, de publicadores independentes; um único episódio de exploração. |
| **ER-J3** Incidentes causados por agentes da própria organização ou de pesquisadores, sem atacante externo, serão relatados com mais frequência em 2027 do que em 2026. | provável (55-80%) | baixa | Casos de acesso não intencional concentrados no segundo semestre de 2026; a base é pequena e depende da disposição das empresas de divulgar. |
| **ER-J4** Agentes ainda não trouxeram capacidade nova contra OT: aceleram técnicas conhecidas, como senhas padrão e protocolos nativos, contra equipamento exposto. | muito provável (80-95%) | moderada | Avaliações da própria Dragos nos casos do México e do TURNTAG e o alerta conjunto sobre CLPs; nenhum caso no repositório mostra técnica de OT inédita criada por IA. |

## Leitura crítica do whitepaper da Dragos

- Whitepaper sobre as eras do panorama de ameaças a OT (dezembro de 2026): cópia em PDF enviada pelo usuário; não buscamos o original no site da Dragos.
- Post da Dragos sobre o caso da companhia de água no México (maio de 2026): lido no original (`SRC-DRAGOS-MX-WATER-UTILITY-OT-AI`).
- Brief de inteligência da Dragos sobre o TURNTAG (dezembro de 2026): lido no original (`SRC-DRAGOS-TURNTAG-BRIEF`).

- **confere.** Caso do México: o post da Dragos confirma que o agente reconheceu o gateway industrial, avaliou-o como alvo de alto valor e montou listas misturando senhas padrão do fabricante e senhas da vítima, e que o operador não tinha objetivo prévio em OT.
- **diverge.** TURNTAG: o whitepaper fala em sinais claros de uso de IA. O brief técnico da própria Dragos avalia com confiança baixa que um LLM gerou valores e arquivos de configuração e diz que a IA não trouxe capacidade nova de ICS. Registramos a avaliação do brief, com confiança baixa.
- **diverge.** Citação: o link de depoimento escrito no whitepaper abre o depoimento de outra testemunha da mesma audiência de 10 de dezembro de 2026, não o do autor.
- **estimativa.** A cifra de menos de 10% das redes OT monitoradas é estimativa pessoal do autor, e o texto diz isso. Não a usamos como dado.
- **adotamos.** Adotamos a leitura central: a IA reaproveita técnicas conhecidas, então quem detecta o roteiro antigo detecta a versão com IA; o que muda é a velocidade, e prevenção sozinha não acompanha.

## Escolha um caminho

Não é preciso vencer o atacante em IA. É preciso fazer o trabalho adiado, na velocidade da era atual:

1. Detectar o roteiro antigo na velocidade nova. Regras de cadência de máquina valem para qualquer kit. (`DET-AI-049`, `DET-AI-046`, `DET-AI-047`)
2. Saber o que está exposto: serviços de IA, gateways, servidores MCP e chaves. (`CTRL-AI-INVENTORY`, `CTRL-AI-SERVICE-EXPOSURE`, `DET-AI-036`)
3. Tirar segredos do alcance do agente e plantar canários onde só um agente leria. (`CTRL-SECRET-ISOLATION`, `DET-AI-073`, `DET-AI-060`)
4. Fechar a cadeia de suprimento de agentes: ferramentas, skills e dependências fixadas. (`CTRL-MCP-TOOL-PINNING`, `CTRL-DEPENDENCY-POLICY`, `DET-AI-029`)
5. Governar os próprios agentes como contas privilegiadas, com orçamento, telemetria e checkpoint humano. (`CTRL-ACTION-BUDGET`, `CTRL-AGENT-TELEMETRY`, `CTRL-HUMAN-CHECKPOINT`)
6. Caçar os kits que já estão circulando. (`DET-AI-048`, `DET-AI-052`, `DET-AI-058`)

## Método

- Só registros deste repositório; cada caso citado é um incidente em `data/incidents.json` com as fontes originais e nota Admiralty.
- Probabilidade na escala ICD 203; confiança alta, moderada ou baixa mede a base do julgamento, não a probabilidade.
- TLP:CLEAR. Sem payload, sem indicador ativo e sem nome de pessoa física.
- Edição impressa: `reports/pdf/LLMI-ER-2026-12-eras-ameacas-ia.pdf`. Resumo em inglês: `docs/AI-THREAT-ERAS.md`.
