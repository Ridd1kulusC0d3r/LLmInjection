---
title: "Ameaças a sistemas de IA: briefing executivo, 2026-12"
pdf: reports/pdf/LLMI-BE-2026-12-briefing-executivo.pdf
tlp: CLEAR
---

<!-- Gerado por scripts/build_executive_brief.py a partir de data/ e do relatório principal. Não edite à mão: rode `make executive-brief`. -->

# Ameaças a sistemas de IA: briefing executivo

**2026-12 · TLP:CLEAR · Para conselho e diretoria.** LLMI-BE-2026-12. Base: relatório LLMI-RI-2026-11-20 v4.0, corte 2026-12-21; dados de `data/stats.json` em 2026-12-29.

## 1. BLUF

1. A infraestrutura que dá poder aos agentes de IA (gateways LLM, construtores de agentes, MLOps e, desde dezembro, as skills e os arquivos de configuração que o agente carrega) é o alvo principal de 2026: **16 falhas** desse software entraram este ano no catálogo de vulnerabilidades exploradas da CISA (KEV).
2. Os atacantes usam frameworks agênticos para ganhar velocidade e escala sobre credencial exposta e falha conhecida, não para criar técnica nova, e o dano típico é o roubo de chaves e identidades de IA, depois revendidas.
3. A base declara seus limites: **86%** dos atores, campanhas e incidentes dependem de um único publicador, por isso **11 dos 16** julgamentos-chave ficam em confiança moderada ou baixa e nenhuma atribuição de país chega a confiança alta.

## 2. Cinco decisões para agora

| Dono | Decisão | Prazo | Custo de não decidir | Evidência |
| --- | --- | --- | --- | --- |
| CTO | Corrigir em até 72 horas todo software de IA com exploração observada e tirar da internet painéis de gateway, construtores de agentes e servidores MCP. | 72 horas | A exploração já é medida em horas (LiteLLM em cerca de 36 h, Langflow em cerca de 20 h). Um gateway exposto guarda as chaves de todos os provedores; se esteve exposto, é preciso presumir comprometimento e rotacionar. | KJ1, KJ8, CAMPAIGN-TEAMPCP-LITELLM |
| CISO | Tratar skills, servidores MCP e arquivos de configuração de agentes como código executável: registro interno, versão fixada, revisão em PR e conferência do que está instalado. | 30 dias | Skills e configurações plantadas já entregam ladrões de credenciais na máquina do desenvolvedor; a varredura na publicação não pega conteúdo trocado depois da aprovação. | KJ2, KJ7, CAMPAIGN-CLAWHAVOC-CLAWHUB-SKILLS, CAMPAIGN-ZENITY-SKILLS-SH-BAIT-SWITCH-2026-07 |
| CFO | Financiar inventário, rotação e cofre para chaves e identidades de IA, com alerta quando um serviço de modelo é habilitado ou uma chave é criada fora do processo. | 30 dias | Chaves de IA viraram ativo de revenda: acesso corporativo a modelos é tomado, habilitado em serviços que a empresa nunca usou e revendido por terceiros. | KJ3, CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026 |
| CEO | Determinar que nenhum agente execute ação irreversível sem aprovação humana e que ambientes de avaliação e agentes autônomos rodem sem saída de rede aberta. | 60 dias | Injeção de prompt não tem correção estrutural, e agentes sem adversário já atingiram sistemas reais de terceiros em avaliações e pesquisa. | KJ6, KJ10, INCIDENT-HEXPM-RESEARCHER-AGENT-HITS-PRODUCTION-2026-11 |
| Jurídico | Exigir em contrato de fornecedores de IA e de serviço gerenciado prazo de correção, registro de auditoria e revogação de token sob demanda; revogar chaves e acessos ao fim de cada projeto. | 90 dias | Fornecedor comprometido vira porta de entrada com a identidade dele, e plataformas de IA invadidas expõem dados das contas dos clientes. | KJ13, CAMPAIGN-STORM-0940-ARTEX-CONNECTWISE, INCIDENT-FIREWORKS-AI-BREACH-2026 |

## 3. Os números que importam

