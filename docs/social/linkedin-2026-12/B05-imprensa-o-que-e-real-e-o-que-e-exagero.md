# B05 · LinkedIn: IA no crime, o que as fontes mostram e o que é exagero

- **Público:** jornalistas e público em geral
- **Data e hora sugeridas:** 2027-01-08 (sexta-feira), 09h00 (America/Sao_Paulo). Sexta fica fora da janela preferida de terça a quinta; serve aqui porque o público é amplo e as datas de terça a quinta da primeira semana de janeiro são do lote A.
- **Tema:** como separar fato de manchete em notícias sobre IA e crime; como funciona a confiança num relatório de inteligência
- **TLP:** TLP:CLEAR
- **Registros usados:** `CAMPAIGN-ZENITY-SKILLS-SH-BAIT-SWITCH-2026-07`, `CAMPAIGN-SHADOW-AETHER-064`, `data/stats.json`, `data/case-lanes.json`
- **Seções usadas:** relatório principal, seções 1 (BLUF, KJ4, KJ9, "Resumo gerencial", perguntas "E o Brasil?" e "O que este relatório não afirma?"), 2 ("A regra do publicador único", escala ICD 203) e 3 (tabela de faixas, "As medições não se somam", skills.sh)

## Texto do post

"A IA já ataca sozinha." É a manchete do ano.
O que as fontes de 2026 sustentam é mais estreito, e mais útil para quem lê.

Algumas regras que seguimos no relatório anual do LLMInjection, um repositório aberto de inteligência sobre ameaças a sistemas de IA:

IA no nome não é IA no ataque. Dos 140 casos distintos da base, 56 têm um modelo ou agente acionado durante a operação, mostrado por uma fonte citada. O resto envolve IA no desenvolvimento, inferência por estilo ou só alegação de vendedor.

O ganho é velocidade, não mágica. Avaliamos como muito provável, com confiança alta, que frameworks agênticos dão ao atacante velocidade e escala sobre falhas e credenciais conhecidas, não técnica nova.

Contador não é vítima. Uma família de skills maliciosas mostrava mais de 1,7 milhão de instalações. É o número do contador do site, não de pessoas afetadas.

Medições diferentes não se somam. Dois estudos sobre skills maliciosas acharam 6.637 em 35.878 e 157 em 98.380. Cada um vale para a sua amostra e o seu método.

Uma fonte é uma fonte. 89% dos atores, campanhas e incidentes da base dependem de um único publicador. Por isso a maioria dos julgamentos fica em confiança moderada. Probabilidade e confiança são coisas separadas: "provável" quer dizer 55% a 80%; a confiança diz quão boa é a base.

E o Brasil? Três casos com alvo no país têm IA em execução mostrada por fonte citada, todos em confiança moderada, entre eles o de um operador que usou framework agêntico contra fornecedores de ERP, e-CNPJ e Pix. Numa intrusão contra o setor financeiro, o uso de agente é só avaliação da fonte.

Ação antes de publicar um número sobre IA e crime: pergunte quem viu em primeira mão, quantos publicadores independentes confirmam e se a IA estava no ataque ou só no nome do caso.

Como medimos evidência e confiança:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=method

#Jornalismo #InteligênciaArtificial #Desinformação #SegurançaDigital

## Imagem sugerida

- **Arquivo:** captura de tela da página "Método e confiança" do site (rota `#tab=method`), na escala de probabilidade do ICD 203. Exportar em 1200×627.
- **Texto alternativo:** "Página de método do LLMInjection com os sete termos de probabilidade do ICD 203 e suas faixas, de quase sem chance a quase certo, e a explicação de que confiança mede a qualidade da base."

## Fontes e verificação

| Afirmação no post | Onde está no repositório |
| --- | --- |
| 140 casos distintos, 56 com IA em execução mostrada por fonte citada | relatório, seção 1, "O que mudou desde a v3.1" (gerado de `data/case-lanes.json`); definição de `runtime_ai_confirmed` na seção 3, nota da tabela de faixas |
| Ganho é velocidade e escala, não capacidade nova; muito provável, confiança alta | relatório, seção 1, KJ4; seção 13, ACH-02 |
| Mais de 1,7 milhão de instalações são valores do contador, não vítimas | `CAMPAIGN-ZENITY-SKILLS-SH-BAIT-SWITCH-2026-07` (`summary`); relatório, seção 3 |
| 6.637 de 35.878 (VirusTotal) e 157 de 98.380 (USENIX Security 2026); não se somam | relatório, seção 3, "As medições não se somam" |
| 89% dependem de um único publicador; maioria em confiança moderada | relatório, seções 1 e 2 (gerado de `data/stats.json`: 341 de 385 registros de atores, campanhas e incidentes) |
| "Provável" = 55% a 80%; confiança mede a base | relatório, seção 1, texto antes da tabela de julgamentos-chave |
| Brasil: três casos com IA em execução mostrada por fonte, confiança moderada; intrusão no setor financeiro só avaliada | `data/case-lanes.json`, faixa `brazil`, `runtime_ai_confirmed: true`: `CAMPAIGN-BR-ERP-ECNPJ-PIX-AGENTIC`, `INCIDENT-ATOS-ARTEX-LATAM-2026-12`, `CAMPAIGN-CROWDSTRIKE-TA2-CHINESE-SPEAKING-HARNESS`; relatório, seção 23; `CAMPAIGN-SHADOW-AETHER-064` (`assessed`, `moderate`) |
| Ação: três perguntas antes de publicar | síntese do analista a partir das seções 2 e 3 |

Nota de redação: o post não cita nenhuma reportagem nem jornalista, e o caso brasileiro aparece sem nome de vítima.
