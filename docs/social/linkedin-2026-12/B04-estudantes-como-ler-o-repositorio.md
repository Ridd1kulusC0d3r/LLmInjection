# B04 · LinkedIn: como ler um repositório aberto de CTI sem se perder

- **Público:** estudantes e pessoas em transição de carreira para CTI e segurança de IA
- **Data e hora sugeridas:** 2026-12-24 (quinta-feira), 10h00 (America/Sao_Paulo). Véspera de Natal: alcance menor no público corporativo, por isso esta data ficou com o post de estudantes, que é um exercício para fazer com calma.
- **Tema:** um exercício de 20 minutos para aprender a separar fato, evidência e confiança num registro de inteligência
- **TLP:** TLP:CLEAR
- **Registros usados:** `ACTOR-GTG-1002`, `ACTOR-TEAMPCP`, `data/stats.json`, `data/actors.json`, `data/sources.json`
- **Seções usadas:** relatório principal, seções 1 ("A base em números") e 2 ("O que aconteceu e quanto confiamos são perguntas diferentes", "A regra do publicador único", "Notas das fontes: Admiralty em duas dimensões"); `docs/TRADECRAFT.md`, seções 1 e 2; `docs/pt-BR/MODELO-ANALITICO-CTI.md`

## Texto do post

Quer entrar em inteligência de ameaças? Comece aprendendo a ler um registro, não a colecionar notícias.
Um exercício de 20 minutos com dados abertos.

O LLMInjection é um repositório aberto sobre ameaças a sistemas de IA. Cada ator, campanha e incidente tem dois campos que respondem perguntas diferentes:

Status de evidência: o que sustenta o fato. "Observado" quer dizer que uma fonte viu em primeira mão; "demonstrado", que foi em laboratório ou pesquisa; "relatado", que só a imprensa repassou; "avaliado", que é inferência.

Confiança, na escala do ICD 203 (alta, moderada, baixa): a qualidade da base do julgamento, não a probabilidade.

O exercício:

1. Abra o registro do ator GTG-1002. São dois textos, os dois da mesma empresa. Resultado: observado, confiança moderada.
2. Compare com o TeamPCP. Duas empresas diferentes viram a mesma coisa. Resultado: observado, confiança alta.
3. Pergunte por quê. A regra do repositório: confiança alta só com dois publicadores diferentes, ou com uma justificativa escrita. Dois relatórios da mesma empresa contam como um.

Depois olhe a fonte, não só o registro. Cada uma tem duas notas: quem publica (A a F) e quanto a informação é confirmada (1 a 6). Das 717 fontes da base, só 298 têm confiabilidade A.

Por que isso importa para a carreira: em entrevista de CTI, explicar por que um fato observado pode ter confiança só moderada vale mais do que listar ferramentas.

Ação: faça o exercício com mais três registros que você escolher e escreva, para cada um, uma frase com o status, a confiança e o motivo. É um bom primeiro item de portfólio.

Comece pelo registro do GTG-1002:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=entity&entity=ACTOR-GTG-1002

#CTI #CarreiraEmSegurança #ThreatIntelligence #SegurançaDaInformação

## Imagem sugerida

- **Arquivo:** `assets/explorer-tour.gif` (tour do Explorer, já no repositório). Para imagem estática, usar o primeiro quadro ou uma captura da página `#tab=entity&entity=ACTOR-GTG-1002`.
- **Texto alternativo:** "Animação do Explorer do LLMInjection mostrando a navegação entre abas, a busca de registros e a página de um registro com status de evidência, confiança e fontes."

## Fontes e verificação

| Afirmação no post | Onde está no repositório |
| --- | --- |
| Definições de observado, demonstrado, relatado e avaliado | `docs/TRADECRAFT.md`, seção 1 (tabela `evidence_status`); relatório, seção 2 |
| Confiança ICD 203 mede a base, não a probabilidade | relatório, seção 1, texto antes da tabela de julgamentos; `docs/TRADECRAFT.md`, seção 2 |
| GTG-1002: dois textos da mesma empresa, observado, moderada | `ACTOR-GTG-1002` em `data/actors.json` (`evidence_status: observed`, `confidence: moderate`, duas fontes do mesmo publicador); relatório, seção 2, tabela da regra do publicador único |
| TeamPCP: duas empresas diferentes, observado, alta | `ACTOR-TEAMPCP` em `data/actors.json` (`observed`, `high`, fontes de Endor Labs e Wiz); relatório, seção 2 |
| Regra: alta só com dois publicadores ou justificativa escrita; mesmo fornecedor conta como um | relatório, seção 2, "A regra do publicador único"; `docs/TRADECRAFT.md`, seção 2 |
| Duas notas por fonte, A a F e 1 a 6 | relatório, seção 2, "Notas das fontes: Admiralty em duas dimensões" |
| 717 fontes, 298 com confiabilidade A | relatório, seção 1, "A base em números" (gerado de `data/stats.json`) |
| Frase sobre entrevistas e portfólio | opinião do analista, sem número; não atribuída a fonte |

Nota de redação: nenhum número sobre mercado de trabalho foi usado, porque o repositório não tem esse dado.
