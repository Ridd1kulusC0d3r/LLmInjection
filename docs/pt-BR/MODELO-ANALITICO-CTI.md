# Modelo analítico de CTI: Diamond, ACH, PIRs, caça, IOCs e IOAs

Gerado por `scripts/cti_model.py` em 2026-12-06 a partir de `data/diamond-model.json`, `data/ach.json`, `data/pirs.json`, `data/hunts.json`, `data/intel-hub.json` e `detections/iocs/`. Não edite à mão: edite os dados e rode `make cti`.

## Método

- **Diamond Model.** Quatro vértices por unidade de análise (ferramenta ou campanha) com evidências citadas e código Admiralty por evidência.
- **Admiralty (NATO AJP-2.1).** Letra = confiabilidade da fonte (campo `reliability`, A a F por papel da fonte, regras em `docs/TRADECRAFT.md`; o grau legado só quando falta). Número = credibilidade da informação: 1 confirmada por outra fonte independente, 2 observada diretamente pela fonte, 3 inferida pela fonte, 4 duvidosa, 6 não avaliável.
- **ICD 203.** Julgamentos usam só os sete termos de probabilidade (quase sem chance 01-05%, muito improvável 05-20%, improvável 20-45%, chance equilibrada 45-55%, provável 55-80%, muito provável 80-95%, quase certo 95-99%) e uma confiança separada (baixa, moderada, alta) que mede a qualidade da base, não a probabilidade.
- **ACH.** Matriz de Heuer; vence a hipótese com menor inconsistência ponderada pela confiabilidade da fonte. O validador falha se a conclusão escrita divergir da matriz.
- **Seleção do top 3.** Ferramentas por grau no grafo (TOOL-ARTEX, TOOL-CAIRN, TOOL-CYBERSTRIKEAI); campanhas por 3 × ferramentas do top 3 usadas + fontes + peso de evidência (confiança ICD 203 alta 2, moderada 1, baixa 0, +1 se observada em primeira mão) + 2 se há ator atribuído + grau no grafo (CAMPAIGN-CRAFTY-FALCON-BFSI-INDIA, CAMPAIGN-VAPOR-PANDA-ARTEX, CAMPAIGN-CINNABAR-STARLING-US-POLICY-2026). O validador falha se os diamantes deixarem de bater com a fórmula.

## Diamantes: ferramentas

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


## Diamantes: campanhas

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


## Attack path e perfis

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


## Hipóteses concorrentes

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


## PIRs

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


## Pacotes de caça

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


## IOAs e TTPs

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


## IOCs com ciclo de vida

254 indicadores, 254 desarmados (`[.]`) ou hashes, de 27 fontes públicas. Tipos: ipv4 175, domain 38, sha256 31, url 10. Ciclo de vida em 2026-12-06: ativo 193, persistente 31, envelhecendo 20, expirado 10.

Regra de validade (calculada por `scripts/ioc_lifecycle.py`): IP e URL valem 90 dias depois da última atividade, domínio 180 dias, hash não expira; IP de proxy vale no máximo 90 dias desde a primeira observação, e IP de proxy residencial ou rotativo, 30. Indicador expirado continua útil para caça retroativa e não deve ir para bloqueio. TLP:CLEAR para todos (fontes públicas). Código Admiralty: confiabilidade da fonte e credibilidade 2 (observado pelo fornecedor, não confirmado por terceiro).

