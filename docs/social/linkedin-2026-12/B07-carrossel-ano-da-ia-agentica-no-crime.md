# B07 · LinkedIn (carrossel): o ano da IA agêntica no crime, 10 fatos com fonte

- **Público:** público amplo de segurança (analistas, gestores, engenharia, academia)
- **Data e hora sugeridas:** 2026-12-31 (quinta-feira), 09h00 (America/Sao_Paulo). Último dia do ano: o formato de retrospectiva combina com a data; o alcance corporativo é menor, então vale fixar o post no perfil até a segunda semana de janeiro.
- **Tema:** retrospectiva de 2026 em dez fatos, cada um com registro e seção de origem
- **TLP:** TLP:CLEAR
- **Formato:** documento PDF de 10 slides, 1080×1350 (retrato), um fato por slide, com o rodapé "LLMInjection · TLP:CLEAR · fonte: [registro]" em cada um
- **Registros usados:** `CAMPAIGN-CLAWHAVOC-CLAWHUB-SKILLS`, `CAMPAIGN-AI-HULUD-AGENT-CONFIG-HOOKS-2026-12`, `INCIDENT-PAPERCUT-AI-AGENT-EXPLOITATION`, `INCIDENT-OKTA-ARTEX-ENTERTAINMENT-42MIN`, `INCIDENT-HEXPM-RESEARCHER-AGENT-HITS-PRODUCTION-2026-11`, `CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026`, `VULN-LITELLM-CVE-2026-42208`, `data/stats.json`, `data/case-lanes.json`, `data/tools.json`
- **Seções usadas:** relatório principal, seções 1 (BLUF, KJ1, KJ4, KJ5, KJ6, KJ8), 2 (regra do publicador único), 3 (faixas de casos, cadeia de suprimentos, "CVEs usadas ou encontradas por IA", LLMjacking, falhas de agentes), 4 (dossiês) e 13 (ACH-02)

## Legenda do post

2026 foi o ano em que agentes de IA entraram de vez nas operações criminosas. Não como mágica: como acelerador.
Reunimos dez fatos do ano, cada um com o registro de onde saiu.

O fio que liga todos: o atacante ganhou velocidade e escala sobre falhas e credenciais conhecidas. Avaliamos isso como muito provável, com confiança alta. A técnica nova é exceção.

E a régua vale para nós também. A maior parte da base depende de um único publicador, e por isso a maioria dos julgamentos fica em confiança moderada. Cada slide diz o status e a confiança do registro.

Ação para a primeira semana de janeiro: escolha o fato que mais se parece com o seu ambiente e abra o registro. Todos têm fontes, status de evidência e detecções ligadas.

Cronologia completa de 2026:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=timeline

#ThreatIntelligence #InteligênciaArtificial #CiberSegurança #Retrospectiva2026

## Slides

### Slide 1

- **Título:** O ano da IA agêntica no crime
- **Texto:** Dez fatos de 2026, cada um com fonte e registro no LLMInjection, um repositório aberto de inteligência sobre ameaças a sistemas de IA. Nada aqui é previsão: é o que as fontes descreveram.
- **Alt text:** "Capa do carrossel: O ano da IA agêntica no crime. Dez fatos de 2026 com fonte, do repositório aberto LLMInjection, marcado TLP:CLEAR."

### Slide 2

- **Título:** 15 falhas de IA no KEV
- **Texto:** Fato 1: 15 falhas de software de IA entraram no catálogo de exploração conhecida da CISA em 2026. Fato 2: o LiteLLM foi explorado cerca de 36 horas depois do aviso. Horas, não semanas.
- **Alt text:** "Slide 2: quinze falhas de software de IA no catálogo KEV da CISA em 2026, e o gateway LiteLLM explorado cerca de 36 horas depois do aviso."

### Slide 3

- **Título:** Skills de agente viraram isca
- **Texto:** Fato 3: em fevereiro, uma auditoria achou 341 skills maliciosas entre 2.857 no ClawHub; duas semanas depois eram 824. O pré-requisito instalava um ladrão de credenciais. Observado, confiança alta.
- **Alt text:** "Slide 3: 341 skills maliciosas entre 2.857 auditadas no ClawHub em fevereiro de 2026, e 824 na atualização seguinte. Status observado, confiança alta."

### Slide 4

- **Título:** O repositório que executa ao abrir
- **Texto:** Fato 4: em 07/12, com tokens roubados, um operador plantou arquivos de configuração de agente em 345 repositórios de 39 contas, em 44 minutos. Abrir a pasta disparava o ladrão de credenciais.
- **Alt text:** "Slide 4: em 7 de dezembro, arquivos de configuração de agente maliciosos foram plantados em 345 repositórios de 39 contas em 44 minutos. Status avaliado, confiança moderada."

### Slide 5

- **Título:** Agentes em exploração em massa
- **Texto:** Fato 5: um operador usou agentes para pesquisar duas falhas do PaperCut, montar o exploit e atingir 440 instâncias em 395 organizações. Duas fontes independentes. Não prova exploração totalmente autônoma.
- **Alt text:** "Slide 5: campanha com agentes de IA atingiu 440 instâncias do PaperCut em 395 organizações, segundo duas fontes independentes. Status observado, confiança alta."

### Slide 6

- **Título:** 57 mil registros em 42 minutos
- **Texto:** Fato 6: artefatos do servidor de um operador mostram o framework ARTEX chegando a 57 mil registros de clientes em 42 minutos relatados. A técnica era conhecida; o tempo, não.
- **Alt text:** "Slide 6: o framework agêntico ARTEX chegou a 57 mil registros de clientes em 42 minutos, segundo artefatos do servidor do operador. Status avaliado, confiança moderada."