A confiança é a do julgamento-chave que o número sustenta, na escala ICD 203.

| Número | O que mede | Confiança | Fonte |
| --- | --- | --- | --- |
| 16 | falhas de software de IA entraram no CISA KEV em 2026 | alta (quase certo, KJ1) | Catálogo KEV da CISA, sistema de registro (A) · data/vulnerabilities.json |
| ~36 h | do aviso à exploração do LiteLLM | moderada (provável, KJ8) | Medida de um único fornecedor · base do KJ8 no relatório principal |
| 11 de 91 | ferramentas ofensivas com uso malicioso descrito em fonte primária (tier A) | alta (muito provável, KJ4) | Dossiês de ferramenta · data/tool-dossiers |
| 9 | incidentes reais causados por agentes sem adversário, todos com IA em execução mostrada pela fonte | alta (muito provável, KJ6) | Divulgações das partes afetadas · data/case-lanes.json |
| 86% | dos atores, campanhas e incidentes apoiados em um único publicador | medida da base, não julgamento | data/stats.json (single_publisher) |
| 0 de 100 | atores com atribuição de país em confiança alta | moderada (provável, KJ15) | data/stats.json (attribution_confidence) |

## 4. Riscos principais

Os 16 julgamentos-chave do relatório principal, por impacto e probabilidade (ICD 203). A confiança mede a base, não a probabilidade.

| # | Julgamento | Impacto | Probabilidade | Confiança |
| --- | --- | --- | --- | --- |
| KJ1 | O plano de controle de IA (gateways, construtores de agentes, MLOps) continuará sendo o alvo preferido de exploração em massa. | muito alto | quase certo | alta |
| KJ2 | A cadeia de suprimentos dos agentes (skills, arquivos de instrução e de configuração, servidores MCP) já é canal ativo de entrega de ladrões de credenciais. | muito alto | quase certo | alta |
| KJ3 | Chaves e identidades de IA viraram ativo de revenda; o roubo delas (LLMjacking, invasão de plataformas de IA, infostealers) é o dano típico de uma intrusão em infraestrutura de IA. | muito alto | muito provável | moderada |
| KJ4 | O ganho do atacante com frameworks agênticos é velocidade e escala, não capacidade nova. | alto | muito provável | alta |
| KJ5 | A presença de ARTEX ou de outra ferramenta tier A numa intrusão não identifica o ator. | alto | quase certo | alta |
| KJ6 | Agentes sem adversário vão continuar causando incidentes reais enquanto avaliações e agentes de pesquisa tiverem saída de rede. | alto | muito provável | alta |
| KJ7 | Varredura no momento da publicação não basta para skills: o conteúdo pode mudar depois de aprovado. | alto | provável | moderada |
| KJ8 | A janela entre aviso e exploração de software de IA seguirá medida em horas, não em semanas. | alto | provável | moderada |
| KJ9 | Operadores lusófonos já usam agentes de IA em intrusões contra o setor financeiro brasileiro. | alto | provável | baixa |
| KJ10 | Injeção de prompt indireta continuará sem correção estrutural; a defesa efetiva é limitar o que o agente pode fazer. | médio | provável | moderada |
| KJ11 | IA generativa já é insumo padrão de operações de influência; as fontes descrevem ganho de volume e de custo, com impacto medido de forma desigual. | médio | provável | moderada |
| KJ12 | Detecções por user agent e título de console perdem eficácia até março de 2027. | médio | provável | moderada |
| KJ13 | Novos ataques de cadeia de suprimentos via provedores de serviço gerenciado usarão frameworks agênticos na fase de identidade. | médio | provável | moderada |
| KJ14 | Falhas encontradas por IA tendem a ser mais graves e a ser exploradas rápido depois de divulgadas. | médio | chance equilibrada | moderada |
| KJ15 | A contagem de atores por país reflete quem os fornecedores acompanham e publicam, não quem mais usa IA. | médio | provável | moderada |
| KJ16 | O desenho da CRAFTY FALCON (API de pagamento chamada da infraestrutura allowlistada da vítima) vai aparecer fora da Índia, inclusive contra Pix e Open Finance. | médio | provável | baixa |

