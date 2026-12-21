# A06 · LinkedIn: publicador único, Admiralty, I&W e checagem de premissas

- **Público:** analistas de CTI
- **Data e hora sugeridas:** 2027-01-06 (quarta-feira), 09h00 (America/Sao_Paulo)
- **Tema:** o método por trás dos julgamentos: ICD 203, Admiralty em duas dimensões, regra do publicador único, indicadores e alertas e checagem de premissas-chave
- **TLP:** TLP:CLEAR
- **Registros usados:** `data/stats.json`, `data/indicators-warnings.json` (`IW-001` a `IW-044`, em especial `IW-020`), `data/key-assumptions.json` (`KA-001` a `KA-032`, em especial `KA-017`), `CAMPAIGN-SHADOW-AETHER-064`, `SRC-TREND-SHADOW-AETHER`
- **Seções usadas:** relatório principal, seções 1 (escala ICD 203, KJ9) e 2 (status de evidência, publicador único, Admiralty); `docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md`, seções 1 e 2; `docs/TRADECRAFT.md`; `docs/INTELLIGENCE-CHANGELOG.md` (entrada de 2026-12-21, registros analíticos)

## Texto do post

Revisamos todos os julgamentos do relatório anual do LLMInjection com uma regra simples: dois relatórios da mesma empresa contam como um publicador.
Resultado: 89% dos atores, campanhas e incidentes dependem de uma fonte só.

O que mudou no método:
- O que aconteceu e quanto confiamos viraram campos separados. Status de evidência (observado, demonstrado, relatado, alegado, avaliado, contestado) e confiança ICD 203 (alta, moderada, baixa). A probabilidade usa os sete termos do ICD 203, cada um com faixa numérica.
- Confiança alta só com dois publicadores independentes, ou com justificativa escrita. A divulgação da própria vítima é exceção.
- Admiralty em duas dimensões, por regra. Antes, 79% das fontes eram "A". Agora 42% têm confiabilidade A, e um relatório de pesquisa de fornecedor vira B2.

Dois registros novos testam os 16 julgamentos-chave:
- Indicadores e alertas: 44 sinais, ao menos um que aumenta e um que diminui cada julgamento. 15 observados, 4 parciais, 25 não observados.
- Checagem de premissas-chave: 32 premissas. 4 sólidas, 16 com ressalvas, 12 frágeis. 11 dos 16 julgamentos dependem de ao menos uma premissa frágil.

Exemplo: o julgamento de que operadores lusófonos já usam agentes contra o setor financeiro brasileiro é provável, com confiança baixa. Ele se apoia na leitura da Trend Micro sobre texto de raciocínio em scripts (KA-017, frágil). Se ela cair, o julgamento vai para chance equilibrada ou menos. O sinal que o fortaleceria é uma fonte primária com o serviço de LLM identificado (IW-020), ainda não observado.

Ação: pegue os três julgamentos que o seu time mais cita. Para cada um, escreva um sinal que aumenta, um que diminui e a premissa que, se falhar, muda a probabilidade. Publique com data de revisão.

Premissas, solidez e testes:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=assumptions

#ThreatIntelligence #CTI #AnáliseDeInteligência #CiberSegurança

## Imagem sugerida

- **Arquivo:** captura de tela da página https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=assumptions (checagem de premissas-chave), mostrando a coluna de solidez, recortada em 1200×627.
- **Texto alternativo:** "Página de checagem de premissas-chave do LLMInjection: tabela com julgamento, premissa, base, solidez (sólida, com ressalvas ou frágil), o que acontece se falhar e o teste que a quebraria."

## Fontes e verificação

| Afirmação no post | Onde está no repositório |
| --- | --- |
| Dois relatórios da mesma empresa contam como um publicador | Relatório principal, seção 2, "A regra do publicador único"; `docs/TRADECRAFT.md` |
| 89% dos atores, campanhas e incidentes com um só publicador | Relatório principal, seções 1 e 2 (gerado de `data/stats.json`) |
| Status de evidência e confiança separados; os seis status | Relatório principal, seção 2, "O que aconteceu e quanto confiamos são perguntas diferentes" |
| Sete termos do ICD 203 com faixa numérica | Relatório principal, seção 1, "Julgamentos-chave" (escala) e seção 2, "Camada analítica" |
| Alta só com dois publicadores ou `confidence_basis`; exceção da divulgação da própria parte afetada | Relatório principal, seção 2 |
| 79% eram "A"; agora 42% com confiabilidade A; GTIG vira B2 | Relatório principal, seção 2, "Notas das fontes: Admiralty em duas dimensões"; `data/stats.json` (717 fontes; `sources.grade.A` 565; `sources.reliability.A` 298) |
| 44 sinais; 15 observados, 4 parciais, 25 não observados | `docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md`, seção 1; `data/indicators-warnings.json`; `docs/INTELLIGENCE-CHANGELOG.md`, entrada 2026-12-21 |
| 32 premissas; 4 sólidas, 16 com ressalvas, 12 frágeis | `docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md`, seção 2; `data/key-assumptions.json` |
| 11 dos 16 julgamentos dependem de premissa frágil | Mesmo documento, seção 2, linha final (KJ3, KJ4, KJ5, KJ7, KJ8, KJ9, KJ11, KJ13, KJ14, KJ15, KJ16) |
| KJ9 provável, baixa; KA-017 frágil; queda para chance equilibrada ou menos | Relatório principal, seção 1, KJ9; `data/key-assumptions.json`, `KA-017`; `CAMPAIGN-SHADOW-AETHER-064`, `SRC-TREND-SHADOW-AETHER` |
| IW-020 não observado | `data/indicators-warnings.json`, `IW-020` |
| Link: página de premissas | `site/index.html` (`<section id="assumptions">`), grupo "reports" em `TAB_GROUPS` de `site/app.js` |

Nota de escala: os registros de I&W e de premissas usam confiança "alta, média, baixa"; o post só cita confiança dos julgamentos do relatório, que usam "alta, moderada, baixa".
