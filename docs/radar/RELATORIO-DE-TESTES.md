# Relatório de testes do radar de fontes · 2026-12-21

Ambiente: contêiner Linux na nuvem, Python 3.13, só biblioteca padrão. A saída de rede desse contêiner só alcança
alguns hosts, então a checagem das fontes foi feita em duas partes.

## 1. Testes automáticos

| Conjunto | Resultado |
|---|---|
| `python -m unittest tests.test_source_radar` (22 testes novos) | 22 ok |
| `python -m unittest discover -s tests` (repositório inteiro) | 335 ok |
| `ruff check scripts tests integrations examples` | sem erros |
| `python scripts/validate_intel.py`, `build_news.py --check`, `audit_graph.py --strict` | ok |
| `python scripts/build_site.py --out _site` | ok: gera `radar.json`, `radar.xml` e `static/radar.html` |

Os testes cobrem: URL canônica (rastreadores, `www.`, barra final, versões do arXiv), datas RFC 822/ISO, limpeza de
HTML, recusa de entidades XML, RSS 1.0/2.0 e Atom, filtro de IA (a sigla "AI" sozinha não basta), junção da mesma
notícia em duas fontes com corroboração, piso de estrelas no GitHub, descoberta de fontes (incluindo links citados no
resumo), segunda rodada sem duplicar, janela de 45 dias, feed com falha sem derrubar os outros, Atom bem formado,
escape de HTML na página e consistência de `data/radar-feeds.json`.

## 2. Coleta ao vivo a partir do contêiner

| Feed | Resultado |
|---|---|
| RADAR-MS-SECURITY (Microsoft Security Blog) | ok: feed lido, pistas mantidas pelo filtro de IA |
| RADAR-GITHUB-NEW-REPOS (6 tópicos) | ok: repositórios novos com 5+ estrelas |
| Total da rodada | 2 feeds ok, 0 falhas, 53 pistas, 48 fontes não registradas |

Nota mais alta da rodada: o post da Microsoft sobre ataques habilitados por IA como o ARTEX (85 pontos).

## 3. Verificação das demais fontes (fora do contêiner, em 2026-12-20/21)

Cada endereço foi aberto por um leitor externo para confirmar que existe, responde e tem o formato esperado.

| Situação | Fontes |
|---|---|
| Respondendo, com itens de dezembro de 2026 | Embrace The Red, Simon Willison (prompt-injection), Google GTIG, OpenAI News, Unit 42, Talos, Check Point Research, Securelist, Trail of Bits, The Hacker News, BleepingComputer, SecurityWeek, Dark Reading, Schneier, AI Incident Database, PortSwigger Research, Hugging Face, Snyk, Wiz, NVD API, OpenAlex API, Hacker News (Algolia) |
| Respondendo, publicação menos frequente | OWASP GenAI (out/2026), ESET (nov/2026), NCSC UK (nov/2026), Google Online Security Blog |
| Válido, mas vazio no dia | arXiv cs.CR (domingo: o arXiv não publica) |
| Não checado daqui | arXiv API (o leitor externo respeita o robots.txt do arXiv; a API é pública e documentada). Confirmar na primeira execução do Actions |
| Desligadas, com motivo no arquivo | CISA avisos (não respondeu), MSRC (feed antigo redireciona para HTML), HiddenLayer, Lakera, 0DIN (feed não encontrado), JFrog (robots.txt bloqueia), Promptfoo (parado desde mar/2026), infosec.exchange #promptinjection (vazio para anônimos) |

## O que falta confirmar

A primeira execução do workflow no GitHub Actions, que tem internet aberta, vai ler as 30 fontes de uma vez. O resumo
da execução mostra a saúde de cada feed; qualquer falha fica registrada em `data/radar.json` e no relatório.
