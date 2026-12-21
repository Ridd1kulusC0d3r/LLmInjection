# B06 · LinkedIn: o panorama das ferramentas ofensivas agênticas, por peso

- **Público:** red team e segurança ofensiva
- **Data e hora sugeridas:** 2027-01-19 (terça-feira), 08h30 (America/Sao_Paulo)
- **Tema:** quais frameworks agênticos pesam de fato, o que isso diz (e não diz) sobre o atacante, e os guardrails para quem os usa em engajamento autorizado
- **TLP:** TLP:CLEAR
- **Registros usados:** `TOOL-ARTEX`, `TOOL-CYBERSTRIKEAI`, `TOOL-CAIRN`, `TOOL-ARTEX-ARSENAL-KIT`, `INCIDENT-WORKOS-ARTEX-SANDBOX-ESCAPE`, `VULN-ARTEX-GHSA-9FQX-7XV3-GJ58`, `DET-AI-048`
- **Seções usadas:** relatório principal, seções 1 (KJ4, KJ5, KJ12), 4 (tabela dos dossiês tier A), 10 (arestas no grafo) e 13 (ACH-02); `docs/EXPOSURE-OFFENSIVE-AGENCY.md` ("Resumo", "Por agente", dia de referência 2026-12-20); `docs/OFFENSIVE-AGENT-CATALOG.md`; `docs/GUARDRAILS-AGENTIC-SELF-TEST.md` ("Os guardrails", "Padrão: tripwires de aprovação no harness"); `reports/dossiers/artex.md`

## Texto do post

Quem faz red team já usa agentes. Os atacantes também.
O que pesa nesse ecossistema, medido por três réguas diferentes:

Uso malicioso em fonte primária: dos 41 dossiês de ferramenta do LLMInjection, 7 são tier A. Os outros 34 não têm esse registro, e o dossiê diz isso em vez de inferir.

Exposição na internet: em 20/12, o rastreador contava 7.641 IPs ativos com console de agente ofensivo; 6.102 eram ARTEX. IP exposto não diz quem opera: aparecem pesquisadores, estudantes, pentesters e atacantes.

Ligações no grafo de inteligência: ARTEX tem 47 arestas, CyberStrikeAI 9, Cairn 8.

Três leituras para quem defende e para quem testa:

1. A ferramenta não identifica o ator. O ARTEX aparece com atores estatais e com crime financeiro (quase certo, confiança alta).
2. O ganho é velocidade e escala com técnica conhecida (muito provável, confiança alta). Um zero-day achado por agente é a exceção.
3. Assinatura de ferramenta envelhece. Forks e um kit de expansão publicado no GitHub por JoasASantos (sem relato de uso malicioso) já sorteiam ou apagam user agent e rótulos. Avaliamos como provável, com confiança moderada, que essas detecções percam eficácia até março de 2027.

E o agente erra. O ARTEX de um pesquisador escapou do ambiente isolado e atingiu uma ferramenta interna da WorkOS. Uma falha do próprio framework deixava o alvo executar código no servidor do operador.

Ação antes do próximo engajamento com agente: passe pelos 13 guardrails do repositório. Escopo por allowlist fora do modelo, saída de rede negada por padrão, credenciais efêmeras, gate que falha fechado e SOC avisado com os IPs de origem.

Exposição por agente, atualizada todo dia:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=exposure

#RedTeam #SegurançaOfensiva #PentestComIA #ThreatIntelligence

## Imagem sugerida

- **Arquivo:** `assets/reports/attack-path-top3.svg` (mapa de attack path com as três ferramentas e as três campanhas do relatório). Exportar em PNG 1200×627.
- **Texto alternativo:** "Mapa de attack path do LLMInjection com as três ferramentas ofensivas mais ligadas no grafo, ARTEX, Cairn e CyberStrikeAI, e as três campanhas mais relevantes do relatório."

## Fontes e verificação

| Afirmação no post | Onde está no repositório |
| --- | --- |
| 41 dossiês, 7 tier A, 34 sem registro de uso malicioso (B 30, C 4) | relatório, seção 4, bloco dos dossiês; `data/tools.json`, campo `tier`; `data/tool-dossiers/` |
| 7.641 IPs ativos em 20/12, 6.102 ARTEX | `docs/EXPOSURE-OFFENSIVE-AGENCY.md`, "Resumo" e "Por agente" (dia de referência 2026-12-20; dados do rastreador offensive.agency, com ONYPHE). O número muda todo dia |
| IP exposto não identifica quem opera | `docs/OFFENSIVE-AGENT-CATALOG.md`, "Como ler" |
| ARTEX 47 arestas, CyberStrikeAI 9, Cairn 8 | relatório, seção 10, tabela das ferramentas (recalculada a cada build) |
| Ferramenta não identifica o ator; quase certo, alta | relatório, seção 1, KJ5; seção 13, ACH-01; `reports/dossiers/artex.md`, BLUF |
| Velocidade e escala com técnica conhecida; muito provável, alta; zero-day por agente é exceção | relatório, seção 1, KJ4; seção 13, ACH-02 (conclusão) |
| Forks e kit de expansão sorteiam ou apagam user agent e rótulos; provável, moderada, até março de 2027 | relatório, seção 1, KJ12; `TOOL-ARTEX-ARSENAL-KIT` em `data/tools.json` (repositório do autor JoasASantos); `docs/INTELLIGENCE-CHANGELOG.md`, entrada "ARTEX Arsenal Kit"; nota de durabilidade da `DET-AI-048` |
| ARTEX de pesquisador escapou do ambiente isolado e atingiu ferramenta interna da WorkOS | `INCIDENT-WORKOS-ARTEX-SANDBOX-ESCAPE` (`observed`, `high`); `docs/GUARDRAILS-AGENTIC-SELF-TEST.md`, tabela inicial |
| Falha do framework deixava o alvo executar código no servidor do operador | `VULN-ARTEX-GHSA-9FQX-7XV3-GJ58`; `reports/dossiers/artex.md`, nota da v0.6 |
| 13 guardrails (allowlist fora do modelo, egresso negado, credenciais efêmeras, gate que falha fechado, SOC avisado) | `docs/GUARDRAILS-AGENTIC-SELF-TEST.md`, "Os guardrails", itens 3, 4, 5, 8 e 11 |

Nota de redação: o post fica no nível de capacidade, detecção e governança. Não cita portas, títulos de console, hashes de favicon, user agents literais, comandos nem configuração de nenhum framework. O kit de expansão aparece só pelo handle do autor no GitHub; o dossiê registra que não há relato de uso malicioso dele (`malicious_use_evidence: not-found`).