| Indicador | Tipo | Contexto | Última atividade | Expira | Status | Fonte (Admiralty) |
| --- | --- | --- | --- | --- | --- | --- |
| `38.244.50[.]120` | ipv4 | ARTEX host and open directory (South Korea financial campaign) | 2026-08-18 | 2026-11-16 | expirado | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `144.172.64[.]60` | ipv4 | ConnectWise campaign: sign-ins and Graph API activity in customer environments (Storm-0940) | 2026-10-31 | 2027-01-29 | ativo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `144.172.64[.]99` | ipv4 | ConnectWise campaign: sign-ins and Graph API activity in customer environments (Storm-0940) | 2026-10-31 | 2027-01-29 | ativo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
| `144.172.64[.]128` | ipv4 | ConnectWise campaign: sign-ins and Graph API activity in customer environments (Storm-0940) | 2026-10-31 | 2027-01-29 | ativo | `SRC-FBI-FLASH-20261113-ARTEX` (B2) |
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
| `103.158.45[.]246` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.152.181[.]15` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `193.86.97[.]83` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `220.134.98[.]202` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `80.78.226[.]43` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `109.120.37[.]30` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.160.21[.]61` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `193.86.97[.]86` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `220.174.100[.]46` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `81.177.186[.]247` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `109.237.233[.]52` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.19.2[.]152` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `193.86.97[.]89` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `220.83.251[.]183` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `84.245.108[.]83` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `112.120.34[.]17` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.25.249[.]207` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `194.1.227[.]97` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `23.227.197[.]229` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `87.229.96[.]242` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `121.143.99[.]191` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.52.173[.]122` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `197.248.143[.]246` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `23.227.198[.]206` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `87.255.201[.]8` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `122.117.135[.]202` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.67.78[.]178` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `202.126.93[.]163` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `31.31.226[.]238` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `89.203.148[.]103` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `122.45.170[.]63` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.74.60[.]80` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `211.21.221[.]71` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `34.156.218[.]56` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `89.28.166[.]14` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `128.0.182[.]166` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.90.164[.]218` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `211.73.189[.]137` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `45.161.237[.]184` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `91.103.248[.]111` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `146.70.100[.]98` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.90.164[.]4` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `211.73.189[.]140` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `45.172.90[.]130` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `91.205.93[.]210` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `149.255.35[.]138` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `185.93.93[.]158` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `211.75.35[.]49` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `45.5.45[.]97` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `91.234.162[.]115` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `151.237.57[.]129` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `187.103.56[.]47` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `212.158.152[.]157` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `45.71.45[.]246` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `91.92.103[.]116` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `167.250.91[.]129` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `187.15.92[.]155` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `212.158.152[.]61` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `46.167.234[.]222` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `93.183.128[.]31` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `172.82.66[.]119` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `187.15.95[.]47` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `212.49.22[.]46` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `46.175.172[.]34` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `146.70.143[.]155` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `176.121.7[.]75` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `188.120.212[.]214` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `212.81.208[.]106` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `46.23.55[.]118` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `89.40.206[.]70` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `176.226.140[.]53` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `188.130.130[.]111` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `213.184.245[.]27` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `46.23.55[.]171` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `178.77.217[.]52` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `176.62.228[.]82` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `188.75.131[.]212` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `213.191.117[.]153` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `46.33.102[.]18` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `181.188.202[.]22` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `176.62.229[.]206` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `188.75.152[.]58` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `213.81.174[.]19` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `49.238.57[.]250` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `193.228.206[.]214` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `177.129.204[.]54` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `189.1.185[.]123` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `216.183.125[.]200` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `59.126.49[.]238` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `193.86.97[.]133` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `177.52.118[.]155` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `190.47.106[.]10` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `216.183.125[.]201` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `60.249.180[.]219` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `220.132.193[.]35` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `178.72.246[.]229` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `191.187.225[.]252` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `220.117.140[.]186` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `66.165.246[.]73` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `220.133.207[.]128` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `80.250.56[.]25` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
| `80.253.237[.]154` | ipv4 | FBI PSA I-120526-PSA: infrastructure of SI-enabled automated intrusions (ARTEX and other frameworks); listed without per-IP context; the PSA says password spraying ran through proxies, so an address may be a proxy exit | 2026-12-05 | 2026-12-30 | ativo | `SRC-FBI-PSA-20261205-SI` (B2) |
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
| `134.209.82[.]225` | ipv4 | Tampered Anthropic.claude-code 2.1.312/2.1.313 in Cursor's marketplace: reverse SSH tunnel (TCP 22) and beacon on 8099/beacon | 2026-11-01 | 2027-01-30 | ativo | `SRC-CURSOR-CLAUDE-CODE-EXT-NOTICE-2026-10` (B2) |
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
| `31.40.205[.]155` | ipv4 | Unit 42: primary source of self-registration, API data access, source-map harvesting and IdP probing; serves WWW-Authenticate Basic realm ARTEX and a Sub2API AI gateway on TCP 8080 | 2026-10-30 | 2027-01-28 | ativo | `SRC-UNIT42-ARTEX-API-IDP-2026-10` (B2) |
| `173.254.220[.]78` | ipv4 | Unit 42: same Sub2API gateway; consumer-site recon, config harvesting, account-recovery probing, hundreds of denied IAP requests (separate intrusion) | 2026-10-30 | 2027-01-28 | ativo | `SRC-UNIT42-ARTEX-API-IDP-2026-10` (B2) |
| `103.100.158[.]103` | ipv4 | Unit 42 MONITOR ONLY: shared user agents and OAuth client IDs with 31.40.205[.]155; scanning and OAuth probing; has hosted a lanmao666[.]com subdomain | 2026-10-30 | 2027-01-28 | ativo | `SRC-UNIT42-ARTEX-API-IDP-2026-10` (B2) |
| `152.233.51[.]12` | ipv4 | Unit 42 MONITOR ONLY: source of probing and of the unauthenticated API writes | 2026-10-30 | 2027-01-28 | ativo | `SRC-UNIT42-ARTEX-API-IDP-2026-10` (B2) |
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
| `154.64.252[.]77` | ipv4 | Datadog: Cognito SignUp spike 2026-10-26/27 followed by failed discovery sweep (NetLab Global hosting) | 2026-10-27 | 2027-01-25 | ativo | `SRC-DATADOG-ARTEX-AWS` (B2) |
| `zeofast[.]cn` | domain | SHARED/PROVIDER INFRASTRUCTURE, pivot only: Datadog: hosting provider domain associated with 103.54.154[.]40; provider, not operator | 2026-10-31 | 2027-04-29 | ativo | `SRC-DATADOG-ARTEX-AWS` (B2) |
