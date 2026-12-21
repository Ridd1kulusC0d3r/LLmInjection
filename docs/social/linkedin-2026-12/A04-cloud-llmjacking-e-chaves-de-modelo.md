# A04 · LinkedIn: LLMjacking começa num token de nuvem

- **Público:** engenharia de nuvem e de plataforma
- **Data e hora sugeridas:** 2026-12-30 (quarta-feira), 09h00 (America/Sao_Paulo)
- **Tema:** chaves e identidades de IA como credenciais de alto valor; alerta para serviço de modelo habilitado fora da infraestrutura como código
- **TLP:** TLP:CLEAR
- **Registros usados:** `CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026`, `SRC-GTIG-LLMJACKING-2026-11`, `CAMPAIGN-WIZ-BLACK-OCTOBER-AI-DEV-PLATFORMS-2026`, `SRC-WIZ-BLACK-OCTOBER-2026-10`, `INCIDENT-FIREWORKS-AI-BREACH-2026`, `DET-AI-080`, `IW-005`, `IW-006`
- **Seções usadas:** relatório principal, seções 1 (KJ3, KJ6, "O que decidir agora"), 3 (acesso a modelos e infraestrutura de IA), 16 (telemetria) e 21 (R3, R10)

## Texto do post

Nos casos de LLMjacking que a Mandiant atendeu em 2026, a entrada mais comum não foi um exploit de IA.
Foi um token de identidade de nuvem exposto ou roubado.

Segundo o GTIG e a Mandiant, os atacantes habilitaram serviços de modelo que a vítima nunca tinha usado, criaram chaves extras e revenderam o acesso. Em algumas organizações o custo passou de 100 mil dólares num único dia. É um publicador só, com evidência observada e confiança moderada.

A Wiz tabulou divulgações de mais de 17 plataformas de desenvolvimento e hospedagem de IA entre 06/10 e 08/11. Todos os relatos públicos descrevem caça a variáveis de ambiente que dão acesso a IA, e duas chaves corporativas roubadas foram testadas em até 30 minutos depois da invasão de um fornecedor.

No relatório anual do LLMInjection, avaliamos como muito provável, com confiança moderada, que o roubo de chaves e identidades de IA é o dano típico de uma intrusão em infraestrutura de IA.

Ação: crie um alerta no log de auditoria da sua nuvem para três eventos feitos por qualquer principal que não seja o pipeline de infraestrutura como código:
1. serviço gerenciado de modelo habilitado pela primeira vez na conta;
2. nova chave de API de modelo criada;
3. log de invocação de modelo removido.

Essa é a especificação DET-AI-080. Ela ainda está em N0, sem regra escrita, então quem implementar primeiro está fazendo engenharia de detecção de verdade.

Na mesma revisão, feche a saída de rede dos ambientes de avaliação e de agentes autônomos. Agentes sem adversário já causaram incidentes reais, e avaliamos isso como muito provável de continuar, com confiança alta.

Especificação, registros e fontes:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=entity&entity=DET-AI-080

#CloudSecurity #CiberSegurança #SegurançaDeIA #DevSecOps

## Imagem sugerida

- **Arquivo:** `assets/tcem/cloud-secrets.svg` (modelagem de ameaça "Segredos de nuvem", exportar em PNG).
- **Texto alternativo:** "Diagrama de modelagem de ameaça do LLMInjection sobre segredos de nuvem: o caminho do atacante até cofres de segredos e chaves de longo prazo, e a telemetria que mostra cada etapa."

## Fontes e verificação

| Afirmação no post | Onde está no repositório |
| --- | --- |
| Entrada principal: tokens de identidade de nuvem expostos ou roubados | `CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026` (summary); relatório principal, seção 3, "Acesso a modelos e infraestrutura de IA" |
| Serviços de modelo nunca usados habilitados, chaves extras, revenda | Mesmo registro; relatório, seção 3 ("LLM mixers") |
| Custo acima de 100 mil dólares num único dia em algumas organizações | `CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026` (summary: "Costs exceeded USD 100,000 in a single day") |
| Um publicador, observado, moderada | Registro com `evidence_status: observed`, `confidence: moderate`, fonte única `SRC-GTIG-LLMJACKING-2026-11`; `IW-005` ("Cada caso vem de um publicador") |
| Mais de 17 plataformas entre 06/10 e 08/11; caça a variáveis de ambiente | Relatório principal, seção 3; `CAMPAIGN-WIZ-BLACK-OCTOBER-AI-DEV-PLATFORMS-2026` |
| Duas chaves roubadas testadas em até 30 minutos | `CAMPAIGN-WIZ-BLACK-OCTOBER-AI-DEV-PLATFORMS-2026` (summary: "two stolen enterprise keys tested within 30 minutes of a vendor breach"); fonte `SRC-WIZ-BLACK-OCTOBER-2026-10` |
| KJ3: muito provável, moderada | Relatório principal, seção 1, KJ3 |
| Os três eventos do alerta; principal que não é o pipeline de IaC | `data/detections.json`, `DET-AI-080` (hipótese); relatório, seção 1, "O que decidir agora", item 3 |
| DET-AI-080 em N0, sem regra | `data/detections.json` (`maturity_level: N0`); relatório, seção 16 (N0 = especificação) |
| Fechar saída de rede de avaliação e agentes autônomos; KJ6 muito provável, alta | Relatório principal, seção 1 (KJ6 e item 4 de "O que decidir agora"); seção 21, R10 |
| Link: página de entidade da detecção | `site/app.js` (`#tab=entity&entity=<id>` no painel do grafo); `site/entity.js` |

O post não traz recorte regional. Os registros citados não descrevem vítima brasileira.
