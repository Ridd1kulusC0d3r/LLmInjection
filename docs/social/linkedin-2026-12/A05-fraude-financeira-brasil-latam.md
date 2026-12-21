# A05 · LinkedIn: IA e fraude financeira no Brasil, o que as fontes mostram

- **Público:** prevenção a fraude e segurança no setor financeiro, Brasil e América Latina
- **Data e hora sugeridas:** 2027-01-05 (terça-feira), 08h30 (America/Sao_Paulo)
- **Tema:** o risco regional mais demonstrado é fraude contra meios de pagamento acelerada por IA; separar o que foi visto do que é avaliado
- **TLP:** TLP:CLEAR
- **Registros usados:** `CAMPAIGN-BREEZE-COMET-PAYMENTS`, `CAMPAIGN-BR-ERP-ECNPJ-PIX-AGENTIC`, `CAMPAIGN-SHADOW-AETHER-064`, `INCIDENT-BR-OPERACAO-MIL-FACES-2026-04`, `CAMPAIGN-CRAFTY-FALCON-BFSI-INDIA`, `HUNT-004`, `IW-020`, `IW-021`, `IW-035`
- **Seções usadas:** relatório principal, seções 1 (KJ9, KJ16, resumo gerencial "E o Brasil?"), 3 (Brasil: SHADOW-AETHER-064 e fraude com IA) e 23 (Brasil e América Latina); `docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md`, seção 1

## Texto do post

O risco de IA mais demonstrado no Brasil não é ataque a chatbot. É fraude contra Pix, boleto e CNAB, com scripts e iscas acelerados por IA.
E vale separar o que as fontes viram do que elas avaliam.

O que as fontes mostram:
- BREEZE COMET (GTIG e Mandiant): intrusões em serviços financeiros, varejo e comércio eletrônico que movimentam Pix, STR e boleto. Há evidência de LLM acelerando scripts sob medida, sem integração de LLM em execução.
- Fornecedores de ERP (SpyCloud): um operador com framework agêntico invadiu seis fornecedores, levou certificados e-CNPJ dos clientes e, com um deles, obteve um token da API Pix de uma cooperativa e leu 2.170 pagamentos recebidos, cerca de R$ 9,23 milhões consultados. Consultados, não roubados.
- Operação Mil Faces: biometria facial gerada por IA para passar em checagens de operadora e depois fazer troca de chip.

O que é avaliação: a Trend Micro avalia que um agente executou a intrusão SHADOW-AETHER-064 contra organizações financeiras brasileiras, pelo texto de raciocínio nos scripts, sem identificar o serviço de LLM. Por isso nosso julgamento de que operadores lusófonos já usam agentes contra o setor é provável, com confiança baixa.

E o que não está demonstrado: o desenho da CRAFTY FALCON na Índia (API de pagamento chamada a partir da infraestrutura allowlistada da vítima) contra Pix e Open Finance. Avaliamos como provável, com confiança baixa. Impacto regional não demonstrado nas fontes consultadas.

Ação: monte o modelo de ameaça das suas credenciais de API Pix e Open Finance. Quem consegue obter um token, inclusive a partir de um certificado e-CNPJ? Depois, alerte para chamadas à API de pagamento fora do fluxo da aplicação e para leituras em massa de pagamentos recebidos (pacote HUNT-004).

Panorama Brasil e América Latina, com cada caso e sua fonte:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=latam

#Pix #PrevençãoAFraude #CiberSegurança #SetorFinanceiro

## Imagem sugerida

- **Arquivo:** captura de tela da página https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=latam (Panorama Brasil e América Latina), recortada em 1200×627.
- **Texto alternativo:** "Página Panorama Brasil e América Latina do LLMInjection, com a tabela de campanhas e incidentes da região e a fonte de cada um."
- Não usar `assets/tcem/crafty-falcon.svg`: o SVG ainda mostra a escala antiga de confiança ("confirmada"), que o relatório deixou de usar.

## Fontes e verificação

| Afirmação no post | Onde está no repositório |
| --- | --- |
| Risco regional mais demonstrado: fraude contra Pix, boleto e CNAB com scripts e iscas acelerados por IA | Relatório principal, seção 23, "Leitura para o defensor brasileiro" |
| BREEZE COMET: Pix, STR e boleto; LLM acelerando scripts; sem integração de LLM em execução | `CAMPAIGN-BREEZE-COMET-PAYMENTS` (observado, alta; summary: "no runtime LLM integration"); relatório, seção 23 |
| ERP: operador com framework agêntico; seis fornecedores, e-CNPJ, token Pix, 2.170 pagamentos, cerca de R$ 9,23 milhões consultados, não roubados | `CAMPAIGN-BR-ERP-ECNPJ-PIX-AGENTIC` (avaliado, moderada, fonte única `SRC-SPYCLOUD-ARTEX-OPERATORS-2026-12`); relatório, seção 23; `data/case-lanes.json` (faixa Brasil, `runtime_ai_confirmed: true`, papel `runtime-planning`) |
| Mil Faces: biometria facial gerada por IA, checagens de operadora, troca de chip | `INCIDENT-BR-OPERACAO-MIL-FACES-2026-04`; relatório, seções 3 e 23 |
| SHADOW-AETHER-064: agente avaliado pelo texto de raciocínio, sem serviço de LLM identificado | `CAMPAIGN-SHADOW-AETHER-064` (avaliado, moderada); relatório, seções 3 e 23; `IW-020` (não observado) |
| KJ9: provável, confiança baixa | Relatório principal, seção 1, KJ9 |
| KJ16 (CRAFTY FALCON contra Pix e Open Finance): provável, baixa; nenhum caso brasileiro desse desenho em fonte primária | Relatório principal, seção 1, KJ16; `CAMPAIGN-CRAFTY-FALCON-BFSI-INDIA`; `IW-035` (não observado: "O caso SpyCloud tem token Pix obtido com e-CNPJ, mas não descreve chamada a partir de infraestrutura allowlistada") |
| Ação: modelo de ameaça de credenciais de API Pix; chamadas fora do fluxo (HUNT-004) | `data/hunts.json`, `HUNT-004` ("Chamada de API de pagamento fora do fluxo da aplicação"); `IW-035` (onde observar: log da API do PSP, HUNT-004); o elo e-CNPJ vem de `CAMPAIGN-BR-ERP-ECNPJ-PIX-AGENTIC` |
| Link: Panorama Brasil e América Latina | `site/index.html` (`<section id="latam">`), `TAB_GROUPS` em `site/app.js`; `docs/pt-BR/PANORAMA-BRASIL-LATAM.md` |

Fora do post de propósito: o caso BRA-01 (fonte única, confiança baixa, e uma das análises citadas no relatório é post de rede social) e nomes de pessoas investigadas ou vítimas.