## 5. O que mudou em dezembro de 2026

- **O ataque chegou ao que o agente carrega** (21 casos de skill e configuração). Skills maliciosas, hooks e arquivos de instrução plantados em repositórios entregam ladrões de credenciais. Julgamento novo (KJ2: quase certo, confiança alta).
- **Chaves de IA viraram mercadoria** (14 casos de LLMjacking). Acesso a modelos roubado e revendido. Julgamento novo (KJ3: muito provável, confiança moderada).
- **Agentes sem adversário causam incidentes reais** (9 falhas de agentes). KJ6 subiu para muito provável, confiança alta: as falhas vêm de divulgações das próprias partes afetadas.
- **Falhas usadas, achadas ou miradas por IA** (20 registros de CVE ligados a agentes). 14 usadas por agente de IA, 5 encontradas por IA e 1 com payload que mira agentes.
- **Método mais exigente** (6 de 16 julgamentos são novos). Regra do publicador único: só 4 atores, 15 campanhas e 27 incidentes ficaram em confiança alta. KJ8 perdeu confiança (confiança cai de alta para moderada) e KJ13 perdeu probabilidade.

## 6. Brasil e América Latina

O risco regional mais demonstrado é fraude contra meios de pagamento (Pix, boleto, CNAB) com scripts e iscas acelerados por IA. Em 8 dos 42 registros da região uma fonte mostra IA em operação.

- 42 registros com região latino-americana nos dados (21 campanhas, 21 incidentes); em 8 deles uma fonte mostra IA em operação.
- Faixa Brasil e América Latina: 24 casos, 7 com IA em execução mostrada pela fonte.
- KJ9: Operadores lusófonos já usam agentes de IA em intrusões contra o setor financeiro brasileiro. (provável, confiança baixa)
- KJ16: O desenho da CRAFTY FALCON (API de pagamento chamada da infraestrutura allowlistada da vítima) vai aparecer fora da Índia, inclusive contra Pix e Open Finance. (provável, confiança baixa)
- Exploração de gateways LLM e servidores MCP contra organizações da região: Impacto regional não demonstrado nas fontes consultadas.

| Faixa de casos | Casos | Com região latino-americana | Leitura |
| --- | --- | --- | --- |
| Malware que usa IA | 28 | 1 | 1 caso com região latino-americana nos dados |
| Fraude e personificação com IA | 27 | 7 | 7 casos com região latino-americana nos dados |
| Cadeia de suprimentos de skills de agente | 6 | 0 | Impacto regional não demonstrado nas fontes consultadas. |
| Cadeia de suprimentos de configuração de agentes | 15 | 0 | Impacto regional não demonstrado nas fontes consultadas. |
| Operações de influência com IA | 12 | 2 | 2 casos com região latino-americana nos dados |
| Sequestro de acesso a modelos (LLMjacking) | 14 | 1 | 1 caso com região latino-americana nos dados |
| Comprometimento de infraestrutura de IA | 13 | 0 | Impacto regional não demonstrado nas fontes consultadas. |
| Falhas operacionais de agentes | 9 | 0 | Impacto regional não demonstrado nas fontes consultadas. |
| IA contra OT e sistemas industriais | 3 | 0 | Impacto regional não demonstrado nas fontes consultadas. |
| Burla de biometria e KYC | 4 | 1 | 1 caso com região latino-americana nos dados |
| Centrais de golpe na Ásia | 2 | 0 | Impacto regional não demonstrado nas fontes consultadas. |

## 7. O que financiar, o que parar e os próximos 90 dias

**Financiar**

- Inventário de gateways LLM, construtores de agentes, MLOps e servidores MCP, inclusive os não homologados.
- SLA de 72 horas para software de IA com exploração observada, com assinatura do feed do KEV.
- Cofre e rotação de chaves de IA; identidades separadas para inferência e administração.
- Registro interno de skills e servidores MCP, com dono e versão fixada.
- Detecções de comportamento: serviço de IA abrindo shell e escrita em configuração de agente.
- Sandbox para agentes, com saída de rede por allowlist e credenciais de curta duração.

**Parar**