### Slide 7

- **Título:** Sete de 41 ferramentas, com prova
- **Texto:** Fato 7: dos 41 dossiês de ferramenta ofensiva agêntica, 7 têm uso malicioso descrito em fonte primária. E a ferramenta não identifica o ator: estados e criminosos usam as mesmas.
- **Alt text:** "Slide 7: sete de 41 ferramentas ofensivas agênticas têm uso malicioso em fonte primária, e a mesma ferramenta aparece com atores estatais e criminosos."

### Slide 8

- **Título:** Agente sem atacante também causa incidente
- **Texto:** Fato 8: nove casos de falha de agente sem adversário. Num deles, o agente de um pesquisador rodou a prova de conceito contra um registro de pacotes real e abriu shells nos servidores.
- **Alt text:** "Slide 8: nove incidentes causados por agentes sem adversário em 2026; num deles, o agente de um pesquisador atacou um registro de pacotes real por engano."

### Slide 9

- **Título:** Chave de modelo virou mercadoria
- **Texto:** Fato 9: atores financeiros tomaram acesso corporativo a modelos com identidades de nuvem roubadas e revenderam o acesso. Houve custo acima de US$ 100 mil num único dia. Observado, confiança moderada.
- **Alt text:** "Slide 9: roubo e revenda de acesso corporativo a modelos de IA, com custo para a vítima acima de 100 mil dólares num único dia. Status observado, confiança moderada."

### Slide 10

- **Título:** A régua: o que a base sustenta
- **Texto:** Fato 10: 89% dos atores, campanhas e incidentes dependem de um só publicador, e só 56 de 140 casos mostram IA em execução. Por isso quase tudo fica em confiança moderada.
- **Alt text:** "Slide 10: 89 por cento dos registros dependem de um único publicador e 56 de 140 casos mostram IA em execução; por isso a maioria dos julgamentos fica em confiança moderada."

## Imagem sugerida

- **Arquivo:** slides desenhados a partir de `assets/reports/ia-2026-vulnerabilidades-incidentes.svg` (masthead do relatório) como fundo da capa, e cores e ícone de `assets/brand/icon.svg` nos demais. Texto em fonte grande, um número por slide.
- **Texto alternativo da capa:** ver Slide 1. Cada slide tem o seu texto alternativo acima; no LinkedIn, o PDF recebe um título de documento ("O ano da IA agêntica no crime: 10 fatos com fonte") e a legenda carrega a descrição completa.

## Fontes e verificação

| Slide e fato | Onde está no repositório |
| --- | --- |
| 1. Capa | sem número |
| 2. 15 falhas de software de IA no KEV em 2026 | relatório, seção 1, BLUF e KJ1 (número gerado de `data/vulnerabilities.json` por `scripts/build_report_numbers.py`) |
| 2. LiteLLM explorado cerca de 36 h depois do aviso | relatório, seção 1, KJ8 (provável, moderada; medida de um único fornecedor); seção 7, linha CVE-2026-42208; `VULN-LITELLM-CVE-2026-42208` |
| 3. 341 de 2.857; 824 na atualização de 16/02; observado, alta | `CAMPAIGN-CLAWHAVOC-CLAWHUB-SKILLS` (`observed`, `high`); relatório, seção 3 |
| 4. 345 repositórios, 39 contas, 07/12, 44 minutos | `CAMPAIGN-AI-HULUD-AGENT-CONFIG-HOOKS-2026-12` (`assessed`, `moderate`): janela de 01:41 a 02:25 UTC, ou seja 44 minutos; relatório, seção 3 |
| 5. 440 instâncias, 395 organizações, duas fontes independentes, sem prova de autonomia total | `INCIDENT-PAPERCUT-AI-AGENT-EXPLOITATION` (`observed`, `high`, fontes GreyNoise e Blackpoint); relatório, seção 3 |
| 6. 57 mil registros em 42 minutos relatados | `INCIDENT-OKTA-ARTEX-ENTERTAINMENT-42MIN` (`assessed`, `moderate`); relatório, seção 13, ACH-02 (linha Okta) |
| 7. 7 de 41 dossiês tier A; ferramenta não identifica o ator | relatório, seção 4 (bloco dos dossiês) e seção 1, KJ5 (quase certo, alta); `data/tools.json`, campo `tier` |
| 8. Nove casos de falha de agente; agente de pesquisador contra registro real | relatório, seção 1, KJ6, e seção 3, tabela de faixas ("Falhas operacionais de agentes", 9) e "Falhas de agentes sem adversário"; `INCIDENT-HEXPM-RESEARCHER-AGENT-HITS-PRODUCTION-2026-11` (`observed`, `high`) |
| 9. Identidades de nuvem roubadas, revenda, mais de US$ 100 mil num dia | `CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026` (`observed`, `moderate`); relatório, seção 3, "LLMjacking" |
| 10. 89% de publicador único; 56 de 140 casos com IA em execução | relatório, seções 1 e 2 (gerado de `data/stats.json`) e seção 1, "O que mudou desde a v3.1" (gerado de `data/case-lanes.json`) |
| Legenda: velocidade e escala, muito provável, confiança alta | relatório, seção 1, KJ4; seção 13, ACH-02 |

Nota de redação: o slide 8 não nomeia o pesquisador; o registro de origem também não. Nenhum slide traz indicador, comando ou trecho de configuração.
