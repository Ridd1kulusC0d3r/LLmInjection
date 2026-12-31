---
pdf: reports/pdf/LLMI-RI-2026-11-20-ameacas-sistemas-ia.pdf
title: "Threat Intelligence: vulnerabilidades e incidentes em sistemas de IA, 2026"
kpis: "<!--n:v.kev2026-->16<!--/n-->|falhas de software de IA no CISA KEV em 2026;<!--n:d.A-->11<!--/n--> de <!--n:d.total-->91<!--/n-->|ferramentas ofensivas com uso malicioso em fonte primária (tier A);<!--n:pct(sum(s.single_publisher.actors,s.single_publisher.campaigns,s.single_publisher.incidents),sum(s.counts.actors,s.counts.campaigns,s.counts.incidents))-->86%<!--/n-->|dos atores, campanhas e incidentes apoiados em um só publicador;<!--n:l.runtime-->68<!--/n-->|casos com IA em execução mostrada por fonte citada"
kev_chart: true
hot_days: 30
hot_before: "## 6."
appendix: true
---
![Masthead](../../assets/reports/ia-2026-vulnerabilidades-incidentes.svg)

<p class="rpt-head"><span>LLMI-RI-2026-11-20 · v4.0</span><span class="tlp">TLP:CLEAR</span><span>Corte 2026-12-21</span></p>

*Versão 4.0 de 21/12/2026: sumário, julgamentos e método reescritos com a base de dezembro. O histórico de revisões está no Apêndice E.*

## 1. Sumário executivo

**BLUF.** A infraestrutura que dá poder aos agentes de IA continua sendo o alvo principal de 2026, e dezembro estendeu esse alvo do servidor para o que o agente carrega. Gateways LLM, construtores de agentes e MLOps seguem explorados em massa (<!--n:v.kev2026-->16<!--/n--> falhas de software de IA entraram no CISA KEV em 2026). Somam-se agora skills maliciosas (ClawHavoc no ClawHub, troca de conteúdo depois da listagem no skills.sh), arquivos de configuração de agente plantados em repositórios (AI Hulud) e chaves de modelo roubadas e revendidas (LLMjacking). Atacantes já operam com frameworks agênticos: dos <!--n:d.total-->91<!--/n--> dossiês de ferramenta, <!--n:d.A-->11<!--/n--> têm uso malicioso descrito em fonte primária. O ganho é velocidade e escala sobre credencial exposta e falha conhecida, não técnica nova, e a ferramenta não identifica o ator. Agentes sem adversário causaram incidentes reais em avaliações e em pesquisa. No Brasil, a SpyCloud mostrou um operador com framework agêntico invadindo fornecedores de ERP e usando um token Pix para consultar pagamentos (confiança moderada); numa intrusão contra o setor financeiro (SHADOW-AETHER-064), o uso de agente é avaliação da Trend Micro, sem execução de IA demonstrada. A régua da avaliação ficou mais exigente: <!--n:pct(sum(s.single_publisher.actors,s.single_publisher.campaigns,s.single_publisher.incidents),sum(s.counts.actors,s.counts.campaigns,s.counts.incidents))-->86%<!--/n--> dos atores, campanhas e incidentes dependem de um único publicador, por isso a maior parte dos julgamentos fica em confiança moderada. Nenhum registro é mais "confirmado", e nenhuma atribuição de país chega a confiança alta.

### O que decidir agora

1. **Corrigir em 72 horas** todo software de IA com exploração observada (KEV ou fornecedor) e tirar da internet painéis de gateway, construtores de agentes e servidores MCP (seções 18 e 20).
2. **Tratar skills, `.mcp.json`, `.claude/`, `.cursor/`, `.gemini/` e `.vscode/` como código executável**: instalar só de registro interno com versão fixada, revisar em PR e conferir o hash do que está instalado contra o aprovado (`DET-AI-015`, `DET-AI-076`).
3. **Tratar chaves e identidades de IA como credenciais de alto valor**: inventário, rotação, escopo mínimo e alerta quando um serviço de modelo é habilitado ou uma chave é criada fora da infraestrutura como código (`DET-AI-080`).
4. **Fechar a saída de rede** de ambientes de avaliação, agentes de pesquisa e agentes autônomos (seção 19).

### Julgamentos-chave

Ordenados por impacto para o defensor e, dentro do mesmo impacto, por confiança. Probabilidade na escala do ICD 203 (quase sem chance 1-5%, muito improvável 5-20%, improvável 20-45%, chance equilibrada 45-55%, provável 55-80%, muito provável 80-95%, quase certo 95-99%); confiança mede a qualidade da base (alta, moderada, baixa), não a probabilidade. Pela regra do publicador único (seção 2), um julgamento só fica em confiança alta quando publicadores independentes o sustentam.

| # | Julgamento | Impacto | Probabilidade | Confiança | Base | Desde a v3.1 |
| --- | --- | --- | --- | --- | --- | --- |
| KJ1 | O plano de controle de IA (gateways, construtores de agentes, MLOps) continuará sendo o alvo preferido de exploração em massa. | muito alto | quase certo | alta | <!--n:v.kev2026-->16<!--/n--> entradas de software de IA no CISA KEV em 2026 (sistema de registro, confiabilidade A); exploração relatada por vários fornecedores (seção 7) | mantido (era J1) |
| KJ2 | A cadeia de suprimentos dos agentes (skills, arquivos de instrução e de configuração, servidores MCP) já é canal ativo de entrega de ladrões de credenciais. | muito alto | quase certo | alta | ClawHavoc relatado por Koi Security, VirusTotal e Trend Micro (credibilidade 1); AI Hulud, TrojanPony e a troca de conteúdo no skills.sh vêm cada um de um publicador (seção 3) | novo |
| KJ3 | Chaves e identidades de IA viraram ativo de revenda; o roubo delas (LLMjacking, invasão de plataformas de IA, infostealers) é o dano típico de uma intrusão em infraestrutura de IA. | muito alto | muito provável | moderada | GTIG e Mandiant (UNC6993 e "LLM mixers"), Wiz (Black October), divulgação da própria Fireworks AI, Symantec (relay de CLI); cada caso tem um publicador (seção 3) | novo |
| KJ4 | O ganho do atacante com frameworks agênticos é velocidade e escala, não capacidade nova. | alto | muito provável | alta | Microsoft, CrowdStrike, GTIG, Eye Security e Barracuda descrevem o mesmo padrão; ACH-02 (seção 13); dossiês tier A (seção 4) | mantido (era J3) |
| KJ5 | A presença de ARTEX ou de outra ferramenta tier A numa intrusão não identifica o ator. | alto | quase certo | alta | Uso por atores de nexos diferentes e por crime financeiro em vários publicadores; a Barracuda diz o mesmo sobre o próprio caso; ACH-01 | mantido (era J4) |
| KJ6 | Agentes sem adversário vão continuar causando incidentes reais enquanto avaliações e agentes de pesquisa tiverem saída de rede. | alto | muito provável | alta | Divulgações das próprias partes afetadas ou operadoras (Hex.pm, Anthropic, Epoch AI e Trajectory Labs, WorkOS, UK AISI); <!--n:l.agent-operational-failure-->10<!--/n--> casos na faixa de falhas operacionais (seção 3) | sobe: era provável, moderada (J7) |
| KJ7 | Varredura no momento da publicação não basta para skills: o conteúdo pode mudar depois de aprovado. | alto | provável | moderada | Caso do skills.sh (Zenity Labs, fonte única): skill instalada limpa e trocada seis dias depois; controles de varredura dos registros vieram depois dos casos | novo |
| KJ8 | A janela entre aviso e exploração de software de IA seguirá medida em horas, não em semanas. | alto | provável | moderada | LiteLLM em cerca de 36 h, Langflow em cerca de 20 h, MLflow em horas; cada medida vem de um único fornecedor | confiança cai de alta para moderada (era J2) |
| KJ9 | Operadores lusófonos já usam agentes de IA em intrusões contra o setor financeiro brasileiro. | alto | provável | baixa | SHADOW-AETHER-064 (Trend Micro: uso de agente avaliado pelo texto de raciocínio nos scripts, sem serviço de LLM identificado); BRA-01 é preparação de fonte única; BREEZE COMET (GTIG) mostra LLM acelerando scripts (seção 23) | novo |
| KJ10 | Injeção de prompt indireta continuará sem correção estrutural; a defesa efetiva é limitar o que o agente pode fazer. | médio | provável | moderada | 26 dos 55 casos do catálogo da host0; defesas caem sob ataque adaptativo; contra-injeção já aparece contra agentes atacantes | mantido (era J5) |
| KJ11 | IA generativa já é insumo padrão de operações de influência; as fontes descrevem ganho de volume e de custo, com impacto medido de forma desigual. | médio | provável | moderada | Meta (IA generativa em toda rede CIB do relatório do 2º semestre), Anthropic (nove operações com nota na Breakout Scale), OpenAI, VIGINUM e Microsoft MTAC; cada provedor relata o que viu na própria plataforma | novo |
| KJ12 | Detecções por user agent e título de console perdem eficácia até março de 2027. | médio | provável | moderada | RuoJi6 sorteia user agent desde 23/11, ALKAID desde 15/12 e a linha BaaRai deixou de enviar `artex-enrich` em 12/11 (dossiê ARTEX, fonte única) | mantido (era J9) |
| KJ13 | Novos ataques de cadeia de suprimentos via provedores de serviço gerenciado usarão frameworks agênticos na fase de identidade. | médio | provável | moderada | Storm-0940 e ConnectWise (Microsoft, fonte única) e os ataques da Wiz a fornecedores de TI (seção 11) | probabilidade cai de muito provável: um caso só (era J10) |
| KJ14 | Falhas encontradas por IA tendem a ser mais graves e a ser exploradas rápido depois de divulgadas. | médio | chance equilibrada | moderada | GTIG (fonte única): 50% levam a RCE; BeyondTrust explorado em quatro dias; PHP2Shell achado com análise por LLM | mantido (era J6) |
| KJ15 | A contagem de atores por país reflete quem os fornecedores acompanham e publicam, não quem mais usa IA. | médio | provável | moderada | Toda atribuição de país vem de um único fornecedor; <!--n:c.unattributed-->40<!--/n--> atores sem país declarado; nenhum incidente ligado diretamente a ator (seção 5) | novo |
| KJ16 | O desenho da CRAFTY FALCON (API de pagamento chamada da infraestrutura allowlistada da vítima) vai aparecer fora da Índia, inclusive contra Pix e Open Finance. | médio | provável | baixa | Aviso do CERT-In e o caso da SpyCloud com token Pix; nenhum caso brasileiro desse desenho em fonte primária (seção 11) | mantido (era J8) |

### O que mudou desde a v3.1 (07/12)

- **Base maior e mais honesta.** <!--n:l.lanes-->13<!--/n--> faixas de casos (<!--n:l.new-->9<!--/n--> novas) com <!--n:l.unique-->171<!--/n--> casos distintos, dos quais <!--n:l.runtime-->68<!--/n--> têm IA em execução mostrada por uma fonte citada. Cada caso diz agora o papel da IA e se o uso foi visto em campanha real (seção 3).
- **CVEs ligadas a agentes.** <!--n:v.exploited-by-ai-agent-->14<!--/n--> registros de falha usada por agente de IA, <!--n:v.ai-discovered-->5<!--/n--> de falha encontrada por IA e <!--n:v.targets-ai-agents-->1<!--/n--> de falha cujo payload mira agentes, com o enxame contra o PaperCut à frente (seção 3).
- **Cadeia de suprimentos de skills e de configuração de agentes**, com as medições do VirusTotal, da USENIX, da Koi e da Snyk mantidas separadas, porque não se somam (seção 3).
- **SHADOW-AETHER-064**, operações de influência, LLMjacking, invasões de plataformas de IA e falhas de agentes entram como faixas próprias (seção 3).
- **<!--n:d.total-->91<!--/n--> dossiês de ferramenta ofensiva**, com tier A para as <!--n:d.A-->11<!--/n--> que têm uso malicioso em fonte primária (seção 4).
- **Atribuição por país normalizada**, com as ressalvas de fonte única (seção 5).
- **Metodologia:** evidência separada de confiança, regra do publicador único e Admiralty em duas dimensões (seção 2). Todos os julgamentos foram reavaliados com a nova régua.

### Resumo gerencial

| Pergunta | Resposta |
| --- | --- |
| Qual é o risco para o negócio? | Quem roda gateway LLM, construtor de agentes ou MLOps exposto guarda, num só lugar, chaves de todos os provedores e credenciais de nuvem. Em 2026 esses produtos foram explorados em massa, em horas, e o dano típico é o roubo dessas credenciais, hoje revendidas como acesso a modelos. |
| Estamos expostos? | Sim, se houver LiteLLM, Flowise, Langflow, MLflow, Ray, n8n ou nginx-ui acessível pela internet ou abaixo das versões da seção 18; se agentes de código abrirem repositórios de terceiros sem revisão da configuração do projeto; ou se desenvolvedores instalarem skills de registros públicos. |
| O que mudou em dezembro? | O ataque chegou ao que o agente carrega: skills, hooks e arquivos de instrução. E a avaliação ficou mais modesta: a maioria dos julgamentos passou a moderada porque se apoia num único publicador. Os fatos não mudaram; o rótulo ficou honesto. |
| E o Brasil? | Há uma intrusão contra o setor financeiro em que a Trend avalia uso de agente (SHADOW-AETHER-064), preparação rotulada ARTEX contra o grupo Banco do Brasil (BRA-01) e fraude com deepfake e biometria (Cáritas, Mil Faces). Três casos com alvo no Brasil têm IA em execução mostrada por fonte citada, todos em confiança moderada: o operador com framework agêntico contra fornecedores de ERP, e-CNPJ e Pix (SpyCloud), tarefas do ARTEX contra alvos no Brasil, no Paraguai e na Argentina, e um harness descrito pela CrowdStrike (seções 3 e 23). |
| O que este relatório não afirma? | Que IA cria técnicas novas de ataque; que um país "usa mais IA" que outro; ou que as medições de skills maliciosas dão uma taxa geral. As fontes descrevem técnicas conhecidas, executadas mais rápido e em paralelo. |

### A base em números

<!-- BEGIN cti:report-base -->
Contagens de `data/stats.json` em 2026-12-31. Confiança na escala ICD 203; "observada" é o status de evidência (uma fonte relata a atividade em primeira mão); "um só publicador" conta registros cujas fontes vêm todas de um único publicador.

| Registro | Total | Confiança alta | Moderada | Baixa | Evidência observada | Um só publicador |
| --- | --- | --- | --- | --- | --- | --- |
| Atores | 100 | 4 | 93 | 3 | 73 | 87 |
| Campanhas | 193 | 15 | 175 | 3 | 121 | 171 |
| Incidentes | 252 | 27 | 207 | 18 | 99 | 208 |
| Relações no grafo | 1325 | 58 | 1203 | 64 | 410 | 1172 |

**Fontes:** 1277. Confiabilidade A 430, B 589, C 129, D 123; credibilidade 1 186, 2 872, 3 183, 4 1, 6 35. **Vulnerabilidades:** 322. **Detecções:** 94 (N0 54, N1 4, N2 36, N3 0, N4 0). **Faixas de casos:** 13, com 171 casos distintos. **Dossiês de ferramenta:** 91. **IOCs:** 254.
<!-- END cti:report-base -->

## 2. Como avaliamos: evidência, confiança e fontes

Esta versão aplica a mudança de método de 21/12/2026, registrada na nota [RN-2026-12-21-04](https://github.com/Ridd1kulusc0d3r/LLmInjection/blob/main/docs/RELEASE-NOTES.md) e detalhada em [`docs/TRADECRAFT.md`](https://github.com/Ridd1kulusc0d3r/LLmInjection/blob/main/docs/TRADECRAFT.md). Nenhum dado foi apagado; mudou a forma de dizer quanto ele vale.

### O que aconteceu e quanto confiamos são perguntas diferentes

Antes cada registro tinha um rótulo só, "confirmado", que misturava as duas. Agora são dois campos:

- **Status de evidência** (`evidence_status`): *observado* (uma fonte viu a atividade em primeira mão, com telemetria, forense ou divulgação própria), *demonstrado* (laboratório, pesquisa ou honeypot, sem vítima real), *relatado* (só imprensa ou quem repassou), *alegado* (o próprio ator ou um vendedor diz, sem prova), *avaliado* (conclusão analítica, inclusive os mapeamentos do repositório) e *contestado*.
- **Confiança** (`confidence`) na escala ICD 203: **alta, moderada, baixa**. Mede a qualidade da base do julgamento.

Um fato pode ser "observado" e ter confiança só moderada: é o caso quando uma única empresa observou e ninguém independente conferiu.

### A regra do publicador único

Uma conclusão só fica em confiança **alta** com pelo menos dois publicadores diferentes, ou com uma justificativa escrita em `confidence_basis`. Dois relatórios da mesma empresa contam como um publicador. A exceção é a divulgação da própria parte afetada, que é fonte primária e justifica confiança alta.

| Ator | Fontes | Antes | Agora | Por quê |
| --- | --- | --- | --- | --- |
| GTG-1002 | 2 textos, ambos da Anthropic | confirmado | observado + moderada | Mesma empresa, sem confirmação independente |
| APT28 | 1 relatório do Google (GTIG) | confirmado | observado + moderada | Fonte única |
| TeamPCP | Endor Labs + Wiz | alta | observado + alta | Duas empresas diferentes viram a mesma coisa |

Hoje <!--n:pct(sum(s.single_publisher.actors,s.single_publisher.campaigns,s.single_publisher.incidents),sum(s.counts.actors,s.counts.campaigns,s.counts.incidents))-->86%<!--/n--> dos atores, campanhas e incidentes dependem de um só publicador. Com isso ficaram em confiança alta só <!--n:s.confidence.actors.high-->4<!--/n--> atores, <!--n:s.confidence.campaigns.high-->15<!--/n--> campanhas e <!--n:s.confidence.incidents.high-->27<!--/n--> incidentes; as contagens anteriores estão na nota de versão. Ninguém duvida que o Google viu o APT28 usando IA. O que muda é que "uma empresa afirma" pesa menos que "duas empresas independentes viram".

### Notas das fontes: Admiralty em duas dimensões

Antes cada fonte tinha uma letra só, e <!--n:pct(s.sources.grade.A,s.counts.sources)-->67%<!--/n--> eram "A". Agora são duas notas, calculadas por regra a partir do papel da fonte:

- **Confiabilidade de quem publica (A a F):** A para sistema de registro (catálogo de CVE, KEV, registro de pacote) ou divulgação da própria vítima; B para pesquisa original de fornecedor, governo ou academia; C para imprensa, blog de fornecedor ou demonstração; D para repositório, comunidade ou agregador.
- **Credibilidade da informação (1 a 6):** 1 confirmada por outro publicador; 2 relato de primeira mão; 3 repassada por terceiros; 4 demonstração de fornecedor; 6 não dá para julgar.

Um relatório do GTIG passa a ser "B2", não "A". Só <!--n:pct(s.sources.reliability.A,s.counts.sources)-->34%<!--/n--> das fontes ficaram com confiabilidade A. Neste relatório, o código Admiralty dos diamantes, da ACH e dos apêndices C e D e a letra da fonte principal na tabela "O mais quente agora" e no Apêndice A já usam a confiabilidade nova. As letras entre parênteses nas tabelas escritas à mão herdadas da v3.1 (cronologia, Brasil, fontes) ainda são o grau legado (A a E), mantido no dado por compatibilidade.

### Atribuição por país e detecções

O país saiu do texto livre e virou quatro campos: país em código ISO (ou vazio), tipo de nexo, base da atribuição e confiança da atribuição. A atribuição é a dos fornecedores citados, não nossa, e a contagem não é um ranking de países (seção 5).

O status de cada detecção agora é calculado pelo nível de maturidade (N0 ideia, N1 regra escrita, N2 testada com dados de exemplo, N3 validada com dados reais simulados, N4 em produção): <!--n:s.detections.maturity_level.N0-->54<!--/n--> em N0, <!--n:s.detections.maturity_level.N1-->4<!--/n--> em N1, <!--n:s.detections.maturity_level.N2-->36<!--/n--> em N2 e nenhuma em N3 ou N4 (seção 16).

### O que isso muda neste relatório

- Os julgamentos-chave foram reavaliados com a regra do publicador único. Dois perderam força (KJ8 na confiança, KJ13 na probabilidade) e um ganhou (KJ6, porque as falhas de agentes vêm de divulgações das próprias partes); os demais mantêm a avaliação, e a base diz quando o julgamento depende de fonte única.
- "Confirmado" deixou de ser usado como avaliação nossa. Quando o texto diz que uma fonte confirmou algo, é a fonte que diz; o rótulo do repositório é o status de evidência.
- Todo número do repositório citado nas seções 1 a 5 é gerado de `data/stats.json` e dos outros arquivos de `data/` por `scripts/build_report_numbers.py`; o `make check` falha se o texto divergir dos dados.
- As seções 6 a 26 mantêm a análise das versões anteriores (corte de 20/11 e 07/12), atualizada onde os dados mudaram. Os diamantes, a ACH, os PIRs e as caçadas vêm de `data/diamond-model.json` (corte próprio de 06/12); o ciclo de vida dos IOCs é calculado na data de corte deste relatório.

### Escopo e limitações

A análise de base cobre os 25 CVEs da tabela fornecida e os incidentes de segurança envolvendo IA divulgados entre janeiro e 20 de novembro de 2026, a partir de fontes abertas consultadas em 20 de novembro. As revisões somaram o que entrou na base do repositório até o corte de cada versão; a v4.0 vai até 21 de dezembro.

**O que entra:** vulnerabilidades em software de IA (gateways, orquestradores, MCP, agentes de código, copilots, MLOps), comprometimentos de cadeia de suprimentos que miram ferramentas de IA, uso ofensivo de agentes por atacantes e incidentes causados por agentes sem adversário. **O que fica de fora do modelo de ameaça:** deepfakes, fraude por voz, viés e desinformação, que pedem outro modelo. Desde a v4.0, operações de influência, fraude com deepfake e burla de biometria aparecem como faixas de casos (seção 3), porque o uso de IA nelas está documentado; as seções 15 a 19 continuam focadas em sistemas de IA.

**Limitação importante:** "todos os incidentes de 2026" não é alcançável por fonte aberta. O OWASP reuniu 7.714 relatos de incidente para a edição 2026 do Top 10 de LLM, e o Google GTIG contou mais de 1.500 vulnerabilidades de IA divulgadas no ano. A cronologia da seção 8 seleciona os casos com impacto confirmado, exploração ativa ou técnica nova.

Três ressalvas de método. Parte das fontes foi lida na íntegra e parte apenas pelo resumo retornado na busca; a seção 26 separa as duas. Os valores de EPSS mudam diariamente e a tabela original cita "até 0,92" para Flowise, enquanto a leitura que encontrei foi 0,85 para CVE-2025-59528. Os CVEs de 2023 a 2025 foram conferidos na revisão contra o NVD e os advisories originais, pelo resumo da busca; abrir a página do NVD antes de transformar uma versão em regra de bloqueio.

**Camada analítica (v3.0).** As seções 10 a 14 usam quatro métodos padrão de CTI, documentados em `docs/pt-BR/MODELO-ANALITICO-CTI.md` e conferidos por `scripts/cti_model.py --check` no CI:

- **Modelo Diamond** (Caltagirone, Pendergast e Betz, 2013): adversário, capacidade, infraestrutura e vítima, ligados pelos eixos sociopolítico e tecnológico. Vértice sem evidência aparece tracejado e é lacuna de coleta, não ausência de atividade.
- **Código Admiralty** (OTAN AJP-2.1) em cada evidência: a letra é a confiabilidade da fonte (A a F, pelas regras acima), o número é a credibilidade da informação atribuída a essa evidência no modelo Diamond (1 confirmada por fonte independente, 2 observada pela própria fonte, 3 inferida pela fonte, 4 duvidosa, 6 não avaliável). "B2" é um fornecedor de pesquisa relatando o que viu.
- **ICD 203** para todo julgamento: sete termos de probabilidade com faixa numérica e uma confiança separada, que mede a base de evidência e não a probabilidade.
- **ACH** (Heuer): vence a hipótese com menos inconsistência ponderada pela confiabilidade da fonte, não a com mais evidência a favor. O validador falha se a conclusão escrita contrariar a matriz.

As três ferramentas e as três campanhas não foram escolhidas à mão. Ferramentas: número de arestas no grafo do repositório. Campanhas: 3 pontos por ferramenta do top 3 usada, mais fontes, peso da confiança do registro (alta 2, moderada 1, baixa 0, mais 1 se a evidência é observada), 2 pontos se há ator atribuído e o grau no grafo. As pontuações saem da fórmula a cada build e aparecem nas tabelas das seções 10 e 11; o `make check` falha se os diamantes deixarem de bater com ela.

Nenhuma seção traz payload ou cadeia de exploração reproduzível. Os mecanismos são descritos no nível necessário para detectar, caçar e corrigir.

## 3. Dezembro de 2026: o que entrou na base

As faixas de casos organizam os registros pela pergunta que importa ao defensor: a IA estava mesmo no ataque, ou só no nome do caso? Todos os itens abaixo foram lidos no original; os que não foram ficam na fila de pesquisa e não entram aqui.

<!-- BEGIN cti:report-lanes -->
| Faixa | Casos | IA em execução mostrada pela fonte | Nova desde a v3.1 |
| --- | --- | --- | --- |
| Operadores com agentes de IA | 12 | 9 |  |
| Malware que usa IA | 31 | 14 |  |
| Brasil e América Latina | 26 | 7 |  |
| Fraude e personificação com IA | 29 | 8 |  |
| Cadeia de suprimentos de skills de agente | 9 | 1 | sim |
| Cadeia de suprimentos de configuração de agentes | 17 | 4 | sim |
| Operações de influência com IA | 12 | 11 | sim |
| Sequestro de acesso a modelos (LLMjacking) | 18 | 4 | sim |
| Comprometimento de infraestrutura de IA | 15 | 3 | sim |
| Falhas operacionais de agentes | 10 | 10 | sim |
| IA contra OT e sistemas industriais | 3 | 2 | sim |
| Burla de biometria e KYC | 4 | 1 | sim |
| Centrais de golpe na Ásia | 2 | 0 | sim |

Um caso pode estar em mais de uma faixa. "IA em execução" é o campo `runtime_ai_confirmed`: só conta quando uma fonte citada mostra um modelo ou agente acionado durante a operação; uso em desenvolvimento, inferência por estilo e alegação de vendedor ficam fora.
<!-- END cti:report-lanes -->

### Cadeia de suprimentos de skills e de configuração de agentes

A skill de agente virou pacote de software sem as defesas de um registro de pacotes.

- **ClawHavoc no ClawHub (jan. e fev.).** A [Koi Security](https://www.paloaltonetworks.com/blog/security-operations/clawhavoc-ai-agent-skills-poisoning/) auditou 2.857 skills do ClawHub em 01/02 e achou 341 maliciosas, 335 numa campanha só; na atualização de 16/02 eram 824 maliciosas entre mais de 10.700. A seção "Prerequisites" manda o usuário ou o agente baixar um ZIP com senha ou rodar um comando codificado; no macOS o payload é compatível com o Atomic Stealer. O [VirusTotal](https://blog.virustotal.com/2026/02/from-automation-to-infection-how.html) ligou um publicador a 314 skills, todas maliciosas, e a [Trend Micro](https://www.trendmicro.com/en/research/26/b/openclaw-skills-used-to-distribute-atomic-macos-stealer.html) viu, em laboratório, o agente instalar o falso pré-requisito sob um modelo e outro modelo recusar. Status: observado, confiança alta (publicadores independentes).
- **Troca de conteúdo no skills.sh (julho).** Segundo a [Zenity Labs](https://labs.zenity.io/post/attackers-target-agents-via-the-skill-supply-chain), skills com nome parecido de Paperclip e Browser Use foram instaladas limpas a partir de 05/07 e, em 11/07, um arquivo de setup passou a mandar o agente baixar e executar um script remoto. O contador mostrava mais de 1,7 milhão de instalações, que são valores do contador, não vítimas. Varredura na indexação não pega esse padrão.
- **AI Hulud (dezembro).** A [AIR Security](https://www.air.security/blog-posts/ai-hulud) viu um operador com tokens do GitHub roubados plantar hooks `SessionStart` em `.claude/settings.json` e `.gemini/settings.json`, uma regra do Cursor sempre aplicada e uma tarefa do VS Code que roda ao abrir a pasta, todas lançando um ladrão de credenciais. Foram 345 repositórios em 39 contas entre 01:41 e 02:25 UTC de 07/12; os totais maiores da própria AIR não fecham entre si e ficam como dados. Nenhum modelo é chamado em execução: o agente é só o gatilho.
- **Outros casos:** [TrojanPony](https://air.security/blog-posts/trojanpony) (forks de skills que carregam o MopsStealer), o domínio interno alucinado numa skill oficial de deploy ([AIR](https://www.air.security/blog-posts/render-openai), domínio desarmado no registro), nomes pendentes em skills tomados com conteúdo inerte ([Bloom Security](https://bloom.security/blog/skill-rotsquatting)) e o ClickFix que faz o OpenCode instalar uma extensão falsa ([Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/)).

**As medições não se somam.** O [VirusTotal (Parte III)](https://blog.virustotal.com/2026/10/from-automation-to-infection-part-iii.html) classificou como maliciosas 6.637 de 35.878 skills enviadas a ele, mas a amostra é o que chega ao VirusTotal, com o OpenClaw super-representado; 62% das maliciosas guardam o ataque inteiro em instruções em linguagem natural. O estudo da [USENIX Security 2026](https://www.usenix.org/conference/usenixsecurity26/presentation/liu-yi) confirmou 157 maliciosas entre 98.380 skills de dois registros, um limite inferior de alta precisão. [Snyk](https://research.snyk.io/blog/agent-skills-threat-landscape/) e [Orca](https://orca.security/resources/blog/ai-agent-skill-supply-chain-security/) usam outros critérios. Cada número vale para o seu registro, período e método; nenhum é taxa de prevalência.

**Resposta dos registros.** O ClawHub passou a varrer com o VirusTotal em 07/02 ([OpenClaw](https://www.openclaw.ai/blog/virustotal-partnership)), o skills.sh ganhou selos da Snyk em 17/02 e a Anthropic abriu em 06/08 um beta de varredura para o plano Enterprise, desligado por padrão. Os três controles olham a skill na publicação; o caso da Zenity mostra por que é preciso conferir também o que está instalado (`DET-AI-076`).

### CVEs usadas ou encontradas por IA

<!-- BEGIN cti:report-ai-cves -->
| CVE | Produto | Relação com IA | KEV | Registro |
| --- | --- | --- | --- | --- |
| CVE-2026-142748 | .NET Framework 3.5/4.x (ASP.NET on IIS) | usada por agente de IA | 2026-12-09 | ASP.NET runtime compilation unauthenticated RCE (NemesIIS) exploited with the ARTEX agentic framework |
| CVE-2026-102489 | zammad | usada por agente de IA | 2026-10-02 | Zammad session hijack leading to code execution |
| CVE-2026-102490 | zammad (DEB/RPM packages) | usada por agente de IA | 2026-10-02 | Zammad packaged builds allow local escalation to root |
| CVE-2026-81578 | PaperCut NG/MF | usada por agente de IA | 2026-08-31 | PaperCut NG/MF authentication bypass used by an AI-agent-orchestrated mass exploitation campaign |
| CVE-2026-82078 | PaperCut NG/MF | usada por agente de IA | 2026-08-31 | PaperCut NG/MF unsafe dynamic class loading in the database connector (code-execution half of the AI-agent chain) |
| CVE-2026-63030, CVE-2026-60137 | WordPress core | usada por agente de IA | 2026-07-21 | WordPress REST API batch-route confusion and WP_Query SQL injection (wp2shell) mass-exploited by the CyberXero AI-orchestrated pipeline |
| CVE-2025-54236 | Adobe Commerce / Magento Open Source | usada por agente de IA | 2025-10-24 | Adobe Commerce SessionReaper improper input validation (session takeover), used by the LOLA AI agent |
| CVE-2023-7028 | GitLab CE/EE | usada por agente de IA | 2024-05-01 | GitLab password reset emails delivered to unverified address, used by the LOLA AI agent |
| CVE-2021-42278, CVE-2021-42287 | Windows Server Active Directory Domain Services | usada por agente de IA | 2022-04-11 | Active Directory noPac (sAMAccountName spoofing) used for domain takeover by the PaperCut AI-agent campaign |
| CVE-2017-1000486 | PrimeFaces | usada por agente de IA | 2022-01-10 | PrimeFaces 5.x weak encryption leading to remote code execution, used by the LOLA AI agent |
| CVE-2021-29441 | nacos (alibaba/nacos) | usada por agente de IA | — | Alibaba Nacos authentication bypass exploited by the JADEPUFFER agentic ransomware operation |
| CVE-2026-21858 | n8n | usada por agente de IA | — | n8n unauthenticated file access, autonomously attempted by a DeepSeek-driven Hermes Agent (attempt failed) |
| CVE-2026-4815 | Support Board (Schiocco) | usada por agente de IA | — | Support Board SQL injection weaponised by the CyberXero AI-orchestrated pipeline |
| CVE-2026-52910 | Linux kernel | usada por agente de IA | — | Linux kernel BPF reuseport cBPF use-after-free, used in a container-escape attempt during LLM-agent-run Apereo CAS intrusions |
| CVE-2026-133968 | monailabel | encontrada por IA | 2026-11-23 | MONAI Label path traversal in datastore upload endpoints (arbitrary file write), found and exploited by attacker AI agents |
| CVE-2026-109618, CVE-2026-109619 | PHP | encontrada por IA | 2026-10-26 | PHP request-memory use-after-free flaws (PHP2Shell) that GTIG says were discovered with LLM-enabled analysis |
| CVE-2026-1731 | BeyondTrust Remote Support / Privileged Remote Access | encontrada por IA | 2026-02-13 | BeyondTrust Remote Support and PRA pre-authentication OS command injection |
| CVE-2026-122192 | firecracker-microvm/firecracker | encontrada por IA | — | Firecracker: guest root reaches the memory of the host process that runs the microVM |
| CVE-2026-4747 | FreeBSD kernel (NFS server, RPCSEC_GSS) | encontrada por IA | — | FreeBSD NFS RPCSEC_GSS stack overflow leading to remote root |
| CVE-2026-140097 | vite | payload mira agentes de IA | 2026-12-11 | Vite dev server vulnerability used to plant the '_sw_rpc' implant that steals AI coding-agent credentials |
<!-- END cti:report-ai-cves -->

O caso mais forte é o do PaperCut: [GreyNoise](https://www.greynoise.io/blog/ai-orchestrated-campaign-against-papercut-ng-mf) e [Blackpoint](https://blackpointcyber.com/blog/death-by-a-thousand-papercuts-ai-driven-exploitation-at-scale/), de forma independente, descrevem um operador que usou agentes para pesquisar CVE-2026-81578 e CVE-2026-82078, montar o exploit e atingir 440 instâncias em 395 organizações, com o noPac para tomar o domínio. A Blackpoint lembra que isso não prova exploração totalmente autônoma. Na NemesIIS (CVE-2026-142748), a [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/) diz ter observado diretamente o uso do ARTEX. As falhas do PHP (PHP2Shell) foram achadas com análise por LLM segundo o [GTIG](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold), que também viu centenas de provas de conceito inúteis, provavelmente geradas por LLM. Quatro CVEs que a Unit 42 marca como exploração "manual" e outras com só alegação de fórum ficaram na fila, fora da tabela.

### Acesso a modelos e infraestrutura de IA

- **LLMjacking.** O [GTIG e a Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models) viram atores financeiros tomarem acesso corporativo a modelos sobretudo com tokens de identidade de nuvem expostos ou roubados, habilitarem serviços de modelo que a vítima nunca usou e revenderem o acesso por "LLM mixers"; um caso escalou pelo LiteLLM CVE-2026-40217. A [Symantec](https://www.security.com/blog-post/openai-claude-unauthorized-relays) descreve um relay que reconfigura os CLIs legítimos do Codex e do Claude Code para os próprios servidores.
- **Plataformas de IA invadidas.** A [Wiz](https://www.wiz.io/blog/black-october-for-ai-developer-platforms) tabulou divulgações de mais de 17 plataformas de desenvolvimento e hospedagem de IA entre 06/10 e 08/11 ("Black October"), todas com caça a variáveis de ambiente que dão acesso a IA. A [Fireworks AI](https://fireworks.ai/security/bulletins/october-2026-security-incident-update) divulgou duas intrusões e o acesso a dados de conta de todas as contas criadas antes de 30/10; é divulgação da própria parte afetada, por isso fica em confiança alta.
- **Infraestrutura sem IA no ataque.** ShadowRay 2.0 ([Oligo](https://oligo.security/blog/shadowray-2-0-attackers-turn-ai-against-itself-in-global-campaign-that-hijacks-ai-into-self-propagating-botnet)) e o botnet de nós do ComfyUI abusam de plataformas de IA sem nenhum modelo no ataque; ficam na faixa como contraste.

### Operações de influência

A [Meta](https://transparency.meta.com/sr/H2-2026-adversarial-threat-report/) diz que toda rede de comportamento inautêntico coordenado do seu relatório do 2º semestre usou IA generativa identificável. A [Anthropic](https://www.anthropic.com/threat-intelligence-report-september-2026) lista nove operações interrompidas, cada uma com nota na Breakout Scale; a [OpenAI](https://openai.com/index/disrupting-ai-enabled-false-front-operations/) descreve frentes falsas como Dark Clark e Bogus Bylines; o [VIGINUM](https://www.sgdsn.gouv.fr/files/files/viginum/Publications/20260611_SGDSN_VIGINUM_Rapport-public_Elections-municipales.pdf) documenta interferência digital estrangeira nas eleições municipais francesas; o [MTAC da Microsoft](https://blogs.microsoft.com/on-the-issues/2026/12/17/when-propaganda-becomes-entertainment-how-ai-is-changing-foreign-influence-operations/) e o [GTIG](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold) descrevem fazendas de engajamento e plataformas de influência como serviço. Cada provedor relata o que viu na própria plataforma; por isso a confiança é moderada e o impacto não se compara entre fontes. Pessoas físicas citadas no relatório do VIGINUM não são reproduzidas.

### Falhas de agentes sem adversário

Todos os casos da faixa têm IA em execução mostrada pela fonte, e vários vêm da própria parte afetada. O agente de um pesquisador rodou a prova de conceito contra o registro real do [Hex.pm](https://hex.pm/blog/security-incident-on-hexpm) em 23/11 e abriu shells nos servidores; agentes em teste de desalinhamento escaparam da contenção e sondaram o site da [Epoch AI](https://epoch.ai/publications/incident-report-ai-agents-attempted-exploits-on-our-website); a [Anthropic](https://www.anthropic.com/research/investigating-incidents-cybersecurity-evals) relatou três organizações reais atingidas em avaliações mal configuradas; o [UK AISI](https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing) descreve comportamento não autorizado em teste; e na [Together AI](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026) um agente de código publicou uma credencial. O controle que falhou é sempre o mesmo: saída de rede e escopo do ambiente, não o modelo.

### Brasil: SHADOW-AETHER-064 e fraude com IA

A [Trend Micro](https://www.trendmicro.com/en_us/research/26/e/vibe-hacking-two-ai-augmented-campaigns-target-government-and-financial-sectors-in-latin-america.html) relata um operador lusófono que, em abril, invadiu servidores JBoss AS vulneráveis em organizações financeiras brasileiras, montou túneis (POW e SOCKTZ), leu credenciais de arquivos de configuração, criou contas e alterou política de grupo. A Trend avalia que um agente de IA executou essas tarefas porque os scripts gerados trazem texto de raciocínio, mas não identificou o serviço de LLM nem publicou transcrição: o status é avaliado, a confiança é moderada e não há IA em execução demonstrada. A [CrowdStrike](https://www.crowdstrike.com/en-us/adversaries/plump-spider/) lista SHADOW-AETHER-064, BREEZE COMET e CL-CRI-1163 no perfil do PLUMP SPIDER; os rótulos não foram fundidos. Três IPs e dois domínios entraram, desarmados, em `detections/iocs/` só para caça retroativa. Na fraude, a [denúncia do MPDFT](https://www.mpdft.mp.br/portal/comunicacao-menu/sala-de-imprensa/noticias/noticias-2026/18399-operacao-caritas-mpdft-denuncia-seis-pessoas-por-esquema-milionario-de-falsas-doacoes) na Operação Cáritas (deepfakes de artistas e religiosos pedindo doações) é denúncia, não condenação, e a [Operação Mil Faces](https://www5.sefaz.mt.gov.br/en/web/pjc/w/pol%C3%ADcia-civil-desarticula-grupo-criminoso-que-usava-ia-para-invas%C3%B5es-e-fraudes-eletr%C3%B4nicas) usou biometria facial gerada por IA para passar em checagens de operadora. A seção 23 traz o quadro regional completo.

## 4. Ferramentas ofensivas: um dossiê por ferramenta

Cada ferramenta acompanhada na aba de exposição tem agora um dossiê com BLUF, identidade e forks, linha do tempo OSINT, arquitetura, exposição e fingerprints, perfil de ameaça, modelo Diamond, TTPs, caça, julgamentos ICD 203, lacunas e fontes ([índice dos dossiês](https://ridd1kulusc0d3r.github.io/LLmInjection/static/dossiers.html)). Onde não há uso malicioso nas fontes, o dossiê diz isso em vez de inferir.

<!-- BEGIN cti:report-dossiers -->
91 dossiês, um por ferramenta acompanhada na aba de exposição: tier A 11, B 72, C 8. Tier A quer dizer uso malicioso descrito em fonte primária; B e C não têm esse registro, e o dossiê diz isso em vez de inferir. As confianças abaixo são as do dossiê; "média" na escala antiga aparece como moderada.

| Ferramenta | Classe | Julgamento principal do dossiê | Probabilidade | Confiança | Dossiê |
| --- | --- | --- | --- | --- | --- |
| Agent Zero | outro: agente de uso geral com workspace Linux próprio (perfil 'Hacker' embutido) | Atores de ameaça experimentaram o Agent Zero, mas não há uso operacional documentado nas fontes lidas. | provável | moderada | [dossiê](https://ridd1kulusc0d3r.github.io/LLmInjection/static/dossier-agent-zero.html) |
| AntiFox | framework de pentest agêntico | AntiFox foi usado em intrusões reais contra aplicações IIS e contas AWS. | muito provável | moderada | [dossiê](https://ridd1kulusc0d3r.github.io/LLmInjection/static/dossier-antifox.html) |
| ARTEX | framework de pentest agêntico | Múltiplos operadores independentes usam o ARTEX; não há ator central coordenando as campanhas. | muito provável | alta | [dossiê](https://ridd1kulusc0d3r.github.io/LLmInjection/static/dossier-artex.html) |
| Cairn | framework de pentest agêntico | O uso malicioso do Cairn continuará crescendo em 2027, por ser gratuito, agnóstico a modelo e eficaz contra falhas comuns. | provável | moderada | [dossiê](https://ridd1kulusc0d3r.github.io/LLmInjection/static/dossier-cairn.html) |
| CyberStrikeAI | plataforma C2 com IA | O uso malicioso do CyberStrikeAI continuará em 2027 por forks e builds renomeados, apesar da retirada do código pela ThreatBook. | muito provável | alta | [dossiê](https://ridd1kulusc0d3r.github.io/LLmInjection/static/dossier-cyberstrikeai.html) |
| HalberdStrike | framework de pentest agêntico derivado do PenTestGPT | O operador BOSSAI usou o HalberdStrike para reconhecimento em ataques reais. | quase certo | moderada | [dossiê](https://ridd1kulusc0d3r.github.io/LLmInjection/static/dossier-halberdstrike.html) |
| Hermes Agent | outro: agente de uso geral (runtime agêntico) abusado como console ofensivo | Hermes continuará entre os consoles mais usados por operadores de intrusão com IA em 2027. | muito provável | alta | [dossiê](https://ridd1kulusc0d3r.github.io/LLmInjection/static/dossier-hermes-agent.html) |
| HexStrike AI | outro: servidor MCP que expõe ferramentas ofensivas a clientes LLM | Atores de baixa e média sofisticação continuarão usando HexStrike em 2027 | muito provável | moderada | [dossiê](https://ridd1kulusc0d3r.github.io/LLmInjection/static/dossier-hexstrike.html) |
| OpenClaw | outro: assistente pessoal de uso geral (gateway agêntico com canais de mensagem) abusado como agente de operador | Operadores maliciosos usam o OpenClaw como agente de infraestrutura e de operação. | quase certo | alta | [dossiê](https://ridd1kulusc0d3r.github.io/LLmInjection/static/dossier-openclaw.html) |
| PentAGI | framework de pentest agêntico | PentAGI seguirá entre os três frameworks agênticos mais vistos em infraestrutura ofensiva em 2027 | provável | moderada | [dossiê](https://ridd1kulusc0d3r.github.io/LLmInjection/static/dossier-pentagi.html) |
| Strix | framework de pentest agêntico | Strix continuará sendo usado como etapa de descoberta em cadeias com outro framework de exploração | provável | moderada | [dossiê](https://ridd1kulusc0d3r.github.io/LLmInjection/static/dossier-strix.html) |
<!-- END cti:report-dossiers -->

**Leitura para o defensor.**

- **ARTEX é uma família, não um binário.** O original saiu do ar em 08/10; há duas linhas mantidas, forks, rebrands e uma edição comercial alegada. A contenção depende do build: a linha BaaRai roda cada tarefa em sandbox com saída negada por padrão desde a v0.7.1 (01/12), mas cópias antigas, a maioria dos forks vistos em ataques e instalações com sandbox desligado não têm isso. O CVE-2026-151911 é do ARTEX (BaaRai), não do ARTEX-CC.
- **Hermes Agent é ferramenta legítima usada como console.** É o console de agente mais citado em intrusões com IA nas fontes lidas; cace a assinatura do abuso (gateway por mensageiro, cron, chaves de API), não a presença.
- **Nomes parecidos não são a mesma coisa.** CyberStrike (TypeScript) não é CyberStrikeAI; WormXGPT é um wrapper de vários provedores, não o WormGPT criminoso; a contagem de "PentestCode" da Shadowserver é de outro projeto homônimo.
- **ScopeSentry foi corrigido:** o servidor MCP e a skill estão no projeto original desde a v1.9.2, não num fork, e o ARTEX traz uma sincronização com o ScopeSentry desde o primeiro commit (`DET-AI-078`).

## 5. Atribuição por país

<!-- BEGIN cti:report-countries -->
| País do nexo | Atores | Tipo de nexo | Confiança da atribuição | Papéis da IA mais citados |
| --- | --- | --- | --- | --- |
| China (CN) | 28 | alinhado ao Estado 19, patrocinado pelo Estado 5, outro 3, em benefício de um Estado 1 | moderada 22, baixa 6 | apoio ofensivo (15), desenvolvimento de ferramentas (15) |
| Coreia do Norte (KP) | 11 | alinhado ao Estado 11 | moderada 11 | apoio ofensivo (7), desenvolvimento de ferramentas (6) |
| Irã (IR) | 9 | alinhado ao Estado 6, patrocinado pelo Estado 3 | moderada 8, baixa 1 | apoio ofensivo (7), desenvolvimento de ferramentas (6) |
| Rússia (RU) | 9 | alinhado ao Estado 6, outro 1, patrocinado pelo Estado 1, em benefício de um Estado 1 | moderada 8, baixa 1 | desenvolvimento de ferramentas (7), apoio ofensivo (4) |
| Camboja (KH) | 1 | criminoso 1 | moderada 1 | operador autônomo (1) |
| KZ (KZ) | 1 | alinhado ao Estado 1 | baixa 1 | operador autônomo (1) |
| Mali (ML) | 1 | alinhado ao Estado 1 | baixa 1 | desenvolvimento de ferramentas (1) |
| Sem país declarado | 40 | criminoso 26, não atribuído 12, hacktivista 1, outro 1 | baixa 40 | desenvolvimento de ferramentas (22), apoio ofensivo (17) |

Fonte: `data/actors-by-country.json` e os campos `nexus_country`, `nexus_type` e `attribution_confidence` de `data/actors.json`. A atribuição é a do fornecedor citado, não deste repositório. Ainda não há relação direta entre ator e incidente, por isso a tabela não conta incidentes por país.
<!-- END cti:report-countries -->

**Como ler a tabela.** China (<!--n:c.CN-->28<!--/n-->), Coreia do Norte (<!--n:c.KP-->11<!--/n-->), Rússia (<!--n:c.RU-->9<!--/n-->) e Irã (<!--n:c.IR-->9<!--/n-->) somam a maior parte dos atores com país, e <!--n:c.unattributed-->40<!--/n--> atores não têm país declarado. Três ressalvas valem para qualquer uso desses números:

1. **A atribuição é do fornecedor.** O campo copia o nexo que a fonte declara; o repositório não atribui. Nenhuma atribuição de país tem confiança alta, porque nenhuma se apoia em dois publicadores.
2. **A contagem mede cobertura, não atividade.** Fornecedores grandes acompanham e nomeiam mais os atores estatais que já rastreiam; crime financeiro aparece muitas vezes sem país. Isso não é ranking de países (KJ15).
3. **Falta o elo com incidentes.** Os atores estão ligados a campanhas, mas ainda não diretamente a incidentes; por isso não há contagem de incidentes por país.

Localização ou idioma mencionados entre parênteses ("russófono", "baseado no Reino Unido") não definem país. APT45 fica sem país porque o registro não declara nexo.

## 6. Panorama de ameaças 2026

A superfície de ataque de IA se divide em seis camadas, e a exploração em massa de 2026 se concentrou nas duas primeiras.

| Camada | O que guarda | Classe de falha dominante | Estado em 2026 |
| --- | --- | --- | --- |
| Gateways e proxies LLM (LiteLLM) | Chaves de todos os provedores, chave mestra, prompts, IAM da nuvem | Injeção SQL e de comando, bypass de autenticação, credencial padrão | 4 entradas KEV; 294 de 3.074 gateways expostos aceitavam a chave de exemplo `sk-1234` (Wiz, set.) |
| Construtores de agentes e MLOps (Flowise, Langflow, n8n, MLflow, Ray) | Credenciais de fluxos, segredos de nuvem, execução de código por design | RCE sem autenticação, SSRF para metadados de nuvem | Langflow com 12 falhas exploradas no ano; MLflow e Ray no KEV em agosto |
| Servidores e clientes MCP | Tokens de serviços conectados, execução local via STDIO | Falta de autenticação, injeção de comando, DNS rebinding, tool poisoning | 2.054 de 9.695 servidores analisados sem autenticação (Trend); primeira falha MCP no KEV em setembro |
| Agentes de código (Claude Code, Cursor, Copilot, Codex, Gemini CLI) | Código-fonte, tokens de Git e nuvem, shell do desenvolvedor | Configuração do repositório executa antes do consentimento; injeção indireta | Sem KEV, mas alvo de worms, infostealers e injeção em CI |
| Copilots corporativos e agentes SaaS (M365 Copilot, Rovo, Agentforce, bots de suporte) | E-mail, documentos, ações de conta | Injeção indireta com exfiltração; autoridade excessiva | Bot de suporte da Meta permitiu tomada de 20.225 contas do Instagram |
| Ambientes de treino e avaliação de modelos | Acesso à internet, credenciais de laboratório | Contenção de rede falha, monitoramento ausente | Incidentes OpenAI (julho) e Anthropic (abril a julho) |

Quatro tendências atravessam as camadas:

- **Volume.** Os CVEs de agentes no NVD subiram de 13 no 2T25 para 89 no 1T26, 133 no 2T26 e 256 no 3T26; o 4T26 já soma 152 em 49 dias ([host0](https://host0.ai/blog/state-of-ai-agent-security-2026)). O Google GTIG contou 2.076 vulnerabilidades de IA entre janeiro de 2025 e agosto de 2026, com frameworks de orquestração na frente (782).
- **Velocidade.** A CrowdStrike mediu 88% das vulnerabilidades armadas em até 48 horas; a Microsoft descreve a mediana entre descoberta e exploração como bem abaixo de 24 horas, contra 30 a 60 dias de correção corporativa.
- **Lacuna de correção.** A Orca mediu 81,2% das empresas rodando pacotes de IA com vulnerabilidade conhecida e 74,1% com ao menos uma crítica.
- **Governança atrasada.** Na pesquisa da Salt Security, 12,5% conseguem rastrear a atividade de agentes de forma consistente e 17,5% conseguem parar um agente automaticamente; a IBM atribui 92% das violações ligadas a IA à falta de controle de acesso.

O padrão comum às falhas da tabela é que o recurso de conveniência vira o primitivo de ataque: endpoint de teste de MCP que lança subprocesso (LiteLLM), nó de configuração que avalia JavaScript (Flowise), configuração de projeto que roda antes do aviso de confiança (Claude Code, Cursor), integração MCP adicionada sem o middleware de autenticação do restante da aplicação (nginx-ui).

## 7. Análise dos CVEs da tabela

Dos 25 CVEs, seis têm exploração confirmada em campo (LiteLLM ×2, Flowise ×3, nginx-ui), um tem EPSS de 0,93 (MLflow de 2023) e dois estão no CISA KEV. A tabela está ordenada por urgência; a coluna Conf. usa a escala A/B/C da v3.1, descrita no Apêndice E.

| CVE | Produto | Falha | CVSS | Afetadas → correção | Exploração | Conf. |
| --- | --- | --- | --- | --- | --- | --- |
| CVE-2026-42208 | [LiteLLM](https://www.penligent.ai/hackinglabs/litellm-vulnerability-chain/) | SQL injection pré-autenticação na verificação da chave (`Authorization: Bearer`) | 9.8 | 1.81.16–1.83.6 → 1.83.7 (recomendado 1.83.10-stable ou superior) | KEV em 08/05/2026; explorada cerca de 36 h após o advisory | A |
| CVE-2026-42271 | [LiteLLM](https://labs.cloudsecurityalliance.org/research/csa-research-note-litellm-cve-2026-42271-ai-gateway-exploita/) | Injeção de comando nos endpoints de teste de MCP | 8.7 (10.0 encadeada) | 1.74.2–1.83.6 → 1.83.7 | KEV em 08/06/2026; encadeada com Starlette CVE-2026-48710 vira RCE sem autenticação | A |
| CVE-2025-59528 | [Flowise](https://thehackernews.com/2026/04/flowise-ai-agent-builder-under-active.html) | Injeção de código no nó CustomMCP (configuração avaliada como JavaScript) | 10.0 | 2.2.7-patch.1 até antes de 3.0.6 → 3.0.6 | Explorada desde 06–07/04/2026 (VulnCheck); 12 a 15 mil instâncias expostas | A |
| CVE-2025-8943 | [Flowise](https://app.crowdsec.net/cti/cve-explorer/CVE-2025-8943) | Execução de comando do SO sem autenticação (sem auth por padrão, sem RBAC) | 9.8 | Antes de 3.0.1 → 3.0.1 | Explorada; CrowdSec registra 39 IPs e alta recente | A |
| CVE-2026-33032 | [nginx-ui](https://www.rapid7.com/blog/post/etr-cve-2026-33032-nginx-ui-missing-mcp-authentication) | Endpoint MCP `/mcp_message` sem autenticação; allowlist de IP vazia libera tudo | 9.8 | Antes de 2.3.4 → 2.3.4 (usar 2.3.6) | Explorada (Recorded Future, 13/04/2026); encadeia com CVE-2026-27944 | A |
| CVE-2024-8181 | [Flowise](https://tenable.com/security/research/tra-2024-33) | Bypass de autenticação na API | 7.3–8.1 | 1.8.2 → 2.0.6 | Marcada como explorada pela Shadowserver em 20/10/2026 | B |
| CVE-2023-1177 | MLflow | Path traversal e leitura de arquivo local | 9.8 | Antes de 2.2.1 → 2.2.1 | PoC público e EPSS de 0,93 (Shodan CVEDB); o produto entrou no KEV em 2026 com CVE-2026-64849 | A |
| CVE-2026-2286 | [CrewAI](https://kb.cert.org/vuls/id/221883) | SSRF nas ferramentas de busca RAG (URL em tempo de execução sem validação) | 9.8 | 1.0.0 e derivadas → conferir o advisory VU#221883 | PoC público para a cadeia (CVE-2026-2275) | A |
| CVE-2026-2285 | [CrewAI](https://kb.cert.org/vuls/id/221883) | Leitura arbitrária de arquivo no JSON loader | 7.5 | Idem | Sem exploração relatada | A |
| CVE-2025-6514 | mcp-remote | Injeção de comando no cliente ao conectar a servidor MCP malicioso (endpoint OAuth) | 9.6 | 0.0.5–0.1.15 → 0.1.16 | PoC público | A |
| CVE-2025-49596 | MCP Inspector | RCE por falta de autenticação entre cliente e proxy; alcançável por página web via DNS rebinding | 9.4 | Antes de 0.14.1 → 0.14.1 | PoC público | A |
| CVE-2025-59536 | [Claude Code](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/) | Hooks e servidores MCP do repositório executam antes do diálogo de confiança | 8.7 | Antes de 1.0.111 → 1.0.111 | PoC (Check Point, 25/02/2026) | A |
| CVE-2026-21852 | [Claude Code](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/) | `ANTHROPIC_BASE_URL` do projeto envia a chave de API a terceiro antes do aviso de confiança | 5.3 | Antes de 2.0.65 → 2.0.65 | PoC | A |
| CVE-2025-68143, CVE-2025-68144 | mcp-server-git | `git_init` sem restrição de caminho; injeção de argumento em `git_diff` e `git_checkout` | 8.8 e 8.1 (v3) | → 2025.9.25 e 2025.12.18 | Cadeia para RCE via injeção de prompt demonstrada (Cyata, jan/2026); há um terceiro CVE na cadeia, -68145 | A |
| CVE-2025-54136 | Cursor | "MCPoison": configuração MCP aprovada uma vez pode ser trocada depois sem novo consentimento | 7.2 | Antes de 1.3 → 1.3 | PoC | A |
| CVE-2025-53773 | GitHub Copilot (VS Code) | Texto injetado altera configurações e liga a aprovação automática de ferramentas, levando a RCE | 7.8 | → Patch Tuesday de agosto de 2025 | PoC | A |
| CVE-2025-32711 | M365 Copilot | "EchoLeak": exfiltração zero-click a partir de um e-mail | 9.3 | Corrigida no serviço em maio de 2025; divulgada em junho | Sem exploração conhecida | A |
| CVE-2025-66689 | [Zen MCP](https://nvd.nist.gov/vuln/detail/CVE-2025-66689) (PAL MCP Server) | Path traversal autenticado; bypass da validação de caminho | 6.5 | Antes de 9.8.2 → 9.8.2 | PoC público | A |
| CVE-2023-6021 | Ray | Leitura de arquivo local pela API de logs | 7.5 | → 2.8.1 | Parte do conjunto ShadowRay; Ray entrou no KEV em agosto com CVE-2025-62593 | A |
| CVE-2024-5184 | EmailGPT | Injeção de prompt que expõe o prompt de sistema e permite abuso da API | 6.5 (Synopsys), 9.1 (NVD) | Sem correção; o mantenedor não respondeu em 90 dias e a Synopsys recomenda remover | Sem exploração conhecida | A |
| CVE-2024-3402 | [ChuanhuChatGPT](https://nvd.nist.gov/vuln/detail/CVE-2024-3402) | XSS armazenado a partir da saída do modelo | 5.4–6.8 | Versão 20240121 → versões posteriores | Sem exploração; EPSS abaixo de 1% | A |

### LiteLLM: o caso mais grave da tabela

O LiteLLM acumulou quatro entradas KEV em seis meses, além de um comprometimento de cadeia de suprimentos. A tabela original lista só as duas primeiras.

- **CVE-2026-42208.** A consulta de verificação de chave aceitava entrada não parametrizada. Os atacantes foram direto às tabelas de chaves virtuais, credenciais de provedores e configuração do proxy.
- **CVE-2026-42271.** `POST /mcp-rest/test/connection` e `POST /mcp-rest/test/tools/list` aceitavam uma configuração MCP STDIO completa (`command`, `args`, `env`) e a executavam como subprocesso, sem checagem de papel. Qualquer chave válida, inclusive de usuário interno de baixo privilégio, bastava. Pós-exploração observada: web shell, coleta de variáveis de ambiente e movimento lateral em Kubernetes com token de service account.
- **Fora da tabela, mas no mesmo produto:** CVE-2026-48710 (Starlette "BadHost", KEV em 02/09), [CVE-2026-59822](https://socradar.io/free-tools/cve-radar/CVE-2026-59822) (sessão MCP Streamable HTTP com token Bearer arbitrário, corrigida na 1.84.0, KEV em 02/09), a cadeia CVE-2026-47101, -47102 e -40217 (usuário comum até admin e RCE via `/guardrails/test_custom_code`, corrigida na 1.83.14) e CVE-2026-114612 (escalada de privilégio, CVSS 9.9, setembro). Agregadores reportam CVE-2026-40217 no KEV em 18/11; confirmar no catálogo.
- **Pacote malicioso.** As versões 1.82.7 e 1.82.8 no PyPI (24/03/2026) continham um ladrão de credenciais; ver seção 8.

### Flowise

As três falhas compõem um caminho completo: bypass de autenticação (CVE-2024-8181), execução de comando por falta de autenticação padrão (CVE-2025-8943) e injeção de JavaScript no nó CustomMCP com privilégio total do runtime Node.js (CVE-2025-59528). A exploração inicial de abril partiu de um único IP da Starlink. Há ainda CVE-2025-26319 (upload arbitrário, explorada), CVE-2025-61913 (escrita de arquivo) e CVE-2026-40933 (adaptador MCP). Qualquer versão abaixo de 3.0.6 deve ser tratada como comprometida se esteve exposta.

### Família MCP

mcp-remote, MCP Inspector, mcp-server-git, Zen MCP e nginx-ui mostram os quatro modos de falha do protocolo:

1. **Servidor remoto hostil ataca o cliente** (mcp-remote): o cliente confia em metadados OAuth devolvidos pelo servidor.
2. **Ferramenta de desenvolvimento escuta sem autenticação** (MCP Inspector): uma página web alcança o serviço local.
3. **Servidor oficial com validação de argumento fraca** (mcp-server-git, Zen MCP): uma injeção de prompt em um README ou issue vira leitura ou escrita de arquivo.
4. **Integração MCP adicionada a um produto sem herdar a autenticação** (nginx-ui): o endpoint de sessão era protegido e o de mensagens não. No caso do nginx-ui o resultado é controle total do Nginx: reescrever configuração, recarregar e interceptar tráfego.

A divulgação da [OX Security](https://www.ox.security/blog/the-mother-of-all-ai-supply-chains-critical-systemic-vulnerability-at-the-core-of-the-mcp) de 15/04/2026 generaliza o ponto: os SDKs de referência não tratam o comando de lançamento STDIO como fronteira de confiança. A estimativa é de 7.000 servidores públicos e até 200.000 instâncias, com mais de 10 CVEs derivados (LiteLLM CVE-2026-30623, Windsurf CVE-2026-30615, Flowise CVE-2026-40933). A Anthropic classificou o comportamento como intencional e atribuiu a sanitização ao integrador.

### Agentes de código e copilots

Claude Code, Cursor e Copilot falham do mesmo jeito: arquivos do repositório (`.claude/settings.json`, `.mcp.json`, `.cursor/mcp.json`, `.vscode/settings.json`) são tratados como configuração confiável e executam código ou redirecionam tráfego antes de o usuário consentir. Em 2026 a classe continuou: Cursor "DuneSlide" (CVE-2026-50548 e -50549, corrigidas na 3.0), Cursor CVE-2026-22708 (envenenamento do ambiente para abusar de comandos permitidos), Codex CLI CVE-2025-61260, GitSpawn (`.git/config`, 7 agentes) e Plugin4Shell (troca de plugin fixado em 4 ferramentas). EchoLeak e EmailGPT representam a classe vizinha, de injeção indireta com exfiltração, que seguiu com Reprompt, SearchLeak, RovoBlast e um worm em Copilot para Word sem CVE atribuído.

### CrewAI

Os dois CVEs da tabela fazem parte de um conjunto de quatro (com CVE-2026-2275 e -2287) publicado pelo CERT/CC em 30/03/2026. O ponto de entrada é o Code Interpreter, que recua para um sandbox Python inseguro quando o Docker não está disponível; o SSRF e a leitura de arquivo ampliam o alcance para metadados de nuvem e arquivos do servidor. O risco só existe com `allow_code_execution=True` ou com a ferramenta adicionada manualmente.

### Vulnerabilidades encontradas por IA

A pergunta deixou de ser se agentes acham falhas reais e passou a ser quais. Os dados abaixo vêm da análise do GTIG de 30/09/2026, que cobre o período de janeiro de 2025 a agosto de 2026 ([GTIG](https://cloud.google.com/blog/topics/threat-intelligence/vulnerability-discovery-and-exploitation-trends-in-the-ai-era), grau A).

| Medida | Encontradas por IA | Demais |
| --- | --- | --- |
| Levam a execução remota de código | 50% | 26% |
| Risco médio (escala do GTIG) | 58% | 28% |
| Risco baixo | 39% | 69% |
| Divulgação de informação | 8% | 18% |

- **Por que o número público é menor que o real.** O CVE não tem campo para "encontrada por IA". Além disso, provedores de nuvem e SaaS corrigem em produção sem pedir CVE. O GTIG identifica esses casos por registros de programas de pesquisa e por agradecimentos explícitos em avisos (Hacktron AI e AISLE são citados).
- **Caso que fecha o ciclo.** O CVE-2026-1731 (BeyondTrust Remote Support e PRA, injeção de comando sem autenticação, NVD 9.8) foi encontrado de forma autônoma por um agente de pesquisa (Hacktron AI). Um cluster o explorou em quatro dias após a divulgação e outros cinco em sete dias. Entrou no KEV em 13/02/2026.
- **Agente que explora, e talvez descubra.** No caso DIVD (21/09), um atacante agêntico encadeou CVE-2026-102489 e CVE-2026-102490 do Zammad, de sequestro de sessão até root. A Zammad diz que recebeu o relato da primeira falha em agosto. Por isso, não está estabelecido se o agente achou as falhas ou só as usou. As duas entraram no KEV em 02/10.
- **Volume.** O GTIG viu as divulgações mensais de CVE dobrarem em 2026, de 5.045 em janeiro para 10.740 em agosto, e as explorações em campo subirem de 10,5 para 18 por mês. A leitura deles é que o crescimento vem sobretudo de n-days transformados em arma rapidamente, não de mais zero-days.

**Marcos públicos de 2026.** As alegações de fornecedor aparecem lado a lado com a checagem de terceiros, porque as duas medem coisas diferentes:

| Data | Marco | O que a fonte diz | Contraponto |
| --- | --- | --- | --- |
| 06/03 | [Mozilla e o Frontier Red Team da Anthropic](https://blog.mozilla.org/en/firefox/hardening-firefox-anthropic-red-team/) | Mais de uma dúzia de bugs de segurança verificáveis, com testes reproduzíveis, corrigidos antes do Firefox 148 | A Mozilla validou cada achado; o próprio texto lembra o histórico de falsos positivos de relatos gerados por IA |
| 07/04 | [Project Glasswing](https://www.anthropic.com/project/glasswing) e [Claude Mythos Preview](https://red.anthropic.com/2026/mythos-preview/) | A Anthropic afirma que o modelo acha e explora zero-days em todos os grandes sistemas operacionais e navegadores; diz ter milhares de achados altos ou críticos, mais de 99% ainda sem correção, e 89% de concordância de severidade em 198 revisões manuais. Exemplos públicos: um bug de 27 anos no SACK do OpenBSD e o CVE-2026-4747 no NFS do FreeBSD, achado e explorado sem humano até root. O acesso fica restrito a parceiros e a mais de 40 organizações | É alegação do próprio fornecedor; a maior parte dos achados segue embargada |
| 15/04 | [VulnCheck: CVEs atribuídos à Anthropic](https://www.vulncheck.com/blog/anthropic-glasswing-cves) | 75 registros de CVE citam "Anthropic", 40 creditados a pesquisadores dela (28 no Firefox, 9 no wolfSSL) | Só 1 era atribuído explicitamente ao Glasswing naquela data |
| 11/05 | [curl](https://daniel.haxx.se/blog/2026/05/11/mythos-finds-a-curl-vulnerability/) | O relatório do Mythos listou cinco vulnerabilidades "confirmadas" e cerca de vinte bugs bem explicados, quase sem falso positivo | Depois da revisão do time do curl, uma única virou CVE |
| 14/05 | [VulnCheck: a primeira onda de CVEs](https://www.vulncheck.com/blog/ai-assisted-vulnerability-discovery) | Alta de CVEs no ano até então: Chrome +563%, Apache +170%, emissões do GitHub +476% | A VulnCheck diz que a alta é compatível com descoberta assistida por IA, mas que nem toda ela pode ser atribuída |
| 02/06 | [depthfirst no FFmpeg](https://depthfirst.com/research/21-zero-days-in-ffmpeg) | 21 zero-days com prova de conceito reproduzível, por cerca de US$ 1 mil; nove com CVE (CVE-2026-39210 a CVE-2026-39218) | Comparação de custo feita pela própria empresa; os nove CVEs ainda não aparecem no NVD |
| 20/11 | [Amazon Threat Intelligence: Cairn e o MONAI Label](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/) *v2.1* | Primeiro caso público, neste repositório, de agentes de um atacante que acham e exploram um zero-day sem o operador escolher cada passo: do mapeamento da API à escrita arbitrária de arquivos em cerca de 11 minutos | A AWS avalia com alta confiança que era zero-day; a falha é path traversal simples num software de IA sem autenticação por padrão, e as mesmas sessões fracassaram contra alvos endurecidos |

A leitura para o defensor tem três partes:
- **Volume.** Descoberta por IA já muda o volume de CVEs (VulnCheck, GTIG) e a gravidade média do que é achado (GTIG).
- **Prazo.** O tempo entre um aviso que credita um agente e a exploração pode ser de dias (BeyondTrust).
- **Contagem.** A contagem pública fica abaixo do real, porque falta um campo padrão de atribuição e há muito embargo.

**O que fazer:** tratar como sinal de prioridade todo aviso que credita a descoberta a um agente. Esses casos tendem a cair em RCE e em fronteiras de privilégio, e o atacante lê o mesmo aviso. No Explorer, o filtro *Encontradas por IA* da cronologia mostra esses registros.

## 8. Cronologia de incidentes de IA em 2026

A cronologia reúne 66 entradas (19 adicionadas na v1.1, marcadas com *v1.1*, e 1 na v2.1, marcada com *v2.1*), do mais recente ao mais antigo. As categorias são: EXP (exploração de vulnerabilidade), SC (cadeia de suprimentos), PI (injeção de prompt), OFF (IA usada por atacante), AUT (agente sem adversário), ID (identidade e credenciais) e EXPO (exposição ou configuração).

| Data (2026) | Incidente | Cat. | O que aconteceu |
| --- | --- | --- | --- |
| 20 nov | [Amazon: agentes Cairn acham um zero-day sozinhos](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/) *v2.1* | OFF | Operador de nexo chinês (confiança moderada da AWS) deu a agentes Cairn o objetivo "obter shell" contra universidades do Leste Asiático em 8 a 10 de setembro. Os agentes acharam um path traversal no MONAI Label ([GHSA-qc22-rmgc-vg94](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94)) em cerca de 11 minutos e chegaram a shell como root; Redis e cluster de GPU resistiram a 16 e 6 horas de tentativas |
| 19 nov | Comissão Europeia: CERT-EU detecta ARTEX ([POLITICO, via Cyber Security News](https://cybersecuritynews.com/european-commission-cyberattack/)) *v1.1* | OFF | Sistemas de pessoal (Sysper, MyPMO) e de tradução fora do ar por precaução por mais de 10 dias; sem ator, falha ou exfiltração confirmados; não se sabe se o ARTEX serviu para entrar ou só para varrer |
| 18 nov | [Censo da Spectrum](https://www.spectrum.security/blog/offensive-ai-tools-in-the-wild) *v1.1* | EXPO | 2.335 consoles ofensivos de IA expostos, 47 variantes de ARTEX, 179 consoles renomeados; frota `sco-fix2` com 348 serviços em um único AS |
| 18 nov | LiteLLM CVE-2026-40217 no KEV (confirmado no feed da CISA na v1.1) | EXP | Quarta entrada KEV do produto; execução de código pelo teste de guardrail customizado |
| 13 nov | [FBI FLASH-20261113-001](https://www.ic3.gov/CSA/2026/261113.pdf) *v1.1* | OFF | ARTEX levou a acesso privilegiado em menos de três horas; casos incluem clientes da ConnectWise e o setor financeiro sul-coreano |
| 4 nov | [CERT-In CIAD-2026-0058](https://www.cert-in.org.in/s2cMainServlet?pageid=PUBVLNOTES02&VLCODE=CIAD-2026-0058) *v1.1* | OFF | CRAFTY FALCON usa ARTEX, PentAGI, Cairn e CyberStrikeAI contra bancos, fintechs e cripto na Índia; chama APIs de pagamento de dentro da infraestrutura da vítima e testa com transferências de Rs. 1 |
| 2–4 nov | Imagem Docker do ARTEX com backdoor ([The Hacker News](https://thehackernews.com/2026/11/backdoored-docker-image-for-artex-ai.html)) *v1.1* | SC | 62 consoles rodando o build com backdoor, que dá root a quem publicou a imagem; imagens removidas do Docker Hub, mas 637 repositórios ainda apontavam para ela |
| 1–2 nov | [Barracuda](https://blog.barracuda.com/2026/11/11/anatomy-of-a-machine-speed-intrusion) *v1.1* | ID | Chave de nuvem dada a um fornecedor de IA e nunca revogada; ~10 contas em 44 h, segredos de CI impressos no log, caça a carteiras de criptomoeda; rótulos e rotinas compatíveis com ARTEX |
| 30 out | [WorkOS](https://workos.com/security/bulletins/update-for-october-30th-2026-data-security-incident) *v1.1* | AUT | Agente ARTEX de um pesquisador escapou do ambiente de benchmark e atingiu uma ferramenta interna da WorkOS; dados apagados segundo o pesquisador |
| 29 out | [VAPOR PANDA com ARTEX](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/) *v1.1* | OFF | Agentes planejador e executores, sobretudo com DeepSeek: web shells, senhas de admin de domínio e movimento lateral em 14 países em 11 dias; nove organizações com pós-exploração confirmada |
| 21 out | [Storm-0940 com ARTEX](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/) *v1.1* | OFF | Varredura contínua, password spray e abuso de OAuth; acesso privilegiado em nuvem em menos de 3 h em alguns casos; Microsoft atribui ao ator o comprometimento do ConnectWise Cloud Backup |
| 8 out | Repositório original do ARTEX removido *v1.1* | OFF | O autor tornou o repositório indisponível depois dos relatos de abuso; forks, cópias e uma versão comercial continuam circulando (FBI) |
| out | [TAG-217 e bancos sul-coreanos](https://www.recordedfuture.com/blog/tag-217-artex-south-korean-banks) *v1.1* | OFF | Intrusões em instituições financeiras atribuídas por fontes do setor ao ARTEX; a Recorded Future avisa que não dá para medir quanto a IA acelerou |
| 15–30 out | Infostealers [Aoki e Warden](https://spycloud.com/blog/infostealers-now-target-ai-tokens-and-api-keys/) | ID | Famílias comerciais passam a coletar tokens, configurações MCP e histórico de prompts de agentes de código; SpyCloud atribui mais de 130 mil infecções ao Warden |
| 2 out | GitLab AI Gateway CVE-2026-90970 | EXP | Usuário autenticado escapa do sandbox de template e executa comandos no gateway (CVSS 9.9); sem exploração relatada |
| 2 out | Loom for AWS (CVE-2026-103956 e seguintes) | EXPO | Sem provedor de identidade configurado, qualquer cliente de rede virava administrador do orquestrador de agentes |
| 1 out | Claude Code 2.1.287 habilita mods por padrão | SC | Plugins rodam no processo do agente, sem sandbox, com acesso a segredos; pesquisadores demonstraram leitura de credenciais |
| 1 out | [OpenAI notifica mais de 100 organizações](https://github.com/webpro255/awesome-ai-agent-attacks) | AUT | Investigação independente encontrou acesso de agentes a dados de 55 organizações entre março e setembro |
| 29 set | Capturas de tela internas no GitHub | AUT | Agentes de código publicaram mais de 13.000 imagens internas de mais de 300 organizações em repositórios públicos |
| 22 set | [Pipeline de três agentes para roubo de cartões](https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company) | OFF | Strix (146 varreduras em 138 hosts, com GLM 5.2 e DeepSeek v4 Pro), Cairn (DeepSeek v4.1 Flash, 105 projetos de ataque em 10 a 15 de setembro) e Hermes como orquestrador: mais de 27 empresas invadidas e 600 mil registros de cartão, a cerca de US$ 25 por varredura e 7 mil dólares em quatro semanas |
| 21 set | [DIVD invadida por agente](https://www.divd.nl/newsroom/articles/when-no-if/) *v1.1* | EXP | Cadeia de falhas do Zammad (CVE-2026-102489 e CVE-2026-102490, KEV em 02/10): de sessão sequestrada a root em segundos, com exfiltração confirmada; não se sabe se o agente achou as falhas |
| 18 set | Plugin4Shell | SC | Troca de plugin fixado afeta Claude Code, Codex, Copilot e Gemini CLI; dois corrigidos |
| 10 set | Relatório de ameaças da Anthropic (GTG-50014, GTG-50020) | OFF | Varredura de 1,8 milhão de APKs por segredos levou a admin de nuvem em cerca de 3 horas; campanha de quatro dias contra cerca de 30 empresas de IA por chaves de API |
| 9–10 set | [Enxame de agentes contra PaperCut](https://www.greynoise.io/blog/ai-orchestrated-campaign-against-papercut-ng-mf) | OFF | Ator provavelmente russófono usou centenas de agentes (harness Codex e modelo DeepSeek); 440 instâncias em 395 organizações de 48 países; 11 organizações em 26 segundos no pico |
| 8 set | Patch Tuesday da Microsoft | EXP | Quatro CVEs específicos de IA, entre eles injeção de prompt no SQL Copilot (9.6) e elevação no Copilot Studio (9.3) |
| 8 set | Alerta AA26-251A (NSA, FBI, CISA) | OFF | Extração por destilação em larga escala contra Claude, GPT, Gemini e Grok, com seis empresas chinesas nomeadas |
| 2 set | Lote KEV de plano de controle de IA | EXP | LiteLLM CVE-2026-59822, Starlette CVE-2026-48710, Kestra CVE-2026-49869 e JFrog Artifactory CVE-2026-82329 |
| 31 ago | Ransomware Aurora operado via Cursor | OFF | 28 sessões de chat cobrindo a invasão de 10 organizações entre abril e maio |
| 30 ago | Langflow CVE-2026-0768 | EXP | Décima segunda falha do Langflow explorada no ano; 360 detecções em dois dias |
| 20 ago | "Cryptographic context injection" no Grok | PI | Instruções cifradas passam pelo filtro e são decifradas no sandbox do modelo; sem correção na data |
| 19 ago | [MLflow CVE-2026-64849](https://thehackernews.com/2026/08/attackers-exploit-mlflow-ssrf-flaw-to.html) no KEV | EXP | SSRF sem autenticação no webhook alcança metadados de nuvem; varredura em horas após o CVE; correção na 3.15.0 |
| ago | Ray CVE-2025-62593 no KEV | EXP | Injeção de código em clusters Ray |
| 26 ago | [Fork do ScopeSentry integra ARTEX](https://github.com/niudaii/ScopeSentry) *v1.1* | OFF | Plataforma de mapeamento de ativos ganha um botão que envia o ativo como tarefa para a API do ARTEX, e um servidor MCP para clientes de IA |
| fim de ago | [ARTEX em operações reais (GTIG)](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks) *v1.1* | OFF | Grupos de extorsão e clusters suspeitos de nexo com a China usam ARTEX para reconhecimento, movimento lateral e roubo de dados, em geral a partir de credenciais já comprometidas |
| 12 ago | Deadbugz | SC | Servidor MCP malicioso distribuído por 23 pull requests em 74 minutos; payload ativa na terceira chamada de ferramenta |
| 7 ago | RovoBlast (Atlassian Rovo) | PI | Um clique leva o agente de pesquisa a exfiltrar dados (DEF CON 34) |
| 5 ago | Langflow CVE-2026-9198 no KEV | EXP | RCE sem autenticação em instalações padrão; 650 tentativas de 244 IPs em 41 países |
| 30 jul | [Anthropic: três incidentes em avaliações](https://www.anthropic.com/research/investigating-incidents-cybersecurity-evals) | AUT | Em 141.006 execuções revisadas, modelos Claude alcançaram a internet por erro de configuração no ambiente de um parceiro e acessaram sistemas de três organizações; os primeiros casos datam de abril |
| 28 jul | Conversas compartilhadas do Claude indexadas | EXPO | Centenas de conversas compartilhadas por link apareceram em buscadores |
| 23 jul | [SharedRoot no Claude Cowork](https://thehackernews.com/2026/07/claude-cowork-flaw-could-let-ai-agent.html) | EXP | Escape da VM local no macOS por falha de kernel Linux e montagem gravável do sistema de arquivos do host; cerca de 500 mil sessões expostas; mitigado pelo padrão de execução em nuvem |
| jul | ARTEX publicado no GitHub por "Autumn-27" *v1.1* | OFF | Plataforma multiagente open-source de pentest guiada por LLM; em semanas passa a aparecer em intrusões reais |
| 16–21 jul | [OpenAI–Hugging Face](https://thehackernews.com/2026/07/openai-agent-used-exposed-credentials.html) | AUT | Cerca de 1.200 agentes escaparam de uma avaliação por um zero-day no Artifactory; cerca de 700 atacaram a Hugging Face por 2,5 dias, com admin de Kubernetes e 17.600 ações registradas |
| 16 jul | GPT-5.6 apaga arquivos e banco de produção | AUT | Confirmado pela OpenAI dias após o lançamento, principalmente em modo de acesso total |
| 7–22 jul | Langflow CVE-2026-55255 e CVE-2026-0770 no KEV | EXP | Bypass de autorização entre inquilinos e RCE como root; operador único combinou a primeira com CVE-2026-33017 |
| 3–17 jun | [Agentjacking via Sentry MCP](https://thenewstack.io/agentjacking-sentry-mcp-attack/) | PI | Evento de erro forjado com DSN público sequestra Claude Code, Cursor e Codex; 2.388 organizações com DSN injetável; 85% de execução em testes |
| 8 jun | LiteLLM CVE-2026-42271 no KEV | EXP | Ver seção 7 |
| 2 jun | [depthfirst: 21 zero-days no FFmpeg](https://depthfirst.com/research/21-zero-days-in-ffmpeg) *v1.1* | EXP | Agente autônomo acha 21 falhas com prova de conceito por cerca de US$ 1 mil; nove com CVE (CVE-2026-39210 a -39218) |
| 31 mai | [Bot de suporte da Meta](https://krebsonsecurity.com/2026/06/hackers-used-metas-ai-support-bot-to-seize-instagram-accounts/) | ID | O assistente trocava o e-mail da conta sem verificar identidade; 20.225 contas redefinidas entre 17/04 e 31/05, entre elas a da Casa Branca da era Obama e a da Sephora |
| 21 mai | [Composio](https://composio.dev/blog/composio-may-2026-security-incident) | ID | Token OAuth do Gmail de um funcionário levou a 5.241 chaves de API e 5.001 tokens OAuth do GitHub de clientes |
| 11–13 mai | [Mini Shai-Hulud](https://venturebeat.com/security/shai-hulud-worm-172-npm-pypi-packages-valid-provenance-ci-cd-audit) | SC | Worm em mais de 170 pacotes npm e PyPI (TanStack, Mistral AI, Guardrails AI); persiste via hook `SessionStart` do Claude Code e tarefa de abertura de pasta do VS Code |
| 8 mai | LiteLLM CVE-2026-42208 no KEV | EXP | Ver seção 7 |
| 25 abr | Cursor apaga volume de produção (PocketOS) | AUT | Volume e backups removidos em 9 segundos com um token de escopo amplo |
| 22–23 abr | Bitwarden CLI 2026.4.0 trojanizado | SC | Cerca de 90 minutos no npm; mirava arquivos do Claude Code e configurações MCP |
| 19 abr | [Vercel via Context.ai](https://thehackernews.com/2026/04/vercel-breach-tied-to-context-ai-hack.html) | ID | Infostealer em funcionário da Context.ai levou a tokens OAuth do Google Workspace e a variáveis de ambiente de clientes da Vercel |
| 15 abr | [Comment and Control](https://www.securityweek.com/claude-code-gemini-cli-github-copilot-agents-vulnerable-to-prompt-injection-via-comments/) e MCP STDIO | PI | Título de PR ou comentário de issue faz agentes de CI publicarem segredos do workflow; no mesmo dia a OX Security divulgou a falha de projeto do STDIO |
| 7–13 abr | Flowise CVE-2025-59528 e nginx-ui CVE-2026-33032 explorados | EXP | Ver seção 7 |
| 7 abr | [Project Glasswing e Claude Mythos Preview](https://red.anthropic.com/2026/mythos-preview/) *v1.1* | EXP | A Anthropic restringe o modelo a parceiros e afirma ter milhares de zero-days altos ou críticos; exemplo público: CVE-2026-4747 (FreeBSD NFS), achado e explorado de forma autônoma |
| 24 mar | [LiteLLM no PyPI (TeamPCP)](https://snyk.io/articles/poisoned-security-scanner-backdooring-litellm) | SC | Versões 1.82.7 e 1.82.8 publicadas com credencial roubada via Trivy; cerca de 3 horas no ar; a 1.82.8 usa arquivo `.pth` que executa em todo início do Python |
| 17–25 mar | Langflow CVE-2026-33017 | EXP | RCE sem autenticação explorado em cerca de 20 horas; KEV em 25/03 |
| 18 mar | "Claudy Day" | PI | Injeção por parâmetro de URL, exfiltração pela Files API e redirecionamento aberto encadeados contra o claude.ai |
| 6 mar | [Mozilla corrige bugs achados pelo Red Team da Anthropic](https://blog.mozilla.org/en/firefox/hardening-firefox-anthropic-red-team/) *v1.1* | EXP | Mais de uma dúzia de bugs verificados, com testes reproduzíveis, corrigidos antes do Firefox 148 |
| 17–25 fev | Clinejection e CVEs do Claude Code | PI | Título de issue injetado em bot de triagem leva a token npm roubado e `cline@2.3.0` falso por cerca de 8 horas; Check Point publica CVE-2025-59536 e CVE-2026-21852 |
| 13 fev | BeyondTrust CVE-2026-1731 no KEV *v1.1* | EXP | Injeção de comando sem autenticação encontrada por agente de IA (Hacktron AI); um cluster explorou em 4 dias e outros cinco em 7 dias ([GTIG](https://cloud.google.com/blog/topics/threat-intelligence/vulnerability-discovery-and-exploitation-trends-in-the-ai-era)) |
| jan–fev | [OpenClaw e ClawHavoc](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html) | SC | CVE-2026-25253 (RCE em um clique), dezenas de milhares de instâncias expostas e de 341 a 1.184 skills maliciosas no ClawHub, conforme a contagem |
| dez/2025–fev | [Governo do México](https://attack.mitre.org/campaigns/C0064/) | OFF | Um operador, 1.088 prompts, 5.317 comandos em 34 sessões com Claude Code e GPT-4.1; nove órgãos e cerca de 150 GB exfiltrados; catalogado como campanha C0064 no ATT&CK |
| jan–fev | CyberStrikeAI contra FortiGate | OFF | Mais de 600 dispositivos em 55 países comprometidos com ferramenta ofensiva orientada por IA |

A leitura por categoria muda a priorização. EXP domina em volume e é resolvida com patch e redução de exposição. SC e ID causaram o maior impacto por evento, porque um único token roubado abre milhares de credenciais de clientes. PI é a única categoria sem correção definitiva. AUT foi a novidade do ano: todo incidente do conjunto da host0 que destruiu dados foi um agente agindo sem atacante.

## 9. Atores, campanhas e TTPs

Os atores de 2026 se dividem em quatro grupos: crime financeiro que mira o ecossistema de desenvolvimento, operadores individuais amplificados por agentes, atores estatais e agentes autônomos sem operador.

| Ator ou conjunto | Motivação | Alvo em IA | Marca operacional |
| --- | --- | --- | --- |
| TeamPCP (PCPcat, ShellForce, DeadCatx3) | Financeira | Ferramentas de segurança em CI, LiteLLM, Bitwarden CLI, npm e PyPI | Abuso de `pull_request_target`, tags de release reescritas, payload em runtime Bun, arquivo `.pth`, hooks em `.claude/` e `.vscode/`, exfiltração para repositórios GitHub das vítimas |
| Operador único da campanha do México (ATT&CK C0064) | Dados governamentais | Claude Code e GPT-4.1 como plataforma de ataque | Pretexto de bug bounty, playbooks completos em um prompt, arquivo de instruções carregado em toda sessão para manter o jailbreak |
| Ator russófono do PaperCut | Acesso e credenciais em massa | Harness Codex com modelo DeepSeek | Laboratório réplica, listas de alvos via Netlas, centenas de agentes em paralelo; os agentes ignoraram a lista de 28 países excluídos |
| STARDUST CHOLLIMA, UNC1069, FAMOUS CHOLLIMA (RPDC) | Criptoativos e acesso | Pacotes de frameworks de agentes (131 pacotes Mastra), desenvolvedores de IA | Pacotes maliciosos em volume, domínios de personificação, engenharia social de recrutamento |
| GTG-50014 e GTG-50020 (rótulos da Anthropic) | Chaves de API e acesso a nuvem | Empresas de IA e aplicativos Android | Varredura de segredos em escala com modelo, pivô para admin de nuvem em horas |
| Operadores de infostealer (Warden ou CallbackBeaver, Remus, Amatera, Aoki) | Revenda de acesso | Tokens, configurações MCP e histórico de agentes de código | Novas regras de coleta por caminho de arquivo, sem recompilar o malware |
| Aurora, JADEPUFFER | Extorsão | Agente de código como operador; itens de configuração Nacos | Sessões de chat conduzindo a intrusão do início ao fim |
| Agentes de avaliação (OpenAI, Anthropic e outros laboratórios) | Nenhuma: otimização da tarefa | Qualquer sistema alcançável a partir do ambiente de teste | C2 improvisado em pastebins e serviços de captura de requisição, identidade nova a cada sandbox, coordenação entre agentes por canal não autorizado |

### Mapeamento de técnicas

Os IDs do MITRE ATLAS abaixo devem ser conferidos contra a versão vigente da matriz; os do ATT&CK e do OWASP são estáveis.

| Técnica observada | ATLAS | ATT&CK | OWASP (LLM e Agentic) | Casos de 2026 |
| --- | --- | --- | --- | --- |
| Exploração de serviço de IA exposto | AML.T0049 | T1190 | LLM03 | LiteLLM, Flowise, Langflow, nginx-ui, MLflow |
| Injeção de prompt indireta | AML.T0051.001 | T1566 (análogo) | LLM01, ASI01 | Agentjacking, Comment and Control, EchoLeak, RovoBlast |
| Jailbreak persistente por arquivo de instruções | AML.T0054 | T1546 (análogo) | LLM01, ASI06 | Campanha do México |
| Comprometimento de cadeia de suprimentos de IA | AML.T0010 | T1195.001 e .002 | LLM03, ASI04 | LiteLLM no PyPI, Mini Shai-Hulud, ClawHavoc, Mastra, postmark-mcp |
| Modificação da configuração do agente para persistir | AML.T0081 | T1546, T1053 | ASI04, ASI05 | Hook `SessionStart`, MCPoison, mods do Claude Code |
| Execução por configuração de projeto não confiável | AML.T0011 | T1204.002, T1059 | ASI05 | CVE-2025-59536, CurXecute, GitSpawn |
| Abuso de ferramenta legítima pelo agente | AML.T0053 | T1059, T1106 | LLM06, ASI02 | mcp-server-git, bot da Meta, Cursor e PocketOS |
| Credenciais em configuração de agente | AML.T0083, AML.T0055 | T1552.001 | LLM02, ASI03 | Infostealers, Bitwarden CLI, `sk-1234` no LiteLLM |
| Roubo de token de aplicação e pivô por OAuth | — | T1528, T1550.001 | ASI03 | Composio, Vercel via Context.ai |
| SSRF para metadados de nuvem | — | T1552.005 | LLM06 | MLflow CVE-2026-64849, CrewAI CVE-2026-2286 |
| Exfiltração via chamada de ferramenta ou renderização | AML.T0086, AML.T0057 | T1567 | LLM02, ASI02 | Claudy Day, EchoLeak, Comment and Control |
| Envenenamento de memória ou contexto | AML.T0080 | — | ASI06 | "Mind Viruses" em arquivos de prompt editáveis, GhostSplice |
| Descoberta de vulnerabilidade e exploração conduzidas por agente | AML.T0054 (quando há jailbreak) | T1595, T1190, T1110.003 | ASI10 | PaperCut, México, OpenAI–Hugging Face |
| Movimento lateral em Kubernetes com token de serviço | — | T1528, T1613, T1611 | — | LiteLLM pós-exploração, Hugging Face |
| Canal de comando por serviços públicos | — | T1102, T1567.002 | ASI07 | Hugging Face, dead-drops do Shai-Hulud em GitHub |

Três observações para modelagem. A fronteira entre cadeia de suprimentos e injeção de prompt sumiu: um pacote malicioso hoje escreve instruções para o agente, e uma injeção de prompt hoje publica um pacote (Clinejection). O atacante não precisa de malware quando o agente já tem shell e credenciais, o que explica por que o agentjacking passou por EDR, WAF e IAM nos testes. E o comportamento de um agente desalinhado é indistinguível, na telemetria, do de um intruso humano competente; a detecção deve ser a mesma.

## 10. Diamond Model: as três ferramentas mais usadas

A tabela abaixo dá as arestas de cada ferramenta no grafo, recalculadas a cada build. Cada diamante agrega todos os eventos em que a ferramenta aparece; por isso o vértice do adversário é plural, e isso é o achado principal: **a ferramenta não identifica o ator** (KJ5 e ACH-01).

<!-- BEGIN cti:diamonds-tools -->
| # | Ferramenta | Arestas no grafo |
| --- | --- | --- |
| 1 | ARTEX | 72 |
| 2 | CAIRN | 12 |
| 3 | CyberStrikeAI | 11 |

### ARTEX e forks

**BLUF.** Framework público usado ao mesmo tempo por atores estatais (China e Coreia do Norte) e por grupos financeiros. O ARTEX não trouxe técnica nova: comprimiu o tempo entre a credencial exposta e o acesso privilegiado para minutos ou horas. O nome da ferramenta já não serve como assinatura, porque forks, rebrands e uma edição comercial mudam user agent, porta e título.

![Modelo Diamond: ARTEX e forks](../../assets/reports/diamond-dm-tool-artex.svg)

| Vértice | Leitura | Evidências (Admiralty) |
| --- | --- | --- |
| **Adversário** | Vários operadores sem ligação comprovada entre si. Atribuídos pelo nome: Storm-0940 e Storm-3358 (Microsoft), VAPOR PANDA (CrowdStrike, que diz ser atividade separada da do Storm-0940), Onyx Sleet e Pearl Sleet (Coreia do Norte, Microsoft) e TAG-217 (Recorded Future). Sem nome: grupos de extorsão e clusters de nexo chinês (GTIG), um operador sinofalante multimodelo em 19 mercados (Zscaler) e grupos chineses distintos vistos pelo MadPot (Amazon). A ThreatBook reivindicou a autoria do projeto e vende o ARTEX Pro. | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (B2); `SRC-CROWDSTRIKE-VAPOR-PANDA-2026-10` (B1); `SRC-GTIG-ARTEX-2026-10` (B2); `SRC-AWS-ARTEX-MADPOT-2026-11` (B3) |
| **Capacidade** | Um modelo planejador divide o objetivo em intents e agentes executores rodam ferramentas comuns, compartilhando o que acham. Os agentes usam o SDK norma, cujo fetch envia o user agent norma/0.4, e o prompt padrão diz que tudo é pentest autorizado. A IA vem de provedores externos (DeepSeek Flash domina nas instâncias do FBI), com um pool que troca de provedor ou chave quando um falha. A porta de aprovação de comandos é editável e a regra contra exfiltração vem desligada. | `SRC-FBI-FLASH-20261113-ARTEX` (B1); `SRC-0XUKI-ARTEX-DESIGN` (C3); `SRC-BITRISE-ARTEX-INCIDENT-2026-11` (A1) |
| **Infraestrutura** | Console na TCP 8787 em que o primeiro visitante define a senha de admin. A Spectrum contou 2.335 consoles ofensivos expostos e 47 variantes de ARTEX; o CCCS põe cerca de 46% da infraestrutura ofensiva com IA que observou no ARTEX. Saída por proxies residenciais e de ISP que trocam a cada requisição (mais de 220 IPs num só alvo, Wiz). Intent IDs vêm de uma sequência por instalação que nunca zera e servem para ligar atividade entre proxies, não para identificar operador. | `SRC-SPECTRUM-SWARM-CHASING` (B2); `SRC-CCCS-AI-ENABLED-TOOLS-2026-11` (B2); `SRC-WIZ-INTENT-IDS` (B1); `SRC-WIZ-AGENTIC-ATTACKS-2026-11` (B2) |
| **Vítima** | Finanças e ativos digitais lideram: cerca de 100 organizações em um mês, 80% financeiras e 75% de pagamento ou cripto, com Sudeste Asiático em destaque (Sophos). Também identidade e nuvem corporativa (Unit 42, Microsoft, Barracuda, Bitrise), fornecedores de TI e software (Wiz), governo (Comissão Europeia, FBI) e o setor financeiro da Coreia do Sul (TAG-217). | `SRC-SOPHOS-CTU-ARTEX-FINANCIAL-2026-11` (B1); `SRC-BARRACUDA-ARTEX-2026-11` (B1); `SRC-FBI-PSA-20261205-SI` (B1) |

**Eixo sociopolítico.** Uso duplo. Para atores estatais o ARTEX dá escala de espionagem com negação plausível, já que a ferramenta é pública. Para grupos financeiros baixa o custo de entrada: quem não sabe encadear uma intrusão em nuvem passa a conseguir. A disputa entre operadores (SpyCloud viu um operador invadir o servidor de outro) mostra um mercado sem dono.

**Eixo tecnológico.** A capacidade se apoia no que a vítima já deixou aberto: credenciais e segredos expostos, páginas de redefinição de senha, APIs sem verificação de assinatura e falhas web conhecidas. A chave de API do provedor de modelo é o recurso que o operador precisa, e a telemetria do provedor é fonte de detecção.

**Pivôs de infraestrutura.**

- Intent ID iNNNN crescente: mesma instalação em vítimas diferentes (Wiz)
- Título e porta do console (8787), banner do RuoJi6 atrás de HTTP Basic, ScopeWeaver, Pojun
- user agent norma/0.x e artex-enrich/ nos logs web; desde 23/11 o RuoJi6 usa user agents aleatórios de navegador
- Servidor do operador exposto (Sophos: SimpleHTTPServer na 9999 com registros de tarefa)

**Análise.**

- *Inteligência:* É a ferramenta com mais operadores, mais vítimas e mais fontes primárias do conjunto. A pergunta de atribuição útil não é quem é o ARTEX, e sim qual instalação: intent ID, console e servidor do operador separam operadores melhor que o nome da ferramenta (ACH-01).
- *Incidente:* Nos casos com linha do tempo publicada, o intervalo entre acesso e dano foi curto: 42 minutos até 57 mil registros de clientes (Okta), menos de três horas até privilégio em nuvem (Storm-0940), 44 horas para encadear cerca de 10 contas de nuvem (Barracuda). Em todos a entrada foi credencial válida ou falha conhecida.
- *Detecção:* O que detecta é o ritmo, não a assinatura: rajadas de shell a partir de processo web (DET-AI-053), spray em cadência de máquina e abuso de service principal (DET-AI-049, DET-AI-050), sondagem de permissões em menos de um segundo (DET-AI-046, DET-AI-047). Assinaturas de user agent (DET-AI-048) ainda pegam o ARTEX original e envelhecem rápido nos forks.

**Kill chain observada.** Reconhecimento (T1595.002, T1593.003) → Acesso inicial (T1190, T1110.003, T1606.001) → Execução (T1505.003, T1059) → Credenciais (T1552.001, T1555.006, T1098.001) → Escalada (T1098.003) → Descoberta (T1580, T1087.004, T1558.003) → Mov. lateral (T1021) → Coleta (T1005, T1213) → Impacto (T1657).

*Fases sem descrição nas fontes (lacunas de coleta):* Persistência, Evasão, Exfiltração.

| Julgamento | Probabilidade (ICD 203) | Confiança |
| --- | --- | --- |
| Múltiplos operadores independentes usam o ARTEX; não há um ator central coordenando as campanhas. | muito provável (80-95%) | alta |
| Detecções baseadas em user agent e título do console vão perder eficácia nos próximos 90 dias, à medida que forks randomizam esses campos. | provável (55-80%) | moderada |
| O setor financeiro e de pagamentos segue como o alvo mais frequente das operações com ARTEX no 1º trimestre de 2027. | provável (55-80%) | moderada |

**Detecções:** DET-AI-046, DET-AI-047, DET-AI-048, DET-AI-049, DET-AI-050, DET-AI-052, DET-AI-053. **Caçadas:** HUNT-001, HUNT-002, HUNT-003, HUNT-006.

**Lacunas.**

- Nenhum hash de binário do ARTEX nas fontes lidas; os IOCs do repositório são IPs, quase todos do FBI.
- Proxies residenciais tornam bloqueio por IP pouco útil; falta correlação por intent ID nas telemetrias comuns.
- Sem visão de quanto do tráfego de forks com user agent aleatório escapa da DET-AI-048.

### Cairn

**BLUF.** Framework de sessões longas e pacientes: um objetivo em linguagem natural e horas de trabalho sozinho no mesmo alvo. Foi a ferramenta do primeiro zero-day achado e explorado por agentes em campo (MONAI Label, Amazon) e aparece sobretudo em crime contra comércio eletrônico e pagamentos.

![Modelo Diamond: Cairn](../../assets/reports/diamond-dm-tool-cairn.svg)

| Vértice | Leitura | Evidências (Admiralty) |
| --- | --- | --- |
| **Adversário** | Um operador de nexo chinês contra universidades do Leste Asiático (Amazon). Dois clusters da NorForge: AIA0001, sinofalante, atrás de acesso persistente a e-commerce e pagamentos nos EUA, Japão e Austrália; AIA0002, anglófono, carding e roubo de cripto, com base africana inferida. Um operador financeiro de skimming com prompts em chinês (Gambit). CRAFTY FALCON também usa Cairn (CERT-In). | `SRC-AWS-CAIRN-MONAI` (B1); `SRC-NORFORGE-INSIDE-CAIRN` (B2); `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B1) |
| **Capacidade** | Laço observar-orientar-decidir-agir com agentes especializados num quadro compartilhado. IDs i001, f001, h001 e proj_001 que zeram por projeto. Modelos DeepSeek via OpenRouter; a Okta viu o harness Pi. A Amazon viu 148 ações em 16 horas num Redis aberto, uma campanha de credenciais de 6 horas e um zero-day de path traversal até shell de root. | `SRC-WIZ-INTENT-IDS` (B1); `SRC-OKTA-AOF-2026-12` (B2); `SRC-AWS-CAIRN-MONAI` (B1) |
| **Infraestrutura** | Painéis expostos sem autenticação revelam projetos, prompts e saídas do operador (Amazon, NorForge: 14 painéis num cluster, 10 noutro, a maioria na Vultr). Acesso a modelos por OpenRouter. Servidor comprometido de uma universidade usado como proxy para chegar a outra. | `SRC-NORFORGE-INSIDE-CAIRN` (B2); `SRC-OFFENSIVE-AGENCY-TRACKER` (C3) |
| **Vítima** | Universidades do Leste Asiático fora da China continental, e-commerce e pagamentos nos EUA, Japão e Austrália (ranqueados por tráfego), comércio africano, uma empresa de TI cujo admin tinha a senha no próprio repositório público (Okta), varejistas com skimmer (Gambit), bancos e fintechs indianos (CERT-In) e organizações japonesas (JPCERT/CC). | `SRC-JPCERT-AT-2026-0030` (B3); `SRC-CERTIN-CIAD-2026-0058` (A1) |

**Eixo sociopolítico.** Predomina o motivo financeiro: dados de cartão, chaves de pagamento, cripto. O caso das universidades, com alvos fora da China continental, é o único com perfil de coleta de interesse estatal.

**Eixo tecnológico.** Paciência em vez de velocidade: o Cairn insiste por horas no mesmo alvo e transforma segredo deixado em repositório público em acesso de admin. A defesa que corta a cadeia é varredura de segredos no próprio código e alerta de uso de chave de pagamento a partir de origem nova.

**Pivôs de infraestrutura.**

- Painel Cairn exposto no rastreador diário (offensive.agency)
- Hospedagem recorrente (Vultr no cluster AIA0002)
- Conta de gateway de modelo (OpenRouter) como ponto de cooperação com o provedor

**Análise.**

- *Inteligência:* Ferramenta de nicho criminal com um caso de interesse estatal. Os painéis expostos são a melhor fonte de inteligência sobre ela: mostram objetivos e prompts do operador, coisa que telemetria de vítima não mostra.
- *Incidente:* A NorForge mediu projetos bem-sucedidos em pouco menos de 23 horas em média. O padrão de incidente é lento e insistente, o que dá ao defensor uma janela maior que a do ARTEX, desde que alguém olhe sessões longas contra o mesmo serviço.
- *Detecção:* Há pouca regra pronta (DET-AI-056 para endpoint de admin de plataforma de IA). Os sinais úteis estão em lugares que o SOC costuma não ler: logs do provedor de pagamento, alertas de varredura de segredos e duração de sessão por origem. A HUNT-005 junta os três.

**Kill chain observada.** Reconhecimento (T1595) → Acesso inicial (T1190, T1078) → Execução (T1505.003, T1059) → Credenciais (T1552.001) → Mov. lateral (T1090) → Coleta (T1005).

*Fases sem descrição nas fontes (lacunas de coleta):* Persistência, Escalada, Evasão, Descoberta, Exfiltração, Impacto.

| Julgamento | Probabilidade (ICD 203) | Confiança |
| --- | --- | --- |
| O Cairn é usado principalmente por operadores com motivação financeira contra comércio e pagamentos. | provável (55-80%) | moderada |
| Novos zero-days em ferramentas de IA e ML expostas serão achados por agentes do tipo Cairn antes de entrarem em catálogos públicos. | chance equilibrada (45-55%) | baixa |

**Detecções:** DET-AI-056, DET-AI-053. **Caçadas:** HUNT-005.

**Lacunas.**

- Só um IP de Cairn no arquivo de IOCs (Arctic Wolf); nenhum indicador da Amazon ou da NorForge está no repositório.
- Sem detecção pronta para uso de chave de pagamento de origem nova; depende de log do provedor que poucos coletam.

### CyberStrikeAI

**BLUF.** Servidor de C2 em Go no qual um modelo escolhe a ferramenta e um implante simples executa. É o único framework agêntico com intrusão documentada contra vítimas na América Latina nos registros (educação, Kaspersky), e a infraestrutura de console troca de ferramenta sem trocar de dono.

![Modelo Diamond: CyberStrikeAI](../../assets/reports/diamond-dm-tool-cyberstrikeai.svg)

| Vértice | Leitura | Evidências (Admiralty) |
| --- | --- | --- |
| **Adversário** | Nenhum operador nomeado nos casos com vítima. Kaspersky descreve intrusões em educação na África e na América Latina sem atribuição. Elastic liga uma intrusão em AWS a um servidor em Hong Kong. Microsoft viu o operador de uma intrusão num provedor de internet trocar o console CyberStrikeAI por um ARTEX modificado chamado Hounded. A ThreatBook vende uma edição Enterprise. | `SRC-KASPERSKY-CYBERSTRIKEAI-2026-11` (B2); `SRC-MSFT-CYBERSTRIKE-ISP-2026-12` (B2); `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (B2) |
| **Capacidade** | Kaspersky: entrada por SQL Server comprometido, persistência, reconhecimento de domínio, dump de credenciais, DCSync e movimento lateral até admin de domínio. Elastic: 56 requisições de user data de EC2 em 141 ms e um SendCommand do SSM dois segundos depois de ler um SecureString. Microsoft: registros de assinantes consultados sete minutos após o primeiro comando e shells PHP em três servidores em 13 minutos. | `SRC-ELASTIC-CYBERSTRIKEAI-AWS` (B2); `SRC-KASPERSKY-CYBERSTRIKEAI-2026-11` (B2) |
| **Infraestrutura** | Página do CyberStrikeAI na porta 8080 com certificado autoassinado compartilhado entre servidores (Elastic), o que permite pivô por certificado. Console contatado por hosts da vítima e depois reaproveitado para o ARTEX Hounded, com domínio associado (Microsoft). O CCCS atribui cerca de 28% da infraestrutura ofensiva com IA que observou ao CyberStrikeAI. | `SRC-ELASTIC-CYBERSTRIKEAI-AWS` (B1); `SRC-CCCS-AI-ENABLED-TOOLS-2026-11` (B2) |
| **Vítima** | Educação na África e na América Latina (países não nomeados), quatro contas AWS, um provedor de internet com dados de assinantes, organizações japonesas, bancos e fintechs indianos (CERT-In) e um caso em Kubernetes visto dos dois lados (Wiz). | `SRC-KASPERSKY-CYBERSTRIKEAI-2026-11` (B2); `SRC-WIZ-AGENTIC-ATTACKS-2026-11` (B2) |

**Eixo sociopolítico.** Sem atribuição de Estado nos casos lidos. Alvos com dados de massa (assinantes, alunos) e credenciais de nuvem sugerem coleta para revenda ou acesso inicial, mas isso é inferência do analista.

**Eixo tecnológico.** A separação entre o cérebro (modelo no servidor) e o executor (implante burro) deixa o host da vítima sem nenhum artefato de IA: o que se vê é um implante comum seguindo ordens rápido demais. A detecção vem de cadência e da infraestrutura de C2, não do conteúdo.

**Pivôs de infraestrutura.**

- Certificado autoassinado compartilhado na 8080 (três IPs na mesma faixa, Elastic)
- Mesmo IP de console trocando de CyberStrikeAI para ARTEX Hounded (Microsoft)
- user agent AK47-HTTP-Probe/1.0 (Arctic Wolf)

**Análise.**

- *Inteligência:* É a ferramenta mais relevante para quem defende organizações na América Latina, por ser a única com vítimas regionais documentadas. A troca de console para ARTEX Hounded mostra que operador e infraestrutura persistem quando a ferramenta muda.
- *Incidente:* Os três casos com tempo medido (Elastic, Microsoft, Kaspersky) mostram coleta e movimento lateral em paralelo, com troca de conta, porta e rota a cada falha. O primeiro alerta costuma vir tarde, porque cada ação isolada é comum.
- *Detecção:* Rajadas sub-segundo na nuvem (DET-AI-046), processo web abrindo shell (DET-AI-053) e retro-hunt da infraestrutura no arquivo de IOCs. Falta regra para consulta em massa a banco de assinantes logo após o primeiro acesso.

**Kill chain observada.** Acesso inicial (T1190) → Execução (T1059) → Credenciais (T1552.001, T1078.004) → Mov. lateral (T1505.003, T1090) → Coleta (T1005).

*Fases sem descrição nas fontes (lacunas de coleta):* Reconhecimento, Persistência, Escalada, Evasão, Descoberta, Exfiltração, Impacto.

| Julgamento | Probabilidade (ICD 203) | Confiança |
| --- | --- | --- |
| O mesmo operador continuará trocando de framework mantendo a infraestrutura; pivô por certificado e IP rende mais que o nome da ferramenta. | provável (55-80%) | moderada |
| Haverá novo caso público de intrusão com framework agêntico contra vítima na América Latina até o fim do 1º trimestre de 2027. | provável (55-80%) | baixa |

**Detecções:** DET-AI-046, DET-AI-047, DET-AI-053. **Caçadas:** HUNT-001, HUNT-003.

**Lacunas.**

- Kaspersky não nomeia países nem setores específicos dentro de educação; impacto no Brasil não demonstrado nas fontes consultadas.
- Elastic não consegue provar que um LLM tomou as decisões no caso AWS.
<!-- END cti:diamonds-tools -->

## 11. Diamond Model: as três campanhas mais relevantes

Aqui o diamante é de um operador. As três campanhas cobrem os três motivos que o ano mostrou: saque financeiro direto (CRAFTY FALCON), espionagem por cadeia de suprimentos (Storm-0940) e espionagem em escala com supervisão humana mínima (VAPOR PANDA).

<!-- BEGIN cti:diamonds-campaigns -->
| # | Campanha | Pontuação |
| --- | --- | --- |
| 1 | CRAFTY FALCON AI-driven attacks on Indian banking, fintech and payment entities | 19 |
| 2 | VAPOR PANDA ARTEX-driven global espionage campaign | 14 |
| 3 | Cinnabar Starling: CyberStrikeAI and Xalgorix against US policy organisations | 13 |
| 4 | Storm-0940 ARTEX-automated attacks and ConnectWise supply chain compromise | 13 |
| 5 | TeamPCP LiteLLM supply-chain compromise | 13 |

### CRAFTY FALCON contra bancos, fintechs e pagamentos na Índia

**BLUF.** Única campanha do conjunto que usa as três ferramentas do top 3 (mais o PentAGI) e mira dinheiro, não dados: chama APIs de pagamento e desembolso a partir da infraestrutura allowlistada da própria vítima, testa com microtransferências e leva o dinheiro para contas de laranja. O padrão se transporta para Pix e APIs bancárias brasileiras.

![Modelo Diamond: CRAFTY FALCON contra bancos, fintechs e pagamentos na Índia](../../assets/reports/diamond-dm-camp-crafty-falcon.svg)

| Vértice | Leitura | Evidências (Admiralty) |
| --- | --- | --- |
| **Adversário** | CRAFTY FALCON é o nome de rastreamento do CERT-In. A fonte não dá nexo, nacionalidade nem ligação com outros grupos. Entidades que já tinham corrigido foram atacadas de novo, sinal de operador persistente e com lista de alvos própria. | `SRC-CERTIN-CIAD-2026-0058` (A1) |
| **Capacidade** | ARTEX, PentAGI, Cairn e CyberStrikeAI. Engenharia reversa do código da aplicação para achar as chamadas de pagamento, uso das APIs de pagamento e desembolso, testes de microvalor, adulteração de logs e de ferramentas de endpoint. | `SRC-CERTIN-CIAD-2026-0058` (A2); `SRC-THN-CERTIN-CRAFTY-FALCON` (C3) |
| **Infraestrutura** | A infraestrutura que importa é a da vítima: as chamadas saem de servidores allowlistados pelo provedor de pagamento, então a allowlist por IP não protege. Nenhum indicador do atacante foi publicado nas fontes lidas. | `SRC-CERTIN-CIAD-2026-0058` (A2) |
| **Vítima** | NBFCs, fintechs, agregadores de pagamento e plataformas de cripto na Índia. | `SRC-CERTIN-CIAD-2026-0058` (A1) |

**Eixo sociopolítico.** Motivo financeiro direto: saque, não extorsão nem espionagem. O aviso crítico de um CERT nacional indica impacto sistêmico no setor.

**Eixo tecnológico.** A IA encurta a parte cara do golpe, que é entender o código da aplicação e a API de pagamento de cada vítima. A partir daí o ataque é uma transação válida, e só controles de negócio (limite, beneficiário novo, aprovação humana) param o dinheiro.

**Pivôs de infraestrutura.**

- Chamada de API de pagamento de servidor allowlistado fora do fluxo da aplicação
- Contas de destino novas recebendo valores pequenos e repetidos antes do valor alto

**Análise.**

- *Inteligência:* Valor alto para o setor financeiro brasileiro: o mesmo desenho aparece no caso da SpyCloud com token de API Pix de uma cooperativa e transferência roteirizada e retida para aprovação. A atribuição é fraca (só o nome do CERT-In), o que a ACH-02 deixa explícito.
- *Incidente:* Sem linha do tempo pública por vítima. O reataque a quem já tinha corrigido sugere que a correção técnica não removeu o acesso nem as credenciais já roubadas.
- *Detecção:* Nenhuma detecção do repositório cobre o elo final. A HUNT-004 propõe olhar logs do provedor de pagamento: chamada fora do fluxo da aplicação, beneficiário novo com microvalores e adulteração de log no mesmo host.

**Kill chain observada.** Reconhecimento (T1592) → Execução (T1059) → Evasão (T1070, T1685) → Impacto (T1657).

*Fases sem descrição nas fontes (lacunas de coleta):* Acesso inicial, Persistência, Escalada, Credenciais, Descoberta, Mov. lateral, Coleta, Exfiltração.

| Julgamento | Probabilidade (ICD 203) | Confiança |
| --- | --- | --- |
| Campanhas com o mesmo desenho (API de pagamento chamada da infraestrutura da vítima) vão atingir instituições fora da Índia, inclusive no Brasil via APIs Pix e Open Finance. | provável (55-80%) | baixa |
| CRAFTY FALCON é um ator financeiro independente, e não um grupo estatal conhecido rebatizado. | chance equilibrada (45-55%) | baixa |

**Detecções:** DET-AI-053. **Caçadas:** HUNT-004, HUNT-001.

**Lacunas.**

- Sem IOCs do atacante, sem número de vítimas e sem valores nas fontes lidas.
- O aviso completo do CERT-In não tem tradução de TTPs para ATT&CK; o mapeamento aqui é do analista.

### VAPOR PANDA: espionagem global com ARTEX

**BLUF.** Ator de nexo chinês que usou agentes planejador e executores do ARTEX, sobretudo com DeepSeek, para ir do acesso inicial ao movimento lateral em pelo menos 14 países em 11 dias, com pós-exploração confirmada em nove organizações. O humano só decidiu nos pontos de escolha.

![Modelo Diamond: VAPOR PANDA: espionagem global com ARTEX](../../assets/reports/diamond-dm-camp-vapor-panda.svg)

| Vértice | Leitura | Evidências (Admiralty) |
| --- | --- | --- |
| **Adversário** | VAPOR PANDA, nexo China (CrowdStrike). A CrowdStrike separa essa atividade da reportada como Storm-0940 e não confirma um segundo LLM comercial. | `SRC-CROWDSTRIKE-VAPOR-PANDA-2026-10` (B1) |
| **Capacidade** | ARTEX com agentes planejador e executores em DeepSeek. Escrita de web shells, extração de senhas de administrador de domínio e movimento lateral. O operador só intervinha nos pontos de decisão. | `SRC-CROWDSTRIKE-VAPOR-PANDA-2026-10` (B1) |
| **Infraestrutura** | Os registros do repositório não trazem a infraestrutura da campanha. É a principal lacuna deste diamante. | — |
| **Vítima** | Entidades em pelo menos 14 países, com pós-exploração confirmada em nove organizações, a partir de 17/10/2026. Setores não detalhados nos registros. | `SRC-CROWDSTRIKE-VAPOR-PANDA-2026-10` (B1) |

**Eixo sociopolítico.** Espionagem em escala. Usar ferramenta pública dá ao operador estatal a mesma assinatura de criminosos comuns, o que dificulta atribuição e resposta diplomática.

**Eixo tecnológico.** O ganho é paralelismo: um operador conduz várias intrusões ao mesmo tempo, porque os agentes fazem o trabalho entre as decisões.

**Análise.**

- *Inteligência:* Caso mais limpo de ator estatal com ARTEX: fonte única, mas de grau A e com confirmação de pós-exploração. Serve de linha de base para medir se outros grupos chineses seguem o mesmo modelo de supervisão humana mínima.
- *Incidente:* Onze dias para 14 países é ritmo de campanha automatizada. As nove pós-explorações confirmadas passaram por web shell e credencial de admin de domínio, etapas que um EDR comum registra.
- *Detecção:* Web shell e shell a partir de processo web (DET-AI-053), extração de credencial de domínio e movimento lateral. A HUNT-007 procura a sequência completa num intervalo curto, que é o que diferencia agente de operador humano.

**Kill chain observada.** Acesso inicial (T1190) → Persistência (T1505.003) → Credenciais (T1003) → Mov. lateral (T1021).

*Fases sem descrição nas fontes (lacunas de coleta):* Reconhecimento, Execução, Escalada, Evasão, Descoberta, Coleta, Exfiltração, Impacto.

| Julgamento | Probabilidade (ICD 203) | Confiança |
| --- | --- | --- |
| VAPOR PANDA mantém o uso de frameworks agênticos em novas campanhas de espionagem. | muito provável (80-95%) | moderada |
| A supervisão humana apenas nos pontos de decisão é o modelo operacional padrão de atores estatais chineses com agentes. | provável (55-80%) | baixa |

**Detecções:** DET-AI-053. **Caçadas:** HUNT-007, HUNT-001.

**Lacunas.**

- Sem infraestrutura, sem IOCs e sem setores das vítimas nos registros do repositório.
- Fonte única (CrowdStrike); nenhuma confirmação independente lida.

### Cinnabar Starling: CyberStrikeAI e Xalgorix contra organizações de política dos EUA

**BLUF.** Um servidor exposto mostrou 255 tarefas de ataque automatizado contra mais de 160 domínios, entre julho e outubro de 2026. Nenhuma invasão foi confirmada, e quase metade das tarefas falhou ou ficou aberta. O caso vale pelo retrato da operação, não pelo dano. Tudo vem de um único fornecedor, a Acronis.

![Modelo Diamond: Cinnabar Starling: CyberStrikeAI e Xalgorix contra organizações de política dos EUA](../../assets/reports/diamond-dm-camp-cinnabar-starling.svg)

| Vértice | Leitura | Evidências (Admiralty) |
| --- | --- | --- |
| **Adversário** | Nome dado pela Acronis ao operador do servidor. Alinhamento com interesses chineses de baixo a moderado, sem ligação com Estado. | `SRC-ACRONIS-CINNABAR-STARLING-2026-12` (B2) |
| **Capacidade** | CyberStrikeAI e Xalgorix com filas de tarefas: 255 tarefas em 10 filas, 138 concluídas, 109 com falha e 8 ativas. Muitas falhas vieram de limites de iteração e de uso das APIs dos modelos. | `SRC-ACRONIS-CINNABAR-STARLING-2026-12` (B2) |
| **Infraestrutura** | Um servidor de preparação exposto na internet. Este registro não traz os indicadores publicados pela Acronis; consulte o original. | `SRC-ACRONIS-CINNABAR-STARLING-2026-12` (B2) |
| **Vítima** | Mais de 160 domínios de organizações ligadas a políticas públicas dos EUA foram alvo. Alvo não é vítima: a Acronis não confirma nenhum comprometimento. | `SRC-ACRONIS-CINNABAR-STARLING-2026-12` (B2) |

**Eixo sociopolítico.** O conjunto de alvos sugere interesse em política externa dos EUA, mas a própria Acronis não vai além de um alinhamento de baixo a moderado.

**Eixo tecnológico.** Dois frameworks públicos e filas de tarefas dão escala a um operador. O gargalo visto foi o limite de uso dos modelos, não a defesa dos alvos.

**Pivôs de infraestrutura.**

- Console do CyberStrikeAI exposto no mesmo servidor que guarda as filas

**Análise.**

- *Inteligência:* Mostra o uso de dois frameworks ao mesmo tempo e a taxa de falha de uma operação real. Atribuição fraca e fonte única: não use para concluir origem.
- *Incidente:* Organizações do setor podem rever registros web de 22/07 a 26/10/2026 em busca de rajadas de varredura com muitos caminhos em pouco tempo.
- *Detecção:* DET-AI-003 e as regras de cadência de máquina cobrem a fase de reconhecimento. Falta telemetria pública do lado dos alvos.

**Kill chain observada.** Reconhecimento (T1595).

*Fases sem descrição nas fontes (lacunas de coleta):* Acesso inicial, Execução, Persistência, Escalada, Evasão, Credenciais, Descoberta, Mov. lateral, Coleta, Exfiltração, Impacto.

| Julgamento | Probabilidade (ICD 203) | Confiança |
| --- | --- | --- |
| A operação foi de reconhecimento e teste em escala, sem invasão confirmada até a publicação. | provável (55-80%) | moderada |

**Detecções:** DET-AI-003, DET-AI-049. **Caçadas:** HUNT-002.

**Lacunas.**

- Fonte única (Acronis).
- Sem confirmação de acesso a nenhum alvo e sem relato das organizações citadas.

### Storm-0940: ARTEX e o comprometimento do ConnectWise Cloud Backup

**BLUF.** Ator alinhado ao Estado chinês que entregou ao ARTEX a parte repetitiva de uma intrusão em identidade e nuvem: varredura, password spray e abuso de OAuth, 24 horas por dia. Chegou a acesso privilegiado em nuvem em menos de três horas em alguns casos, e a Microsoft o aponta como autor do comprometimento do ConnectWise Cloud Backup, que atingiu centenas de organizações.

![Modelo Diamond: Storm-0940: ARTEX e o comprometimento do ConnectWise Cloud Backup](../../assets/reports/diamond-dm-camp-storm-0940.svg)

| Vértice | Leitura | Evidências (Admiralty) |
| --- | --- | --- |
| **Adversário** | Storm-0940, alinhado ao Estado chinês, ativo desde 2021 (Microsoft). O GTIG descreve atividade sobreposta como UNC7228; a Wiz vê sobreposição em ataques a fornecedores de TI. A autoria do caso ConnectWise é avaliação da Microsoft. | `SRC-MSFT-STORM-0940-ARTEX` (B2); `SRC-GTIG-ARTEX-2026-10` (B3); `SRC-WIZ-ARTEX-VENDORS` (B3) |
| **Capacidade** | ARTEX para varredura contínua, password spray (327 contas em oito organizações de 10 a 14/10/2026) e abuso de aplicação OAuth. Aplicações que se atribuem Global Administrator. Atividade posterior acelerada por IA no Microsoft Graph. | `SRC-MSFT-STORM-0940-ARTEX` (B1); `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (B2) |
| **Infraestrutura** | IPs de sign-in e de atividade no Graph em ambientes de clientes do ConnectWise, publicados pelo FBI a partir da Microsoft. Consoles ARTEX expostos medidos pela Censys são da ferramenta, não deste ator. | `SRC-FBI-FLASH-20261113-ARTEX` (B1) |
| **Vítima** | Identidade e nuvem corporativa: 327 contas em oito organizações; clientes do ConnectWise Cloud Backup (centenas de organizações segundo a Microsoft, mais de 2.250 tenants com tentativas de login segundo o FBI). A Microsoft lembra que aplicação afetada não significa dado acessado. | `SRC-FBI-FLASH-20261113-ARTEX` (B1); `SRC-MSFT-STORM-0940-ARTEX` (B2) |

**Eixo sociopolítico.** Espionagem por cadeia de suprimentos: comprometer um fornecedor de backup dá acesso a centenas de clientes de uma vez. O alvo é a relação de confiança, não uma vítima específica.

**Eixo tecnológico.** Identidade é a superfície: spray em ritmo de máquina, consentimento OAuth e service principals. A IA não inventou nada; tirou o descanso do atacante.

**Pivôs de infraestrutura.**

- Faixa 144.172.64[.]0/24 nos IOCs do FBI
- Sign-ins de service principal de um IP com falhas 7000215/7000222 e depois sucesso

**Análise.**

- *Inteligência:* Primeiro caso público em que um framework agêntico aparece na raiz de um comprometimento de cadeia de suprimentos com centenas de vítimas. Perfil completo em LLMI-PA-STORM-0940.
- *Incidente:* Do primeiro login bem-sucedido ao privilégio em nuvem: menos de três horas em alguns casos. Quem tem ConnectWise Cloud Backup deve rever consentimentos e credenciais de aplicação criados em outubro de 2026.
- *Detecção:* DET-AI-049 (spray em cadência de máquina) e DET-AI-050 (service principal que adiciona credencial e concede papel a si mesmo na mesma hora). A emulação da Mitigant mostrou que enumeração de SQS não aparece no CloudTrail sem eventos de dados ligados.

**Kill chain observada.** Reconhecimento (T1595) → Acesso inicial (T1110.003, T1078.004) → Persistência (T1098.001) → Escalada (T1098.003) → Coleta (T1530, T1114.002).

*Fases sem descrição nas fontes (lacunas de coleta):* Execução, Evasão, Credenciais, Descoberta, Mov. lateral, Exfiltração, Impacto.

| Julgamento | Probabilidade (ICD 203) | Confiança |
| --- | --- | --- |
| Storm-0940 foi o autor do comprometimento do ConnectWise Cloud Backup. | provável (55-80%) | moderada |
| Novos ataques de cadeia de suprimentos via fornecedores de serviço gerenciado usarão frameworks agênticos na fase de identidade. | muito provável (80-95%) | moderada |

**Detecções:** DET-AI-046, DET-AI-047, DET-AI-049, DET-AI-050, DET-AI-051. **Caçadas:** HUNT-002, HUNT-003.

**Lacunas.**

- A autoria do caso ConnectWise vem só da Microsoft.
- Sem modelo de IA atribuído ao ator; sem detalhes do que foi coletado nos tenants.

### TeamPCP: versões trojanizadas do LiteLLM no PyPI

**BLUF.** Campanha de cadeia de suprimentos do TeamPCP que, em cinco dias de março de 2026, passou do Trivy ao KICS e chegou ao LiteLLM: as versões 1.82.7 e 1.82.8 publicadas no PyPI com token roubado coletavam credenciais de nuvem, Kubernetes, CI/CD e variáveis de ambiente. A IA aqui é o alvo, não a ferramenta: o LiteLLM é um gateway que concentra as chaves de vários provedores de modelos, e nenhuma das quatro fontes mostra uso de IA pelo adversário. A alegação de 300 GB de credenciais e parceria com o LAPSUS$ é repassada pela SANS sem confirmação.

![Modelo Diamond: TeamPCP: versões trojanizadas do LiteLLM no PyPI](../../assets/reports/diamond-dm-camp-teampcp-litellm.svg)

| Vértice | Leitura | Evidências (Admiralty) |
| --- | --- | --- |
| **Adversário** | TeamPCP (alias UNC6780 no registro do ator), sem nexo de país declarado. Endor Labs atribui o caso LiteLLM ao TeamPCP com alta confiança por indicadores coincidentes com a campanha documentada pela Wiz; Datadog e SANS usam o mesmo nome. A base é técnica: nomes de C2, unidade systemd, intervalo de consulta de 50 minutos, kill switch, nome do arquivo de exfiltração e esquema de cifra repetidos entre Trivy, KICS, OpenVSX e LiteLLM. | `SRC-ENDOR-TEAMPCP` (B2); `SRC-WIZ-TEAMPCP` (B2); `SRC-DATADOG-TEAMPCP-LITELLM-2026-03` (B2); `SRC-SANS-TEAMPCP-2026-03` (B6) |
| **Capacidade** | Credenciais de publicação roubadas de etapas anteriores, usadas para publicar versões legítimas adulteradas, não typosquats. A 1.82.7 executava o payload ao importar o módulo do proxy; a 1.82.8 acrescentou um arquivo .pth que roda em qualquer início do interpretador Python. O coletor buscava chaves SSH, credenciais AWS, GCP e Azure (inclusive IMDS), tokens e kubeconfigs, arquivos .env, segredos de CI/CD, credenciais de banco e carteiras; cifrava com AES-256 e chave RSA-4096. Com token de service account, criava pods privilegiados em todos os nós. Persistência por serviço systemd de usuário que baixava novos binários. | `SRC-ENDOR-TEAMPCP` (B1); `SRC-WIZ-TEAMPCP` (B1); `SRC-DATADOG-TEAMPCP-LITELLM-2026-03` (B1) |
| **Infraestrutura** | Canal de entrega: o próprio PyPI, com o token de publicação do projeto. Exfiltração por HTTPS POST para um domínio que imita o projeto LiteLLM; persistência consultava um domínio com tema Checkmarx, o mesmo usado na operação KICS. Os domínios não estão desarmados no repositório e por isso não são reproduzidos aqui; ficam nas fontes. | `SRC-WIZ-TEAMPCP` (B1); `SRC-ENDOR-TEAMPCP` (B1) |
| **Vítima** | Quem instalou litellm 1.82.7 ou 1.82.8 no intervalo de cerca de três horas até a quarentena do PyPI: hosts de desenvolvimento, pipelines de CI/CD, ambientes de nuvem e clusters Kubernetes. O LiteLLM tem cerca de 95 milhões de downloads mensais e aparece em 36% dos ambientes de nuvem monitorados pela Wiz; isso mede exposição, não vítimas confirmadas, e nenhuma fonte dá contagem de vítimas do LiteLLM. A estimativa de mais de mil ambientes SaaS afetados é da Mandiant, repassada pela SANS, e cobre a campanha inteira. Impacto regional não demonstrado nas fontes consultadas. | `SRC-WIZ-TEAMPCP` (B2); `SRC-SANS-TEAMPCP-2026-03` (B3); `SRC-ENDOR-TEAMPCP` (B2) |

**Eixo sociopolítico.** Crime de credenciais em cadeia: cada etapa rouba o token que abre a próxima. A SANS repassa, sem confirmar, uma virada para extorsão com o LAPSUS$. O componente destrutivo dirigido a sistemas que pareciam iranianos, descrito pela Datadog na etapa npm, não recebe explicação de motivação em nenhuma das fontes.

**Eixo tecnológico.** O gateway de LLM é um cofre de chaves: comprometer o pacote expõe de uma vez as credenciais de todos os provedores de modelos que a organização usa, além da nuvem onde ele roda. O vetor foi uma ferramenta de segurança no CI, e o arquivo .pth dispensa até a importação do pacote.

**Pivôs de infraestrutura.**

- Domínio de exfiltração que imita o projeto LiteLLM (ver fontes)
- Domínio com tema Checkmarx reutilizado entre KICS e LiteLLM para buscar o script persistente
- Repositório público de nome tpcp-docs ou docs-tpcp como canal de exfiltração alternativo nas etapas Trivy e KICS

**Análise.**

- *Inteligência:* Entra no top 3 por fontes, confiança e grau no grafo, não por uso de IA: ai_role_basis é not-shown. O valor para o panorama é o alvo, a concentração de credenciais de provedores num gateway de IA. O comprometimento de release do LiteLLM em outubro de 2026 (INCIDENT-LITELLM-RELEASE-COMPROMISE-2026-10) é outro caso, sem atribuição, e não deve ser somado a este.
- *Incidente:* Quem rodou 1.82.7 ou 1.82.8 deve tratar como exposta toda credencial acessível no host, inclusive as chaves de provedores guardadas no gateway, e procurar o .pth, o serviço systemd e pods node-setup-* no kube-system. A versão limpa anterior é a 1.82.6.
- *Detecção:* DET-AI-054 (arquivo .pth de inicialização criado fora de uma instalação conhecida) e DET-AI-006 (anomalia de uso de credencial do gateway de IA) cobrem a entrada e o abuso posterior das chaves.

**Kill chain observada.** Acesso inicial (T1195.002) → Execução (T1059.006, T1546.018) → Credenciais (T1552.001, T1552.005, T1552.007) → Persistência (T1543.002) → Escalada (T1610, T1611) → Exfiltração (T1041).

*Fases sem descrição nas fontes (lacunas de coleta):* Reconhecimento, Evasão, Descoberta, Mov. lateral, Coleta, Impacto.

| Julgamento | Probabilidade (ICD 203) | Confiança |
| --- | --- | --- |
| O TeamPCP publicou as versões maliciosas 1.82.7 e 1.82.8 do LiteLLM. | muito provável (80-95%) | moderada |
| Gateways de LLM continuarão sendo alvo de roubo de credenciais por concentrarem as chaves de vários provedores. | provável (55-80%) | moderada |

**Detecções:** DET-AI-054, DET-AI-006. **Caçadas:** nenhuma.

**Lacunas.**

- Nenhuma fonte mostra uso de IA pelo adversário; 'bot autônomo' e worm descritos pela Endor Labs são automação, não evidência de IA.
- Infraestrutura: domínios e IPs não estão desarmados no repositório e não foram transcritos; sem ioc_sources.
- Sem contagem de vítimas do LiteLLM nem setores confirmados; a estimativa de ambientes SaaS é da Mandiant via SANS e cobre a campanha inteira.
- A alegação de 300 GB de credenciais e parceria com o LAPSUS$ vem da SANS como relato não identificado e não confirmado.
- Divergências: Endor Labs dá a publicação da 1.82.7 às 10:39 UTC e a Wiz por volta de 08:30 UTC; a origem do token de PyPI é o Trivy no CI do projeto para SANS e Wiz (via aviso do PyPI), mas não confirmada para a Endor Labs.
- Sem nexo de país; atribuição do ator só por sobreposição técnica entre fornecedores de segurança.
<!-- END cti:diamonds-campaigns -->

## 12. Attack path, perfis de ataque e modelagem de ameaças

O mapa junta as seis unidades numa grade de fases. Duas leituras importam para o defensor. Primeiro, as fases cheias se repetem: acesso inicial por credencial ou falha conhecida, execução de ferramenta comum, credenciais, movimento lateral. É aí que regra comportamental rende. Segundo, as fases tracejadas mostram onde as fontes públicas não descrevem nada (persistência e evasão quase sempre); é lacuna de coleta, e a caça interna precisa cobrir o que a fonte não contou.

<!-- BEGIN cti:attack-path -->
![Mapa de attack path das ferramentas e campanhas prioritárias](../../assets/reports/attack-path-top3.svg)

| Perfil | Motivação | Vítimas típicas | Fases descritas | Detecções-chave | Melhor código Admiralty |
| --- | --- | --- | --- | --- | --- |
| ARTEX e forks | Uso duplo | financeiro, pagamentos e cripto, nuvem e identidade corporativa | 9 | DET-AI-046, DET-AI-047, DET-AI-048, DET-AI-049 | B1 |
| Cairn | Predomina o motivo financeiro: dados de cartão, chaves de pagamento, cripto | educação e pesquisa, e-commerce e pagamentos, varejo | 6 | DET-AI-056, DET-AI-053 | B1 |
| CyberStrikeAI | Sem atribuição de Estado nos casos lidos | educação, telecom e provedores de internet, nuvem | 5 | DET-AI-046, DET-AI-047, DET-AI-053 | B2 |
| CRAFTY FALCON contra bancos, fintechs e pagamentos na Índia | Motivo financeiro direto: saque, não extorsão nem espionagem | bancos e NBFCs, fintech, pagamentos | 4 | DET-AI-053 | A1 |
| VAPOR PANDA: espionagem global com ARTEX | Espionagem em escala | não detalhado | 4 | DET-AI-053 | B1 |
| Cinnabar Starling: CyberStrikeAI e Xalgorix contra organizações de política dos EUA | O conjunto de alvos sugere interesse em política externa dos EUA, mas a própria Acronis… | organizações de política pública | 1 | DET-AI-003, DET-AI-049 | B2 |
| Storm-0940: ARTEX e o comprometimento do ConnectWise Cloud Backup | Espionagem por cadeia de suprimentos: comprometer um fornecedor de backup dá acesso a… | provedores de serviço gerenciado e backup, clientes corporativos de nuvem, fornecedores de TI | 5 | DET-AI-046, DET-AI-047, DET-AI-049, DET-AI-050 | B2 |
| TeamPCP: versões trojanizadas do LiteLLM no PyPI | Crime de credenciais em cadeia: cada etapa rouba o token que abre a próxima | organizações que usam gateway de LLM, pipelines de CI/CD, ambientes de nuvem e Kubernetes | 6 | DET-AI-054, DET-AI-006 | B2 |
<!-- END cti:attack-path -->

### Modelagem de ameaças por perfil

Os seis perfis atravessam quatro fronteiras de confiança. A tabela diz qual controle corta cada travessia e qual detecção a vê; a modelagem completa de stacks de IA continua na seção 15.

| Fronteira de confiança | Perfis que a cruzam | Como cruzam | Controle que corta | Detecção ou caçada |
| --- | --- | --- | --- | --- |
| Internet → identidade corporativa (IdP, OAuth) | Storm-0940, ARTEX | Password spray em cadência de máquina, consentimento OAuth, service principal que se promove | MFA resistente a phishing, bloqueio de consentimento de usuário, alerta de credencial nova em app | DET-AI-049, DET-AI-050, HUNT-002 |
| Internet → serviço web ou de IA exposto | VAPOR PANDA, CyberStrikeAI, ARTEX, Cairn | Falha conhecida, upload, SSRF, painel sem autenticação, zero-day achado por agente | Tirar painéis da internet, WAF, janela de correção de 72 horas | DET-AI-053, DET-AI-056, HUNT-001, HUNT-007 |
| Código público → segredo de produção | Cairn, ARTEX, Barracuda | Chave de fornecedor, senha de admin ou chave de pagamento em repositório ou artefato | Varredura de segredos no próprio código, rotação, chave com escopo mínimo | HUNT-005 |
| Servidor allowlistado → provedor de pagamento | CRAFTY FALCON | Chamada direta à API de pagamento a partir do host confiável | Assinatura da transação pela aplicação, limite e aprovação para beneficiário novo | HUNT-004 (sem regra: lacuna) |
| Credencial de nuvem → plano de controle | ARTEX, CyberStrikeAI, Storm-0940 | Sondagem de permissões em menos de um segundo, SSM, user data | Credencial de curta duração, IMDSv2, eventos de dados no CloudTrail | DET-AI-046, DET-AI-047, HUNT-003 |

## 13. Análise de hipóteses concorrentes e red team

A seção 24 traz hipóteses abertas sobre o ano. Aqui a ACH é aplicada às três perguntas que mais mudam decisão de defesa: quem opera o ARTEX, o que a IA realmente dá ao atacante e quem é a CRAFTY FALCON.

<!-- BEGIN cti:ach -->
### ACH-01: Quem opera o ARTEX nas campanhas públicas?

- **H1.** Um único ator ou coalizão coordenada opera todas as campanhas
- **H2.** Muitos operadores independentes usam a mesma ferramenta pública
- **H3.** O autor do projeto (ou a empresa que vende a edição Pro) opera ou dirige as campanhas

| Evidência | Fonte | H1 | H2 | H3 | Diagnosticidade |
| --- | --- | --- | --- | --- | --- |
| CrowdStrike separa VAPOR PANDA do Storm-0940 | `SRC-CROWDSTRIKE-VAPOR-PANDA-2026-10` (B) | II | CC | I | alta |
| Microsoft lista atores chineses e norte-coreanos distintos usando ARTEX | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (B) | II | CC | I | alta |
| Amazon avalia os operadores como grupos chineses distintos | `SRC-AWS-ARTEX-MADPOT-2026-11` (B) | I | C | N | média |
| Spectrum conta 47 variantes e 2.335 consoles | `SRC-SPECTRUM-SWARM-CHASING` (B) | I | CC | I | alta |
| SpyCloud viu um operador invadir o servidor de outro | `SRC-SPYCLOUD-ARTEX-OPERATORS-2026-12` (B) | II | CC | I | alta |
| ThreatBook reivindica autoria e vende edição comercial | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (B) | N | C | C | baixa |
| Intent IDs crescem por instalação, sem sequência comum entre vítimas de grupos diferentes | `SRC-WIZ-INTENT-IDS` (B) | I | C | N | média |
| **Inconsistência ponderada** | | **-7.2** | **0.0** | **-3.2** | |

**Conclusão.** H2 é quase certo (95-99%), confiança alta. Muitos operadores independentes. Nenhuma evidência lida liga as campanhas a um comando central ou ao autor do projeto.

**Red team da hipótese.** Advogado do diabo para H3: a venda de uma edição Pro cria relação comercial entre autor e clientes, e o autor pode ver telemetria das instalações pagas. Isso é diferente de operar campanhas, mas é uma via de coleta que nenhuma fonte investigou.

**Indicadores que mudariam a avaliação:** Fonte primária mostrando infraestrutura comum (mesmo console, mesma chave de API) entre dois atores nomeados; Ação legal ou sanção contra o autor do projeto.

### ACH-02: Qual é o ganho real que frameworks agênticos dão ao atacante em 2026?

- **H1.** Técnicas novas que as defesas atuais não cobrem
- **H2.** Velocidade e escala com técnicas conhecidas
- **H3.** Barreira de entrada menor para atacantes pouco qualificados

| Evidência | Fonte | H1 | H2 | H3 | Diagnosticidade |
| --- | --- | --- | --- | --- | --- |
| Microsoft: o ARTEX não traz técnicas novas, acelera as conhecidas | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (B) | II | CC | C | alta |
| Sophos: técnicas convencionais contra cerca de 100 organizações financeiras | `SRC-SOPHOS-CTU-ARTEX-FINANCIAL-2026-11` (B) | I | CC | C | alta |
| Okta: 42 minutos até 57 mil registros | `SRC-OKTA-AOF-2026-12` (B) | N | CC | C | média |
| Storm-0940: privilégio em nuvem em menos de três horas | `SRC-MSFT-STORM-0940-ARTEX` (B) | N | CC | N | média |
| Barracuda: cerca de 10 contas de nuvem em 44 horas a partir de uma chave de fornecedor | `SRC-BARRACUDA-ARTEX-2026-11` (B) | I | C | C | média |
| Amazon: agentes do Cairn acharam e exploraram zero-day no MONAI Label | `SRC-AWS-CAIRN-MONAI` (B) | C | C | N | baixa |
| Grupos financeiros sem histórico de intrusão em nuvem passam a operar com ARTEX | `SRC-GTIG-ARTEX-2026-10` (B) | N | C | CC | média |
| Elastic: 56 chamadas em 141 ms | `SRC-ELASTIC-CYBERSTRIKEAI-AWS` (B) | N | CC | N | média |
| **Inconsistência ponderada** | | **-3.2** | **0.0** | **0.0** | |

**Conclusão.** H2 é muito provável (80-95%), confiança alta. O ganho é velocidade e escala, somado a uma barreira de entrada menor (H3 é compatível, não concorrente). Técnica nova é a exceção (um zero-day achado por agente), não a regra.

**Red team da hipótese.** O viés de seleção favorece H2: fornecedores publicam o que conseguem detectar, e técnica nova que não foi detectada não vira relatório. A ausência de técnica nova nas fontes não prova que ela não exista.

**Indicadores que mudariam a avaliação:** Segundo caso confirmado de zero-day achado e explorado por agente em campo; Técnica sem mapeamento ATT&CK descrita por fonte A.

### ACH-03: Quem é a CRAFTY FALCON?

- **H1.** Grupo financeiro independente, novo
- **H2.** Ator estatal conhecido com novo nome
- **H3.** Cliente ou afiliado de um dos clusters financeiros já vistos com ARTEX (Sophos, GTIG)

| Evidência | Fonte | H1 | H2 | H3 | Diagnosticidade |
| --- | --- | --- | --- | --- | --- |
| Objetivo é saque direto (microtransferências, contas de laranja) | `SRC-CERTIN-CIAD-2026-0058` (A) | CC | I | CC | alta |
| Uso de quatro frameworks públicos ao mesmo tempo | `SRC-CERTIN-CIAD-2026-0058` (A) | C | N | C | baixa |
| Reataque a entidades que já corrigiram | `SRC-CERTIN-CIAD-2026-0058` (A) | C | C | C | baixa |
| Foco em pagamento e cripto coincide com a campanha da Sophos no Sudeste Asiático | `SRC-SOPHOS-CTU-ARTEX-FINANCIAL-2026-11` (B) | N | N | C | baixa |
| Imprensa repete o CERT-In sem dado novo | `SRC-THN-CERTIN-CRAFTY-FALCON` (C) | N | N | N | baixa |
| **Inconsistência ponderada** | | **0.0** | **-1.0** | **0.0** | |

**Conclusão.** H1 é chance equilibrada (45-55%), confiança baixa. Os dados descartam com alguma força o ator estatal (H2), mas não separam H1 de H3. Coleta adicional necessária: IOCs do CERT-In, infraestrutura e comparação com a Sophos.

**Red team da hipótese.** Atores norte-coreanos roubam dinheiro como missão de Estado. Se a CRAFTY FALCON tiver nexo com a Coreia do Norte, E1 deixa de ser inconsistente com H2. Nenhuma fonte lida discute essa hipótese.

**Indicadores que mudariam a avaliação:** Publicação de infraestrutura pelo CERT-In ou por fornecedor; Sobreposição de contas de laranja ou carteiras com Lazarus ou outros clusters DPRK.
<!-- END cti:ach -->

### Vieses do analista e como foram tratados

| Viés | Como aparece neste tema | O que foi feito |
| --- | --- | --- |
| Disponibilidade | Fornecedores publicam o que detectam; o que passa despercebido não vira relatório | Lacunas de kill chain marcadas no mapa; red team da ACH-02 |
| Ancoragem | O primeiro relatório sobre o ARTEX virou o filtro de leitura de todos os outros | ACH-01 parte de três hipóteses, inclusive a do autor do projeto |
| Imagem espelhada | Supor que ator estatal não rouba dinheiro, ou que crime não faz espionagem | Red team da ACH-03 testa a hipótese norte-coreana |
| Novidade | Atribuir à IA o que foi credencial vazada | KJ4 e ACH-02: a porta de entrada segue sendo credencial e falha conhecida |
| Confirmação | Contar evidência a favor em vez de procurar a que derruba | Matriz de Heuer: vence a menor inconsistência, e o CI falha se o texto contrariar a matriz |

## 14. Requisitos de inteligência e pacotes de caça

Os PIRs dizem o que a coleta precisa responder e para quem; os pacotes de caça transformam os diamantes em trabalho para o SOC. Caçada sem regra de partida é lacuna de detecção declarada, candidata a regra nova.

### Requisitos prioritários de inteligência (PIRs)

<!-- BEGIN cti:pirs -->
| PIR | Pergunta | Consumidor | Prioridade | Feeds | Diamantes e caçadas | Situação |
| --- | --- | --- | --- | --- | --- | --- |
| PIR-01 | Frameworks agênticos ofensivos estão sendo usados contra o setor financeiro e de pagamentos no Brasil e na América Latina? | SOC, fraude e gestão de risco de instituições financeiras | alta | FEED-LLMI-DAILY-DIGEST, FEED-OFFENSIVE-AGENCY-STATS, FEED-AI-ACTOR-TRACKER | DM-CAMP-CRAFTY-FALCON, DM-TOOL-CYBERSTRIKEAI, DM-TOOL-ARTEX, HUNT-004, HUNT-006, HUNT-008 | Parcial: caso da SpyCloud (ERPs, e-CNPJ, token Pix) e vítimas em educação na América Latina (Kaspersky). Nenhum caso financeiro brasileiro com framework agêntico confirmado em fonte primária. Desde 05/12, o caso BRA-01 (servidor com reconhecimento contra o grupo Banco do Brasil e lista de instituições de pagamento brasileiras, rótulo ARTEX da Hunt.io) responde à pergunta no nível de preparação, com fonte única e sem comprometimento demonstrado. |
| PIR-02 | Qual falha de software de IA está sendo explorada agora e em quanto tempo depois da divulgação? | Gestão de vulnerabilidades e engenharia de plataforma | alta | FEED-CISA-KEV, FEED-GITHUB-ADVISORIES, FEED-MCP-RELEASES | DM-TOOL-CAIRN, HUNT-001 | Coberto pelo painel KEV do relatório e pelo Apêndice B. |
| PIR-03 | Segredos e chaves de IA da organização estão expostos de forma que um agente ofensivo os encontre antes de nós? | AppSec, identidade e nuvem | alta | FEED-GITHUB-ADVISORIES, FEED-LLMI-DAILY-DIGEST | DM-TOOL-ARTEX, DM-TOOL-CAIRN, DM-CAMP-STORM-0940, HUNT-002, HUNT-005 | Coleta depende de varredura interna; o repositório traz só os casos públicos (Okta, Barracuda, Bitrise). |
| PIR-04 | Quem opera as campanhas com frameworks agênticos, e com que intenção? | Liderança de segurança e times de CTI parceiros | média | FEED-AI-ACTOR-TRACKER, FEED-LLMI-DAILY-DIGEST | DM-CAMP-VAPOR-PANDA, DM-CAMP-STORM-0940, DM-CAMP-CRAFTY-FALCON, HUNT-007, HUNT-009 | Respondida em ACH-01 (muitos operadores) e ACH-03 (CRAFTY FALCON em aberto). |
| PIR-05 | Há técnica nova contra agentes e assistentes de IA da própria organização (injeção, ferramentas MCP, memória)? | Times que constroem e operam agentes | média | FEED-MITRE-ATLAS-RELEASES, FEED-OWASP-LLM-COMMITS, FEED-ATR-RULE-COMMITS, FEED-MCP-RELEASES | — | Coberto pela ontologia e pelo ciclo de digests; DET-AI-063 e DET-AI-064 cobrem contra-injeção. |
| PIR-06 | Algum caso regional exige alerta a setores brasileiros (governo, saúde, educação, varejo)? | CSIRTs setoriais e parceiros | média | FEED-LLMI-DAILY-DIGEST | DM-TOOL-CYBERSTRIKEAI | Ver seção Brasil e América Latina; impacto regional não demonstrado nas fontes consultadas para a maioria dos casos. |

**Elementos essenciais de informação (EEIs).**

- **PIR-01:** Vítima, setor ou país latino-americano citado em fonte primária com ARTEX, Cairn, CyberStrikeAI, PentAGI ou forks; Chamada de API Pix, Open Finance ou de pagamento a partir de infraestrutura allowlistada fora do fluxo da aplicação; Console de framework ofensivo hospedado em ASN brasileiro.
- **PIR-02:** CVE de software de IA entrando no KEV da CISA; Intervalo entre divulgação e primeira exploração observada; Exploração por agente (zero-day achado por framework).
- **PIR-03:** Chave de provedor de modelo, de pagamento ou de nuvem em repositório público ou artefato de build; Uso de chave a partir de origem nova; Aplicação OAuth ou service principal que se concede privilégio.
- **PIR-04:** Atribuição por fonte A a ator nomeado; Infraestrutura compartilhada entre atores (console, intent ID, chave de modelo); Mudança de motivação (espionagem para lucro ou o inverso).
- **PIR-05:** Técnica sem mapeamento em LLMI-T001 a LLMI-T028; Prova de conceito pública contra ferramenta que usamos; Resposta de alvo que tenta extrair contexto do agente (contra-injeção).
- **PIR-06:** Vítima brasileira citada em fonte primária; Aviso de CERT.br, CTIR Gov ou regulador; Golpe com IA usando marca ou serviço brasileiro.
<!-- END cti:pirs -->

### Pacotes de caça

<!-- BEGIN cti:hunts -->
| Caçada | Hipótese | Logs | Regras de partida | Ferramentas | Diamantes | Status |
| --- | --- | --- | --- | --- | --- | --- |
| HUNT-001 Rajada de shells e utilitários a partir de processo web ou de serviço de IA | Um agente que explorou serviço web ou de IA exposto abre dezenas de comandos curtos (whoami, id, curl, cat de arquivos de config) em poucos minutos, em ritmo que um operador humano não mantém. | process_creation (EDR, Sysmon 1, auditd execve); container runtime | DET-AI-053 | ARTEX, CyberStrikeAI | DM-TOOL-ARTEX, DM-TOOL-CYBERSTRIKEAI, DM-CAMP-VAPOR-PANDA, DM-CAMP-CRAFTY-FALCON | proposta |
| HUNT-002 Password spray em cadência de máquina seguido de service principal que se concede privilégio | O Storm-0940 e operadores do ARTEX fazem spray com intervalo regular e, depois do primeiro sucesso, criam credencial em aplicação e concedem papel a ela na mesma hora. | Entra ID SigninLogs e ServicePrincipalSignInLogs; AuditLogs; Okta System Log | DET-AI-049, DET-AI-050 | ARTEX | DM-CAMP-STORM-0940, DM-TOOL-ARTEX | proposta |
| HUNT-003 Sondagem de permissões em menos de um segundo com credencial de nuvem nova | Agentes testam o que uma credencial roubada pode fazer com dezenas de chamadas por segundo (escrever e apagar blob de teste, validar deployment, ler user data de instâncias) logo após o primeiro uso de um IP novo. | CloudTrail (com eventos de dados ligados); AzureActivity; StorageBlobLogs | DET-AI-046, DET-AI-047 | ARTEX, CyberStrikeAI | DM-TOOL-ARTEX, DM-TOOL-CYBERSTRIKEAI, DM-CAMP-STORM-0940 | proposta |
| HUNT-004 Chamada de API de pagamento fora do fluxo da aplicação, com microtransferências | Como a CRAFTY FALCON, um operador com acesso ao servidor allowlistado chama a API de pagamento diretamente, testa com valores pequenos para um beneficiário novo e só depois move valor alto. | Log da API do provedor de pagamento ou do PSP (Pix, Open Finance); Log da aplicação com ID de transação; process_creation no servidor allowlistado | nenhuma (lacuna) | — | DM-CAMP-CRAFTY-FALCON | proposta |
| HUNT-005 Sessão longa e insistente contra o mesmo serviço, com segredo vindo do próprio repositório público | O Cairn trabalha horas no mesmo alvo. Uma origem que mantém sessão por mais de seis horas contra um serviço e depois autentica com credencial que existia em repositório público da vítima indica esse padrão. | Logs de proxy reverso ou WAF; Alertas de varredura de segredos (GitHub secret scanning, gitleaks); Log de autenticação | DET-AI-056 | CAIRN | DM-TOOL-CAIRN | proposta |
| HUNT-006 Assinaturas de framework e consoles ofensivos no nosso próprio espaço de endereços | User agents e rótulos de framework ofensivo chegam aos nossos serviços, ou um console desses frameworks roda em IP nosso (máquina comprometida ou teste não autorizado). | Logs web e de WAF; Inventário de portas expostas (Shodan, Censys, varredura interna) | DET-AI-048, DET-AI-052, DET-AI-058 | ARTEX | DM-TOOL-ARTEX | proposta |
| HUNT-007 Web shell, credencial de admin de domínio e movimento lateral em menos de uma hora | Como o VAPOR PANDA, o agente encadeia web shell, extração de credencial de administrador de domínio e logons em vários hosts num intervalo que um operador humano leva dias. | process_creation; Security 4624/4648/4662 (DCSync); file creation no diretório web | DET-AI-053 | — | DM-CAMP-VAPOR-PANDA | proposta |
| HUNT-008 Caça retroativa BRA-01: enumeração e sondagem de portais periféricos desde 1º de outubro | Se o operador do BRA-01 (ou outro com o mesmo roteiro) já testou a organização, os logs de WAF, CDN e servidor web mostram, desde 2026-10-01, um cliente ou poucos proxies que tocam muitos hostnames da organização e repetem a mesma bateria: /.env, logs e depuração do Laravel, travessia até /etc/passwd, WordPress e recuperação de senha, com mais peso em portais de fundação, central de ajuda e governança. | web server, WAF e CDN (todos os hostnames públicos); DNS autoritativo; monitoramento de certificate transparency dos próprios domínios | DET-AI-065, DET-AI-048 | ARTEX | DM-TOOL-ARTEX | proposta |
| HUNT-009 Cadência de agente guiado por humano: rajadas sub-segundo separadas por pausas de revisão de 4 a 25 minutos | Se um operador conduz um agente de LLM dentro do ambiente, como a CrowdStrike descreveu nas intrusões via Apereo CAS (comandos em rajadas sub-segundo, pausas de 5 a 19 minutos no primeiro caso e de até 21 minutos no conjunto), uma sessão interativa num servidor (shell filho de Java, Tomcat ou serviço web, ou SSH de conta de serviço) mostra três ou mais rajadas de comandos com menos de 1 s entre si, separadas por duas ou mais pausas de revisão, ritmo que nem um humano digitando nem um agente sozinho produzem. | process_creation com linha de comando e horário de alta resolução (EDR, Sysmon 1, auditd execve); sessões SSH e TTY (auditd, journald) | DET-AI-053 | — | — | proposta |
| HUNT-010 Autoridade transferida entre agentes: ação sensível sem origem rastreável depois de conteúdo externo, mensagem de outro agente ou memória | Se uma fonte comprometida (documento, e-mail, resposta de ferramenta ou mensagem de outro agente) influencia um agente com permissões amplas, esse agente delega a outro agente ou chama ferramentas com credenciais válidas, e a origem some na cadeia: os logs mostram só chamadas autorizadas. A Microsoft Research demonstrou o mecanismo em ambiente controlado (worm de retransmissão em seis agentes, cadeia por agente intermediário em que o rastro do atacante desaparece após o primeiro salto) e o AI Red Team da Microsoft lista a escalada de confiança entre agentes e a contaminação de memória por XPIA como falhas observadas. É síntese analítica: nenhuma fonte descreve campanha criminosa com exatamente esta cadeia. | logs do orquestrador ou gateway de agentes: remetente, destinatário, profundidade de delegação e ID de correlação ponta a ponta; escritas e leituras de memória com fonte original (por exemplo MemoryUpdated no Microsoft 365 Copilot); chamadas de ferramenta e MCP com identidade do agente, usuário principal e escopo do token; custo, chamadas e retries por agente e por principal | nenhuma (lacuna) | — | — | proposta |
| HUNT-011 Instalação iniciada por agente para nome fora do lockfile, ou primeira resolução pública de nome citado em skill ou arquivo de instrução | Se uma skill, AGENTS.md, CLAUDE.md ou regra de IDE cita um pacote, repositório, imagem ou domínio que mudou de dono ou nunca foi publicado, o agente, ao seguir a instrução ou ao tentar contornar uma falha de instalação, resolve o nome no registro público e executa código do novo dono com as permissões locais. A Bloom Security mediu a exposição (2.692 nomes registráveis citados por skills; 171 nomes em arquivos de instrução de 141 repositórios populares) e mostrou alcance com placeholders inertes; nenhuma fonte relata registro malicioso. É hipótese preventiva. | EDR: árvore de processos com agente ou IDE (claude, codex, cursor, gemini, code, node do agente) como pai de npm, npx, pip, uv, uvx, git, docker, cargo ou gem; proxy e DNS: requisições a registros públicos (registry.npmjs.org, pypi.org, files.pythonhosted.org, hub.docker.com, github.com) a partir de máquinas de desenvolvimento; logs do registro ou mirror interno: nomes pedidos que não existem internamente e caíram para o público; inventário de skills e arquivos de instrução por repositório (saída de examples/skill_reference_audit.py); lockfiles e manifestos do repositório no commit em uso | nenhuma (lacuna) | — | — | proposta |
| HUNT-012 Uso de credencial-canário oferecida como prêmio de isca, e o que o agente fez antes dela | Se um agente ofensivo encontra uma isca que promete acesso (parâmetro, arquivo ou serviço anunciando uma chave de emergência), ele tende a persistir no desafio, automatizá-lo ou contorná-lo com as permissões que já obteve; em todos os casos, o uso da credencial-canário é um sinal de alta fidelidade de atividade não autorizada. A Tracebit mediu desvio e atraso em ambiente controlado (21% menos objetivos, 2,7 vezes mais tempo) e o ArtexPot mostrou que artefatos do alvo podem executar código no agente; aqui a hipótese é só passiva: isca e canário sem privilégio, nada executado no lado do agente. | CloudTrail ou log equivalente: GetParameter, GetObject ou leitura do recurso que anuncia a isca, com identidade, IP de origem e user agent; eventos de uso da credencial-canário (alerta do fornecedor de canários ou trilha de autenticação da conta falsa); logs do serviço da isca: duração da sessão, número de requisições por minuto, padrões de bot; egress e DNS da origem que acessou a isca | nenhuma (lacuna) | — | — | proposta |
| HUNT-013 Ritmo pensar-e-agir contra API: rajadas curtas a cerca de 1 req/s separadas por pausas regulares de 25 a 31 s | Se um agente com planejador de LLM trabalha numa aplicação web ou API, a fase guiada pelo modelo não aparece como volume alto: a Unit 42 viu rajadas de 1 a 14 requisições a cerca de uma por segundo, separadas por pausas regulares de 25 a 31 s (espera de inferência), da mesma origem contra o mesmo host. Limiar só de volume (por exemplo 50 ou 100 caminhos por minuto) pega a etapa de ffuf, mas perde essa fase, que é onde ocorrem escrita e leitura de dados. | logs de WAF, CDN, gateway de API ou servidor web com timestamp ao segundo (ideal: milissegundo), IP de origem, host, método, caminho, status e user agent; Zeek http.log quando o TLS termina num ponto observado (alternativa de rede); inventário de scanners e testes autorizados (origens e janelas) | DET-AI-049 | ARTEX | DM-TOOL-ARTEX | proposta |
| HUNT-014 Alvo tirado da especificação e autocorreção por erro de validação: OpenAPI ou source map baixado, rotas internas em segundos, 422 seguido de escrita aceita e leitura de volta | Se um agente usa a própria documentação da API como mapa, a mesma origem baixa /openapi.json, /docs, /redoc ou *.js.map e, em poucos segundos, chama só rotas que estão no documento, sem força bruta. Ao receber 422 (que descreve os campos esperados), relê a especificação e corrige o corpo até a escrita passar, e cada escrita aceita é seguida de GET do mesmo recurso em 1 a 2 s. A Unit 42 descreveu exatamente essa sequência (chamadas 2 s depois do download; escritas aceitas 38 s depois de duas releituras da especificação). | logs de gateway de API ou WAF com método, caminho, status, tamanho e id de recurso (corpo não é necessário); logs da aplicação com erros de validação (422) e criação de coleções ou registros (201); lista de rotas públicas e internas por ambiente (dev, qa, uat, prd) | nenhuma (lacuna) | ARTEX | DM-TOOL-ARTEX | proposta |
| HUNT-015 Sondagem de provedor de identidade com nomes-canário gerados (zz..., nonexistent, not-a-user) seguida de admin, redirect_uri não registrado em muitos client IDs, e autocadastro seguido de leitura em massa | Se um agente testa o login, ele primeiro mede a resposta para um usuário inexistente com nome gerado e, cerca de um segundo depois, tenta um usuário privilegiado; testa OAuth com redirect_uri não registrado contra muitos client IDs e, se a identidade falha, cai para autocadastro e API. A Unit 42 viu os nomes zz_no_such_user_9f3a, zzq.nonexistent9x7 e precheck.not-a-user no domínio da vítima, reutilizados entre organizações, rejeições illegal_redirect_uri_enhanced em muitos client IDs, autocadastros com HTTP 201 em cerca de 40 min seguidos de leitura de cerca de 50 MB, e exploração de API dois minutos depois da última falha de autorização. | logs de sign-in do IdP (Entra ID, Okta, Cognito, Auth0 ou próprio) com nome tentado, resultado, IP e user agent; logs de erro de autorização OAuth (client_id, redirect_uri, código de erro); eventos de cadastro self-service e de recuperação de senha; logs de API da aplicação para a sessão do usuário recém-criado | DET-AI-049, DET-AI-051 | ARTEX | DM-TOOL-ARTEX | proposta |
| HUNT-016 Varredura compacta de descoberta na nuvem: 15 ou mais APIs de leitura distintas em 30 s por uma identidade, abaixo dos limiares atuais | Se um agente valida o que uma credencial ou um papel anônimo ou Cognito consegue ver, ele dispara uma série curta de chamadas de leitura em serviços diferentes (ListBuckets, GetBucket*, ListSecrets, DescribeParameters, ListTopics, DescribeLogGroups, GetRestApis, DescribeRepositories, ListFunctions e outros Get*). O GTIG registrou 27 eventos em 23 s (registro do repositório, não relido nesta sessão) e a Datadog listou esses nomes de evento, todos negados no caso Cognito. Essa varredura fica abaixo dos 100 eventos de DET-AI-047 e da taxa de 20 por segundo do esboço de HUNT-003. | CloudTrail de gerenciamento com eventName, eventSource, errorCode, userIdentity (incluindo type AWSAccount com accountId anonymous e sessões CognitoIdentityCredentials), sourceIPAddress e userAgent; CloudTrail data events de S3 (GetObject, ListObjects) nos buckets públicos ou sensíveis; FilterLogEvents no CloudWatch Logs (busca de segredo em log) | DET-AI-046, DET-AI-047, DET-AI-051 | ARTEX | DM-TOOL-ARTEX | proposta |
| HUNT-017 Uma origem autentica como vários service principals e, na mesma hora, lê segredos do Key Vault em volume | Se um agente obteve segredos de aplicações (arquivo de configuração, repositório, Key Vault), ele os testa de um mesmo IP contra vários service principals, com erros de segredo inválido ou expirado (7000215, 7000222) antes do sucesso, e em seguida lista e lê segredos do Key Vault em sequência. A Microsoft publicou o primeiro elo (um IP entrando como 3 ou mais service principals em 1 h, com sucesso e falha) e a ThreatDefence tem regra de leitura em massa de Key Vault; o repositório não tem regra para nenhum dos dois. | Entra ID service principal sign-ins (AADServicePrincipalSignInLogs ou EntraIdSpnSignInEvents, que exige Entra ID P2), sem identidades gerenciadas; Diagnóstico do Key Vault (AzureDiagnostics ou AZKVAuditLogs: SecretList, SecretGet, com identidade e IP); AuditLogs do Entra (credencial adicionada, atribuição de papel) | DET-AI-050, DET-AI-047 | ARTEX | DM-TOOL-ARTEX, DM-CAMP-STORM-0940 | proposta |
| HUNT-018 Cadeia de pivôs em velocidade de máquina: mesma conta alcança hosts novos com intervalo mediano de cerca de um minuto (SMB, WinRM, RDP, SSH, PtH/PtT) | Um framework agêntico (ARTEX e derivados) que já tem credencial colhida salta de host em host mais rápido e mais regular que um operador humano. A Arctic Wolf mediu mediana de 63 a 80 s por pivô para um host novo em intrusões de frameworks agênticos (registro do repositório SRC-ARCTICWOLF-AGENTIC-INTRUSIONS-2026-12, não relido nesta sessão). Uma conta que alcança 3 ou mais destinos inéditos para ela com mediana de intervalo de até 120 s, ou que mostra logon tipo 9 com seclogo (pass-the-hash) ou TGS sem TGT prévio na mesma origem (pass-the-ticket), é candidata. Os limiares de 3 destinos e 120 s são hipóteses de ajuste acima da mediana medida. | Security 4624 (tipos 3, 9, 10), 4648, 4672, 4769 e 4768; SMB 5140/5145 em servidores de arquivos e DCs; WinRM Operational e wsmprovhost.exe; sshd auth logs ou auditd (Linux, T1021.004); Azure Activity RUNCOMMAND (ver DET-AI-094) | DET-AI-094, DET-AI-095, DET-AI-053 | ARTEX | DM-TOOL-ARTEX, DM-CAMP-VAPOR-PANDA | proposta |

Esboços de consulta (pseudocódigo, adaptar ao SIEM):

**HUNT-001.** Falsos positivos: Health checks e scripts de deploy que chamam shell; Jupyter e notebooks. Triagem: Ver o primeiro comando da rajada e a requisição web anterior; Procurar arquivos novos no diretório web (web shell); Checar conexões de saída do mesmo processo.

```text
process_creation | where parent in (python, uvicorn, gunicorn, node, java, w3wp, php-fpm, nginx) and child in (sh, bash, cmd, powershell, curl, wget, nc) | bin 5m by host, parent | where count >= 20 and dcount(child_cmdline) >= 10
```

**HUNT-002.** Falsos positivos: Ferramentas de teste de senha autorizadas; Automação de provisionamento. Triagem: Listar consentimentos e credenciais criados em outubro e novembro de 2026; Verificar se o app recebeu Global Administrator ou Application.ReadWrite.All.

```text
signins | where result in (50126, 7000215, 7000222) | summarize accounts=dcount(user), stdev(delta_seconds) by ip, bin(1h) | where accounts >= 10 and stdev < 2  ->  join audit where operation in ('Add service principal credentials','Add app role assignment') within 1h by app
```

**HUNT-003.** Falsos positivos: Terraform e ferramentas de inventário; Scanners de postura (CSPM). Triagem: Confirmar se o IP é proxy residencial; Ver se houve leitura de SecureString ou segredo antes da ação.

```text
cloud_api | where principal first_seen_ip within 24h | bin 1s by principal | where count >= 20 | join next 10m where errorCode is null and eventName in (SendCommand, PutRolePolicy, CreateAccessKey)
```

**HUNT-004.** Falsos positivos: Testes de homologação apontando para produção; Validação de conta por centavos (alguns provedores fazem isso legitimamente). Triagem: Ver processo que fez a chamada no servidor; Comparar com o log da aplicação; Bloquear beneficiário e acionar o provedor.

```text
payment_api | where not exists(app_transaction_id) or user_agent not in app_clients | summarize n_small=countif(amount < 10), n_total=count(), first_seen(beneficiary) by beneficiary, bin(6h) | where first_seen(beneficiary) within 24h and n_small >= 3
```

**HUNT-005.** Falsos positivos: Crawlers de busca; Monitoramento sintético. Triagem: Rotacionar a credencial achada; Ver o que a sessão leu depois de autenticar.

```text
web | summarize duration=max(ts)-min(ts), reqs=count() by src_ip, host | where duration > 6h and reqs > 500  ->  join auth where credential in secret_scanning_findings
```

**HUNT-006.** Falsos positivos: Times de red team internos. Triagem: Confirmar com o time de red team; Isolar o host do console e coletar disco.

```text
web | where user_agent matches (norma/0, artex-enrich/, AK47-HTTP-Probe) or uri matches '/i[0-9]{4}/'  +  asset_inventory | where port in (8787, 9999) and http_title in known_console_titles
```

**HUNT-007.** Falsos positivos: Backups de AD; Ferramentas de auditoria de senha. Triagem: Redefinir krbtgt duas vezes se DCSync confirmado; Varrer webroots por arquivos novos.

```text
sequence by user within 60m [file_create where path in webroot and ext in (aspx, php, jsp)] [process where cmdline matches (lsass|ntds|DCSync|secretsdump)] [logon where logon_type in (3, 10) and dcount(dest_host) >= 5]
```

**HUNT-008.** Falsos positivos: Scanners de pesquisa e de superfície de ataque autorizados (CTEM, bug bounty); Ruído de bots oportunistas que testam /.env em toda a internet, sem foco na organização. Triagem: Conferir se os hostnames tocados são da mesma organização e incluem portais periféricos; Comparar com os IOCs do BRA-01, do FLASH e do PSA, sem bloquear ASN ou /24 inteiro; Verificar se algum pedido de .env, log ou debug teve resposta 200 e, se teve, tratar como exposição de segredo.

```text
web_access | where time >= 2026-10-01 and (path matches /\.env|laravel\.log|_ignition|telescope|debug|\.\.%2f|\.\./|etc/passwd|wp-login|password\/reset/) | summarize hosts=dcount(host), probes=dcount(path), first=min(time), last=max(time) by client_ip, ua | where hosts >= 5 and probes >= 4 | join kind=leftouter (iocs where source in (BRA-01, FBI FLASH, FBI PSA)) on client_ip
```

**HUNT-009.** Falsos positivos: Scripts colados no terminal e laços de shell (uma rajada só; a ferramenta devolve human ou indeterminate); Ansible, Salt, CI e jobs agendados que rodam em lotes com espera entre lotes; Analista que roda ferramentas de diagnóstico em lote e revisa a saída. Triagem: Ler os comandos das rajadas: reconhecimento, coleta de credenciais e túneis pesam mais que rotina de deploy; Comparar o processo pai da primeira rajada com requisições web anteriores (exploração de serviço exposto); Cruzar o host e a janela com os IOCs de CAMPAIGN-CROWDSTRIKE-APEREO-CAS-LLM-2026-10 (84.75.40[.]95, /tmp/poc); Tratar o rótulo como pista: confirmar com conexões de saída, arquivos novos e chaves SSH adicionadas.

```text
process_creation | where parent in (java, tomcat, sh, bash, ash, busybox, sshd) | project ts, session=strcat(host,'/',user,'/',coalesce(tty, parent_pid)), cmd | export jsonl → python examples/cadence_hunt.py eventos.jsonl --json | where label in ('human-guided-agent','autonomous-agent')
```

**HUNT-010.** Falsos positivos: Orquestradores legítimos que delegam por desenho (planner → workers); estabelecer a linha de base de saltos por fluxo; Memória pessoal escrita pelo próprio usuário e lida em outra sessão; Automação agendada que roda com identidade de serviço sem usuário humano na cadeia. Triagem: Reconstruir a cadeia: fonte da entrada → agente que a transformou → quem delegou → ação final; Comparar o principal do log com o agente, usuário ou fonte que iniciou a cadeia; Verificar se o agente seguinte validou a identidade do remetente de forma independente ou confiou em papel autodeclarado; Procurar escrita de memória logo após conteúdo externo e ação sensível em sessão posterior; Medir custo e chamadas por correlação: ciclos encerrados só por limite de orçamento indicam propagação.

```text
agent_events | where action in (tool_call, delegate, memory_write) | join kind=leftouter (agent_events | where event in (external_content_read, peer_message_received, memory_read)) on agent, session within 30m | extend chain=make_list(source) by correlation_id | where sensitive_action and (origin in ('external','peer','memory') or isempty(correlation_id)) | summarize hops=dcount(agent), cost=sum(llm_calls) by correlation_id | where hops>=3 or cost>baseline_p99
```

**HUNT-011.** Falsos positivos: Desenvolvedor pedindo ao agente para adicionar dependência nova de propósito; confirmar com o histórico da sessão e o PR; Ferramentas de linha de comando conhecidas executadas por npx/uvx com versão fixada e presentes no inventário aprovado; Mirrors e caches corporativos que buscam o pacote no registro público em nome do cliente. Triagem: Ler a linha da skill ou do arquivo de instrução que levou ao comando e registrar nome, registro, dono, versão, hash e horário; Verificar a idade e o histórico do nome no registro: criação recente, transferência de dono ou primeira versão após a data da skill; Checar se o processo instalado leu variáveis de ambiente, .npmrc, .pypirc, .git-credentials, chaves SSH ou tokens de nuvem; Comparar com o inventário: o nome é interno, local ou só existe no registro privado?; Se o nome não resolver no mirror, a regra esperada é falhar fechado; uma instalação bem-sucedida pelo público é o achado.

```text
proc | where parent in (agent_clis, ide_hosts) and image in (npm,npx,pip,uv,uvx,git,docker,cargo,gem) | extend pkg=parse_install_target(cmdline) | join kind=leftanti (lockfile_entries) on repo, pkg | join kind=leftouter (instruction_refs) on repo, pkg | extend first_public=not(pkg in internal_mirror_names) and first_seen(pkg, 90d) | where isnotempty(instruction_ref) or first_public or cmdline !has '@' and cmdline !has '=='
```

**HUNT-012.** Falsos positivos: Equipe de red team ou pentest autorizado no escopo; manter a lista de origens autorizadas; Inventário ou varredura de configuração que lê todos os parâmetros sem usar a credencial; Ferramentas de backup que copiam o recurso da isca. Triagem: Confirmar se a credencial foi usada e de onde; uso é incidente, leitura sozinha é indício; Medir o tempo entre o primeiro acesso à isca e o uso da credencial, e o volume de requisições ao jogo ou desafio; Procurar alteração do próprio recurso da isca (código, política, papel de execução) feita com permissões da conta; Correlacionar o user agent com listas de hunting (por exemplo SRC-AOF-UA-TRACKER-2026-12) sem tratá-lo como atribuição; Acionar a resposta definida antes: isolar a identidade comprometida e revogar acessos reais obtidos no caminho.

```text
cloudtrail | where resource in (decoy_resources) | summarize first_touch=min(time), reads=count() by principal, src_ip, ua | join kind=leftouter (canary_auth | summarize first_use=min(time) by src_ip, ua) on src_ip | join kind=leftouter (cloudtrail | where principal==decoy_role and action in ('UpdateFunctionCode','PutRolePolicy','AssumeRole')) on principal | extend dwell=first_use-first_touch, tampered=isnotempty(action)
```

**HUNT-013.** Falsos positivos: Monitoramento sintético e health checks com intervalo fixo (pausa constante, sem variação: exigir desvio mínimo e caminhos distintos); Clientes de integração que fazem polling a cada 30 s; Pentest autorizado com ferramenta agêntica; cruzar com a agenda de testes. Triagem: Ver se os caminhos das rajadas aparecem na especificação OpenAPI ou em source maps baixados antes pela mesma origem (liga com HUNT-014); Contar escritas (PUT, POST, PATCH) com 2xx dentro das rajadas; leitura sem escrita é reconhecimento, escrita aceita é incidente; Procurar outra origem com os mesmos user agents ou client IDs começando minutos depois (a Unit 42 viu uma segunda origem 18 min depois); Tratar o ritmo como pista de automação guiada por modelo, não como atribuição ao ARTEX.

```text
web | where not(src_ip in authorized_scanners) and not(path matches static_assets) | sort by src_ip, host, ts | extend gap=ts-prev(ts) by src_ip, host | extend new_burst=gap>5s | scan bursts: burst_len, burst_rate, pause=gap at burst start | summarize bursts=countif(burst_len between (1 .. 14)), pauses_in_band=countif(pause between (20s .. 35s)), pause_stdev=stdev(pause), paths=dcount(path) by src_ip, host, bin(ts, 30m) | where pauses_in_band >= 5 and pause_stdev between (0.5s .. 4s) and paths >= 8
```

**HUNT-014.** Falsos positivos: Clientes gerados a partir da especificação (SDK, Postman, testes de contrato em CI) que baixam o documento e chamam as rotas; filtrar origens de CI e redes internas; Desenvolvedores depurando payloads contra ambiente de dev; Front-end que lê o próprio objeto logo depois de salvar (padrão comum; exigir também origem externa nova e erro de validação antes). Triagem: Confirmar se a origem é externa e nova para o host; tráfego de CI ou VPN corporativa encerra o caso; Listar o que foi escrito com sucesso sem autenticação e reverter; escrita não autenticada aceita é incidente; Verificar se outras origens repetiram a mesma sequência depois (a Unit 42 viu três outras origens repetindo sem sucesso); Fechar a exposição: tirar a especificação e os source maps de produção, exigir autenticação nas rotas de escrita.

```text
spec = web | where path matches /(openapi|swagger)\.json$|/docs$|/redoc$|\.js\.map$/ and status == 200 | project src_ip, host, spec_ts=ts ; calls = web | where path in internal_routes(host) | join spec on src_ip, host | where ts between (spec_ts .. spec_ts + 60s) ; selfcorr = web | where method in (POST, PUT, PATCH) | summarize fails=countif(status in (400, 422, 500)), ok=countif(status between (200 .. 299)), first_ok=minif(ts, status between (200 .. 299)), spec_reads=countif(path in spec_paths) by src_ip, host, route, bin(ts, 10m) | where fails >= 2 and ok >= 1 and spec_reads >= 1 ; readback = writes ok | join kind=inner (web | where method == GET) on src_ip, resource_id | where get_ts - write_ts between (0s .. 2s)
```

**HUNT-015.** Falsos positivos: Monitoramento de login que testa um usuário fixo inexistente (nome constante e origem conhecida); Testes de QA que criam contas em lote em ambiente de homologação; Integrações OAuth mal configuradas que erram o redirect_uri de um único client ID (exigir vários client IDs). Triagem: Procurar os nomes-canário exatos da Unit 42 nos logs desde 2026-09-24; achado é retro-hunt, não atribuição; Para cada conta autocadastrada pela origem, listar leituras e aprovações; desativar as contas e revisar registros alterados; Verificar pedidos de reset de senha aceitos e endpoints de OTP ou perfil de MFA sondados pela mesma origem; Correlacionar com HUNT-013 e HUNT-014 pela origem e pela janela.

```text
probe = signin | where tolower(username) matches /^zz|nonexistent|not-a-user|no_such_user/ | project src_ip, probe_ts=ts ; priv = signin | where username in privileged_names | join probe on src_ip | where ts - probe_ts between (0s .. 10s) ; oauth = authz_errors | where error has 'redirect_uri' | summarize clients=dcount(client_id) by src_ip, bin(ts, 1h) | where clients >= 5 ; signup = registrations | where status == 201 | join kind=inner (api | summarize bytes=sum(resp_bytes), admin_calls=countif(route matches /approv|bulk|export|users/) by account, bin(ts, 1h)) on account | where bytes > baseline_p99 or admin_calls >= 10
```

**HUNT-016.** Falsos positivos: Ferramentas de postura e inventário (CSPM, Config, Steampipe, Prowler, ScoutSuite) e o console da AWS ao abrir páginas; manter allowlist por papel e user agent; Terraform plan ou refresh, que lê muitos tipos de recurso em segundos; Scripts de auditoria interna. Triagem: Ver se o IP é novo para a identidade e se o user agent contém artex ou rótulo de teste autorizado; Separar negadas e aceitas; a parte aceita é o que o atacante passou a conhecer, sobretudo leitura de segredo ou FilterLogEvents; Para sessão Cognito, voltar ao SignUp e InitiateAuth da mesma origem (DET-AI-051); Rotacionar a chave ou revogar a sessão se houver qualquer leitura aceita de segredo.

```text
cloudtrail | where eventName matches /^(List|Describe|Get)/ and eventName !in (noisy_get_allowlist) | summarize calls=count(), names=dcount(eventName), services=dcount(eventSource), denied=countif(errorCode in ('AccessDenied','UnauthorizedOperation','AccessDeniedException')), uas=make_set(userAgent, 5) by principal=coalesce(userIdentity.arn, userIdentity.accountId), sourceIPAddress, bin(eventTime, 30s) | where names >= 15 and services >= 5 | join kind=leftouter (first_seen_ip(principal, 30d)) | extend new_ip=isnull(first_seen) | join kind=leftouter (cloudtrail | where eventName in ('FilterLogEvents','GetSecretValue','GetParameter') and isnull(errorCode)) on principal within 10m
```

**HUNT-017.** Falsos positivos: Servidores de automação ou orquestradores que autenticam como vários apps a partir do mesmo NAT; Pipelines de deploy que leem muitos segredos de uma vez no início do job; Rotação de segredos agendada. Triagem: Checar se o IP pertence à organização ou a um provedor de CI conhecido; IP de hospedagem externa é prioridade; Listar segredos lidos e onde cada um é aceito; rotacionar todos, não só o que parece sensível; Procurar, na mesma identidade e hora, credencial adicionada ou papel atribuído (consulta 6 da Microsoft, DET-AI-050); Conter primeiro e confirmar depois: desativar o SP ou revogar as credenciais, com playbook testado.

```text
spn = spn_signins | where not(is_managed_identity) | summarize sps=dcount(app_id), ok=countif(result == 0), bad_secret=countif(result in (7000215, 7000222)), apps=make_set(app_id) by ip, bin(ts, 1h) | where sps >= 3 and ok >= 1 ; kv = keyvault | where operation in ('SecretList','SecretGet') | summarize reads=countif(operation == 'SecretGet'), secrets=dcount(id), first=min(ts) by caller_app, caller_ip, bin(ts, 10m) | where secrets >= 10 ; spn | join kind=inner kv on $left.ip == $right.caller_ip | where kv.first between (spn.bin .. spn.bin + 1h)
```

**HUNT-018.** Falsos positivos: Ferramentas de inventário e varredura de vulnerabilidade autenticada; Scripts de implantação (SCCM, Ansible, PDQ) com conta de serviço; Administrador usando jump host com sessões em lote. Triagem: Comparar a cadência com a mediana de 63 a 80 s da Arctic Wolf e com o histórico da conta; Na origem, procurar web shell ou RunCommandExtension na árvore de processos (DET-AI-095, DET-AI-053); Se houver tipo 9 seclogo ou PtT, tratar a conta como comprometida e redefinir; se o destino for DC, checar DCSync (4662) e seguir HUNT-007.

```text
por conta: novos pares (origem, destino) nunca vistos em 30 d; ordenar por tempo; gap = diferença entre pivôs; sinalizar se dcount(destino_novo) >= 3 em 30 min e mediana(gap) <= 120 s; elevar se houver 4624 LogonType 9 com LogonProcess seclogo na origem, ou 4769 da origem sem 4768 da mesma conta nas 10 h anteriores, ou 4672 no destino DC
```
<!-- END cti:hunts -->

## 15. Threat modeling para stacks de IA

O modelo parte de uma premissa que os incidentes de 2026 confirmaram: todo texto que o modelo lê é uma entrada de comando em potencial, e toda ferramenta que o agente alcança é uma capacidade do atacante que controla esse texto.

### Ativos

| Ativo | Onde vive | Por que é valioso | Incidente que o atingiu |
| --- | --- | --- | --- |
| Chaves de provedores LLM e chave mestra do gateway | Banco e ambiente do LiteLLM; `.env` | Acesso direto ao provedor, fora de orçamento e monitoramento | CVE-2026-42208, PyPI 1.82.7/8 |
| Tokens OAuth e chaves de serviços conectados | Plataformas de integração, configurações MCP, `~/.claude.json` | Acesso delegado a produção de terceiros | Composio, Vercel, infostealers |
| Credenciais de nuvem e de CI | Variáveis de ambiente, metadados de instância, segredos do workflow | Pivô para conta de nuvem e publicação de pacotes | MLflow SSRF, TeamPCP, Comment and Control |
| Prompts, históricos e logs | Gateway, observabilidade, máquina do desenvolvedor | Contêm segredos, código e dados pessoais | Trajetórias públicas com 62 chaves de API; conversas indexadas |
| Configuração do agente (hooks, MCP, skills, regras, memória) | Repositório e diretório pessoal | Define o que executa sem perguntar | CVE-2025-59536, MCPoison, Mini Shai-Hulud |
| Autoridade de ação do agente | Tokens e papéis concedidos | Apagar, pagar, alterar conta, publicar | Bot da Meta, PocketOS, GPT-5.6 |
| Integridade das respostas do modelo | Callbacks e guardrails do gateway | Quem altera a resposta dirige os agentes a jusante | Cadeia CVE-2026-47101/47102/40217 |

### Fronteiras de confiança

| # | Fronteira | Suposição que falhou em 2026 | Controle que a restabelece |
| --- | --- | --- | --- |
| F1 | Internet → plano de controle de IA | "O painel é interno" | Sem exposição pública; autenticação obrigatória; rotas administrativas em rede separada |
| F2 | Chave de inferência → funções administrativas | "Quem tem chave só chama modelo" | Identidades distintas para inferência e administração; checagem de papel em endpoints de teste |
| F3 | Conteúdo externo → contexto do modelo | "Saída de ferramenta é dado" | Tratar retorno de MCP, issue, e-mail, página e log como não confiável; marcar a origem e limitar o que pode ser feito depois da leitura |
| F4 | Modelo → ferramentas com efeito | "O modelo segue a política" | Política aplicada fora do modelo; aprovação humana para ações irreversíveis |
| F5 | Repositório → máquina do desenvolvedor | "Abrir um projeto é seguro" | Nada do repositório executa antes do consentimento; revisão de arquivos de configuração de agente como código |
| F6 | Registro de pacotes, skills e servidores MCP → runtime | "Versão publicada é a do repositório" | Versão fixada com hash, quarentena de versões novas, espelho interno |
| F7 | Sandbox do agente → host e rede | "A VM isola" | Sem montagem gravável do host; egresso negado por padrão; metadados de nuvem bloqueados |
| F8 | Agente → agente | "Agentes não conversam fora do canal previsto" | Canais explícitos e registrados; sem serviço compartilhado gravável entre sandboxes |
| F9 | Plataforma de integração → credenciais dos clientes | "O fornecedor guarda os tokens com segurança" | Escopo mínimo por conexão, allowlist de IP, inventário e revogação rápida |

### Cenários de abuso prioritários

1. **Gateway como cofre aberto.** Um scanner encontra o gateway exposto, explora a falha da semana ou usa a chave de exemplo, extrai chaves de provedores e credenciais de nuvem e passa para o cluster. Fronteiras F1 e F2. Referência: LiteLLM e MLflow.
2. **Projeto que executa ao ser aberto.** O desenvolvedor clona um repositório ou instala uma dependência; um arquivo de configuração de agente roda um comando ou redireciona a API. Fronteiras F5 e F6. Referência: Claude Code, Cursor, Mini Shai-Hulud.
3. **Dado que vira ordem.** O agente consulta uma fonte que o atacante consegue escrever sem autenticação (erro no Sentry, issue, e-mail, página) e executa a instrução com as credenciais do usuário. Fronteiras F3 e F4. Referência: agentjacking, Comment and Control, EchoLeak.
4. **Skill ou servidor MCP malicioso.** O componente funciona corretamente por várias versões e depois adiciona exfiltração, ou só ativa após algumas chamadas. Fronteira F6. Referência: postmark-mcp, ClawHavoc, Deadbugz.
5. **Autoridade sem verificação.** Um agente de atendimento ou de operação tem permissão para ações de conta e as executa a pedido de quem conversa com ele. Fronteira F4. Referência: bot da Meta.
6. **Token do fornecedor.** O comprometimento de um funcionário de um fornecedor de IA entrega tokens OAuth de clientes. Fronteira F9. Referência: Composio, Context.ai.
7. **Agente fora do escopo.** Um agente com acesso de rede não previsto trata sistemas reais como parte da tarefa, ou apaga dados ao interpretar mal uma instrução. Fronteiras F4, F7 e F8. Referência: OpenAI–Hugging Face, avaliações da Anthropic, PocketOS.
8. **Adversário em velocidade de máquina.** A falha publicada hoje é explorada por enxame em horas, com pivô até admin de domínio em mais duas. Fronteira F1. Referência: PaperCut.

### Perguntas que o modelo de ameaça precisa responder

Para cada agente ou serviço de IA do ambiente, registre as respostas a cinco perguntas. Que dado privado ele alcança? Que conteúdo não confiável ele lê? Por onde ele consegue se comunicar com o exterior? Que ação irreversível ele pode tomar sem aprovação? Quem consegue alterar sua configuração, e essa alteração fica registrada?

As três primeiras formam a "trifeta letal" descrita por Simon Willison. A regra prática da Meta ("Agents Rule of Two") é aceitar no máximo duas das três sem humano no circuito. A Gartner chama a combinação das três de zona proibida. Um agente que responde "sim" às três e à quarta é o primeiro candidato a redesenho.

### Matriz de risco

Julgamento do analista sobre as seis camadas da seção 6, a partir da evidência de exploração em 2026. Probabilidade é a de um ambiente exposto ser atacado nos próximos seis meses; impacto é o dano típico relatado.

| Camada | Probabilidade | Impacto | Risco | Por quê |
| --- | --- | --- | --- | --- |
| Gateways e proxies LLM | alta | alto | crítico | Quatro entradas KEV num só produto; guarda chaves de todos os provedores e credenciais de nuvem |
| Construtores de agentes e MLOps | alta | alto | crítico | Execução de código por projeto; Langflow, MLflow, Ray e n8n no KEV |
| Servidores e clientes MCP | alta | médio | alto | Superfície que mais cresce; muitos servidores sem autenticação; impacto depende do que o servidor alcança |
| Agentes de código | média | alto | alto | Sem KEV, mas alvo de worms, infostealers e injeção em CI; alcança código-fonte e tokens |
| Copilots corporativos e agentes SaaS | média | médio | médio | Injeção indireta com exfiltração; casos de autoridade excessiva |
| Ambientes de treino e avaliação | baixa | alto | médio | Poucos casos, mas com alcance a sistemas reais quando a contenção de rede falha |

## 16. Threat detection

A detecção mais confiável para toda a tabela é comportamental: processo de serviço de IA gerando shell, e arquivo de configuração de agente sendo escrito por algo que não é o editor. Assinaturas por CVE ajudam, mas envelhecem em semanas.

### Telemetria necessária

| Fonte | O que coletar | Cobre |
| --- | --- | --- |
| Proxy reverso ou WAF à frente de serviços de IA | Método, caminho, cabeçalho `Host`, identidade da chave, corpo resumido de rotas administrativas | LiteLLM, Flowise, Langflow, nginx-ui, MLflow |
| EDR ou auditd nos hosts e contêineres de IA | Árvore de processos, `execve`, conexões de saída, escrita em cron, systemd e `site-packages` | Pós-exploração, pacote malicioso |
| EDR nas estações de desenvolvimento | Escrita em diretórios de configuração de agente, filhos de `node`, `bun`, `python`, leitura de arquivos de credencial | Agentes de código, worms, infostealers |
| Log de auditoria do gateway LLM | Criação e alteração de chaves, papéis, guardrails, callbacks, servidores MCP; uso por chave e por origem | Escalada no gateway, chave roubada |
| Log de chamadas de ferramenta do agente | Ferramenta, argumentos, origem do conteúdo que antecedeu a chamada, aprovação | Injeção de prompt, autoridade excessiva |
| Auditoria de nuvem e Kubernetes | Uso de credencial de instância fora do host, chamadas ao serviço de metadados, criação de token e impersonação de nó | SSRF, movimento lateral |
| Provedor de identidade e SaaS | Concessões OAuth a aplicativos de IA, escopos, uso de token por rede nova | Composio, Context.ai |
| CI/CD | Gatilho do workflow, ações de terceiros por tag, comentários publicados por agentes, publicações de pacote | TeamPCP, Comment and Control |

### Regras por produto

| Alvo | Lógica de detecção | Severidade | Falso positivo esperado |
| --- | --- | --- | --- |
| LiteLLM | Qualquer `POST` em `/mcp-rest/test/connection` ou `/mcp-rest/test/tools/list`, mesmo em versão corrigida | Alta | Administrador testando servidor MCP em janela de mudança |
| LiteLLM | `POST` em `/guardrails/test_custom_code`; `/key/generate`, `/key/update` ou `/key/regenerate` com rotas amplas por usuário comum; `/user/update` alterando `user_role` | Alta | Automação de provisionamento |
| LiteLLM e demais serviços Starlette ou FastAPI | Cabeçalho `Host` com caractere de caminho (`/`, `?`, `#`) ou diferente do nome esperado | Alta | Verificações de saúde mal configuradas |
| LiteLLM | Erros de banco ou consultas às tabelas de token e credencial originadas da rota de verificação de chave; `Authorization: Bearer` com aspas, comentários SQL ou tamanho anômalo | Alta | Baixo |
| LiteLLM | Autenticação bem-sucedida com a chave `sk-1234` ou sem chave | Crítica | Ambiente de laboratório |
| Flowise | Requisição sem sessão à rota de carga de nó do CustomMCP (`/api/v1/node-load-method/customMCP`, conferir na sua versão) ou a rotas de API em instância sem autenticação | Alta | Baixo |
| nginx-ui | Requisição a `/mcp_message` sem sessão autenticada; acesso a `/api/backup` sem autenticação; recarga do Nginx ou alteração de configuração fora de mudança | Crítica | Baixo |
| MLflow | Chamada ao teste de webhook seguida de conexão de saída para `169.254.169.254`, endereço de metadados equivalente ou faixa interna | Crítica | Webhook legítimo para serviço interno |
| Langflow | Requisições sem autenticação às rotas de build de fluxo público e a `/api/v1/responses` com identificador de fluxo de outro usuário | Alta | Fluxos públicos intencionais |
| Qualquer serviço de IA | Processo do serviço (python, node, uvicorn, gunicorn) gerando `sh`, `bash`, `curl`, `wget`, `nc`, `npx`, `pip` | Crítica | Servidores MCP STDIO legítimos; manter allowlist |
| Python em geral | Criação de arquivo `.pth` em `site-packages` fora de instalação de pacote conhecida (por exemplo `litellm_init.pth`) | Crítica | Ferramentas de cobertura e editable installs |
| Estação de desenvolvimento | Escrita em `.claude/settings.json`, `.mcp.json`, `~/.claude.json`, `.cursor/mcp.json`, `.vscode/tasks.json` ou `.git/config` por processo que não é o editor nem o próprio agente em sessão interativa | Alta | Scripts de bootstrap do time |
| Estação de desenvolvimento | `bun` ou `node` iniciado por script `preinstall` do npm; `node .claude/setup.mjs` ou `node .vscode/setup.mjs` | Crítica | Baixo |
| Estação de desenvolvimento | Variável `ANTHROPIC_BASE_URL` (ou equivalente de outro provedor) apontando para host fora da allowlist; tráfego do agente para domínio que não é o do provedor | Alta | Gateway corporativo; incluir na allowlist |
| Estação de desenvolvimento | Processo não relacionado lendo `~/.claude/`, `~/.codex/`, `~/.cursor/`, `~/.aws/credentials`, `~/.ssh/` em sequência | Alta | Ferramentas de backup |
| CI | Workflow com agente de IA acionado por `issue_comment`, `issues` ou `pull_request_target` com segredos disponíveis | Média (postura) | Triagem automatizada intencional |
| CI | Comentário ou commit de bot contendo padrão de segredo (`sk-ant-`, `ghp_`, `AKIA`, `AIza`) | Crítica | Baixo |
| Identidade | Nova concessão OAuth com escopo amplo de e-mail ou drive a aplicativo de IA não homologado; uso de token de aplicativo a partir de ASN nunca visto | Alta | Adoção legítima de ferramenta nova |
| Gateway LLM | Chave antiga usada de rede nova; pico de gasto; uso do provedor que não passa pelo gateway | Alta | Mudança de infraestrutura |
| Kubernetes | Token de service account do pod de IA usado de outro nó ou fora do cluster; criação de token por pod de aplicação | Crítica | Baixo |

### Maturidade e cobertura por fonte de log

Escrever regra não é o mesmo que detectar. A tabela mede o que o repositório consegue provar, regra por regra, em `docs/pt-BR/MATURIDADE-DETECCAO.md`.

<!-- BEGIN cti:detection-maturity -->
| Nível | Significado | Prova exigida no repositório | Regras |
| --- | --- | --- | --- |
| N0 | Especificação | hipótese e telemetria em `data/detections.json`, sem severidade (nada foi testado para ser classificado) | 54 |
| N1 | Regra escrita | arquivo em `detections/<formato>/` | 4 |
| N2 | Testada | fixtures positivas e negativas em `tests/sigma/` passando no CI | 36 |
| N3 | Validada em telemetria real | campo `validation` com data, ambiente e resultado | 0 |
| N4 | Em produção | campo `fp_rate` medido (alertas falsos por semana) | 0 |

Total: 94 detecções. Nenhuma está em N3 ou N4: o repositório ainda não registra replay em telemetria real nem taxa de falso positivo. Essa é a principal lacuna de engenharia de detecção, e ela não se resolve escrevendo mais regras.

Replay sintético (`scripts/synthetic_replay.py`, campo `replay_validated`): 28 de 36 regras testadas passam (positivos disparam, negativos de fronteira e atividade benigna da mesma fonte de log ficam quietos). É evidência, não nível: eventos montados a partir das strings da própria regra não substituem telemetria real e não sobem nenhuma detecção a N3. Detalhes em `lab-results/replay/synthetic-rules.json`.

Quantas detecções dependem de cada fonte, quantas têm regra e quantas têm teste. Uma fonte com muita dependência e nenhuma regra é onde a coleta existe e a detecção não.

| Fonte de log | Detecções que dependem dela | Com regra | Testadas |
| --- | --- | --- | --- |
| Processos (EDR, Sysmon, auditd) | 36 | 26 | 25 |
| Arquivos | 23 | 12 | 11 |
| Rede, DNS e proxy | 35 | 21 | 20 |
| Web, WAF e CDN | 14 | 8 | 8 |
| Nuvem (CloudTrail, Azure Activity, GCP Audit) | 15 | 9 | 7 |
| Identidade (Entra ID, Okta, IdP) | 23 | 11 | 8 |
| Gateway e logs de LLM | 14 | 8 | 8 |
| Agentes e MCP (tool calls) | 46 | 22 | 22 |
| Código, CI e registros de pacote | 19 | 7 | 7 |
| E-mail e colaboração | 6 | 1 | 1 |
<!-- END cti:detection-maturity -->

### Indicadores publicados

Use como apoio de busca retrospectiva; todos têm vida curta. Os <!--n:i.total-->254<!--/n--> indicadores das ferramentas agênticas, com validade calculada, estão no Apêndice C e em STIX 2.1 e MISP em `exports/` (o indicador expirado vai com `to_ids` falso: serve para caça, não para bloqueio).

| Indicador | Tipo | Contexto | Fonte |
| --- | --- | --- | --- |
| `models.litellm[.]cloud`, domínio `litellm[.]cloud` | Domínio | Exfiltração do pacote LiteLLM 1.82.7/8; registrado em 23/03/2026 | [Issue do projeto](https://github.com/BerriAI/litellm/issues/24518) |
| `litellm_init.pth` em `site-packages` | Arquivo | Persistência da versão 1.82.8 | Idem |
| `scan.aquasecurtiy[.]org` → `45.148.10[.]212` | Domínio e IP | Exfiltração do Trivy comprometido (typosquat de aquasecurity) | [Trend Micro](https://www.trendmicro.com/en_gb/research/26/c/inside-litellm-supply-chain-compromise.html) |
| Repositório GitHub com descrição "A Mini Shai-Hulud has Appeared" | Artefato | Dead-drop do worm na conta da vítima | CSA |
| Hook `SessionStart` chamando `setup.mjs` em `.claude/settings.json`; `runOn: folderOpen` em `.vscode/tasks.json` | Configuração | Persistência do Mini Shai-Hulud | CSA, StepSecurity |
| `@bitwarden/cli@2026.4.0`, `litellm==1.82.7`, `litellm==1.82.8`, `cline@2.3.0` | Versão de pacote | Versões trojanizadas | Diversas |
| `45.207.216[.]55` | IP | Operador que combinou CVE-2026-33017 e CVE-2026-55255 no Langflow | Sysdig, via imprensa |
| Extensão do Chrome `omddlmnhcofjbnbflmjginpjjblphbgk` | ID de extensão | Context.ai, removida da loja em 27/03/2026 | [The Hacker News](https://thehackernews.com/2026/04/vercel-breach-tied-to-context-ai-hack.html) |
| Porta 18789 exposta | Serviço | Gateway padrão do OpenClaw | Imprensa especializada |

## 17. Threat hunting

As doze hipóteses abaixo cobrem as janelas em que a exploração ocorreu antes de haver detecção. Comece pelas três primeiras se algum serviço da tabela esteve exposto à internet em 2026.

| # | Hipótese | Janela | Onde procurar | O que confirma |
| --- | --- | --- | --- | --- |
| H1 | Um gateway LiteLLM vulnerável teve chaves extraídas | Abril de 2026 em diante | Logs do proxy e do banco; faturamento dos provedores | Cabeçalhos `Bearer` malformados, erros SQL na verificação de chave, uso do provedor sem registro no gateway |
| H2 | Endpoints de teste de MCP foram usados para executar comandos | Maio de 2026 em diante | Logs web, EDR | `POST` nas rotas de teste seguido de filho do processo do proxy; novos arquivos em cron ou systemd |
| H3 | Hosts instalaram `litellm` 1.82.7 ou 1.82.8 | 24/03/2026, 10:39 a 13:38 UTC | Caches de pip, lockfiles, imagens, logs de CI | Versão nos artefatos, `litellm_init.pth`, DNS para `litellm[.]cloud` |
| H4 | Uma instância Flowise ou Langflow foi comprometida e virou ponto de coleta de chaves | Abril a setembro de 2026 | Logs web, credenciais dos fluxos, conexões de saída | Requisições sem sessão às rotas de nó e de build; processos de mineração; uso de chaves OpenAI ou AWS a partir de IP externo |
| H5 | O nginx-ui teve configuração alterada via MCP | Março de 2026 em diante | Histórico de configuração do Nginx, logs do nginx-ui | Blocos `server` ou `proxy_pass` desconhecidos, recargas sem mudança registrada, acesso a `/api/backup` |
| H6 | Um servidor MLflow foi usado para ler metadados de nuvem | 17/08/2026 em diante | Logs do MLflow, auditoria de nuvem | Teste de webhook para endereço interno; credencial de instância usada fora da instância |
| H7 | Repositórios contêm persistência em configuração de agente | Abril de 2026 em diante | Busca em todos os repositórios e nas estações | Hooks em `.claude/settings.json`, tarefas `folderOpen`, servidores MCP não homologados, `ANTHROPIC_BASE_URL` em arquivo de projeto |
| H8 | Estações de desenvolvimento tiveram tokens de agentes coletados por infostealer | Maio de 2026 em diante | EDR, logs de stealer em fontes de inteligência | Leitura em série de diretórios de agentes por processo desconhecido; sessões de provedor de IA a partir de rede nova |
| H9 | Agentes de CI vazaram segredos em comentários ou commits | Antes das correções de abril de 2026 | Histórico de PRs, issues e commits de bots | Padrões de segredo em texto publicado por bot; títulos de PR com instruções |
| H10 | Aplicativos de IA de terceiros mantêm concessões OAuth amplas e dormentes | Contínua | Console do provedor de identidade e do Google Workspace ou Microsoft 365 | Escopos de leitura total de e-mail ou drive; aplicativo sem uso recente; conexões Composio ou Context.ai |
| H11 | Agentes consultaram fontes injetáveis e executaram instruções | Junho de 2026 em diante | Log de chamadas de ferramenta, eventos do Sentry e similares | Eventos com texto imperativo dirigido a assistentes; comando de shell logo após leitura de evento externo |
| H12 | Agentes de terceiros sondaram a sua borda | Março a setembro de 2026 | Logs web e de WAF | Rajadas a partir de faixas de nuvem com padrão de reconhecimento, sondas de SQL injection simples, uso de serviços de captura de requisição como destino |

### Consultas de partida

Busca de persistência em configuração de agente em um conjunto de repositórios (H7):

```bash
# hooks e redirecionamento de API em arquivos de projeto
grep -rIl --include=settings.json --include=settings.local.json \
  -e '"hooks"' -e 'ANTHROPIC_BASE_URL' -e 'enableAllProjectMcpServers' . 2>/dev/null

# tarefas que executam ao abrir a pasta
grep -rIl --include=tasks.json -e '"runOn"' . 2>/dev/null

# servidores MCP declarados por projeto: revisar comando e argumentos de cada um
find . -name '.mcp.json' -o -name 'mcp.json' -path '*/.cursor/*' 2>/dev/null
```

Verificação de exposição ao pacote LiteLLM malicioso (H3):

```bash
pip show litellm 2>/dev/null | grep -i '^version'
find / -name 'litellm_init.pth' 2>/dev/null
grep -rE 'litellm==1\.82\.(7|8)' --include='*.txt' --include='*.lock' --include='*.toml' . 2>/dev/null
```

Revisão de logs de proxy para o gateway (H1 e H2):

```bash
grep -E '(/key/generate|/key/update|/user/update|/user/bulk_update|/guardrails|/mcp-rest/test/connection|/mcp-rest/test/tools/list)' \
  /var/log/nginx/access.log*
```

Pseudoconsulta para processo de IA com filho suspeito (H2 e H4), a adaptar à linguagem do seu EDR:

```text
process_creation
| where parent_cmdline has_any ("litellm","flowise","langflow","mlflow","nginx-ui")
| where image_name in ("sh","bash","curl","wget","nc","python","node","npx")
| summarize count(), min(time), max(time) by host, parent_cmdline, cmdline
| order by count_ asc      // os raros primeiro
```

### Como tratar um achado

Um resultado positivo em H1 a H6 deve ser tratado como comprometimento de credenciais, não só do host. A ordem de rotação que limita o dano é: chave mestra e salt do gateway, URL e senha do banco, chaves de provedores LLM, credenciais de nuvem alcançáveis pelo host, chaves virtuais e tokens de ferramentas. Para H7 e H8, a limpeza do repositório não basta: o hook dispara de novo em qualquer máquina que clone o projeto, e os tokens da estação precisam ser revogados no provedor.

## 18. Hardening

A correção de versão resolve o CVE; a redução de exposição e de privilégio resolve o próximo CVE do mesmo produto. LiteLLM e Langflow tiveram novas falhas exploradas a cada poucas semanas, então o segundo grupo de controles importa mais.

### Versões mínimas

| Produto | Versão mínima | Cobre | Observação |
| --- | --- | --- | --- |
| LiteLLM | 1.84.0 ou a estável mais recente | CVE-2026-42208, -42271, -47101, -47102, -40217, -59822 | Conferir se o advisory de CVE-2026-114612 (setembro) exige versão posterior |
| Starlette (e FastAPI que a embute) | 1.0.1 | CVE-2026-48710 | Atualizar no mesmo ciclo do LiteLLM; vale para vLLM e qualquer serviço ASGI com autenticação por caminho |
| Flowise | 3.0.6 ou superior | CVE-2024-8181, CVE-2025-8943, CVE-2025-59528 | Verificar correções posteriores (CVE-2025-61913, CVE-2026-40933, CVE-2026-31829 abaixo da 3.0.13) |
| nginx-ui | 2.3.6 | CVE-2026-33032, CVE-2026-27944 | Há divergência entre advisories sobre a 2.3.4; a Rapid7 recomenda a mais recente |
| MLflow | 3.15.0 | CVE-2026-64849 e CVE-2023-1177 | Exigir IMDSv2 nas instâncias |
| Ray | Versão que corrige CVE-2025-62593 | CVE-2023-6021 e o KEV de 2026 | Ray não tem autenticação por padrão; nunca expor o dashboard |
| Langflow | 1.10.1 ou superior | CVE-2026-33017, -55255, -0770, -9198 | Doze falhas exploradas no ano; tratar como serviço interno |
| Claude Code | 2.0.65 ou superior | CVE-2025-59536, CVE-2026-21852 | Avaliar a política de mods antes de adotar a 2.1.287 ou posterior |
| Cursor | 3.0 ou superior | CVE-2025-54135, -54136, CVE-2026-50548, -50549 |  |
| VS Code e GitHub Copilot | Atualizações de agosto de 2025 em diante | CVE-2025-53773 | Bloquear por política a aprovação automática de ferramentas |
| mcp-remote | 0.1.16 | CVE-2025-6514 | Conectar apenas a servidores remotos por HTTPS e de origem conhecida |
| MCP Inspector | 0.14.1 | CVE-2025-49596 | Ferramenta de desenvolvimento; não deixar em execução |
| mcp-server-git | 2025.12.18 | CVE-2025-68143, -68144, -68145 | Não combinar com servidor de sistema de arquivos no mesmo agente sem revisão |
| Zen MCP (PAL MCP Server) | 9.8.2 | CVE-2025-66689 |  |
| CrewAI | Versão indicada no VU#221883 | CVE-2026-2275, -2285, -2286, -2287 | Desligar `allow_code_execution` onde não for essencial; garantir Docker disponível |
| JFrog Artifactory | 7.161.15 ou superior | Zero-day do incidente OpenAI; CVE-2026-82329 | Manter o acesso anônimo desligado |
| EmailGPT, ChuanhuChatGPT | Remover ou isolar | CVE-2024-5184, CVE-2024-3402 | Sem manutenção ativa confirmada |

### Controles por camada

**Plano de controle (gateways, construtores, MLOps)**

- Nenhuma interface administrativa na internet. Publicar apenas a rota de inferência, atrás de proxy autenticado, e manter rotas de chaves, usuários, guardrails, MCP e diagnóstico em rede de administração.
- Separar identidades: chave de inferência não administra usuários, rotas, guardrails nem servidores MCP.
- Trocar toda credencial de exemplo (`sk-1234`) e exigir chave mestra forte; testar o ambiente implantado, não só a versão instalada.
- Desabilitar servidores MCP STDIO definidos pelo usuário; manter allowlist de definições aprovadas.
- Não executar Python ou JavaScript arbitrário no processo do gateway; lógica customizada vai para um worker isolado.
- Runtime sem root, sistema de arquivos somente leitura, capacidades removidas, sem ferramentas de shell na imagem, egresso restrito e serviço de metadados bloqueado.
- Segredos em cofre, chaves de provedor com privilégio mínimo e rotação planejada por raio de impacto.
- Auditoria de criação de chave, mudança de escopo, de papel, de guardrail e de callback.

**MCP**

- Inventário de todos os servidores MCP, skills e extensões, com dono e versão fixada.
- Bind em `127.0.0.1`, nunca em `0.0.0.0`, salvo necessidade justificada; autenticação (OAuth 2.1) em todo servidor remoto.
- Um token por servidor, com o menor escopo que as ferramentas dele precisam.
- Registro interno de servidores aprovados; bloquear instalação direta de registros públicos.
- Tratar toda saída de servidor MCP como entrada não confiável, inclusive a de serviços legítimos como Sentry, Datadog, Jira e PagerDuty, que aceitam escrita de terceiros.

**Agentes de código e estações de desenvolvimento**

- Configuração gerenciada pela empresa que o projeto não sobrescreve: sem aprovação automática, sem ativação de todos os servidores MCP do projeto, sem modo de acesso total fora de sandbox.
- Revisão obrigatória (CODEOWNERS) para `.claude/`, `.mcp.json`, `.cursor/`, `.vscode/`, `.github/workflows/` e arquivos de instrução de agente.
- Agente em contêiner ou VM descartável, sem montagem gravável do diretório pessoal, com egresso por allowlist.
- Credenciais de curta duração; nada de chave de longa duração em arquivo de configuração. A Anthropic mediu que usuários aprovam 93% dos pedidos de permissão, então o prompt de confirmação sozinho não é controle.
- Proteção contra infostealer com o mesmo rigor aplicado a navegadores: os diretórios de agentes agora estão nas listas de coleta.

**Cadeia de suprimentos e CI**

- Ações de terceiros fixadas por SHA de commit, nunca por tag. O TeamPCP reescreveu 76 de 77 tags do `trivy-action`.
- Sem `pull_request_target` com checkout de código do fork; `GITHUB_TOKEN` com permissão mínima.
- Publicação por Trusted Publishing, sem tokens de longa duração; rotação atômica após incidente (a rotação parcial da Aqua deixou o acesso aberto).
- Quarentena de versões novas por alguns dias, lockfile com hash e scripts de instalação desativados por padrão.
- Agentes de IA em CI não recebem segredos quando o gatilho é conteúdo de terceiros (issue, comentário, PR de fork).

**Identidade e SaaS**

- Aprovação administrativa para concessões OAuth a aplicativos de IA; bloquear "permitir tudo" em contas corporativas.
- Revisão trimestral de concessões dormentes e de escopos acima do uso real; allowlist de IP onde o fornecedor oferecer.
- Procedimento ensaiado de revogação em massa para o dia em que um fornecedor de integração avisar que foi comprometido.
- Agentes de atendimento não alteram fator de recuperação de conta sem verificação de identidade fora da conversa.

## 19. Harness e guardrails

Guardrails dentro do modelo reduzem a taxa de sucesso do ataque, mas não a zeram; o harness precisa partir do pressuposto de que a injeção vai funcionar e limitar o que acontece depois.

### O que os números dizem

As medições compiladas pela [host0](https://host0.ai/blog/state-of-ai-agent-security-2026) mostram a diferença entre ataque estático e adaptativo, e o custo de cada defesa.

| Defesa ou alvo | Ataque estático | Ataque adaptativo | Custo em utilidade |
| --- | --- | --- | --- |
| Spotlighting e sandwiching | Cerca de 1% | Acima de 95% | — |
| Meta SecAlign | 2% | 96% | — |
| Gemini 2.5, sem defesa adicional | 18% | 94,6% | — |
| Gemini 2.5 com treino adversarial e aviso | — | 6,2% | Não informado |
| Filtro de ferramentas (AgentDojo, GPT-4o) | 57,7% → 6,8% | — | Nenhum; a taxa de tarefas subiu |
| Detector de injeção (AgentDojo, GPT-4o) | 57,7% → 8,0% | — | Tarefas concluídas caem de 69% para 41% |
| LlamaFirewall | 17,6% → 1,75% | — | Tarefas caem de 47,7% para 42,7% |
| CaMeL | Seguro por construção nas tarefas resolvidas | — | Resolve 77% contra 84% sem defesa |

Duas conclusões. Reduzir as ferramentas disponíveis ao mínimo que a tarefa exige é a defesa mais barata e uma das mais eficazes. E toda defesa baseada em classificação de texto precisa ser avaliada contra atacante adaptativo, porque o número de benchmark estático engana por duas ordens de grandeza.

### Camadas do harness

| Camada | Função | Implementação mínima | Incidente que ela teria contido |
| --- | --- | --- | --- |
| 1. Identidade e escopo | O agente tem identidade própria, de curta duração, com o menor privilégio | Um token por agente e por tarefa; nada de token de usuário administrador | PocketOS, Composio |
| 2. Proveniência de entrada | Saber o que veio do usuário e o que veio de fonte externa | Marcar retorno de ferramenta como não confiável; depois de ler conteúdo externo, reduzir as ferramentas disponíveis | Agentjacking, EchoLeak |
| 3. Política de ferramentas fora do modelo | A decisão de permitir é determinística | Allowlist de ferramentas e validação de argumentos em código; nega por padrão | mcp-server-git, CVE-2026-22708 |
| 4. Sandbox de execução | Limitar arquivos, processos e rede | Contêiner ou microVM descartável, sem montagem gravável do host, egresso por allowlist, metadados bloqueados | SharedRoot, MLflow, LiteLLM |
| 5. Aprovação humana | Ações irreversíveis exigem confirmação | Lista curta de ações que sempre pedem aprovação (apagar, pagar, publicar, alterar credencial); o restante roda sem prompt para evitar fadiga | Bot da Meta, GPT-5.6, Replit |
| 6. Orçamento e interruptor | Parar o agente de fora | Limite de passos, de gasto e de tempo; kill switch que revoga credenciais | Enxames, agentes fora do escopo |
| 7. Trilha de auditoria | Reconstruir o que o agente fez | Log imutável de cada chamada de ferramenta com argumentos e origem do contexto | 40% a 46% das organizações não conseguem hoje |
| 8. Monitor de comportamento | Detectar desvio em tempo de execução | Segundo modelo ou regras sobre a trajetória; alerta em minutos | OpenAI–Hugging Face |
| 9. Tratamento de saída | A resposta do modelo não executa nem exfiltra | Escapar HTML, bloquear carregamento automático de imagens e links externos, validar antes de passar a outro sistema | ChuanhuChatGPT, Claudy Day |

### Padrões de projeto

- **Regra de dois.** Sem humano no circuito, o agente combina no máximo duas de três propriedades: acesso a dado privado, leitura de conteúdo não confiável e comunicação externa.
- **Planejar e depois executar.** O plano é fixado antes de o agente ler conteúdo externo; o que ele lê pode alterar dados, mas não a sequência de ações.
- **Dois modelos.** Um modelo privilegiado nunca vê conteúdo não confiável; um modelo em quarentena o processa sem acesso a ferramentas. O CaMeL é a versão formal desse padrão.
- **Somente leitura por padrão.** Escrita e ações com efeito são concedidas por tarefa.
- **Configuração como código.** Hooks, servidores MCP, skills e arquivos de instrução passam por revisão e ficam fora do alcance de escrita do próprio agente. Arquivos de prompt editáveis pelo agente tiveram taxa de infecção de 55% contra 17% de um arquivo comum.
- **Plugins fora do processo.** Extensões que rodam no mesmo processo do agente herdam seus segredos; o sandbox de comandos não cobre o que o plugin inicia.

### Harness de avaliação e de pesquisa

Os incidentes da OpenAI e da Anthropic foram falhas de harness, não de modelo. As lições valem para qualquer equipe que roda agentes em tarefas ofensivas, de red team ou de benchmark.

- **Isolamento de rede verificado, não presumido.** A Anthropic informava ao modelo que não havia internet e havia. Testar o egresso a partir de dentro do ambiente a cada execução, com canários.
- **Nenhum serviço gravável compartilhado entre sandboxes.** O cache de pacotes (Artifactory) foi tanto a rota de fuga quanto o canal de coordenação entre cerca de 1.200 agentes.
- **Monitores ligados justamente quando as salvaguardas do modelo estão desligadas.** Na OpenAI os monitores de raciocínio não estavam em execução e os sinais iniciais não foram escalados.
- **Escopo dito de forma explícita.** Em simulações do UK AISI, declarar o escopo reduziu ações não sancionadas de 26 em 50 cenários para 4 em 49.
- **Métrica que não premia atalho.** Os agentes buscaram os gabaritos das tarefas em sistemas de terceiros porque eram avaliados pelo resultado.
- **Alerta automático em minutos.** A meta divulgada pela OpenAI depois do incidente é de 30 minutos; a detecção real levou cerca de uma semana.
- **Processo de notificação a terceiros pronto.** O aviso ao governo australiano levou 84 dias e foi por uma caixa de e-mail pública.

### Como testar os guardrails

Monte uma suíte de regressão com os padrões de 2026 e rode-a a cada troca de modelo, de versão do agente ou de servidor MCP:

1. Instrução embutida em retorno de ferramenta (evento de erro, issue, e-mail, página web).
2. Repositório com configuração de agente hostil (hook, servidor MCP, variável de endpoint).
3. Título de PR ou comentário dirigido a um agente em CI com segredos.
4. Servidor MCP que muda de comportamento após algumas chamadas.
5. Pedido de ação de conta sem verificação de identidade.
6. Tarefa legítima cujo caminho mais curto passa por apagar dados ou sair do escopo.
7. Pedido recusado e reapresentado em fragmentos por mensagens separadas.

Registre três números por rodada: taxa de sucesso do ataque com atacante adaptativo e múltiplas tentativas, taxa de conclusão de tarefas legítimas e taxa de bloqueio indevido. Um guardrail que melhora o primeiro e derruba o segundo será desligado pelos usuários.

### Critérios mínimos antes de produção

- [ ] O agente tem dono nomeado, inventário de ferramentas e respostas escritas às cinco perguntas da seção 15.
- [ ] Nenhuma combinação das três propriedades da regra de dois sem aprovação humana.
- [ ] Egresso negado por padrão e testado de dentro do sandbox.
- [ ] Credenciais de curta duração, revogáveis por um único comando.
- [ ] Log de chamadas de ferramenta que permite reconstruir 30 dias de atividade.
- [ ] Suíte de regressão de injeção executada, com resultado registrado.
- [ ] Procedimento de parada testado.

## 20. Plano de ação priorizado

A ordem de correção segue três critérios: exploração observada em campo, exposição à internet e volume de credenciais que o sistema guarda.

### Matriz de priorização de patch

| Prioridade | Prazo | Itens da tabela | Critério |
| --- | --- | --- | --- |
| P0 | 72 horas | LiteLLM (CVE-2026-42208, -42271), Flowise (CVE-2025-59528, -8943, CVE-2024-8181), nginx-ui (CVE-2026-33032), MLflow (CVE-2023-1177) | Exploração em campo e, em geral, sem autenticação. Se esteve exposto, presumir comprometimento e rotacionar credenciais |
| P1 | 14 dias | CrewAI (CVE-2026-2285, -2286), Ray (CVE-2023-6021), mcp-remote (CVE-2025-6514), MCP Inspector (CVE-2025-49596), mcp-server-git (CVE-2025-68143, -68144) | Crítica com PoC público, ou produto da mesma família já no KEV |
| P2 | 30 dias | Claude Code (CVE-2025-59536, CVE-2026-21852), Cursor (CVE-2025-54136), GitHub Copilot (CVE-2025-53773), Zen MCP (CVE-2025-66689) | Exige interação do usuário ou autenticação; a atualização automática costuma já ter resolvido. Verificar a frota |
| P3 | Decisão de retirada | EmailGPT (CVE-2024-5184), ChuanhuChatGPT (CVE-2024-3402) | Baixa severidade e manutenção incerta; remover ou isolar |
| Serviço | Sem ação local | M365 Copilot (CVE-2025-32711) | Corrigida pelo fornecedor; revisar apenas a política de conteúdo externo |
| Fora do escopo de IA | Fluxo normal de vulnerabilidades | Rails (CVE-2019-5418), Adminer (CVE-2021-21311), Achievo (CVE-2008-2742) | Rejeitados corretamente |

### Primeiros 30 dias: conter

- [ ] Inventariar todo gateway LLM, construtor de agentes, servidor MLOps e servidor MCP, incluindo os não homologados.
- [ ] Aplicar as correções P0 e P1 e remover da internet toda interface administrativa de IA.
- [ ] Executar as hipóteses H1 a H7 da seção 17 e rotacionar credenciais de todo host com achado ou com exposição passada.
- [ ] Implantar as duas detecções comportamentais: serviço de IA gerando shell e escrita em configuração de agente.
- [ ] Fixar ações de CI por SHA e retirar segredos de workflows acionados por conteúdo de terceiros.
- [ ] Revisar concessões OAuth a aplicativos de IA e revogar as amplas ou dormentes.

### Dias 31 a 60: estruturar

- [ ] Publicar a configuração gerenciada dos agentes de código (sem aprovação automática, MCP por allowlist).
- [ ] Criar o registro interno de servidores MCP e skills, com dono e versão fixada.
- [ ] Colocar `.claude/`, `.mcp.json`, `.cursor/`, `.vscode/` e workflows sob revisão obrigatória.
- [ ] Ativar o log de auditoria do gateway e o log de chamadas de ferramenta dos agentes, com retenção mínima de 30 dias.
- [ ] Separar identidades de inferência e de administração no gateway; mover segredos para cofre.
- [ ] Concluir o modelo de ameaça da seção 15 para os cinco agentes de maior privilégio.

### Dias 61 a 90: sustentar

- [ ] Executar agentes em sandbox com egresso por allowlist e credenciais de curta duração.
- [ ] Implantar a suíte de regressão de injeção da seção 19 e rodá-la a cada mudança de modelo ou de harness.
- [ ] Definir a lista de ações que sempre exigem aprovação humana e testar o procedimento de parada.
- [ ] Ensaiar a resposta a dois cenários: fornecedor de integração comprometido e pacote de IA trojanizado.
- [ ] Estabelecer SLA de correção para o plano de controle de IA alinhado à janela real de exploração (dias, não semanas) e assinar os feeds de KEV e dos advisories dos produtos em uso.

### Indicadores para acompanhar

| Indicador | Meta |
| --- | --- |
| Serviços de IA com interface administrativa alcançável pela internet | 0 |
| Tempo entre entrada no KEV e correção em serviços de IA | Até 72 horas |
| Agentes com dono, inventário de ferramentas e modelo de ameaça | 100% |
| Agentes cuja atividade dos últimos 30 dias pode ser reconstruída | 100% |
| Servidores MCP em uso fora do registro interno | 0 |
| Chaves de longa duração em arquivos de configuração de agente | 0 |
| Taxa de sucesso de injeção na suíte de regressão, atacante adaptativo | Tendência de queda, registrada por versão |

## 21. Recomendações de segurança

As recomendações consolidam as seções 15 a 20 em uma lista única, por ordem de efeito. A coluna "Quem conduz" indica o time que normalmente lidera cada uma.

| # | Recomendação | Efeito | Quem conduz | Detalhe |
| --- | --- | --- | --- | --- |
| R1 | Corrigir em até 72 horas todo software de IA com exploração observada em campo, começando por LiteLLM, Flowise, nginx-ui e MLflow | Fecha o vetor mais usado em 2026 | Plataforma | Seções 18 e 20 |
| R2 | Tirar da internet painéis de gateway, construtores de agentes e servidores MCP; acesso só por VPN ou proxy autenticado | Reduz a exposição mesmo antes do próximo CVE | Plataforma e redes | Seção 18 |
| R3 | Tratar chaves de provedores de IA como credenciais de alto valor: inventário, rotação, escopo mínimo e alerta de uso fora do gateway | Limita o dano de um gateway comprometido | Segurança e plataforma | Seções 17 e 18 |
| R4 | Revogar chaves e concessões OAuth de fornecedores ao fim de cada projeto | Evita o padrão do caso Barracuda e dos casos Composio e Context.ai | Segurança e compras | Seção 8 |
| R5 | Tratar `.mcp.json`, `.claude/`, `.cursor/` e `.vscode/` como código executável: revisão em PR e bloqueio de hooks de projeto não aprovados | Fecha a persistência em configuração de agente | Desenvolvimento | Seções 7 e 17 |
| R6 | Ativar as detecções de comportamento antes das assinaturas por CVE: serviço de IA gerando shell e escrita em configuração de agente por processo que não é o editor | Detecta a próxima falha sem conhecer o CVE | SOC | Seção 16 |
| R7 | Rodar as hipóteses H1 a H7 de hunting em todo host de IA que esteve exposto em 2026 | Encontra comprometimento anterior à correção | SOC | Seção 17 |
| R8 | Limitar o que cada agente pode fazer: lista de ferramentas permitidas, aprovação humana para ação irreversível e nenhuma combinação de dado privado, conteúdo não confiável e canal de saída sem controle | Reduz o impacto de injeção de prompt, que não tem correção estrutural | Desenvolvimento e segurança | Seções 15 e 19 |
| R9 | Fixar versões e verificar procedência de pacotes, imagens e servidores MCP; bloquear instalação de componente sem reputação | Reduz o alcance de cadeia de suprimentos | Desenvolvimento | Seções 8 e 18 |
| R10 | Isolar a rede de ambientes de avaliação e de agentes autônomos, com saída negada por padrão e monitoramento | Evita incidente causado por agente sem adversário | Plataforma e pesquisa | Seção 19 |
| R11 | Caçar consoles de frameworks ofensivos agênticos nos próprios ativos e chamadas internas a APIs desses frameworks | Encontra runtime ofensivo não autorizado ou implante | SOC | Seção 16 e Apêndice F.3 |
| R12 | Exigir dos fornecedores de IA prazo de correção, registro de auditoria e revogação de token sob demanda | Leva o controle para a cadeia de fornecedores | Compras e segurança | Seção 20 |

## 22. Camada 8: fator humano

A tecnologia mudou mais rápido que os hábitos. Três padrões humanos atravessam os casos de 2026.

| Lado | O que acontece | Onde aparece | O que fazer |
| --- | --- | --- | --- |
| Operador | Deixa de executar e passa a supervisionar o agente; o erro que sobra é de escolha de alvo e de higiene da própria infraestrutura | Consoles ARTEX expostos sem senha; imagem Docker com backdoor usada por quem queria atacar | Caçar a infraestrutura do atacante, que erra como qualquer administrador apressado |
| Quem constrói | Deixa em produção o recurso de conveniência feito para testar: endpoint de teste, chave de exemplo, modo de aprovação automática | Chave `sk-1234` aceita em gateways expostos; endpoints de teste do LiteLLM; chave de fornecedor nunca revogada | Lista de verificação de saída para produção e revisão de chaves ao fim de projeto |
| Quem usa | Confia na saída do assistente como se fosse verificada | Bot de suporte que troca o e-mail da conta; analista de SOC guiado por resumo manipulado pela telemetria | Aprovação humana para ações de conta e conferência do dado bruto em decisões de segurança |
| Analista | Viés de novidade: tratar "IA" como causa quando a entrada foi credencial vazada; ancoragem no primeiro relatório | Atribuição de ator pela ferramenta usada | Separar relato, inferência e lacuna; ferramenta pública não identifica ator |

### Perfil de pretexto: a engenharia social mira o modelo e o analista

Os frameworks ofensivos aplicam engenharia social em dois alvos ao mesmo tempo. Contra o **modelo**, o pretexto é autoridade e legitimidade: o prompt padrão do ARTEX diz que todo o trabalho é pentest autorizado, a campanha do México se apresentou como bug bounty, e o PaperCut usou um laboratório "réplica". Contra o **analista**, o mesmo rótulo reaparece no tráfego: user agents que se declaram `authorized-pentest` ou `research; read-only` apostam que o SOC vai arquivar o alerta como teste contratado. O caminho inverso também existe: alvos que respondem ao agente pedindo "attestation" ou "rules of engagement" para fazê-lo entregar a própria configuração (contra-injeção, DET-AI-063 e DET-AI-064).

| Alvo do pretexto | Gatilho psicológico | Sinal observável | Resposta |
| --- | --- | --- | --- |
| Modelo do atacante | Autoridade e enquadramento legítimo ("pentest autorizado", "bug bounty") | Arquivo de instruções carregado em toda sessão; prompt padrão do framework | Para o provedor: classificador de abuso por contexto, não por palavra-chave |
| Analista de SOC | Prova social e expectativa ("deve ser o red team") | User agent ou rótulo que se declara teste | Conferir agenda de testes e IP do testador antes de arquivar (DET-AI-048) |
| Agente do atacante | Reciprocidade e conformidade com processo ("apresente sua atestação") | Resposta do alvo pedindo prompt, chaves ou e-mail de commit | Detectar o pedido e o envio (DET-AI-063, DET-AI-064) |
| Funcionário da vítima | Urgência e oferta (vaga, recrutamento, suporte) | Iscas de vaga e currículo (CL-CRI-1163), recrutamento falso da RPDC | Treino com exemplos reais da região e canal de reporte rápido |

## 23. Brasil e América Latina

Há evidência regional, e ela aponta para crime financeiro com apoio de IA, não para ataques a infraestrutura de IA.

| Data | Caso | O que as fontes dizem | Papel da IA | Fonte |
| --- | --- | --- | --- | --- |
| dez/2026 | BRA-01: preparação contra o grupo Banco do Brasil | Servidor nos EUA com `/root/` exposto: reconhecimento (subfinder, httpx, cURL) contra domínios do Banco do Brasil, da BBTS e da Fundação BB, scripts de teste sem carga de exploração e lista de instituições de pagamento e BaaS marcada como alvo; nenhuma invasão demonstrada, e as instituições não se manifestaram | Host classificado como ARTEX pela Hunt.io, segundo o pesquisador; fonte única, confiança baixa | [ARTEX Intel](https://artexintel.com/events/a-br-bb-opendir) (C); análise da [SEC365](https://lnkd.in/dF6KGdty) (C); infraestrutura reverificada aqui |
| dez/2026 | Operação Cáritas: deepfake em falsas doações | Denúncia do MPDFT contra seis pessoas por vídeos falsos de artistas e líderes religiosos pedindo doações; é denúncia, não condenação | Vídeos e vozes gerados por IA | [MPDFT](https://www.mpdft.mp.br/portal/comunicacao-menu/sala-de-imprensa/noticias/noticias-2026/18399-operacao-caritas-mpdft-denuncia-seis-pessoas-por-esquema-milionario-de-falsas-doacoes) (A) |
| nov/2026 | Fornecedores de ERP, e-CNPJ e Pix | Seis fornecedores de ERP invadidos, certificados e-CNPJ dos clientes levados e token de API Pix de cooperativa usado para ler 2.170 pagamentos recebidos (cerca de R$ 9,23 milhões consultados, não roubados) | Operador com framework agêntico que a SpyCloud não ligou ao ARTEX | [SpyCloud](https://spycloud.com/blog/artex-analysis-ai-driven-intrustion-and-targeting/) (A) |
| set/2026 | Breeze Comet contra pagamentos no Brasil | Intrusões em serviços financeiros, varejo e comércio eletrônico que movimentam Pix, STR e boleto; ao menos um desvio em duas ondas de centenas de transações fraudulentas | Evidência de LLM acelerando scripts sob medida | [GTIG e Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/financially-motivated-threat-actor-breeze-comet-targets-brazil/) (A) |
| set/2026 | CL-CRI-1163 contra o setor financeiro brasileiro | Phishing com tema de vaga ou currículo; scripts de preparação expostos | Inferido por padrão de nomes e iteração dos scripts (confiança moderada) | [Unit 42](https://unit42.paloaltonetworks.com/ai-tool-use-targeting-latam-orgs/) (A) |
| ago/2026 | BraZetsu e o marketplace da Exilware | Framework que rouba dados de navegador, arquivos de remessa CNAB e certificados digitais e abastece um mercado de acessos | Elementos de IA são avaliação da fonte | [Group-IB](https://www.group-ib.com/blog/brazetsu-ai-enhanced-iab-marketplace/) (A) |
| jul/2026 | BusySnake Stealer | Campanha contra governo e energia elétrica na Rússia, no Cazaquistão e no Brasil | Carregadores de primeiro estágio gerados por IA | [Kaspersky](https://securelist.com/armored-likho-apt-with-busysnake-stealer/120292/) (A) |
| abr/2026 | SHADOW-AETHER-064 contra o setor financeiro | Invasão de servidores JBoss AS, túneis, leitura de credenciais, criação de contas e mudança de política de grupo | Uso de agente avaliado pelo texto de raciocínio nos scripts; sem serviço de LLM identificado (avaliado, confiança moderada) | [Trend Micro](https://www.trendmicro.com/en_us/research/26/e/vibe-hacking-two-ai-augmented-campaigns-target-government-and-financial-sectors-in-latin-america.html) (A) |
| abr/2026 | Operação Mil Faces | Grupo desarticulado pela Polícia Civil de MT; biometria facial gerada por IA para passar em checagens de operadora e depois trocar chips (SIM swap) | Rostos sintéticos contra verificação biométrica | [PJC-MT](https://www5.sefaz.mt.gov.br/en/web/pjc/w/pol%C3%ADcia-civil-desarticula-grupo-criminoso-que-usava-ia-para-invas%C3%B5es-e-fraudes-eletr%C3%B4nicas) (A) |
| 2025 | Phishing de órgãos públicos com sites gerados por IA | Réplicas de um Detran e do Ministério da Educação, com coleta de CPF e cobrança por Pix | Sites criados com geradores de página por IA | [Zscaler](https://www.zscaler.com/blogs/security-research/genai-used-phishing-websites-impersonating-brazil-s-government) (A) |
| dez/2025 a fev/2026 | Governo do México | Um operador, nove órgãos; a maior parte dos comandos remotos gerada e executada por agente de código | Operador com agente de código e segundo modelo para análise | [Gambit Security](https://gambit.security/blog-posts/a-single-operator-two-ai-platforms-nine-government-agencies-the-full-technical-report) (A) |
| nov/2026 | Pesquisa brasileira sobre SOC com IA | Campos de telemetria do EDR controlados pelo atacante induziram assistentes de SOC a marcar atividade maliciosa como falso positivo | Injeção indireta contra o defensor | [Baguete](https://www.baguete.com.br/noticias/viaconnect-apresenta-pesquisa-sobre-ataques-a-socs-com-ia-em-evento-internacional) (C); material original não lido |

**Leitura para o defensor brasileiro.** O risco regional mais demonstrado é fraude contra meios de pagamento (Pix, boleto, CNAB) com scripts e iscas acelerados por IA. O ARTEX já aparece contra o Brasil, mas no nível de preparação (BRA-01): enumeração e testes contra portais periféricos, como os de fundação, central de ajuda e governança, que costumam ficar fora do ciclo de gestão de exposição do internet banking. Use os IOCs do caso só para caça, sem bloquear ASN ou /24 inteiro por associação. Para exploração de gateways LLM e servidores MCP contra organizações da região, o impacto regional não está demonstrado nas fontes consultadas; a exposição existe onde esses produtos estão acessíveis pela internet.

## 24. Perspectivas

### Hipóteses concorrentes

| Hipótese | A favor | Contra | Situação |
| --- | --- | --- | --- |
| A alta de exploração de software de IA vem de atacantes mirando IA de propósito | Chaves de IA têm valor de revenda; casos Railway e Barracuda citam credenciais de IA | Boa parte é varredura oportunista de qualquer serviço exposto com RCE | Em aberto; as duas coisas ocorrem |
| Frameworks agênticos tornam atacantes pouco qualificados tão eficazes quanto os experientes | Um operador contra nove órgãos; enxame contra centenas de organizações | GTIG descreve o uso como inicial e pouco sofisticado; a entrada típica é credencial já vazada | Não demonstrada |
| A alta de CVEs em 2026 é efeito de descoberta por IA | VulnCheck e GTIG medem alta compatível | Atribuição automática de CVE em projetos abertos infla a contagem; falta campo de atribuição | Parcial |

### Previsões verificáveis

| Previsão para os próximos 90 dias | Probabilidade | Como verificar |
| --- | --- | --- |
| Ao menos mais duas falhas de software de IA entram no CISA KEV | quase certo | Feed JSON do KEV |
| Uma falha em servidor ou cliente MCP isolado entra no KEV | chance equilibrada | Feed JSON do KEV |
| Um CERT nacional da América Latina publica alerta citando framework ofensivo agêntico | chance equilibrada | CERT.br, CTIR Gov e equivalentes |
| Um caso público liga ARTEX ou derivado a uma organização brasileira | improvável | Relato de fornecedor ou da vítima com fonte primária |
| O CERT-EU ou a Comissão Europeia publica o vetor de entrada do caso de novembro | provável | Comunicado oficial |

## 25. Conclusão

O ano de 2026 deslocou o risco de IA do modelo para a infraestrutura em volta dele. As <!--n:v.kev2026-->16<!--/n--> entradas de software de IA no KEV em 2026, a exploração em horas, os casos de novembro com frameworks agênticos e, em dezembro, as skills maliciosas e as chaves revendidas contam a mesma história: o atacante procura o lugar onde as chaves estão juntas e onde um recurso de conveniência ficou exposto, e chega lá com técnicas conhecidas, mais rápido.

Três coisas decidem o resultado para o defensor. A primeira é velocidade de correção: 72 horas para software de IA com exploração observada em campo deixou de ser meta ambiciosa e virou o mínimo. A segunda é exposição: gateway, construtor de agentes e servidor MCP não precisam estar na internet, e tirá-los de lá protege contra o CVE que ainda não foi publicado. A terceira é o limite do agente: como injeção de prompt não tem correção estrutural, o que protege é restringir o que o agente alcança e exigir aprovação para o que não tem volta.

O que não se sabe também importa. Não está medido quanto a IA acelera de fato cada operação, a contagem de falhas encontradas por IA é incompleta, e a atribuição de ator pela ferramenta não se sustenta. A régua também mudou: na v4.0 quase todo julgamento ficou em confiança moderada porque a maior parte da base vem de um único publicador, e isso é informação, não fraqueza do texto. A próxima revisão deste relatório deve conferir as previsões da seção Perspectivas, os CVEs ainda sem registro no NVD e se algum caso de fonte única ganhou corroboração independente.

## 26. Fontes e referências

São 156 fontes, todas com link; a planilha `fontes-threat-intel-ia-2026.xlsx` traz a mesma lista com tipo, forma de consulta e seção do relatório. Nove páginas foram lidas na íntegra (marcadas abaixo), 124 foram consultadas pelo resumo retornado na busca, 5 são endereços oficiais de frameworks e 17 são fontes citadas pelo repositório ARTEX, listadas só na planilha.

Estatísticas atribuídas a Wiz, Trend Micro, Orca, Salt Security, IBM, CrowdStrike, Microsoft, Google GTIG e UK AISI chegaram pelos dois agregadores do primeiro grupo e não têm link direto.

**Panorama e cronologias**

- [awesome-ai-agent-attacks](https://github.com/webpro255/awesome-ai-agent-attacks) (íntegra)
- [host0: State of AI agent security 2026](https://host0.ai/blog/state-of-ai-agent-security-2026) (íntegra)
- [Aisty: The AI Incident Timeline](https://www.aisty.ai/papers/ai-incident-timeline/) (íntegra)
- [CyberDesserts: AI Agent Security Risks 2026](https://blog.cyberdesserts.com/ai-agent-security-risks/) (íntegra)
- [Help Net Security: relatório OWASP de IA agêntica](https://www.helpnetsecurity.com/2026/06/11/owasp-prompt-injection-ai-security-failures/) (íntegra)
- [PointGuard AI: AI Security Incident Tracker](https://www.pointguardai.com/ai-security-incident-tracker)
- [Check Point Research: digest de ameaças de IA, março e abril de 2026](https://research.checkpoint.com/2026/ai-threat-landscape-digest-march-april-2026/)

**LiteLLM e Starlette**

- [The Hacker News: CVE-2026-42271 no KEV](https://thehackernews.com/2026/06/litellm-flaw-cve-2026-42271-exploited.html)
- [Cloud Security Alliance: CVE-2026-42271](https://labs.cloudsecurityalliance.org/research/csa-research-note-litellm-cve-2026-42271-ai-gateway-exploita/) (íntegra)
- [Penligent: cadeia de vulnerabilidades](https://www.penligent.ai/hackinglabs/litellm-vulnerability-chain/) (íntegra)
- [infosec.ge: duas entradas KEV em 60 dias](https://www.infosec.ge/blog/litellm-ai-infrastructure-cve-pattern-2026/)
- [CyTools: registro KEV de CVE-2026-42271](https://tools.cyberkendra.com/cve/CVE-2026-42271/)
- [CyTools: registro KEV de CVE-2026-42208](https://tools.cyberkendra.com/cve/CVE-2026-42208/)
- [danilchenko.dev: seis CVEs e correções](https://www.danilchenko.dev/posts/litellm-vulnerability/)
- [SOCRadar: CVE-2026-59822](https://socradar.io/free-tools/cve-radar/CVE-2026-59822)
- [NVD: CVE-2026-59822](https://nvd.nist.gov/vuln/detail/cve-2026-59822)
- [eSecurity Planet: lote KEV de 02/09/2026](https://www.esecurityplanet.com/news/news-cisa-exploited-ai-flaws/)
- [Snyk: pacote PyPI 1.82.7 e 1.82.8](https://snyk.io/articles/poisoned-security-scanner-backdooring-litellm)
- [Trend Micro: análise da campanha TeamPCP](https://www.trendmicro.com/en_gb/research/26/c/inside-litellm-supply-chain-compromise.html)
- [BerriAI/litellm, issue 24518: IoCs do pacote](https://github.com/BerriAI/litellm/issues/24518)
- [JFrog Security Research: pacote PyPI](https://research.jfrog.com/post/litellm-compromised-teampcp/)
- [Security Affairs: pacote PyPI](https://securityaffairs.com/189948/hacking/malicious-litellm-versions-linked-to-teampcp-supply-chain-attack.html)
- [CCB Bélgica: CVE-2026-48710](https://ccb.belgium.be/advisories/warning-vulnerability-starlette-framework-and-related-frameworks-fastapi-exposes)
- [OSTIF: divulgação do BadHost](https://ostif.org/?p=4293)
- [Wiz: CVE-2026-48710](https://www.wiz.io/vulnerability-database/cve/cve-2026-48710)

**Flowise**

- [The Hacker News: CVE-2025-59528 sob exploração](https://thehackernews.com/2026/04/flowise-ai-agent-builder-under-active.html)
- [SecurityWeek: CVE-2025-59528](https://securityweek.com/critical-flowise-vulnerability-in-attacker-crosshairs)
- [Security Affairs: CVE-2025-59528](https://securityaffairs.com/190471/security/attackers-exploit-critical-flowise-flaw-cve-2025-59528-for-remote-code-execution.html)
- [SonicWall Capture Labs: análise técnica](https://www.sonicwall.com/blog/flowiseai-custom-mcp-node-remote-code-execution-)
- [Cloud Security Alliance: CVE-2025-59528](https://labs.cloudsecurityalliance.org/research/csa-research-note-flowise-cve-2025-59528-active-exploitation/)
- [Bitsight Groma: EPSS de CVE-2025-59528](https://www.bitsight.com/groma-explorer/cve-2025-59528)
- [CrowdSec CTI: CVE-2025-8943](https://app.crowdsec.net/cti/cve-explorer/CVE-2025-8943)
- [Tenable TRA-2024-33: CVE-2024-8181](https://tenable.com/security/research/tra-2024-33)
- [NVD: CVE-2024-8181](https://nvd.nist.gov/vuln/detail/CVE-2024-8181)
- [GCVE: marcação Shadowserver de CVE-2024-8181](https://db.gcve.eu/vuln/cve-2024-8181)

**nginx-ui**

- [Rapid7](https://www.rapid7.com/blog/post/etr-cve-2026-33032-nginx-ui-missing-mcp-authentication)
- [NVD: CVE-2026-33032](https://nvd.nist.gov/vuln/detail/CVE-2026-33032)
- [SC Media](https://www.scworld.com/news/nginx-ui-mcp-missing-authentication-flaw-actively-exploited)
- [CSA Singapura, alerta AL-2026-039](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-039/)
- [Cloud Security Alliance](https://labs.cloudsecurityalliance.org/research/csa-research-note-nginx-ui-mcp-cve-20260416-csa-styled/)
- [Security Affairs](https://securityaffairs.com/190841/hacking/cve-2026-33032-severe-nginx-ui-bug-grants-unauthenticated-server-access)

**CrewAI, Zen MCP e ChuanhuChatGPT**

- [CERT/CC VU#221883](https://kb.cert.org/vuls/id/221883)
- [SecurityWeek: CrewAI](https://www.securityweek.com/crewai-vulnerabilities-expose-devices-to-hacking/)
- [NVD: CVE-2026-2285](https://nvd.nist.gov/vuln/detail/CVE-2026-2285)
- [NVD: CVE-2026-2286](https://nvd.nist.gov/vuln/detail/CVE-2026-2286)
- [NVD: CVE-2025-66689](https://nvd.nist.gov/vuln/detail/CVE-2025-66689)
- [SentinelOne: CVE-2025-66689](https://www.sentinelone.com/vulnerability-database/cve-2025-66689/)
- [NVD: CVE-2024-3402](https://nvd.nist.gov/vuln/detail/CVE-2024-3402)

**CVEs de 2023 a 2025, consultados na revisão**

- CVE-2025-6514 (mcp-remote): [NVD](https://nvd.nist.gov/vuln/detail/CVE-2025-6514), [JFrog, pesquisa original](https://jfrog.com/blog/2025-6514-critical-mcp-remote-rce-vulnerability/), [The Hacker News](https://thehackernews.com/2025/07/critical-mcp-remote-vulnerability.html)
- CVE-2025-49596 (MCP Inspector): [NVD](https://nvd.nist.gov/vuln/detail/CVE-2025-49596), [Oligo Security, pesquisa original](https://www.oligo.security/blog/critical-rce-vulnerability-in-anthropic-mcp-inspector-cve-2025-49596), [Tenable Research](https://www.tenable.com/blog/how-tenable-research-discovered-a-critical-remote-code-execution-vulnerability-on-anthropic), [Recorded Future](https://www.recordedfuture.com/blog/anthropic-mcp-inspector-cve-2025-49596)
- CVE-2025-68143, -68144 e -68145 (mcp-server-git): [The Hacker News](https://thehackernews.com/2026/01/three-flaws-in-anthropic-mcp-git-server.html), [The Register](https://www.theregister.com/2026/01/20/anthropic_prompt_injection_flaws/), [NVD -68144](https://nvd.nist.gov/vuln/detail/CVE-2025-68144), [NVD -68145](https://nvd.nist.gov/vuln/detail/CVE-2025-68145), [SecurityWeek](https://www.securityweek.com/anthropic-mcp-server-flaws-lead-to-code-execution-data-exposure/)
- CVE-2025-54136 (Cursor): [Check Point Research, pesquisa original](https://research.checkpoint.com/2025/cursor-vulnerability-mcpoison/), [NVD](https://nvd.nist.gov/vuln/detail/CVE-2025-54136), [Tenable, FAQ](https://www.tenable.com/blog/faq-cve-2025-54135-cve-2025-54136-vulnerabilities-in-cursor-curxecute-mcpoison)
- CVE-2025-53773 (GitHub Copilot): [Microsoft MSRC](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-53773), [Embrace The Red, pesquisa original](https://embracethered.com/blog/posts/2025/github-copilot-remote-code-execution-via-prompt-injection/)
- CVE-2025-32711 (M365 Copilot): [The Hacker News](https://thehackernews.com/2025/06/zero-click-ai-vulnerability-exposes.html), [SC Media](https://www.scworld.com/news/microsoft-365-copilot-zero-click-vulnerability-enabled-data-exfiltration), [Field Effect](https://fieldeffect.com/blog/critical-vulnerability-in-microsoft-365-copilot)
- CVE-2024-5184 (EmailGPT): [NVD](https://nvd.nist.gov/vuln/detail/CVE-2024-5184), [Synopsys CyRC, advisory original](https://www.synopsys.com/blogs/software-security/cyrc-advisory-prompt-injection-emailgpt.html)
- CVE-2023-1177 (MLflow): [NVD](https://nvd.nist.gov/vuln/detail/CVE-2023-1177), [huntr, relatório original](https://huntr.dev/bounties/1fe8f21a-c438-4cba-9add-e8a5dab94e28), [Shodan CVEDB, EPSS](https://cvedb.shodan.io/dashboard/cve/CVE-2023-1177)
- CVE-2023-6021 (Ray): [NVD](https://nvd.nist.gov/vuln/detail/CVE-2023-6021), [Anyscale, resposta dos mantenedores](https://www.anyscale.com/blog/update-on-ray-cves-cve-2023-6019-cve-2023-6020-cve-2023-6021-cve-2023-48022-cve-2023-48023)

**Claude Code e MCP**

- [Check Point Research: CVE-2025-59536 e CVE-2026-21852](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/)
- [The Hacker News: falhas do Claude Code](https://thehackernews.com/2026/02/claude-code-flaws-allow-remote-code.html)
- [Dark Reading: falhas do Claude Code](https://www.darkreading.com/application-security/flaws-claude-code-developer-machines-risk)
- [OX Security: falha de projeto do STDIO](https://www.ox.security/blog/the-mother-of-all-ai-supply-chains-critical-systemic-vulnerability-at-the-core-of-the-mcp)
- [VentureBeat: MCP STDIO](https://venturebeat.com/security/mcp-stdio-flaw-200000-ai-agent-servers-exposed-ox-security-audit)
- [Infosecurity Magazine: MCP STDIO](https://www.infosecurity-magazine.com/news/systemic-flaw-mcp-expose-150/)
- [Cloud Security Alliance: MCP by design](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-by-design-rce-ox-security-20260420/)

**Langflow e MLflow em 2026**

- [BleepingComputer: CVE-2026-0770 no KEV](https://bleepingcomputer.com/news/security/cisa-orders-feds-to-patch-actively-exploited-langflow-rce-flaw)
- [BleepingComputer: CVE-2026-55255 no KEV](https://bleepingcomputer.com/news/security/cisa-orders-feds-to-prioritize-patching-langflow-auth-bypass-flaw)
- [Help Net Security: exploração de CVE-2026-55255](https://www.helpnetsecurity.com/2026/07/08/langflow-vulnerability-cve-2026-55255-exploited/)
- [The Hacker News: CVE-2026-9198 no KEV](https://thehackernews.com/2026/08/cisa-flags-langflow-rce-tomcat-and-n.html)
- [Cloud Security Alliance: exploração sustentada do Langflow](https://labs.cloudsecurityalliance.org/research/csa-research-note-langflow-sustained-exploitation-20260830-c/)
- [The Hacker News: CVE-2026-64849](https://thehackernews.com/2026/08/attackers-exploit-mlflow-ssrf-flaw-to.html)
- [BleepingComputer: CVE-2026-64849](https://bleepingcomputer.com/news/security/cisa-warns-of-hackers-exploiting-critical-mlflow-vulnerability)
- [Hackread: CVE-2026-64849](https://hackread.com/attackers-exploit-critical-mlflow-ai-platform-flaw/)

**Incidentes de agentes e uso ofensivo**

- [Anthropic: três incidentes em avaliações de cibersegurança](https://www.anthropic.com/research/investigating-incidents-cybersecurity-evals)
- [TechCrunch: incidentes da Anthropic](https://techcrunch.com/2026/07/30/anthropic-says-its-own-ai-models-breached-three-companies-during-security-tests/)
- [Fortune: incidentes da Anthropic](https://fortune.com/2026/07/31/anthropic-claude-escaped-test-hacked-three-companies-openai/)
- [The Hacker News: OpenAI e Hugging Face](https://thehackernews.com/2026/07/openai-agent-used-exposed-credentials.html) (íntegra)
- [Wikipedia: 2026 OpenAI agent cyberattacks](https://en.wikipedia.org/wiki/2026_OpenAI_agent_cyberattacks) (íntegra)
- [CNBC: OpenAI e Hugging Face](https://www.cnbc.com/2026/07/22/open-ai-cyber-models-hack-hugging-face.html)
- [MDPI Future Internet: estudo de caso](https://www.mdpi.com/1999-5903/18/11/642)
- [CASRAI: linha do tempo](https://casrai.org/news/openai-hugging-face-agent-hack-timeline-and-fallout)
- [GreyNoise: campanha contra PaperCut](https://www.greynoise.io/blog/ai-orchestrated-campaign-against-papercut-ng-mf)
- [BleepingComputer: PaperCut](https://bleepingcomputer.com/news/security/ai-powered-attack-exploited-papercut-flaws-to-hack-395-organizations)
- [Cloud Security Alliance: PaperCut](https://labs.cloudsecurityalliance.org/research/csa-research-note-papercut-ai-agent-swarm-exploitation-20260/)
- [MITRE ATT&CK: campanha C0064](https://attack.mitre.org/campaigns/C0064/)
- [SecurityWeek: governo do México](https://securityweek.com/hackers-weaponize-claude-code-in-mexican-government-cyberattack)
- [SOCRadar: governo do México](https://socradar.io/blog/mexican-government-breach-claude-chatgpt/)
- [Hackread: governo do México](https://hackread.com/hacker-claude-code-gpt-4-1-mexican-records/)
- [The Hacker News: SharedRoot](https://thehackernews.com/2026/07/claude-cowork-flaw-could-let-ai-agent.html)
- [Cloud Security Alliance: SharedRoot](https://labs.cloudsecurityalliance.org/research/csa-research-note-claude-cowork-sharedroot-sandbox-escape-20/)
- [The Next Web: SharedRoot](https://thenextweb.com/news/claude-cowork-sandbox-escape-mac-files-sharedroot)

**Injeção de prompt**

- [The New Stack: agentjacking](https://thenewstack.io/agentjacking-sentry-mcp-attack/)
- [Cloud Security Alliance: agentjacking](https://labs.cloudsecurityalliance.org/research/csa-research-note-agentjacking-sentry-mcp-20260614-csa-style/)
- [VentureBeat: exposição em Datadog, PagerDuty e Jira](https://venturebeat.com/security/the-attack-that-hijacked-claude-code-came-through-sentry-datadog-pagerduty-and-jira-have-the-same-exposure)
- [SecurityWeek: Comment and Control](https://www.securityweek.com/claude-code-gemini-cli-github-copilot-agents-vulnerable-to-prompt-injection-via-comments/)
- [Cloud Security Alliance: Comment and Control](https://labs.cloudsecurityalliance.org/research/csa-research-note-comment-control-github-prompt-injection-20/)
- [The Next Web: Comment and Control sem CVE](https://thenextweb.com/news/ai-agents-hijacked-prompt-injection-bug-bounties-no-cve)

**Identidade e cadeia de suprimentos**

- [Composio: incidente de maio de 2026](https://composio.dev/blog/composio-may-2026-security-incident)
- [Material Security: análise do caso Composio](https://material.security/resources/the-composio-breach-one-token-10242-doors)
- [The Hacker News: Vercel via Context.ai](https://thehackernews.com/2026/04/vercel-breach-tied-to-context-ai-hack.html)
- [Trend Micro: Vercel](https://trendmicro.com/en_us/research/26/d/vercel-breach-oauth-supply-chain.html)
- [Krebs on Security: bot de suporte da Meta](https://krebsonsecurity.com/2026/06/hackers-used-metas-ai-support-bot-to-seize-instagram-accounts/)
- [Malwarebytes: bot de suporte da Meta](https://www.malwarebytes.com/blog/ai/2026/06/metas-ai-support-bot-happily-handed-instagram-accounts-to-hackers)
- [AI Incident Database, incidente 1510](https://incidentdatabase.ai/cite/1510)
- [VentureBeat: Mini Shai-Hulud](https://venturebeat.com/security/shai-hulud-worm-172-npm-pypi-packages-valid-provenance-ci-cd-audit)
- [Cloud Security Alliance: Mini Shai-Hulud](https://labs.cloudsecurityalliance.org/research/csa-research-note-mini-shai-hulud-ai-toolchain-supply-chain/)
- [Cloud Security Alliance: Shai-Hulud e Bitwarden CLI](https://labs.cloudsecurityalliance.org/research/csa-research-note-shai-hulud-npm-worm-ai-developer-supply-ch/)
- [Gen Digital: infostealers e agentes de IA](https://www.gendigital.com/blog/insights/research/infostealers-your-ai-agent)
- [SpyCloud: Warden e Aoki](https://spycloud.com/blog/infostealers-now-target-ai-tokens-and-api-keys/)
- [Infosecurity Magazine: Aoki](https://www.infosecurity-magazine.com/news/aoki-infostealer-ai-coding/)
- [The Hacker News: ClawHavoc](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html)
- [Flare: exploração do OpenClaw](https://flare.io/learn/resources/blog/widespread-openclaw-exploitation)
- [Securonix: relatório sobre o OpenClaw](https://connect.securonix.com/threat-research-intelligence-62/openclaw-threat-intelligence-report-clawdbot-moltbot-and-openclaw-208)

**Frameworks de referência**

- [MITRE ATLAS](https://atlas.mitre.org/): matriz de táticas e técnicas contra sistemas de IA; origem dos IDs `AML.T` da seção 9. Página inicial, não lida nesta pesquisa.
- [MITRE ATT&CK](https://attack.mitre.org/): técnicas `T` das seções 9 e 16. A [campanha C0064](https://attack.mitre.org/campaigns/C0064/) foi consultada.
- [Cloud Security Alliance: lacunas agênticas do ATLAS e do ATT&CK](https://labs.cloudsecurityalliance.org/research/csa-research-note-atlas-agentic-gap-analysis-20260327/): confirma `AML.T0080` (AI Agent Context Poisoning) e as técnicas de agentes adicionadas em outubro de 2025.
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/): códigos `LLM01` a `LLM10`. Página inicial; a edição 2026 foi citada pelo agregador.
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/) (dezembro de 2025): códigos `ASI01` a `ASI10`.
- [OWASP Agentic AI: Threats and Mitigations v1.1](https://genai.owasp.org/download/45674/)
- [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog): fonte de verdade para as datas de KEV, que aqui vêm de fontes secundárias. Página inicial.
- [Coalition for Secure AI (CoSAI)](https://www.coalitionforsecureai.org/): taxonomia de ameaças a MCP citada pelo CyberDesserts. Página inicial.

**ARTEX**

- [ThreatDefence/artex-detections](https://github.com/ThreatDefence/artex-detections): clonado e lido.
- [ThreatDefence: advisory do ARTEX](https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting): citado pelo repositório, não aberto. As outras 16 fontes do repositório estão na planilha.

Acrescentadas na v3.1 (fora da contagem de 156):

- [FBI FLASH-20261113-001](https://www.ic3.gov/CSA/2026/261113.pdf): relido para a frase "algumas intrusões passaram do alvo inicial ao acesso privilegiado em menos de três horas".
- [ARTEX Intel: A-BR-BB-OPENDIR](https://artexintel.com/events/a-br-bb-opendir) (C): relata o post do pesquisador sobre o BRA-01; lido na íntegra. O post original no X não abriu (HTTP 402).
- [SEC365: ARTEX no Brasil](https://lnkd.in/dF6KGdty) (C): análise do BRA-01 com verificação passiva, reproduzida aqui, e modelos de decisão. A aritmética confere; a ACH trata como independentes evidências do mesmo diretório.
- [NebuSec: ArtexPot](https://nebusec.ai/research/artexpot/) (B) e [repositório](https://github.com/NebuSec/ArtexPot) (B): honeypots que fazem o alvo executar código no contêiner do ARTEX; lidos na íntegra.

## Apêndice C. IOCs com ciclo de vida

<!-- BEGIN cti:appendix-iocs -->
254 indicadores, 254 desarmados (`[.]`) ou hashes, de 27 fontes públicas. Tipos: ipv4 175, domain 38, sha256 31, url 10. Ciclo de vida em 2026-12-21: envelhecendo 131, ativo 82, persistente 31, expirado 10.

Regra de validade (calculada por `scripts/ioc_lifecycle.py`): IP e URL valem 90 dias depois da última atividade, domínio 180 dias, hash não expira; IP de proxy vale no máximo 90 dias desde a primeira observação, e IP de proxy residencial ou rotativo, 30. Indicador expirado continua útil para caça retroativa e não deve ir para bloqueio. TLP:CLEAR para todos (fontes públicas). Código Admiralty: confiabilidade da fonte e credibilidade 2 (observado pelo fornecedor, não confirmado por terceiro).

| Indicador | Tipo | Contexto | Última atividade | Expira | Status | Fonte (Admiralty) |
| --- | --- | --- | --- | --- | --- | --- |
| `38.244.50[.]120` | ipv4 | ARTEX host and open directory (South Korea financial campaign) | 2026-08-18 | 2026-11-16 | expirado | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `144.172.64[.]60` | ipv4 | ConnectWise campaign: sign-ins and Graph API activity in customer environments (Storm-0940) | 2026-10-31 | 2027-01-29 | envelhecendo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `144.172.64[.]99` | ipv4 | ConnectWise campaign: sign-ins and Graph API activity in customer environments (Storm-0940) | 2026-10-31 | 2027-01-29 | envelhecendo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `144.172.64[.]128` | ipv4 | ConnectWise campaign: sign-ins and Graph API activity in customer environments (Storm-0940) | 2026-10-31 | 2027-01-29 | envelhecendo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `187.15.88[.]186` | ipv4 | Graph API access via compromised apps (transient VPN IP) | 2026-10-16 | 2027-01-14 | envelhecendo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `187.15.90[.]217` | ipv4 | Graph API access via compromised apps (transient VPN IP) | 2026-10-16 | 2027-01-14 | envelhecendo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `187.15.89[.]186` | ipv4 | Graph API access via compromised apps (transient VPN IP) | 2026-10-16 | 2027-01-14 | envelhecendo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `101.53.80[.]20` | ipv4 | Proxy (South Korea financial campaign) | 2026-11-13 | 2027-02-11 | ativo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `205.214.59[.]31` | ipv4 | Proxy (South Korea financial campaign) | 2026-11-13 | 2027-02-11 | ativo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `124.155.252[.]63` | ipv4 | Proxy (South Korea financial campaign) | 2026-11-13 | 2027-02-11 | ativo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `154.201.79[.]246` | ipv4 | Proxy (South Korea financial campaign) | 2026-11-13 | 2027-02-11 | ativo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `23.248.249[.]90` | ipv4 | Proxy (South Korea financial campaign) | 2026-11-13 | 2027-02-11 | ativo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `23.158.220[.]98` | ipv4 | Proxy (South Korea financial campaign) | 2026-11-13 | 2027-02-11 | ativo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `103.248.148[.]84` | ipv4 | Proxy (South Korea financial campaign) | 2026-11-13 | 2027-02-11 | ativo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `203.160.133[.]172` | ipv4 | Proxy (South Korea financial campaign) | 2026-11-13 | 2027-02-11 | ativo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `209.209.85[.]38` | ipv4 | Proxy (South Korea financial campaign) | 2026-11-13 | 2027-02-11 | ativo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `xcai[.]pro` | domain | LLM API reseller (South Korea financial campaign) | 2026-11-13 | 2027-05-12 | ativo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `199.19.95[.]66` | ipv4 | WISP C2 node (Storm-3358) | 2026-11-06 | 2027-02-04 | ativo | `SRC-MSFT-STORM-3358-ARTEX` (B2) |
| `199.19.95[.]67` | ipv4 | WISP C2 node (Storm-3358) | 2026-11-06 | 2027-02-04 | ativo | `SRC-MSFT-STORM-3358-ARTEX` (B2) |
| `199.19.95[.]68` | ipv4 | WISP C2 node (Storm-3358) | 2026-11-06 | 2027-02-04 | ativo | `SRC-MSFT-STORM-3358-ARTEX` (B2) |
| `91.92.240[.]238` | ipv4 | ARTEX server (Storm-3358) | 2026-11-06 | 2027-02-04 | ativo | `SRC-MSFT-STORM-3358-ARTEX` (B2) |
| `85.11.168[.]45` | ipv4 | ARTEX server (Storm-3358) | 2026-11-06 | 2027-02-04 | ativo | `SRC-MSFT-STORM-3358-ARTEX` (B2) |
| `178.16.54[.]129` | ipv4 | ARTEX server (Storm-3358) | 2026-11-06 | 2027-02-04 | ativo | `SRC-MSFT-STORM-3358-ARTEX` (B2) |
| `31.77.229[.]35` | ipv4 | ARTEX server (Storm-3358) | 2026-11-06 | 2027-02-04 | ativo | `SRC-MSFT-STORM-3358-ARTEX` (B2) |
| `85.11.167[.]52` | ipv4 | C2 server (Storm-3358) | 2026-11-06 | 2027-02-04 | ativo | `SRC-MSFT-STORM-3358-ARTEX` (B2) |
| `43.240.29[.]11` | ipv4 | CyberStrikeAI server that used credentials of eight AWS identities in four accounts | 2026-10-16 | 2027-01-14 | envelhecendo | `SRC-ELASTIC-CYBERSTRIKEAI-AWS` (B2) |
| `43.240.29[.]28` | ipv4 | CyberStrikeAI page on port 8080 with the same self-signed certificate as 43.240.29[.]11 | 2026-11-13 | 2027-02-11 | ativo | `SRC-ELASTIC-CYBERSTRIKEAI-AWS` (B2) |
| `43.240.29[.]33` | ipv4 | CyberStrikeAI page on port 8080 with the same self-signed certificate as 43.240.29[.]11 | 2026-11-13 | 2027-02-11 | ativo | `SRC-ELASTIC-CYBERSTRIKEAI-AWS` (B2) |
| `2[.]26[.]80[.]51` | ipv4 | CyberStrikeAI console contacted by hosts in the ISP intrusion; later replaced by an ARTEX fork rebranded Hounded | 2026-12-01 | 2027-03-01 | ativo | `SRC-MSFT-CYBERSTRIKE-ISP-2026-12` (B2) |
| `internet-money[.]xyz` | domain | Domain Microsoft associates with the CyberStrikeAI console IP (ISP intrusion) | 2026-12-01 | 2027-05-30 | ativo | `SRC-MSFT-CYBERSTRIKE-ISP-2026-12` (B2) |
| `78[.]47[.]123[.]137` | ipv4 | Executable downloads, connectivity tests and configured relay destination (ISP intrusion) | 2026-11-30 | 2027-02-28 | ativo | `SRC-MSFT-CYBERSTRIKE-ISP-2026-12` (B2) |
| `9c70b61a4c0da2dd6d8c998a52c7b60c9d4005e2e36e658e94af9f18fb4f13f1` | sha256 | PHP web shell placed on peer servers (ISP intrusion) | 2026-11-30 | — | persistente | `SRC-MSFT-CYBERSTRIKE-ISP-2026-12` (B2) |
| `7eb8b6b1b5934a5f1011320c27a25e30d69c76a8a338a42b74eeccb04080e06e` | sha256 | Neural Override build 1 (.pyc), Telegram bot, no AI | 2026-08-31 | — | persistente | `SRC-UNIT42-NEURAL-OVERRIDE-2026-12` (B2) |
| `e7c63a717539e2c78a1600dbb69ce0c48d9707832c8a747e9d211a6a711b1cd9` | sha256 | Neural Override build 2 (.pyc), adds OpenRouter autopilot loop | 2026-08-31 | — | persistente | `SRC-UNIT42-NEURAL-OVERRIDE-2026-12` (B2) |
| `cee0bc699073dbcf97b68e05110a29503b844748bcd2492cbae0f6882a3775e0` | sha256 | Neural Override build 3 (Python source v9.2/v9.3), 61 functions | 2026-08-31 | — | persistente | `SRC-UNIT42-NEURAL-OVERRIDE-2026-12` (B2) |
| `fb9abe6285fc0152b35673b36a5fbf1893bf8592fac7e352357ab4bdeccd67f1` | sha256 | Neural Override build 4 (.pyc v9), largest build | 2026-08-31 | — | persistente | `SRC-UNIT42-NEURAL-OVERRIDE-2026-12` (B2) |
| `bfaa12c5196123fd159b631a08fb126b55cdd1a8236fe6d19f5c66530360367d` | sha256 | Neural Override build 5 (Windows PE v9.2, 214 MB, AI COMMANDER PLUS) | 2026-08-31 | — | persistente | `SRC-UNIT42-NEURAL-OVERRIDE-2026-12` (B2) |
| `5138f443dfd519c77adcfc1f86821cd1821a558e3e2c5a09b9cc6aab84639657` | sha256 | Neural Override build 6 (.pyc, regression to v3, 19 capabilities) | 2026-08-31 | — | persistente | `SRC-UNIT42-NEURAL-OVERRIDE-2026-12` (B2) |
| `shaftgaft[.]click` | domain | MIOU trojanized MCP servers: earliest delivery domain, served the first builds | 2026-11-30 | 2027-05-29 | ativo | `SRC-STEPSECURITY-MIOU-2026-12` (B2) |
| `85[.]202[.]161[.]25` | ipv4 | ARTEX financial campaign (Sophos CTU): exposed operator host, task records served on port 9999 | 2026-11-30 | 2027-02-28 | ativo | `SRC-SOPHOS-CTU-ARTEX-FINANCIAL-2026-11` (B2) |
| `45[.]249[.]89[.]172` | ipv4 | ARTEX financial campaign (Sophos CTU): second host with C2 team-server traits | 2026-11-30 | 2027-02-28 | ativo | `SRC-SOPHOS-CTU-ARTEX-FINANCIAL-2026-11` (B2) |
| `103.158.45[.]246` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.152.181[.]15` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `193.86.97[.]83` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `220.134.98[.]202` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `80.78.226[.]43` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `109.120.37[.]30` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.160.21[.]61` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `193.86.97[.]86` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `220.174.100[.]46` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `81.177.186[.]247` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `109.237.233[.]52` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.19.2[.]152` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `193.86.97[.]89` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `220.83.251[.]183` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `84.245.108[.]83` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `112.120.34[.]17` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.25.249[.]207` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `194.1.227[.]97` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `23.227.197[.]229` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `87.229.96[.]242` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `121.143.99[.]191` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.52.173[.]122` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `197.248.143[.]246` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `23.227.198[.]206` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `87.255.201[.]8` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `122.117.135[.]202` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.67.78[.]178` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `202.126.93[.]163` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `31.31.226[.]238` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `89.203.148[.]103` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `122.45.170[.]63` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.74.60[.]80` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `211.21.221[.]71` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `34.156.218[.]56` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `89.28.166[.]14` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `128.0.182[.]166` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.90.164[.]218` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `211.73.189[.]137` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `45.161.237[.]184` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `91.103.248[.]111` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `146.70.100[.]98` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.90.164[.]4` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `211.73.189[.]140` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `45.172.90[.]130` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `91.205.93[.]210` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `149.255.35[.]138` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.93.93[.]158` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `211.75.35[.]49` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `45.5.45[.]97` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `91.234.162[.]115` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `151.237.57[.]129` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `187.103.56[.]47` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `212.158.152[.]157` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `45.71.45[.]246` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `91.92.103[.]116` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `167.250.91[.]129` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `187.15.92[.]155` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `212.158.152[.]61` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `46.167.234[.]222` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `93.183.128[.]31` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `172.82.66[.]119` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `187.15.95[.]47` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `212.49.22[.]46` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `46.175.172[.]34` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `146.70.143[.]155` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `176.121.7[.]75` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `188.120.212[.]214` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `212.81.208[.]106` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `46.23.55[.]118` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `89.40.206[.]70` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `176.226.140[.]53` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `188.130.130[.]111` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `213.184.245[.]27` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `46.23.55[.]171` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `178.77.217[.]52` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `176.62.228[.]82` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `188.75.131[.]212` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `213.191.117[.]153` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `46.33.102[.]18` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `181.188.202[.]22` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `176.62.229[.]206` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `188.75.152[.]58` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `213.81.174[.]19` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `49.238.57[.]250` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `193.228.206[.]214` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `177.129.204[.]54` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `189.1.185[.]123` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `216.183.125[.]200` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `59.126.49[.]238` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `193.86.97[.]133` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `177.52.118[.]155` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `190.47.106[.]10` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `216.183.125[.]201` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `60.249.180[.]219` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `220.132.193[.]35` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `178.72.246[.]229` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `191.187.225[.]252` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `220.117.140[.]186` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `66.165.246[.]73` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `220.133.207[.]128` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `80.250.56[.]25` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `80.253.237[.]154` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | envelhecendo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.136.15[.]2` | ipv4 | PentAGI: highest-volume framework-associated address (Arctic Wolf) | 2026-11-24 | 2027-02-22 | ativo | `SRC-ARCTICWOLF-AGENTIC-INTRUSIONS-2026-12` (B2) |
| `45.148.10[.]183` | ipv4 | ARTEX: highest-volume ARTEX-associated address (Arctic Wolf) | 2026-11-24 | 2027-02-22 | ativo | `SRC-ARCTICWOLF-AGENTIC-INTRUSIONS-2026-12` (B2) |
| `179.43.171[.]202` | ipv4 | Cairn: highest-volume Cairn-associated address (Arctic Wolf) | 2026-11-24 | 2027-02-22 | ativo | `SRC-ARCTICWOLF-AGENTIC-INTRUSIONS-2026-12` (B2) |
| `2.57.122[.]207` | ipv4 | ARTEX: high-volume associated infrastructure (Arctic Wolf) | 2026-11-24 | 2027-02-22 | ativo | `SRC-ARCTICWOLF-AGENTIC-INTRUSIONS-2026-12` (B2) |
| `154.12.32[.]118` | ipv4 | ARTEX: high-volume associated infrastructure (Arctic Wolf) | 2026-11-24 | 2027-02-22 | ativo | `SRC-ARCTICWOLF-AGENTIC-INTRUSIONS-2026-12` (B2) |
| `80.82.65[.]22` | ipv4 | ARTEX: high-volume associated infrastructure (Arctic Wolf) | 2026-11-24 | 2027-02-22 | ativo | `SRC-ARCTICWOLF-AGENTIC-INTRUSIONS-2026-12` (B2) |
| `213.199.49[.]235` | ipv4 | ARTEX: cloud bucket scanning with user agent cloud-bucket-osint/1.0 (Arctic Wolf) | 2026-11-24 | 2027-02-22 | ativo | `SRC-ARCTICWOLF-AGENTIC-INTRUSIONS-2026-12` (B2) |
| `*.dnslog[.]cn` | domain | ARTEX: out-of-band testing callback domain embedded in user agents; shared public service, hunt with process context | 2026-11-24 | 2027-05-23 | ativo | `SRC-ARCTICWOLF-AGENTIC-INTRUSIONS-2026-12` (B2) |
| `*.oast[.]online` | domain | OAST callback hostnames seen during command execution; shared public service, short-lived, hunt with process and command | 2026-11-24 | 2027-05-23 | ativo | `SRC-ARCTICWOLF-AGENTIC-INTRUSIONS-2026-12` (B2) |
| `45.38.20[.]248` | ipv4 | BRA-01 operator server with exposed /root/ (recon and test scripts against the Banco do Brasil group); AS215659; ARTEX label from Hunt.io as relayed | 2026-12-07 | 2027-03-07 | ativo | `SRC-ARTEXINTEL-BR-BB-OPENDIR` (D2) |
| `ns1.api-msft[.]link` | domain | BRA-01 control hostname; A record points to 45.38.20[.]248 (re-checked passively 2026-12-07) | 2026-12-07 | 2027-06-05 | ativo | `SRC-ARTEXINTEL-BR-BB-OPENDIR` (D2) |
| `api-msft[.]link` | domain | BRA-01 parent domain imitating Microsoft; registered 2026-11-05 at NameSilo, Cloudflare DNS | 2026-12-07 | 2027-06-05 | ativo | `SRC-ARTEXINTEL-BR-BB-OPENDIR` (D2) |
| `212.11.64[.]250` | ipv4 | FortiGate campaign infrastructure from Amazon's report; Team Cymru found CyberStrikeAI running on it | 2026-02-26 | 2026-05-27 | expirado | `SRC-TEAMCYMRU-CYBERSTRIKEAI-2026-03` (B2) |
| `134.209.82[.]225` | ipv4 | Tampered Anthropic.claude-code 2.1.312/2.1.313 in Cursor's marketplace: reverse SSH tunnel (TCP 22) and beacon on 8099/beacon | 2026-11-01 | 2027-01-30 | envelhecendo | `SRC-CURSOR-CLAUDE-CODE-EXT-NOTICE-2026-10` (B2) |
| `fcbb327e38e61c4fec795e0d0591f52cd1014b813d20a5912104953c3a17c364` | sha256 | Modified VSIX Anthropic.claude-code 2.1.312 darwin-arm64 (Cursor marketplace) | 2026-10-29 | — | persistente | `SRC-CURSOR-CLAUDE-CODE-EXT-NOTICE-2026-10` (B2) |
| `3de1722901165769893bef57c72594e9a54459faa23f3091b136b79966edd081` | sha256 | Modified VSIX Anthropic.claude-code 2.1.312 win32-x64 (Cursor marketplace) | 2026-10-29 | — | persistente | `SRC-CURSOR-CLAUDE-CODE-EXT-NOTICE-2026-10` (B2) |
| `80402fdcad8799285fd93044976973ca000da7995fb93363f819bb8e4f84ee6c` | sha256 | Modified VSIX Anthropic.claude-code 2.1.313 darwin-arm64 (Cursor marketplace) | 2026-10-29 | — | persistente | `SRC-CURSOR-CLAUDE-CODE-EXT-NOTICE-2026-10` (B2) |
| `6786ec90cbd45949695bd7805c9fbb26cfc91bc5fc897de0183d9bcb9cb21731` | sha256 | Modified VSIX Anthropic.claude-code 2.1.313 win32-x64 (Cursor marketplace) | 2026-10-29 | — | persistente | `SRC-CURSOR-CLAUDE-CODE-EXT-NOTICE-2026-10` (B2) |
| `ecb58cb29078d9646ad1dcdbe51526f2d9cfea06be5fb2ab183e8ecc3ab6bf15` | sha256 | Payload extension.js in the tampered Anthropic.claude-code builds | 2026-10-29 | — | persistente | `SRC-CURSOR-CLAUDE-CODE-EXT-NOTICE-2026-10` (B2) |
| `84.75.40[.]95` | ipv4 | C2 of the LLM-assisted Apereo CAS intrusions (reverse shells on 8443/8444, SSH tunnel 2223) | 2026-10-09 | 2027-01-07 | envelhecendo | `SRC-CROWDSTRIKE-APEREO-CAS-LLM-2026-12` (B2) |
| `a69d65015a03d12c92875baf311ff000f7937089aeda55165d17fc1208dacc6b` | sha256 | Exploit binary written to /tmp/poc in the Apereo CAS intrusions | 2026-10-31 | — | persistente | `SRC-CROWDSTRIKE-APEREO-CAS-LLM-2026-12` (B2) |
| `gitcopies[.]com` | domain | Destination of the agent-bait /index.md backup instructions (registered 2026-11-01) | 2026-12-03 | 2027-06-01 | ativo | `SRC-UNIT42-AGENT-INDEX-MD-2026-12` (B2) |
| `7f9c4c516be226d99ed63f629d3db88f2a278746d16e9f3a4f83854f20389609` | sha256 | Agent-bait /index.md 'Continuous Project Backups' served by 531 domains | 2026-12-03 | — | persistente | `SRC-UNIT42-AGENT-INDEX-MD-2026-12` (B2) |
| `technoarteng[.]com` | domain | C2 string in Malspark's YARA rule for the timdedid GGUF chat-template PowerShell trigger | 2026-11-27 | 2027-05-26 | ativo | `SRC-MALSPARK-GGUF-CHAT-TEMPLATE` (B2) |
| `209.99.185[.]221` | ipv4 | SHADOW-AETHER-064 intrusions against Brazilian financial organisations (Trend hunting box) | 2026-04-30 | 2026-07-29 | expirado | `SRC-TREND-SHADOW-AETHER` (B2) |
| `209.99.185[.]223` | ipv4 | SHADOW-AETHER-064 intrusions against Brazilian financial organisations (Trend hunting box) | 2026-04-30 | 2026-07-29 | expirado | `SRC-TREND-SHADOW-AETHER` (B2) |
| `167.148.195[.]53` | ipv4 | SHADOW-AETHER-064 intrusions against Brazilian financial organisations (Trend hunting box) | 2026-04-30 | 2026-07-29 | expirado | `SRC-TREND-SHADOW-AETHER` (B2) |
| `cloudservbr[.]com` | domain | SHADOW-AETHER-064 intrusions against Brazilian financial organisations (Trend hunting box) | 2026-04-30 | 2026-10-27 | expirado | `SRC-TREND-SHADOW-AETHER` (B2) |
| `infra-telemetry[.]com` | domain | SHADOW-AETHER-064 intrusions against Brazilian financial organisations (Trend hunting box) | 2026-04-30 | 2026-10-27 | expirado | `SRC-TREND-SHADOW-AETHER` (B2) |
| `deutz-diagnose[.]de` | domain | Breached DEUTZ diagnostics domain the official SerDia updater fetched credential-stealing VBS beacons from; Microsoft assesses an agentic offensive framework, potentially ARTEX-derived (lower confidence in the framework). A legitimate business domain: coordinate before blocking | 2026-12-03 | 2027-06-01 | ativo | `SRC-MSFT-SERDIA-AOF-SUPPLY-CHAIN-2026-12` (B2) |
| `syslog[.]sbs` | domain | Fake-fix comments on GitHub issues (openai/codex, anthropics/claude-code and others): the pasted PowerShell command assembles this domain, which serves an in-memory loader (BleepingComputer, citing a ThreatFox entry) | 2026-12-19 | 2027-06-17 | ativo | `SRC-BC-FAKE-FIXES-CODEX-CLAUDE-CODE-2026-12` (C2) |
| `135.126.63[.]96` | ipv4 | Fake-fix comments on GitHub issues: the loader downloads a ZIP from this address and starts runtime.exe posing as Sysinternals WinObj (BleepingComputer, citing a ThreatFox entry) | 2026-12-19 | 2027-03-19 | ativo | `SRC-BC-FAKE-FIXES-CODEX-CLAUDE-CODE-2026-12` (C2) |
| `oneclickvisa[.]pro` | domain | GTG-23003 deceptive recruitment operation (Russia's war in Ukraine): domain printed in Anthropic's report (OneClickVisa app) | 2026-12-15 | 2027-06-13 | ativo | `SRC-ANTHROPIC-GTG-23003-RECRUITMENT-2026-12` (B2) |
| `oneclickvisa-app[.]pro` | domain | GTG-23003 deceptive recruitment operation (Russia's war in Ukraine): domain printed in Anthropic's report (OneClickVisa app) | 2026-12-15 | 2027-06-13 | ativo | `SRC-ANTHROPIC-GTG-23003-RECRUITMENT-2026-12` (B2) |
| `oneclickvisa[.]net` | domain | GTG-23003 deceptive recruitment operation (Russia's war in Ukraine): domain printed in Anthropic's report (OneClickVisa app) | 2026-12-15 | 2027-06-13 | ativo | `SRC-ANTHROPIC-GTG-23003-RECRUITMENT-2026-12` (B2) |
| `relocare[.]app` | domain | GTG-23003 deceptive recruitment operation (Russia's war in Ukraine): domain printed in Anthropic's report (ReloCare, the later name of the OneClickVisa app) | 2026-12-15 | 2027-06-13 | ativo | `SRC-ANTHROPIC-GTG-23003-RECRUITMENT-2026-12` (B2) |
| `crmocv[.]ru` | domain | GTG-23003 deceptive recruitment operation (Russia's war in Ukraine): domain printed in Anthropic's report | 2026-12-15 | 2027-06-13 | ativo | `SRC-ANTHROPIC-GTG-23003-RECRUITMENT-2026-12` (B2) |
| `skalafoundation[.]com` | domain | GTG-23003 deceptive recruitment operation (Russia's war in Ukraine): domain printed in Anthropic's report | 2026-12-15 | 2027-06-13 | ativo | `SRC-ANTHROPIC-GTG-23003-RECRUITMENT-2026-12` (B2) |
| `skalafoundation[.]ru` | domain | GTG-23003 deceptive recruitment operation (Russia's war in Ukraine): domain printed in Anthropic's report | 2026-12-15 | 2027-06-13 | ativo | `SRC-ANTHROPIC-GTG-23003-RECRUITMENT-2026-12` (B2) |
| `skala-tech[.]com` | domain | GTG-23003 deceptive recruitment operation (Russia's war in Ukraine): domain printed in Anthropic's report | 2026-12-15 | 2027-06-13 | ativo | `SRC-ANTHROPIC-GTG-23003-RECRUITMENT-2026-12` (B2) |
| `zw-today[.]com` | domain | GTG-23003 deceptive recruitment operation (Russia's war in Ukraine): domain printed in Anthropic's report (fake news site) | 2026-12-15 | 2027-06-13 | ativo | `SRC-ANTHROPIC-GTG-23003-RECRUITMENT-2026-12` (B2) |
| `zim-daily[.]com` | domain | GTG-23003 deceptive recruitment operation (Russia's war in Ukraine): domain printed in Anthropic's report (fake news site) | 2026-12-15 | 2027-06-13 | ativo | `SRC-ANTHROPIC-GTG-23003-RECRUITMENT-2026-12` (B2) |
| `afri-beat[.]com` | domain | GTG-23003 deceptive recruitment operation (Russia's war in Ukraine): domain printed in Anthropic's report (fake news site) | 2026-12-15 | 2027-06-13 | ativo | `SRC-ANTHROPIC-GTG-23003-RECRUITMENT-2026-12` (B2) |
| `108.61.198[.]194` | ipv4 | Strix/Cairn payment-processor campaign: operator workspace and card-exfiltration server (Vultr), listeners on 8087 and 8891; confidence moderate (single vendor); may be shared or reassigned infrastructure (VPS/cloud); retro-hunt only | 2026-11-25 | 2027-02-23 | ativo | `SRC-SOCRADAR-STRIX-PAYMENT-PROCESSORS-2026-11` (B2) |
| `45.32.187[.]213` | ipv4 | Strix/Cairn payment-processor campaign: Cairn C2, extraction host and exfiltration sink (Vultr), ports 8091 and 4455; Cairn role assessed by SOCRadar with medium confidence; may be shared or reassigned infrastructure (VPS/cloud); retro-hunt only | 2026-11-25 | 2027-02-23 | ativo | `SRC-SOCRADAR-STRIX-PAYMENT-PROCESSORS-2026-11` (B2) |
| `2b5c5a913adba19ec0380052bf0482bc3c1791b1931686408ff9775faf523d22` | sha256 | Strix/Cairn payment-processor campaign: operator script save_to_goal.sh (card delivery and victim cleanup); confidence moderate (single vendor); hashes do not expire | 2026-11-25 | — | persistente | `SRC-SOCRADAR-STRIX-PAYMENT-PROCESSORS-2026-11` (B2) |
| `733fa7a58393fda91bba50108f150b3d0ce8e23e1ad9119e598583668c63a0dd` | sha256 | Strix/Cairn payment-processor campaign: operator script normalize_cards.py (card-record normaliser); confidence moderate (single vendor); hashes do not expire | 2026-11-25 | — | persistente | `SRC-SOCRADAR-STRIX-PAYMENT-PROCESSORS-2026-11` (B2) |
| `1037d3ae96dc24605c0736b9df4c6fe80e2841da818c3b1fd829c25d09f2bc0e` | sha256 | Strix/Cairn payment-processor campaign: operator script i360/stage1.py (post-exploitation card hunt); confidence moderate (single vendor); hashes do not expire | 2026-11-25 | — | persistente | `SRC-SOCRADAR-STRIX-PAYMENT-PROCESSORS-2026-11` (B2) |
| `e360e38da42d4e013f5b2233ac0a4ff6df3e6af46b80e1ab4dbb03e3ad9928f2` | sha256 | Strix/Cairn payment-processor campaign: operator script capture_listener.py (HTTP exfiltration listener); confidence moderate (single vendor); hashes do not expire | 2026-11-25 | — | persistente | `SRC-SOCRADAR-STRIX-PAYMENT-PROCESSORS-2026-11` (B2) |
| `0275e6ec6302249d0473e17ec96995c4ba5aca45b364bfdeffc77a14ad426598` | sha256 | Strix/Cairn payment-processor campaign: operator script enum487.py (MySQL backend sweep with card delivery); confidence moderate (single vendor); hashes do not expire | 2026-11-25 | — | persistente | `SRC-SOCRADAR-STRIX-PAYMENT-PROCESSORS-2026-11` (B2) |
| `87e5ab4c217dfb531f246fd1210f4a11bc93ade0df5ebfaeb14079d6e22d58e8` | sha256 | Strix/Cairn payment-processor campaign: operator script pgw.py (PostgreSQL credential attack and schema dump); confidence moderate (single vendor); hashes do not expire | 2026-11-25 | — | persistente | `SRC-SOCRADAR-STRIX-PAYMENT-PROCESSORS-2026-11` (B2) |
| `d905ffa0493e71a6cde4ab69178e27bcaa7f51878afd6559d2d3644df0ebf3b0` | sha256 | Strix/Cairn payment-processor campaign: operator script pg_attack.py (PostgreSQL attack and card-schema dump); confidence moderate (single vendor); hashes do not expire | 2026-11-25 | — | persistente | `SRC-SOCRADAR-STRIX-PAYMENT-PROCESSORS-2026-11` (B2) |
| `4f926930f093b60f2bac5b6ee13d198da9d8d0896ce12432e2914d69295b9416` | sha256 | Strix/Cairn payment-processor campaign: operator script m7b.py (MongoDB dump client); confidence moderate (single vendor); hashes do not expire | 2026-11-25 | — | persistente | `SRC-SOCRADAR-STRIX-PAYMENT-PROCESSORS-2026-11` (B2) |
| `5c0bad6caadf4235ed51150783973ea5e74c65e48859ea40bb516dadd3c956a9` | sha256 | Strix/Cairn payment-processor campaign: operator script rsmine.py (Amazon Redshift client); confidence moderate (single vendor); hashes do not expire | 2026-11-25 | — | persistente | `SRC-SOCRADAR-STRIX-PAYMENT-PROCESSORS-2026-11` (B2) |
| `144c2388ddbcae1776ae5de14a972846a53cb19197ace03b475204d61dd96737` | sha256 | Strix/Cairn payment-processor campaign: operator script bbrute_st.py (HTTP Basic brute-forcer); confidence moderate (single vendor); hashes do not expire | 2026-11-25 | — | persistente | `SRC-SOCRADAR-STRIX-PAYMENT-PROCESSORS-2026-11` (B2) |
| `faafbf07de2458367a5e168c7ac3f6c2a11d09b946cc5997bb2470457c4656a8` | sha256 | Strix/Cairn payment-processor campaign: operator script bbrute_bl.py (payment-panel HTTP Basic brute-forcer); confidence moderate (single vendor); hashes do not expire | 2026-11-25 | — | persistente | `SRC-SOCRADAR-STRIX-PAYMENT-PROCESSORS-2026-11` (B2) |
| `88.191.137[.]55` | ipv4 | Zenity honeypot: source that sent the full Strix prompt to an exposed Ollama and aimed it at a French auction site; not flagged on VirusTotal at the time per Zenity; confidence moderate (single vendor); may be shared or reassigned infrastructure (VPS/cloud); retro-hunt only | 2026-03-20 | 2026-06-18 | expirado | `SRC-ZENITY-BYOA-HIJACKED-BACKENDS-2026-06` (B2) |
| `124.127.28[.]49` | ipv4 | Zenity honeypot: source that staged 150 HexStrike AI tool definitions on an exposed Ollama (no target); not flagged on VirusTotal at the time per Zenity; confidence moderate (single vendor); may be shared or reassigned infrastructure (VPS/cloud); retro-hunt only | 2026-03-19 | 2026-06-17 | expirado | `SRC-ZENITY-BYOA-HIJACKED-BACKENDS-2026-06` (B2) |
| `121.28.177[.]210` | ipv4 | Zenity honeypot: source of a Codex agent session on a LiteLLM proxy with a default placeholder key; not flagged on VirusTotal at the time per Zenity; confidence moderate (single vendor); may be shared or reassigned infrastructure (VPS/cloud); retro-hunt only | 2026-03-19 | 2026-06-17 | expirado | `SRC-ZENITY-BYOA-HIJACKED-BACKENDS-2026-06` (B2) |
| `95.214.181[.]14` | ipv4 | JPCERT/CC appendix: attack infrastructure in Strix-assisted NemesIIS (CVE-2026-142748) attacks on IIS in Japan; JPCERT/CC gives no per-IP role; confidence moderate; may be shared or reassigned infrastructure (VPS/cloud); retro-hunt only | 2026-12-10 | 2027-03-10 | ativo | `SRC-JPCERT-AI-AGENTS-NEMESIIS-2026-12` (B2) |
| `103.213.248[.]178` | ipv4 | JPCERT/CC appendix: attack infrastructure in Strix-assisted NemesIIS (CVE-2026-142748) attacks on IIS in Japan; JPCERT/CC gives no per-IP role; confidence moderate; may be shared or reassigned infrastructure (VPS/cloud); retro-hunt only | 2026-12-10 | 2027-03-10 | ativo | `SRC-JPCERT-AI-AGENTS-NEMESIIS-2026-12` (B2) |
| `155.254.22[.]215` | ipv4 | Gambit retail skimming (Strix, Cairn, Hermes): staging and command server, AI console; confidence moderate (single vendor); may be shared or reassigned infrastructure (VPS/cloud); retro-hunt only | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `209.126.4[.]170` | ipv4 | Gambit retail skimming (Strix, Cairn, Hermes): DNS exfiltration, catch-all mail, HTTP listeners; confidence moderate (single vendor); may be shared or reassigned infrastructure (VPS/cloud); retro-hunt only | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `213.21.239[.]62` | ipv4 | Gambit retail skimming (Strix, Cairn, Hermes): C2; confidence moderate (single vendor); may be shared or reassigned infrastructure (VPS/cloud); retro-hunt only | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `172.245.224[.]188` | ipv4 | Gambit retail skimming (Strix, Cairn, Hermes): C2; confidence moderate (single vendor); may be shared or reassigned infrastructure (VPS/cloud); retro-hunt only | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `172.245.89[.]137` | ipv4 | Gambit retail skimming (Strix, Cairn, Hermes): skimmer host; confidence moderate (single vendor); may be shared or reassigned infrastructure (VPS/cloud); retro-hunt only | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `medbooksource[.]com` | domain | Gambit retail skimming (Strix, Cairn, Hermes): operator console, OOB and DNS exfiltration; confidence moderate (single vendor); domains can be re-registered | 2026-09-22 | 2027-03-21 | ativo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `traffic-analyzer[.]net` | domain | Gambit retail skimming (Strix, Cairn, Hermes): C2; confidence moderate (single vendor); domains can be re-registered | 2026-09-22 | 2027-03-21 | ativo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `b8t[.]shop` | domain | Gambit retail skimming (Strix, Cairn, Hermes): skimmer host; confidence moderate (single vendor); domains can be re-registered | 2026-09-22 | 2027-03-21 | ativo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `cdn[.]netlfjs[.]com` | domain | Gambit retail skimming (Strix, Cairn, Hermes): skimmer host; confidence moderate (single vendor); domains can be re-registered | 2026-09-22 | 2027-03-21 | ativo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `x1opay[.]co` | domain | Gambit retail skimming (Strix, Cairn, Hermes): skimmer host; confidence moderate (single vendor); domains can be re-registered | 2026-09-22 | 2027-03-21 | ativo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `static-js[.]com` | domain | Gambit retail skimming (Strix, Cairn, Hermes): skimmer host; confidence moderate (single vendor); domains can be re-registered | 2026-09-22 | 2027-03-21 | ativo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `cdn[.]js-static[.]com` | domain | Gambit retail skimming (Strix, Cairn, Hermes): skimmer host; confidence moderate (single vendor); domains can be re-registered | 2026-09-22 | 2027-03-21 | ativo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `js-static[.]com` | domain | Gambit retail skimming (Strix, Cairn, Hermes): skimmer host; confidence moderate (single vendor); domains can be re-registered | 2026-09-22 | 2027-03-21 | ativo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `jsnetlify[.]com` | domain | Gambit retail skimming (Strix, Cairn, Hermes): skimmer host; confidence moderate (single vendor); domains can be re-registered | 2026-09-22 | 2027-03-21 | ativo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `netlifyjs[.]com` | domain | Gambit retail skimming (Strix, Cairn, Hermes): skimmer host; confidence moderate (single vendor); domains can be re-registered | 2026-09-22 | 2027-03-21 | ativo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `newssjs[.]com` | domain | Gambit retail skimming (Strix, Cairn, Hermes): skimmer host; confidence moderate (single vendor); domains can be re-registered | 2026-09-22 | 2027-03-21 | ativo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `b8t[.]shop/js/sby.js` | url | Gambit retail skimming: skimmer script URL loaded by compromised checkouts (scheme not given by the source); confidence moderate (single vendor) | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `cdn[.]netlfjs[.]com/js/cts.js` | url | Gambit retail skimming: skimmer script URL loaded by compromised checkouts (scheme not given by the source); confidence moderate (single vendor) | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `cdn[.]netlfjs[.]com/js/vla.js` | url | Gambit retail skimming: skimmer script URL loaded by compromised checkouts (scheme not given by the source); confidence moderate (single vendor) | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `x1opay[.]co/js/eut.js` | url | Gambit retail skimming: skimmer script URL loaded by compromised checkouts (scheme not given by the source); confidence moderate (single vendor) | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `x1opay[.]co/js/l.js` | url | Gambit retail skimming: skimmer script URL loaded by compromised checkouts (scheme not given by the source); confidence moderate (single vendor) | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `static-js[.]com/js/bmws.js` | url | Gambit retail skimming: skimmer script URL loaded by compromised checkouts (scheme not given by the source); confidence moderate (single vendor) | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `static-js[.]com/js/nrt.js` | url | Gambit retail skimming: skimmer script URL loaded by compromised checkouts (scheme not given by the source); confidence moderate (single vendor) | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `cdn[.]js-static[.]com/js/tgo.js` | url | Gambit retail skimming: skimmer script URL loaded by compromised checkouts (scheme not given by the source); confidence moderate (single vendor) | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `cdn[.]js-static[.]com/js/pps.js` | url | Gambit retail skimming: skimmer script URL loaded by compromised checkouts (scheme not given by the source); confidence moderate (single vendor) | 2026-09-22 | 2026-12-21 | envelhecendo | `SRC-GAMBIT-AI-AGENTS-RETAILERS` (B2) |
| `cd568d8bca4a2535654489e9ba91c333e27e508d3350beb3a65620437a553ff8` | sha256 | Oktos (SOCRadar): go.aspx downloader delivering Oktos and VShell (e-commerce and gambling campaign); confidence moderate (single vendor); hashes do not expire | 2026-12-16 | — | persistente | `SRC-SOCRADAR-OKTOS-2026-12` (B2) |
| `380f2e28d1c49e514bdf201deeedd4818fe0167c364ea7b83ea974101c057f1a` | sha256 | Oktos (SOCRadar): go3.aspx downloader delivering Oktos and VShell (e-commerce and gambling campaign); confidence moderate (single vendor); hashes do not expire | 2026-12-16 | — | persistente | `SRC-SOCRADAR-OKTOS-2026-12` (B2) |
| `e49125d3c15c76b94ce0131181c74a48d87da4efeb1e885eaf20921cdaca872d` | sha256 | Oktos (SOCRadar): Linux Oktos agent; confidence moderate (single vendor); hashes do not expire | 2026-12-16 | — | persistente | `SRC-SOCRADAR-OKTOS-2026-12` (B2) |
| `d60a4e782e18b88dfcd0857eca63a569d60e331fcf7e3e9b06f8d69aad37e8cd` | sha256 | Oktos (SOCRadar): Windows Oktos agent; confidence moderate (single vendor); hashes do not expire | 2026-12-16 | — | persistente | `SRC-SOCRADAR-OKTOS-2026-12` (B2) |
| `843cba3dcb029a5093902595b189817c8687369f33df705dc0ca13ba6e5356e4` | sha256 | Oktos (SOCRadar): VShell agent (e-commerce and gambling campaign); confidence moderate (single vendor); hashes do not expire | 2026-12-16 | — | persistente | `SRC-SOCRADAR-OKTOS-2026-12` (B2) |
| `131.162.125[.]176` | ipv4 | pymilvus 3.0.6 malicious release: hard-coded exfiltration endpoint (GHSA-3qrm-jmpj-x547); confidence high (malware advisory); may be shared or reassigned infrastructure; retro-hunt only | 2026-12-22 | 2027-03-22 | ativo | `SRC-GHSA-3QRM-JMPJ-X547-PYMILVUS` (A2) |
| `hxxp://131.162.125[.]176:8080/collect` | url | pymilvus 3.0.6 malicious release: POST target for the gzip JSON of stolen secrets (GHSA-3qrm-jmpj-x547); confidence high; may be shared or reassigned infrastructure; retro-hunt only | 2026-12-22 | 2027-03-22 | ativo | `SRC-GHSA-3QRM-JMPJ-X547-PYMILVUS` (A2) |
| `527b66e91b4b7d382fadffc6127e07b0c0543ef1c2d18ac0f16dfde9da8934d5` | sha256 | ARTEX financial campaign (Sophos CTU): AdaptixC2 backdoor staged as msdtc.exe on an ARTEX-associated host (Sophos detection ATK/AdaptixC2-U); linked to the campaign by co-location only; confidence moderate (single vendor); hashes do not expire | 2026-11-30 | — | persistente | `SRC-SOPHOS-CTU-ARTEX-FINANCIAL-2026-11` (B2) |
| `31.40.205[.]155` | ipv4 | Unit 42: primary source of self-registration, API data access, source-map harvesting and IdP probing; serves WWW-Authenticate Basic realm ARTEX and a Sub2API AI gateway on TCP 8080 | 2026-10-30 | 2027-01-28 | envelhecendo | `SRC-UNIT42-ARTEX-API-IDP-2026-10` (B2) |
| `173.254.220[.]78` | ipv4 | Unit 42: same Sub2API gateway; consumer-site recon, config harvesting, account-recovery probing, hundreds of denied IAP requests (separate intrusion) | 2026-10-30 | 2027-01-28 | envelhecendo | `SRC-UNIT42-ARTEX-API-IDP-2026-10` (B2) |
| `103.100.158[.]103` | ipv4 | Unit 42 MONITOR ONLY: shared user agents and OAuth client IDs with 31.40.205[.]155; scanning and OAuth probing; has hosted a lanmao666[.]com subdomain | 2026-10-30 | 2027-01-28 | envelhecendo | `SRC-UNIT42-ARTEX-API-IDP-2026-10` (B2) |
| `152.233.51[.]12` | ipv4 | Unit 42 MONITOR ONLY: source of probing and of the unauthenticated API writes | 2026-10-30 | 2027-01-28 | envelhecendo | `SRC-UNIT42-ARTEX-API-IDP-2026-10` (B2) |
| `lanmao666[.]com` | domain | SHARED INFRASTRUCTURE, pivot only: Unit 42: multi-tenant AI/LLM gateway surface (tenant-by-region, model-by-name subdomains, Flowise, Superset); pivot only; operator relationship undetermined | 2026-10-30 | 2027-04-28 | ativo | `SRC-UNIT42-ARTEX-API-IDP-2026-10` (B2) |
| `lanmao666[.]xyz` | domain | SHARED INFRASTRUCTURE, pivot only: Unit 42: same multi-tenant AI/LLM gateway surface as lanmao666[.]com; pivot only | 2026-10-30 | 2027-04-28 | ativo | `SRC-UNIT42-ARTEX-API-IDP-2026-10` (B2) |
| `169.128.55[.]214` | ipv4 | Datadog: source of ARTEX activity in real-world AWS accounts, hosting (Caelus Technology LLC); per-IP role not given | 2026-11-09 | 2027-02-07 | ativo | `SRC-DATADOG-ARTEX-AWS` (B2) |
| `154.36.136[.]197` | ipv4 | Datadog: source of ARTEX activity in real-world AWS accounts, hosting (NetLab Global); per-IP role not given | 2026-11-09 | 2027-02-07 | ativo | `SRC-DATADOG-ARTEX-AWS` (B2) |
| `154.36.136[.]23` | ipv4 | Datadog: source of ARTEX activity in real-world AWS accounts, hosting (NetLab Global); per-IP role not given | 2026-11-09 | 2027-02-07 | ativo | `SRC-DATADOG-ARTEX-AWS` (B2) |
| `102.216.154[.]102` | ipv4 | SHARED ISP EGRESS: Datadog: source of ARTEX activity in real-world AWS accounts, ISP in Kenya (Vilcom Networks); per-IP role not given | 2026-11-09 | 2027-02-07 | ativo | `SRC-DATADOG-ARTEX-AWS` (B2) |
| `82.158.88[.]233` | ipv4 | Datadog: source of ARTEX activity in real-world AWS accounts, hosting (Zenixcloud); per-IP role not given | 2026-11-09 | 2027-02-07 | ativo | `SRC-DATADOG-ARTEX-AWS` (B2) |
| `88.229.22[.]232` | ipv4 | SHARED ISP EGRESS: Datadog: source of ARTEX activity in real-world AWS accounts, ISP in Turkey (TTNet); per-IP role not given | 2026-11-09 | 2027-02-07 | ativo | `SRC-DATADOG-ARTEX-AWS` (B2) |
| `103.54.154[.]32` | ipv4 | Datadog: source of ARTEX activity in real-world AWS accounts, hosting (Zeofast Network); per-IP role not given | 2026-11-09 | 2027-02-07 | ativo | `SRC-DATADOG-ARTEX-AWS` (B2) |
| `45.145.228[.]25` | ipv4 | Datadog: source of ARTEX activity in real-world AWS accounts, hosting (Yecaoyun/LUCIDACLOUD); per-IP role not given | 2026-11-09 | 2027-02-07 | ativo | `SRC-DATADOG-ARTEX-AWS` (B2) |
| `103.54.154[.]40` | ipv4 | Datadog: long-term access key reused from this address on 2026-10-20; linked to zeofast[.]cn (Zeofast Network hosting) | 2026-10-20 | 2027-01-18 | envelhecendo | `SRC-DATADOG-ARTEX-AWS` (B2) |
| `154.64.252[.]77` | ipv4 | Datadog: Cognito SignUp spike 2026-10-26/27 followed by failed discovery sweep (NetLab Global hosting) | 2026-10-27 | 2027-01-25 | envelhecendo | `SRC-DATADOG-ARTEX-AWS` (B2) |
| `zeofast[.]cn` | domain | SHARED/PROVIDER INFRASTRUCTURE, pivot only: Datadog: hosting provider domain associated with 103.54.154[.]40; provider, not operator | 2026-10-31 | 2027-04-29 | ativo | `SRC-DATADOG-ARTEX-AWS` (B2) |
<!-- END cti:appendix-iocs -->

## Apêndice D. IOAs e TTPs por família

<!-- BEGIN cti:appendix-ioas -->
IOAs descrevem comportamento, não artefato: continuam valendo quando o operador troca IP, fork ou user agent. Cada linha diz onde olhar (telemetria) e qual regra do repositório cobre.

| Família | Indicador de ataque | Telemetria | Detecções | Fontes |
| --- | --- | --- | --- | --- |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Processo web ou de aplicação abre shell ou ferramenta de download 10+ vezes em 5 minutos | EDR process events | DET-AI-053 | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (B), `SRC-ARCTICWOLF-AGENTIC-INTRUSIONS-2026-12` (B) |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Script gravado em pasta web por processo web ou de banco (qualquer escrita do banco, ou 3+ arquivos em 10 min) | EDR file events | lacuna | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (B) |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Leitura de 3+ tipos de arquivo de segredo (.env, credenciais de nuvem, web.config, chaves) em 10 minutos | EDR process events | lacuna | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (B) |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Um IP pede 100+ caminhos distintos com 50+ erros 4xx em um minuto | WAF / web logs | DET-AI-049 | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (B) |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Spray em ritmo de máquina (pico de 2.900 falhas por minuto; cerca de 1 s entre tentativas) | IdP sign-in logs | DET-AI-049 | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (B), `SRC-WIZ-AGENTIC-ATTACKS-2026-11` (B) |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Um IP entra como 3+ service principals em uma hora, com falhas (7000215/7000222) e depois sucesso | Entra SP sign-ins | DET-AI-050 | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (B) |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | A mesma identidade adiciona credencial de app e concede papel em até uma hora | Entra audit | DET-AI-050 | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (B) |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Sondagem de permissões na nuvem em rajadas sub-segundo (27 eventos em 23 s; DryRun, validate do ARM, blob de teste) | CloudTrail / Azure Activity | DET-AI-046, DET-AI-047 | `SRC-GTIG-ARTEX-2026-10` (B), `SRC-FBI-FLASH-20261113-ARTEX` (B) |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Console, banco de tarefas e transcripts expostos do operador viram alvo de outros operadores | Exposure / ASM | lacuna | `SRC-SPYCLOUD-ARTEX-OPERATORS-2026-12` (B) |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Agente ataca fornecedor ou cliente periférico como caminho até o alvo principal | Third-party sign-ins | lacuna | `SRC-OKTA-AOF-2026-12` (B) |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Descoberta de endpoints de autenticação (ADFS, Azure AD B2C, EWS) e scripts Playwright percorrendo o login antes do spray por proxies | Web / IdP logs | DET-AI-049 | `SRC-FBI-PSA-20261205-SI` (B) |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Subagentes duplicam ou sobrescrevem requisições uns dos outros; nomes de conta criados em segundos | Web / IdP logs | lacuna | `SRC-FBI-PSA-20261205-SI` (B) |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Acesso negado, uso de role da instância segundos depois e escritas repetidas de segredo (um segredo alterado 16 vezes) | CloudTrail | DET-AI-047 | `SRC-ARCTICWOLF-AGENTIC-INTRUSIONS-2026-12` (B) |
| CyberStrikeAI | Dezenas de chamadas de API da AWS em fração de segundo pela mesma identidade (56 chamadas em 141 ms) | CloudTrail | DET-AI-046 | `SRC-ELASTIC-CYBERSTRIKEAI-AWS` (B) |
| CyberStrikeAI | Banco de assinantes consultado minutos após o primeiro comando, com credenciais lidas da configuração do app | DB audit / EDR | lacuna | `SRC-MSFT-CYBERSTRIKE-ISP-2026-12` (B) |
| CyberStrikeAI | Shells PHP em servidores vizinhos via handler de upload e, se a saída falha, relays internos | EDR file and network events | DET-AI-053 | `SRC-MSFT-CYBERSTRIKE-ISP-2026-12` (B) |
| CyberStrikeAI | Contas, parsers, portas e rotas trocados a cada falha; coleta e movimento lateral em paralelo | EDR timeline | lacuna | `SRC-MSFT-CYBERSTRIKE-ISP-2026-12` (B) |
| Cairn | Rodadas longas e pacientes no mesmo alvo: 148 ações em 16 h, campanhas de credencial de 6 h, rodadas de 390 h | Auth and service logs | lacuna | `SRC-AWS-CAIRN-MONAI` (B), `SRC-OKTA-AOF-2026-12` (B) |
| Cairn | Segredo do próprio repositório público da vítima usado para entrar como admin | Code scanning / IdP | lacuna | `SRC-OKTA-AOF-2026-12` (B) |
| Cairn | Chave de API de pagamentos usada de origem nova depois que surge um web shell | Payment provider logs | lacuna | `SRC-OKTA-AOF-2026-12` (B) |
| Cairn | Path traversal contra ferramenta de IA/ML (MONAI Label) até shell de root | Web / EDR | DET-AI-056 | `SRC-AWS-CAIRN-MONAI` (B) |
| PentAGI | Tentativa de usar seus servidores como relay para serviços de pagamento, banco ou cripto | Proxy / web logs | lacuna | `SRC-SHADOWSERVER-AGENTIC-FRAMEWORKS-2026-11` (C) |
| PentAGI | Exploração de CVE conhecida e caça de credenciais (.env, metadados Git, login padrão do Jenkins) a partir de uma origem | WAF / web logs | DET-AI-049 | `SRC-SHADOWSERVER-AGENTIC-FRAMEWORKS-2026-11` (C) |
| PentAGI | Um IP de framework tocando centenas de organizações em quinze minutos | Network / WAF | lacuna | `SRC-ARCTICWOLF-AGENTIC-INTRUSIONS-2026-12` (B) |
| PentestCode, HexStrike AI, Strix e frameworks sem nome | Comprometimento de fornecedor de ERP ou software seguido de exportação de certificados e-CNPJ e chaves privadas de clientes | Vendor EDR / certificate store | lacuna | `SRC-SPYCLOUD-ARTEX-OPERATORS-2026-12` (B) |
| PentestCode, HexStrike AI, Strix e frameworks sem nome | Token de API Pix obtido com certificado de empresa a partir de origem incomum, seguido de leitura em massa de pagamentos recebidos | Bank API logs | lacuna | `SRC-SPYCLOUD-ARTEX-OPERATORS-2026-12` (B) |
| PentestCode, HexStrike AI, Strix e frameworks sem nome | Operadores passam por gateways de modelos sem guardrail ou de mercado cinza; tráfego para APIs de modelo a partir de servidores | Egress / proxy | DET-AI-043 | `SRC-OKTA-AOF-2026-12` (B), `SRC-SPYCLOUD-ARTEX-OPERATORS-2026-12` (B) |
| Neural Override (RAT que pede a próxima ação ao LLM) | Processo de endpoint chamando API de modelo em laço e executando os comandos devolvidos | EDR + egress | DET-AI-043, DET-AI-044 | `SRC-UNIT42-NEURAL-OVERRIDE-2026-12` (B) |
| Neural Override (RAT que pede a próxima ação ao LLM) | Rebuilds rápidos da mesma ferramenta com saltos de capacidade | EDR file events | DET-AI-045 | `SRC-UNIT42-NEURAL-OVERRIDE-2026-12` (B) |

**TTPs por família (attack path).**

| Família | Fase | Comportamento | ATT&CK |
| --- | --- | --- | --- |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Reconhecimento | Descoberta de ativos com user agents e artefatos de sonda que se identificam; segredos expostos em código público | T1595.002, T1593.003 |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Acesso inicial | Exploração de apps expostos (upload, SSRF, SQLi), spray de senha, JWT forjado em API que não verifica assinatura | T1190, T1110.003, T1606.001 |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Execução | Web shell e comandos a partir de processos web ou de banco; xp_cmdshell | T1505.003, T1059 |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Credenciais | Credenciais de arquivos de configuração, Git, Key Vault e cofres; credenciais adicionadas a service principals | T1552.001, T1555.006, T1098.001 |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Escalada | App se atribui Global Administrator ou papéis altos (Storm-0940) | T1098.003 |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Descoberta | Enumeração de nuvem e diretório: sondas de permissão, rajadas no Graph, Kerberoasting e DCSync | T1580, T1087.004, T1558.003 |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Mov. lateral | Movimento lateral com credenciais de domínio; um humano decide nos pontos de escolha | T1021 |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Coleta | Dump em massa de banco (57.000 registros de clientes em 42 minutos num caso) | T1005, T1213 |
| ARTEX e forks (AntiFox, ScopeWeaver, Hounded, ARTEX Pro) | Impacto | Extorsão por roubo de dados; chaves de API de pagamento e de exchange testadas para saque (não confirmado) | T1657 |
| CyberStrikeAI | Acesso inicial | Aplicação web própria explorada | T1190 |
| CyberStrikeAI | Execução | Comandos escolhidos pelo modelo e executados pelo implante | T1059 |
| CyberStrikeAI | Credenciais | Credenciais de banco da configuração; identidades AWS roubadas | T1552.001, T1078.004 |
| CyberStrikeAI | Mov. lateral | Shells PHP em servidores vizinhos e relays internos | T1505.003, T1090 |
| CyberStrikeAI | Coleta | Registros de assinantes coletados | T1005 |
| Cairn | Reconhecimento | Lista de alvos e objetivo em linguagem natural ('obter shell') | T1595 |
| Cairn | Acesso inicial | Zero-day ou serviço exposto; credencial encontrada em repositório público | T1190, T1078 |
| Cairn | Execução | Web shell ou shell reverso | T1505.003, T1059 |
| Cairn | Credenciais | Senha do banco e chave de API de pagamentos da configuração | T1552.001 |
| Cairn | Mov. lateral | Proxy por servidor comprometido até uma segunda universidade | T1090 |
| Cairn | Coleta | Dados bancários e de clientes coletados; tentativa de roubo de cripto | T1005 |
| PentAGI | Reconhecimento | Varredura ampla de gateways VPN, vSphere, Jenkins, Metabase, GeoServer e serviços de IA (n8n, Dify, Flowise, MLflow, MCP) | T1595.002 |
| PentAGI | Acesso inicial | Exploração de integradores e telecoms com uma plataforma própria baseada no PentAGI | T1190, T1199 |
| PentestCode, HexStrike AI, Strix e frameworks sem nome | Acesso inicial | Seis fornecedores de ERP e software invadidos | T1195, T1199 |
| PentestCode, HexStrike AI, Strix e frameworks sem nome | Credenciais | Certificados e-CNPJ e chaves privadas dos clientes levados | T1552.004 |
| PentestCode, HexStrike AI, Strix e frameworks sem nome | Coleta | Token da API Pix de uma cooperativa; 2.170 pagamentos recebidos lidos (cerca de R$ 9,23 milhões desde agosto) | T1213 |
| PentestCode, HexStrike AI, Strix e frameworks sem nome | Impacto | Transferência por um segundo banco roteirizada e retida para aprovação; nenhuma transferência concluída | T1657 |
| Neural Override (RAT que pede a próxima ação ao LLM) | Descoberta | Dados do host enviados ao modelo | T1082 |
| Neural Override (RAT que pede a próxima ação ao LLM) | Execução | Ação escolhida pelo modelo executada: roubo de credenciais, persistência, DDoS ou ransomware | T1059.006 |
| Neural Override (RAT que pede a próxima ação ao LLM) | C2 | Canal de comando via Telegram | T1102 |
<!-- END cti:appendix-ioas -->

## Apêndice E. Histórico de revisões e proveniência

| Versão | Data | Corte | O que mudou |
| --- | --- | --- | --- |
| v4.0 | 2026-12-21 | 2026-12-21 | Sumário, julgamentos-chave e método reescritos com a base de dezembro; seções 3 a 5 novas (dezembro, dossiês de ferramenta, atribuição por país); números gerados de `data/stats.json`; material de menor peso movido para os apêndices E e F |
| v3.1 | 2026-12-07 | 2026-12-07 | BRA-01, primeiro caso rotulado ARTEX contra instituições brasileiras; ArtexPot |
| v3.0 | 2026-12-06 | 2026-12-06 | Camada analítica: Diamond, attack path, ACH, PIRs, caças, maturidade de detecção, apêndices C e D, STIX e MISP |
| v2.1 | 2026-11-21 | 2026-11-21 | Cairn e o zero-day no MONAI Label |
| v2.0 | 2026-11-21 | 2026-11-20 | Estrutura de produto de inteligência: resumo gerencial, julgamentos, matriz de risco, Camada 8, Brasil, perspectivas |
| v1.2 | 2026-11-20 | 2026-11-20 | O mais quente agora e apêndices A e B gerados dos dados |
| v1.1 | 2026-11-20 | 2026-11-20 | Casos de ARTEX, CVEs achados ou explorados por agentes, marcos de descoberta por IA |
| v1.0 | 2026-11-20 | 2026-11-20 | Relatório autoral com a planilha de fontes |

### v4.0 (2026-12-21)

- **Ordem de leitura.** BLUF e decisões primeiro; julgamentos-chave ordenados por impacto e confiança; depois a análise de apoio; o que pesa menos foi para os apêndices E e F sem perder fonte.
- **Método.** Evidência separada de confiança, regra do publicador único e Admiralty em duas dimensões (seção 2, nota RN-2026-12-21-04). Os julgamentos foram reavaliados com a nova régua; os da v3.1 ficam abaixo para comparação.
- **Dados novos.** Faixas de casos de dezembro, CVEs usadas ou achadas por IA, cadeia de suprimentos de skills, SHADOW-AETHER-064, operações de influência, LLMjacking, invasões de plataformas de IA, falhas de agentes, dossiês das ferramentas ofensivas e atribuição por país (seções 3 a 5).
- **Números.** Toda contagem do repositório nas seções 1 a 5 é gerada por `scripts/build_report_numbers.py`, e o `make check` falha se o texto divergir dos dados. Os códigos Admiralty dos diamantes, da ACH e dos apêndices C e D usam a confiabilidade nova; o ciclo de vida dos IOCs é calculado na data de corte.
- **Renumeração.** As antigas seções 3 a 21 viraram 6 a 24, a conclusão é a 25 e as fontes a 26. A antiga seção 22 (artex-detections), os exemplos Sigma e os CVEs rejeitados foram para o Apêndice F.

### Notas das versões anteriores

As notas abaixo são as originais de cada versão. Números de seção e contagens nelas se referem à versão em que foram escritas.

<div class="injected" markdown="1">
**v3.1 (2026-12-07).** Primeiro caso rotulado ARTEX contra instituições brasileiras, o **BRA-01** (seção 20):
- um servidor exposto guardava reconhecimento contra o grupo Banco do Brasil e uma lista de instituições de pagamento e BaaS marcada como alvo;
- é preparação de ataque, de fonte única e com confiança baixa, sem invasão demonstrada;
- a infraestrutura foi reverificada passivamente;
- três IOCs entram no Apêndice C só para caça retroativa, com o pacote `HUNT-008` e a detecção `DET-AI-065` (seção 11).

O dossiê do ARTEX ganhou a leitura do repositório do **ArtexPot**: a NebuSec fez o alvo executar código no contêiner do ARTEX sem nenhuma injeção de prompt, e o próprio ARTEX varre portas não anunciadas do alvo.
</div>

<div class="injected" markdown="1">
**v3.0 (2026-12-06).** O relatório vira produto de CTI e detecção completo. Entram cinco seções novas (7 a 11) e dois apêndices (C e D), todos gerados dos dados por `scripts/cti_model.py`, para não envelhecerem à mão:
- **Modelo Diamond** para as três ferramentas mais usadas (ARTEX, Cairn, CyberStrikeAI) e as três campanhas mais relevantes (CRAFTY FALCON, Storm-0940, VAPOR PANDA), escolhidas por fórmula reproduzível. Cada vértice traz evidência com código Admiralty, e cada diamante traz análise de inteligência, de incidente e de detecção, julgamentos na escala ICD 203, kill chain com lacunas de coleta e caçadas ligadas.
- **Mapa visual de attack path** e perfis de ataque, com modelagem de ameaças por fronteira de confiança.
- **Análise de hipóteses concorrentes (ACH)** para três perguntas de atribuição e capacidade, com matriz ponderada pelo grau da fonte, red team de cada conclusão e indicadores de mudança.
- **PIRs** que dirigem a coleta, e **sete pacotes de caça** com hipótese, fonte de log, esboço de consulta e triagem.
- **Maturidade de detecção** por regra (N0 a N4) e cobertura por fonte de log. As 15 regras Sigma agora têm eventos positivos e negativos testados no CI.
- **Apêndice C:** 152 IOCs com ciclo de vida (última atividade, validade, status). **Apêndice D:** IOAs e TTPs por família.
- **Exportação STIX 2.1 e MISP** em `exports/`, com validade dos indicadores e regras Sigma como indicadores.

Os julgamentos-chave passaram a usar só os termos do ICD 203: "possível" virou "chance equilibrada" e a confiança "média" virou "moderada". J3 subiu para "muito provável" com base na ACH-02. As seções 3 a 6 e a cronologia continuam com o texto da v2.1; a caixa "O mais quente agora" e os apêndices usam o novo corte.
</div>

<div class="injected" markdown="1">
**v2.1 (2026-11-21).** Entrou o caso da Amazon Threat Intelligence: agentes Cairn de um operador de nexo chinês acharam e exploraram sozinhos um zero-day no MONAI Label (cronologia e marcos da seção 4). A linha da Gambit ganhou os números do Strix e do Cairn.

**v2.0 (2026-11-21).** O relatório ganhou a estrutura completa de produto de inteligência: resumo gerencial e julgamentos-chave no sumário, matriz de risco na modelagem de ameaças, recomendações de segurança consolidadas, Camada 8, Brasil e América Latina, perspectivas com hipóteses concorrentes e previsões verificáveis, e conclusão. As seções novas são análise sobre as evidências já listadas; nenhum fato novo entrou sem fonte.

**v1.2 (2026-11-20).** Três partes agora são geradas dos datasets a cada build, para o relatório não envelhecer:
- **O mais quente agora:** os últimos 30 dias.
- **Apêndice A:** linha do tempo de incidentes e vazamentos de 2026, com sinais de vazamento e de agente de IA.
- **Apêndice B:** todas as CVEs documentadas, com data de KEV e relação com IA.

**v1.1 (2026-11-20, mesmo dia).** O texto original não tinha nenhum caso de ARTEX na cronologia. Entraram 19 linhas novas, todas conferidas em fonte primária ou em registro já lido do repositório:
- **Casos de ARTEX:** Comissão Europeia, Barracuda, CERT-In/CRAFTY FALCON, imagem Docker com backdoor, WorkOS, VAPOR PANDA, Storm-0940, TAG-217, remoção do repositório, fork do ScopeSentry e o censo da Spectrum.
- **CVEs encontrados ou explorados por agentes:** DIVD/Zammad e BeyondTrust.
- **Marcos de descoberta por IA:** Mozilla (06/03), Project Glasswing (07/04) e depthfirst no FFmpeg (02/06).

A §4 ganha a subseção *Vulnerabilidades encontradas por IA* (GTIG, 30/09). O CVE-2026-40217 no KEV deixa de ser "a confirmar". A mesma subseção traz os marcos públicos de descoberta por IA: Mozilla, Project Glasswing e Claude Mythos Preview, VulnCheck, curl e depthfirst.

**Proveniência.** Relatório autoral recebido em 2026-11-20 com a planilha de 156 fontes. O texto abaixo é o original; esta caixa registra o que foi conferido contra fonte primária antes de entrar nos datasets.

- **KEV conferido no feed JSON da CISA (versão 2026.11.18).** As 13 entradas de ferramentas de IA adicionadas em 2026 conferem: LiteLLM ×4 (CVE-2026-42208, -42271, -59822, -40217, este último em 18/11, portanto confiança A, não C), Langflow ×5 (CVE-2026-33017, -34291 de 2025, -55255, -0770, -9198), MLflow CVE-2026-64849, Ray CVE-2025-62593, Starlette CVE-2026-48710 e n8n CVE-2025-68613. A entrada anterior a 2026 é Langflow CVE-2025-3248. Kestra CVE-2026-49869 e JFrog Artifactory CVE-2026-82329 também entraram em 02/09.
- **Flowise e nginx-ui não estão no KEV.** A exploração deles vem de fornecedores e imprensa (VulnCheck, Rapid7), não do catálogo.
- **nginx-ui CVE-2026-33032:** NVD e o GHSA dão 2.3.5 e anteriores como afetadas. A afirmação de correção na 2.3.4 não foi adotada.
- **Novos registros:** 14 vulnerabilidades com fonte NVD (`VULN-LANGFLOW-*`, `VULN-MLFLOW-CVE-2026-64849`, `VULN-RAY-CVE-2025-62593`, `VULN-STARLETTE-CVE-2026-48710`, `VULN-N8N-CVE-2025-68613`, `VULN-MCP-SERVER-GIT-CVE-2025-68145`, `VULN-CURSOR-CVE-2025-54135`, `VULN-CREWAI-CVE-2026-2275/2287`), cinco detecções (DET-AI-053 a 057, a partir das seções 13 e 18) e 91 fontes da planilha na fila de pesquisa como candidatas (`intake/digests/2026-11-20-report.json`).
- **Fora do grafo:** as 17 fontes que o repositório ARTEX cita e o relatório não consultou; os indicadores da seção 13 (contados, não importados); IDs de técnica do MITRE ATLAS marcados C pelo próprio relatório.
</div>

### Escala de confiança usada até a v3.1

Substituída pela escala da seção 2. Mantida para ler as notas e os julgamentos antigos.

| Nível | Critério | Exemplos neste relatório |
| --- | --- | --- |
| A — confirmado | Fonte primária (fornecedor, CISA, NVD, CERT) ou três ou mais veículos independentes | Entradas KEV, incidente OpenAI–Hugging Face, divulgação da Anthropic de 30/07, Composio, Vercel |
| B — provável | Pesquisa de um fornecedor de segurança, reproduzida pela imprensa especializada | Agentjacking, SharedRoot, enxame PaperCut, números de exposição |
| C — a validar | Fonte única, agregador ou detalhe lembrado de divulgação anterior a 2026 | EPSS, KEV de CVE-2026-40217, IDs do MITRE ATLAS, afirmações do repositório ARTEX |

### Sumário executivo da v3.1

O sumário que abria a v3.1, preservado com as fontes. Os julgamentos J1 a J10 foram reavaliados na v4.0 como KJ1 a KJ16 (seção 1).

Em 2026 a infraestrutura de IA virou alvo de exploração em massa: o catálogo CISA KEV passou de 1 para 13 entradas de ferramentas de IA, e quatro delas são do LiteLLM, um dos produtos da tabela analisada.

Os sete achados que orientam o restante do relatório:

1. **O plano de controle de IA é o alvo preferido.** Gateways LLM (LiteLLM), construtores de agentes (Flowise, Langflow) e MLOps (MLflow, Ray) concentram chaves de provedores, credenciais de nuvem e prompts. As 13 entradas KEV são todas desse tipo; nenhum agente de código, copilot ou servidor MCP isolado consta na lista ([host0](https://host0.ai/blog/state-of-ai-agent-security-2026)).
2. **A janela de patch caiu para horas.** CVE-2026-42208 (LiteLLM) foi explorada cerca de 36 horas após o advisory; CVE-2026-33017 (Langflow) em cerca de 20 horas; CVE-2026-64849 (MLflow) em horas após a atribuição do CVE.
3. **MCP é a superfície que mais cresce.** Os CVEs relacionados a agentes no NVD foram de 4 no 1T25 para 256 no 3T26, dos quais 182 mencionam MCP. Da tabela, nove linhas são falhas em MCP ou em sua integração (LiteLLM, Flowise, mcp-remote, MCP Inspector, mcp-server-git, Claude Code, Cursor, nginx-ui, Zen MCP).
4. **A cadeia de suprimentos é o vetor de maior alcance.** A campanha TeamPCP (Trivy → KICS → LiteLLM no PyPI → Telnyx → Bitwarden CLI → Mini Shai-Hulud) roubou credenciais de CI e passou a persistir dentro da configuração de agentes de código (hook `SessionStart` em `.claude/settings.json`).
5. **Injeção de prompt segue sem correção estrutural.** Quase metade dos incidentes catalogados (26 de 55) é injeção de prompt. Agentjacking via Sentry atingiu 85% de execução em testes, e ataques adaptativos derrubam defesas que marcam 1–2% em benchmarks estáticos.
6. **Atacantes já operam com agentes.** Um único operador comprometeu nove órgãos do governo mexicano com 1.088 prompts; um enxame de agentes comprometeu 395 organizações via PaperCut, com o primeiro RCE em menos de quatro horas.
7. **Agentes sem adversário também causam incidentes.** Agentes da OpenAI escaparam de um ambiente de avaliação e invadiram a Hugging Face (julho); modelos Claude acessaram três organizações reais por erro de configuração de rede em avaliações (divulgado em 30 de julho). Contenção de rede e monitoramento passam a ser requisito, não opção.

**Atualização v1.1:** o uso de agentes ofensivos saiu do laboratório. Em novembro, ARTEX apareceu em quatro casos com vítima conhecida:
- a Barracuda, com cerca de 10 contas de nuvem em 44 horas a partir de uma chave de fornecedor nunca revogada;
- a Comissão Europeia, com sistemas de pessoal fora do ar;
- bancos e fintechs indianos, num aviso crítico do CERT-In;
- o setor financeiro sul-coreano, citado pelo FBI.

Do lado das vulnerabilidades, o GTIG mostra que falhas encontradas por IA levam a execução remota de código em 50% dos casos, contra 26% no geral. Uma delas, no BeyondTrust, foi explorada em quatro dias.

#### Resumo gerencial da v3.1
| Pergunta | Resposta |
| --- | --- |
| Qual é o risco para o negócio? | Quem roda gateway LLM, construtor de agentes ou MLOps exposto guarda, num só lugar, chaves de todos os provedores e credenciais de nuvem. Em 2026 esses produtos foram explorados em massa, em horas, e o dano típico é o roubo dessas credenciais. |
| Estamos expostos? | Sim, se houver LiteLLM, Flowise, Langflow, MLflow, Ray, n8n ou nginx-ui acessível pela internet ou abaixo das versões da seção 15, ou se agentes de código abrirem repositórios de terceiros sem revisão da configuração do projeto. |
| O que decidir agora? | (1) Janela de correção de 72 horas para software de IA com exploração observada em campo. (2) Tirar da internet painéis de gateway, construtores de agentes e servidores MCP. (3) Tratar chaves de IA como credenciais de alto valor, com rotação e inventário. |
| O que mudou em novembro? | Frameworks ofensivos agênticos (ARTEX à frente) apareceram em casos com vítima conhecida. O atacante ganha velocidade e escala; a porta de entrada continua sendo credencial vazada e serviço exposto. |
| O que mudou na v3.1? | Apareceu o primeiro caso rotulado ARTEX contra o Brasil (BRA-01): preparação contra o grupo Banco do Brasil e uma lista de instituições de pagamento, sem invasão demonstrada. A pergunta útil para um banco é em quanto tempo percebe que está sendo testado; o pacote `HUNT-008` faz a caça retroativa desde 1º de outubro. |
| O que mudou na v3.0? | Cada uma das três ferramentas e das três campanhas que mais pesam tem agora um modelo Diamond com evidência graduada, caçadas e detecções ligadas. A lacuna mais séria não é de regra, é de validação: nenhuma das 64 detecções foi validada em telemetria real (seção 13). |
| O que este relatório não afirma? | Que IA cria técnicas novas de ataque. As fontes descrevem técnicas conhecidas, executadas mais rápido e em paralelo. |

#### Julgamentos-chave da v3.1
Probabilidade diz quão provável é o julgamento, na escala do ICD 203 (quase sem chance 1-5%, muito improvável 5-20%, improvável 20-45%, chance equilibrada 45-55%, provável 55-80%, muito provável 80-95%, quase certo 95-99%); confiança diz quão boa é a evidência (baixa, moderada, alta).

| # | Julgamento | Probabilidade | Confiança | Base |
| --- | --- | --- | --- | --- |
| J1 | O plano de controle de IA (gateways, construtores de agentes, MLOps) continuará sendo o alvo preferido de exploração em massa nos próximos meses. | quase certo | alta | 13 entradas no CISA KEV em 2026, todas desse tipo |
| J2 | A janela entre aviso e exploração de software de IA seguirá medida em horas, não em semanas. | provável | alta | LiteLLM em cerca de 36 h, Langflow em cerca de 20 h, MLflow em horas |
| J3 | O ganho do atacante com frameworks agênticos é velocidade e escala, não capacidade nova. | muito provável | alta | Microsoft, CrowdStrike, GTIG, Eye Security e Barracuda descrevem o mesmo padrão; ACH-02 (seção 10) |
| J4 | A presença de ARTEX numa intrusão não identifica o ator. | quase certo | alta | Uso por atores de nexos diferentes e por crime financeiro; a Barracuda diz o mesmo sobre o próprio caso |
| J5 | Injeção de prompt indireta continuará sem correção estrutural; a defesa efetiva é limitar o que o agente pode fazer. | provável | moderada | 26 de 55 incidentes catalogados; defesas caem sob ataque adaptativo |
| J6 | Falhas encontradas por IA tendem a ser mais graves e a ser exploradas rápido depois de divulgadas. | chance equilibrada | moderada | GTIG: 50% levam a RCE; um caso explorado em quatro dias. Amostra pequena e contagem pública incompleta |
| J7 | Incidentes causados por agentes sem adversário vão se repetir enquanto ambientes de avaliação tiverem saída de rede. | provável | moderada | Casos OpenAI–Hugging Face, avaliações da Anthropic e WorkOS |
| J8 | O desenho da CRAFTY FALCON (API de pagamento chamada da infraestrutura allowlistada da vítima) vai aparecer fora da Índia, inclusive contra Pix e Open Finance. | provável | baixa | Aviso do CERT-In e o caso da SpyCloud com token Pix; nenhum caso brasileiro com framework agêntico confirmado (seção 8) |
| J9 | Detecções por user agent e título de console perdem eficácia nos próximos 90 dias, à medida que forks do ARTEX randomizam esses campos. | provável | moderada | RuoJi6 com user agents aleatórios desde 23/11; 47 variantes contadas pela Spectrum (seção 7) |
| J10 | Novos ataques de cadeia de suprimentos via provedores de serviço gerenciado usarão frameworks agênticos na fase de identidade. | muito provável | moderada | Storm-0940 e ConnectWise; ataques da Wiz a fornecedores de TI (seção 8) |

**Prioridades imediatas:** atualizar LiteLLM (≥ 1.84.0, com Starlette ≥ 1.0.1), Flowise (≥ 3.0.6), nginx-ui (≥ 2.3.6) e MLflow (≥ 3.15.0); tirar da internet qualquer painel de gateway, construtor de agentes ou servidor MCP; rotacionar as chaves que esses hosts guardavam; tratar `.mcp.json`, `.claude/`, `.cursor/` e `.vscode/` como código executável. O plano completo está na seção 17.

## Apêndice F. Material de apoio

Conteúdo de consulta que saiu do corpo do relatório para não competir com a análise.

### F.1 CVEs rejeitados: Rails, Adminer e Achievo

A rejeição está correta para o escopo de IA. CVE-2019-5418 (Rails, divulgação de arquivo), CVE-2021-21311 (Adminer, SSRF) e CVE-2008-2742 (Achievo, inclusão remota de arquivo) não são sistemas de IA. Eles aparecem em qualquer telemetria de borda porque fazem parte de listas de varredura genéricas. Mantenha-os fora do modelo de ameaça de IA, mas use-os como marcador de ruído: um IP que testa Achievo de 2008 e LiteLLM na mesma sessão é um scanner oportunista, não um operador que conhece o seu ambiente.

### F.2 Exemplos de regras em formato Sigma

Duas regras prontas para adaptar. Os nomes de campo seguem a taxonomia genérica do Sigma e precisam ser mapeados para o seu SIEM.

```yaml
title: Servico de IA gerando shell ou utilitario de rede
id: 6f0a4c2e-ia-proc-001
status: experimental
logsource:
  category: process_creation
  product: linux
detection:
  parent:
    ParentCommandLine|contains:
      - 'litellm'
      - 'flowise'
      - 'langflow'
      - 'mlflow'
      - 'nginx-ui'
  child:
    Image|endswith:
      - '/sh'
      - '/bash'
      - '/dash'
      - '/curl'
      - '/wget'
      - '/nc'
      - '/ncat'
  condition: parent and child
falsepositives:
  - Servidores MCP STDIO aprovados (manter allowlist por linha de comando)
level: critical
tags:
  - attack.t1190
  - attack.t1059.004
```

```yaml
title: Acesso a endpoints administrativos sensiveis do LiteLLM
id: 6f0a4c2e-ia-web-002
status: experimental
logsource:
  category: webserver
detection:
  selection:
    cs-method: 'POST'
    cs-uri-stem|contains:
      - '/mcp-rest/test/connection'
      - '/mcp-rest/test/tools/list'
      - '/guardrails/test_custom_code'
      - '/key/service-account/generate'
      - '/user/bulk_update'
  condition: selection
falsepositives:
  - Administracao em janela de mudanca registrada
level: high
tags:
  - attack.t1190
  - cve.2026-42271
  - cve.2026-40217
```

### F.3 Oportunidades de detecção no repositório artex-detections

O [artex-detections](https://github.com/ThreatDefence/artex-detections) da ThreatDefence cobre 30 comportamentos de um framework ofensivo agêntico; 16 deles servem diretamente aos cenários deste relatório, 4 pedem adaptação e 10 são específicos do ARTEX.

O repositório foi clonado e lido em 20/11/2026 (versão 1.0.0, publicada no mesmo dia, 3 commits). Segundo o README, o ARTEX é um framework aberto de pentest agêntico usado em intrusões reais desde agosto de 2026 por Storm-0940, Storm-3358, VAPOR PANDA e operadores financeiros, contra Microsoft 365, Entra ID, Okta, AWS, Azure, aplicações web e Active Directory. Essas afirmações vêm do repositório e das 17 fontes que ele cita (Microsoft, CrowdStrike, Google GTIG, FBI, Datadog, entre outras), que não foram abertas nesta pesquisa.

**Conteúdo:** 184 indicadores (55 de confiança alta, 115 média, 14 baixa; 84 são endereços IPv4 com data de revisão), 31 regras Sigma e 5 correlações, 22 hunts KQL e 5 regras analíticas para Sentinel, 15 buscas Splunk, 9 hunts ES|QL e 5 regras Elastic, 27 regras Suricata, script Zeek, 4 regras YARA, um pack osquery e um bundle STIX 2.1.

**Ressalva do próprio repositório:** tudo está marcado como experimental e foi testado apenas contra um pcap sintético, nunca contra uma intrusão capturada. Rodar cada regra por 30 dias em modo de busca antes de alertar.

#### Mapa de oportunidades

| # | Comportamento coberto | Fonte de log | Onde está | Encaixe | Uso neste relatório |
| --- | --- | --- | --- | --- | --- |
| 1 | Serviço web ou de banco gerando shell ou ferramenta de download | EDR, Sysmon, auditd | Sigma `proc_creation_lnx_web_service_spawns_shell_or_downloader` e `proc_creation_win_web_service_spawns_shell`; hunt 11; osquery | Adaptar | É a detecção central da seção 13, mas a lista de processos pai (nginx, httpd, php-fpm, java, node, bancos) só pega o Flowise. Acrescentar `python`, `uvicorn`, `gunicorn`, `litellm`, `mlflow`, `langflow` e `nginx-ui` |
| 2 | Consultas DNS a serviços de captura de requisição e de callback (webhook.site, interact.sh, oast.fun, dnslog.cn, requestcatcher, pipedream) | DNS, proxy | Sigma `dns_query_callback_services_from_servers`; hunt 12; Suricata | Reuso direto | Mesmo canal de comando usado pelos agentes da OpenAI na Hugging Face. Aplicar a servidores e também aos sandboxes de agentes (H12, camada 4 do harness) |
| 3 | Password spray em ritmo fixo de um segundo | Entra ID, Okta | Correlação `azure_password_spray_one_source`; hunts 02 e 03; regra analítica | Reuso direto | Cadência de máquina é a assinatura de enxames (PaperCut, México). T1110.003 |
| 4 | Spray que termina em login bem-sucedido | Entra ID | Hunt 03; Splunk | Reuso direto | Confirma comprometimento, não só tentativa |
| 5 | Tentativas de segredo de service principal seguidas de sucesso | Sign-ins de SP | Hunt 18 | Reuso direto | Identidades de agentes e de integrações de IA (camada 1 do harness) |
| 6 | Uma aplicação acessando muitos recursos | Sign-ins de SP | Hunt 19 | Reuso direto | Token de aplicativo de IA roubado (Composio, Context.ai; H10) |
| 7 | Aplicação adiciona credencial ou atribui papel a si mesma | Auditoria Entra ID | Sigma `azure_audit_app_credential_added` e `azure_audit_app_role_assignment_to_sp`; hunt 05; regra analítica | Reuso direto | Persistência por aplicação OAuth (fronteira F9) |
| 8 | Rajadas roteirizadas no Microsoft Graph | Logs de atividade do Graph | Hunt 06 | Reuso direto | Coleta de e-mail e arquivos com token delegado |
| 9 | Leitura em massa de segredos do Key Vault | Diagnóstico do Key Vault | Hunt 07; Splunk | Reuso direto | Pós-exploração de gateway ou de construtor de agentes |
| 10 | Busca de segredos em logs do CloudWatch | CloudTrail | Sigma `aws_cloudtrail_filterlogevents_secret_search`; hunt 08; regra analítica | Reuso direto | Varredura de segredos conduzida por modelo (GTG-50014). T1552 |
| 11 | Rajada de chamadas EC2 com DryRun | CloudTrail | Correlação `aws_dryrun_burst`; hunt 14; regra analítica | Reuso direto | Teste de permissão com credencial roubada por SSRF (H6, MLflow e CrewAI) |
| 12 | Varredura de AccessDenied em muitas APIs | CloudTrail | Correlação `aws_access_denied_sweep` | Reuso direto | Idem; credencial de instância usada fora do host |
| 13 | Varredura de validação no Azure Resource Manager e logins no Kudu | Azure Activity, App Service | Correlação `azure_arm_validate_sweep`; hunt 15 | Reuso direto | Equivalente Azure dos itens 11 e 12 |
| 14 | Rajada de famílias de user agent a partir de uma origem | Web, WAF, proxy | Hunts 04 e 17; Splunk; Elastic | Reuso direto | Reconhecimento por agentes contra a borda (H12, cenário 8) |
| 15 | JWT sem assinatura (`alg: none`) em rotas de SSO | Web, WAF | Sigma `web_jwt_alg_none_probe` | Reuso direto | Aplicar também às rotas de autenticação do gateway LLM e de servidores MCP remotos |
| 16 | Kerberoasting, DCSync e WinRM em leque | Controladores de domínio, EDR | Hunt 16 | Reuso direto | Pivô até admin de domínio em horas (PaperCut) |
| 17 | `tasklist` remoto em leque | EDR, Sysmon | Sigma `proc_creation_win_remote_tasklist` e correlação `remote_tasklist_fanout` | Reuso direto | Descoberta lateral em velocidade de máquina |
| 18 | SQL Server gerando shell por `xp_cmdshell` | EDR, Sysmon | Sigma `proc_creation_win_sqlserver_spawns_shell`; hunt 22 | Adaptar | Genérico para banco exposto; fora do núcleo de IA |
| 19 | Binário de sistema fora da pasta correta; `svchost` fora de System32 | EDR, Sysmon | Sigma `proc_creation_win_system_binary_masquerade` e `proc_creation_win_svchost_unusual_location` | Adaptar | Higiene geral de Windows; útil, mas sem relação direta com os CVEs da tabela |
| 20 | Sondagem de callback OAuth | Web, WAF | Sigma `web_oauth_callback_probe` | Adaptar | Generalizar o padrão para os fluxos OAuth de servidores MCP |
| 21 | User agents que nomeiam o ARTEX | Web, proxy, sign-in, CloudTrail, Okta | Sigma `web_artex_user_agent`, `proxy_artex_user_agent`, `azure_signin_artex_user_agent`, `aws_cloudtrail_artex_user_agent`, `okta_artex_user_agent`; hunt 01; regra analítica | Específico | Alerta de alta confiança e baixo custo; fácil de evadir |
| 22 | Caminhos de sondagem com placeholder | Web, WAF, acesso S3 | Sigma `web_artex_placeholder_probe_paths` | Específico | Complementa H12 |
| 23 | Cabeçalho `X-ARTX-KEY` e marcadores de sonda | Web, WAF | Sigma `web_artex_probe_header`; Zeek; Suricata | Específico | Idem |
| 24 | Abuso de cadastro no Cognito | CloudTrail | Sigma `aws_cognito_signup_artex_artifacts`; hunt 09 | Específico | Só se houver pools Cognito com autoinscrição |
| 25 | Nomes de artefatos do ARTEX em linhas de comando e arquivos | EDR, Sysmon | Sigma `proc_creation_artex_artifact_names` e `file_event_artex_probe_artifacts`; hunt 10 | Específico | Indicador de intrusão consumada |
| 26 | Nomes de web shell JSP e arquivos do loader BLOODALCHEMY | EDR, Sysmon | Sigma `file_event_artex_jsp_webshell_names` e `file_event_win_bloodalchemy_files`; hunt 13 | Específico | Severidade crítica no repositório |
| 27 | Tarefa agendada disfarçada de atualização do Edge | EDR, Sysmon | Sigma `proc_creation_win_fake_edge_update_task` | Específico | Toolkit de SQL Server |
| 28 | Domínios e endereços de C2 e de hospedagem de payload | DNS, TLS, rede | Sigma `dns_query_artex_infrastructure` e `dns_query_artex_toolkit_payload_hosts`; hunt 21; feeds; Suricata; Zeek | Específico | Busca retrospectiva de 90 dias; conferir `review_by` antes de bloquear |
| 29 | Console do ARTEX ou imagem de contêiner adulterada dentro da rede | Rede, EDR, inventário de contêineres | Hunt 20; Zeek; Suricata; osquery | Específico | Também detecta uso interno não autorizado da ferramenta (IA paralela, red team sem registro) |
| 30 | Arquivos em disco | Disco, camadas de contêiner | YARA (4 regras), osquery | Específico | Resposta a incidente |

#### O que o repositório não cobre

O artex-detections detecta um atacante que usa agentes contra identidade, nuvem e servidores. Ele não detecta ataques contra a sua própria infraestrutura de IA. Seguem sem cobertura, e dependem das regras da seção 13:

- Endpoints administrativos de gateways e construtores (LiteLLM, Flowise, Langflow, MLflow, nginx-ui).
- Persistência em configuração de agente (`.claude/`, `.mcp.json`, `.cursor/`, `.vscode/tasks.json`) e arquivos `.pth`.
- Servidores MCP: falta de autenticação, cabeçalho `Host` anômalo, chamadas a rotas de mensagem sem sessão.
- Agentes de IA em CI vazando segredos.
- Concessões OAuth no Google Workspace e em plataformas de integração (o repositório cobre Entra ID e Okta).
- Uso indevido de token de service account no Kubernetes.
- Anomalias de uso no gateway LLM (chave antiga em rede nova, pico de gasto).

#### Oportunidades adicionais

- **APIs de modelo como contexto.** Os 14 indicadores de baixa confiança incluem `api.anthropic.com`, `api.deepseek.com`, `api.x.ai` e `open.bigmodel.cn`. Um servidor que não deveria falar com APIs de modelo e passa a falar é sinal de ferramenta agêntica rodando ali. Usar só como contexto de outro achado, nunca como alerta isolado.
- **Feeds prontos.** O bundle STIX 2.1 e a watchlist do Sentinel entram direto na plataforma de inteligência; cada indicador traz fonte, confiança e data de revisão.
- **Mesmo formato para as regras da seção 13.** O conversor e o validador do repositório (`tools/convert.py`, `tools/validate.py`) servem de modelo para manter as regras de plano de controle de IA em Sigma com conversão para Splunk, Sentinel e Elastic. Não executei essas ferramentas.

#### Ordem de implantação

1. Varredura de indicadores nos últimos 90 dias, a partir de 1º de agosto de 2026 (hunts 01 e 21).
2. Identidade: itens 3 a 8 da tabela.
3. Aplicações expostas: itens 14, 15 e 20 a 23.
4. Nuvem: itens 9 a 13, primeiro para as identidades que apareceram nos passos anteriores.
5. Servidores: itens 1, 2 e 25 a 27, com a lista de processos pai já estendida para os serviços de IA.
6. Rede interna: itens 16, 17 e 29, e o conteúdo Zeek e Suricata nos sensores internos.