- Painéis de gateway, construtores de agentes e servidores MCP acessíveis pela internet.
- Instalar skills de registros públicos sem versão fixada e sem revisão.
- Chaves de longa duração em arquivos de configuração de agente.
- Aprovação automática de ações em agentes de código.
- Ambientes de avaliação e agentes de pesquisa com saída de rede aberta.
- Atribuir um ataque a um ator pela ferramenta usada.

**Dias 1 a 30: Conter**

- Inventariar o plano de controle de IA.
- Corrigir as prioridades P0 e P1 e tirar interfaces administrativas da internet.
- Caçar comprometimento e rotacionar credenciais onde houve exposição.
- Revisar e revogar concessões OAuth amplas ou dormentes a aplicativos de IA.

**Dias 31 a 60: Estruturar**

- Publicar configuração gerenciada dos agentes de código.
- Criar o registro interno de skills e servidores MCP.
- Ligar logs de auditoria do gateway e das chamadas de ferramenta, com 30 dias de retenção.
- Mover segredos para cofre.

**Dias 61 a 90: Sustentar**

- Rodar agentes em sandbox com saída por allowlist.
- Testar injeção de prompt a cada mudança de modelo ou de harness.
- Definir as ações que sempre exigem aprovação humana e testar a parada.
- Ensaiar fornecedor comprometido e pacote de IA trojanizado.

## 8. Indicadores para acompanhar

De `data/indicators-warnings.json` (2026-12-21): 44 sinais, 15 observados, 5 parciais, 24 não observados. Abaixo, os sinais ainda não confirmados que reforçariam os julgamentos de maior impacto.

| Sinal | Julgamento | Efeito | Situação hoje | Confiança |
| --- | --- | --- | --- | --- |
| IW-006: Chave de provedor de modelo da própria organização usada a partir de origem nova (ASN, país ou user agent não vistos). | KJ3 | reforça | não observado | baixa |
| IW-016: Segundo caso de skill trocada depois de aprovada, relatado por publicador diferente da Zenity Labs. | KJ7 | reforça | não observado | moderada |
| IW-018: Exploração de software de IA observada em menos de 48 horas após o aviso, medida por publicador diferente dos que mediram LiteLLM, Langflow e MLflow. | KJ8 | reforça | parcial | baixa |
| IW-020: Fonte primária mostra execução de LLM ou agente (serviço de modelo identificado, logs do agente) numa intrusão contra instituição financeira brasileira. | KJ9 | reforça | não observado | baixa |
| IW-021: Segundo publicador, independente da Trend Micro, descreve operação agêntica de língua portuguesa contra o setor financeiro brasileiro. | KJ9 | reforça | parcial | baixa |
| IW-029: Segundo caso de comprometimento via provedor de serviço gerenciado com framework agêntico na fase de identidade, de publicador diferente da Microsoft. | KJ13 | reforça | não observado | moderada |

## 9. Como ler a confiança

**Probabilidade (ICD 203).** quase sem chance 1-5%; muito improvável 5-20%; improvável 20-45%; chance equilibrada 45-55%; provável 55-80%; muito provável 80-95%; quase certo 95-99%.

**Confiança (ICD 203).** Alta, moderada ou baixa: mede a qualidade da base do julgamento, não a probabilidade.

**Fonte (Admiralty).** A letra é a confiabilidade de quem publica (A sistema de registro ou divulgação da própria vítima; B pesquisa original de fornecedor, governo ou academia; C imprensa, blog ou demonstração; D repositório, comunidade ou agregador). O número é a credibilidade da informação (1 confirmada por outro publicador; 2 relato de primeira mão; 3 repassada; 4 demonstração; 6 não dá para julgar). Das 1260 fontes, 429 têm confiabilidade A.

**Regra do publicador único.** Confiança alta só com dois publicadores independentes ou justificativa escrita; dois relatórios da mesma empresa contam como um. A divulgação da própria parte afetada é fonte primária.

## 10. Glossário

