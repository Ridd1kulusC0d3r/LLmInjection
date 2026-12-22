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

## Rodada 2 · 2026-12-22: 16 fontes novas, 5 desligadas

| Situação | Fontes |
|---|---|
| Ligadas, feed verificado por leitor externo | Sysdig, SentinelLABS, Datadog Security Labs, VulnCheck (Atom), OX Security, Censys, GreyNoise, NCSC UK blog, NCSC UK notícias, NIST notícias (CAISI sai aqui), MITRE CTID, Epoch AI (newsletter), CSA Labs (só índice, nota pela metade) |
| Ligadas, API verificada | PL 2.338/2023 na API de dados abertos da Câmara (proposição 2487262) |
| Ligadas, lidas do arquivo local | CISA KEV e GitHub Advisory Database, a partir dos candidatos que o `intel_intake.py` já coleta (sem segundo download) |
| Desligadas, com motivo no arquivo | Trend Micro (sem RSS), UK AISI (sem feed), Barracuda (robots.txt bloqueia), ANPD (sem RSS, lista montada por script), Anthropic (sem RSS; raspar a página seria frágil) |

Do contêiner: as duas fontes locais rodaram (11 pistas: 2 da KEV, incluindo LiteLLM e F5 AI Guardrails, e 9 avisos do GitHub em MCP, vLLM e LiteLLM); a entrada da KEV sobre Veeam, rejeitada na revisão da intake, ficou de fora. As fontes de rede bloqueadas aqui rodam no Actions.
Testes: 26 do radar (4 novos: fila da intake, junção KEV com NVD, tramitação na Câmara, peso da CSA Labs) e 568 no repositório, todos ok; todos os `--check` do `make check` passam.