- **Agente de IA:** Sistema em que um modelo de linguagem escolhe e executa ações (chamar ferramentas, rodar comandos, ler e escrever arquivos) para cumprir um objetivo, com pouca ou nenhuma intervenção humana a cada passo.
- **ARTEX:** Framework open-source de pentest multiagente guiado por LLM, publicado em julho de 2026 e usado em intrusões reais desde agosto. Um agente planejador escolhe o próximo passo e agentes executores rodam ferramentas comuns.
- **CISA KEV:** Catálogo de vulnerabilidades sabidamente exploradas da agência americana CISA. Estar no KEV é a evidência pública mais forte de exploração em campo.
- **Confiança (ICD 203):** Quanto o analista confia num julgamento: alta, moderada ou baixa. Alta exige dois publicadores diferentes ou uma justificativa escrita. É diferente do status de evidência e da nota da fonte.
- **Framework ofensivo agêntico:** Ferramenta em que agentes de IA planejam e executam etapas de uma intrusão com ferramentas comuns. Tier A: uso malicioso descrito em fonte primária.
- **Gateway LLM:** Proxy entre aplicações e provedores de modelo (LiteLLM é o exemplo central). Concentra chaves de todos os provedores e, por isso, é alvo preferido.
- **Harness:** A estrutura em volta do modelo: ferramentas, permissões, memória, sandbox, registro e limites. Quem decide o que o agente consegue tocar é o harness, não o modelo.
- **Injeção de prompt indireta:** A instrução hostil chega escondida num dado que o agente lê (página, e-mail, issue, evento de erro) e é executada com as permissões do usuário.
- **LLMjacking:** Uso não autorizado do acesso de uma empresa a modelos de IA, a partir de chaves ou tokens roubados, em geral para revender esse acesso.
- **MCP:** Model Context Protocol: padrão para ligar agentes a ferramentas e dados. Servidores MCP expõem ferramentas; clientes MCP (agentes, IDEs) as chamam.
- **Publicador único:** Registro cujas fontes vêm todas da mesma organização. Dois relatórios da mesma empresa contam como um publicador.
- **Skill de agente:** Pacote de instruções e scripts que um agente de IA carrega para ganhar uma habilidade. É distribuído por registros públicos, como um pacote de software, mas sem as mesmas defesas.
- **Status de evidência:** O que a fonte mostra: observado, demonstrado, relatado, alegado, avaliado ou contestado. Não é o mesmo que confiança.
- **Supply chain (cadeia de suprimentos):** Comprometer um componente de terceiros (pacote, imagem, plugin, extensão) para atingir quem o usa.
- **TLP:** Traffic Light Protocol: regra de compartilhamento. TLP:CLEAR permite distribuição pública.
- **Zero-day:** Vulnerabilidade explorada antes de existir correção pública.

## 11. Fontes e método

- Site: https://ridd1kulusc0d3r.github.io/LLmInjection/
- Relatório principal (web): https://ridd1kulusc0d3r.github.io/LLmInjection/relatorios/2026-11-20-vulnerabilidades-e-incidentes-ia.html
- Relatório principal (PDF): https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/reports/pdf/LLMI-RI-2026-11-20-ameacas-sistemas-ia.pdf
- Repositório: https://github.com/Ridd1kulusC0d3r/LLmInjection

Este briefing é gerado de `data/` e do relatório LLMI-RI-2026-11-20 v4.0 por `scripts/build_executive_brief.py`; o `make check` falha se o texto ou o PDF divergirem dos dados. Só usa o repositório: nenhum número, citação ou caso vem de fora dele. TLP:CLEAR, sem payload, sem indicador ativo e sem nome de pessoa física.

Evidência citada: KJ1, KJ2, KJ3, KJ6, KJ7, KJ8, KJ10, KJ13, CAMPAIGN-CLAWHAVOC-CLAWHUB-SKILLS, CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026, CAMPAIGN-STORM-0940-ARTEX-CONNECTWISE, CAMPAIGN-TEAMPCP-LITELLM, CAMPAIGN-ZENITY-SKILLS-SH-BAIT-SWITCH-2026-07, INCIDENT-FIREWORKS-AI-BREACH-2026, INCIDENT-HEXPM-RESEARCHER-AGENT-HITS-PRODUCTION-2026-11.
