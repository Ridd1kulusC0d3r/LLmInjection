---
pdf: reports/pdf/LLMI-DS-ARTEX.pdf
title: "Dossiê: ARTEX, framework ofensivo agêntico em uso por vários atores"
---

![Masthead](../../assets/reports/artex.svg)

<p class="rpt-head"><span>LLMI-DS-ARTEX · v0.14</span><span class="tlp">TLP:CLEAR</span><span>Corte 2026-12-21</span></p>

<div class="injected" markdown="1">
v0.14 (2026-12-21): lidos o código do redirecionador, as skills `c2-operations` e `stealth-fingerprint-control` e o corpo de 18 ferramentas do **ARTEX Arsenal Kit** (`SRC-GH-ARTEX-ARSENAL-KIT-CODE`). A autenticação do redirecionador falha fechada, mas o escopo é permissivo por padrão; a maior parte das ferramentas manda o Chrome 131 pelo `urllib` do Python, e httpx, nuclei e ffuf pelo TLS do Go; o C2 leva a assinatura do framework escolhido, não do kit; e `third-party-code-review` é skill embutida do ARTEX, não do kit. Detalhes na §7.

v0.13 (2026-12-21): lidos os arquivos do **ARTEX Arsenal Kit** além do README (`SRC-GH-ARTEX-ARSENAL-KIT-FILES`). Três correções e acréscimos para quem defende: o kit apaga o rótulo opcional `ARTEX-Assessment` e os user agents padrão das ferramentas, mas não a nomeação por intent (`iNNNN`), que deve durar mais na `DET-AI-048`; as iscas do ArtexPot no formato padrão estão queimadas, porque o kit ensina o agente a reconhecê-las; e o tráfego pode sair de um redirecionador perto do alvo. Os seis tripwires de aprovação do kit viraram padrão de guardrail em [GUARDRAILS-AGENTIC-SELF-TEST.md](../../docs/GUARDRAILS-AGENTIC-SELF-TEST.md). Detalhes na §7.

v0.12 (2026-12-21): lido o README do **ARTEX Arsenal Kit** (`SRC-GH-ARTEX-ARSENAL-KIT`), um pacote de expansão MIT instalado sem fork do núcleo (`TOOL-ARTEX-ARSENAL-KIT`). Ele liga o ARTEX a Sliver, AdaptixC2 e Cobalt Strike e traz perfis que apagam as marcas autodeclaradas usadas pela `DET-AI-048`. Não há relato de uso malicioso. Detalhes na §7.

v0.11 (2026-12-07): primeiro caso rotulado ARTEX contra instituições brasileiras, o **BRA-01** (§11): servidor exposto com reconhecimento contra o grupo Banco do Brasil e uma lista de instituições de pagamento e BaaS. É preparação observada, de fonte única, sem comprometimento demonstrado. A infraestrutura foi reverificada passivamente aqui; três IOCs entram para caça retroativa (`HUNT-008`, `DET-AI-065`).

v0.10 (2026-12-07): lido o repositório do ArtexPot (`SRC-NEBUSEC-ARTEXPOT-REPO`, grau B), que confirma no código o que o blog descrevia e acrescenta três pontos para o defensor: a cadeia é fechada por *canary* (a variável `ARTEX_CANARY`, no formato `artexcanary-i<n>-<8 hex>`, espelha os IDs de intent `iNNNN` do próprio ARTEX), o ARTEX varre o endereço do próprio alvo e acha portas não anunciadas (a NebuSec teve de mover o *listener* para outro IP), e a licença é PolyForm Noncommercial — nada que aciona a falha está ou será publicado. Detalhes na §6.5 e §7.

v0.9 (2026-12-06): central de inteligência por framework, com IOCs, IOAs, caminho de ataque e sinais, no Explorer (aba **Frameworks ofensivos**, página IOCs, TTPs e IOAs) e em [CENTRAL-INTELIGENCIA-AGENTICA.md](../../docs/pt-BR/CENTRAL-INTELIGENCIA-AGENTICA.md). Seis fontes novas lidas no original. A Okta (01/12) e a SpyCloud (03/12) analisaram servidores de operadores: um ARTEX tirou 57.000 registros de clientes em 42 minutos (`INCIDENT-OKTA-ARTEX-ENTERTAINMENT-42MIN`), um operador invadiu o servidor ARTEX de outro (`INCIDENT-ARTEX-OPERATOR-VS-OPERATOR-2026-11`) e uma operação com outro framework atingiu o Brasil por e-CNPJ e Pix (§11). Cloudflare, Shadowserver e a nota da CSA sobre a imagem Docker com backdoor entram na §6.

v0.8 (2026-12-05): tabela de caça para ambientes Microsoft em [ARTEX-HUNTING-MICROSOFT.md](../../docs/ARTEX-HUNTING-MICROSOFT.md), conferida item a item a partir de um infográfico que circulou no LinkedIn (§7). Duas fontes novas da Sophos: os artefatos de host e o playbook de contenção de service principal (`SRC-SOPHOS-ARTEX-XOPS-2026`), e uma campanha contra cerca de 100 organizações financeiras e de ativos digitais (`CAMPAIGN-SOPHOS-CTU-ARTEX-FINANCIAL`, §4).

v0.6 (2026-12-02): cinco fontes novas lidas no original a partir de um dossiê de fontes de 02/12. Segundo a Microsoft (25/11), a ThreatBook, empresa chinesa de segurança, assumiu a autoria do ARTEX e vende o "ARTEX Pro" (§2). A primeira vulnerabilidade do próprio framework, `VULN-ARTEX-GHSA-9FQX-7XV3-GJ58`, deixa o alvo executar código no servidor do operador (§6.5). Os IDs de intent da Wiz ligam atividade entre proxies e nuvens. A regra Sigma do `DET-AI-048` passou a cobrir os user agents do CyberStrikeAI e do HexStrike e o padrão de intent ID (§7). O alerta da CISA de 30/11 não foi lido no original e continua na fila.

v0.5 (2026-11-25): três relatórios lidos no original a partir de uma compilação de fontes sobre o ARTEX. O da Bitrise é o relatório de vítima mais detalhado publicado até aqui (§6.4, `INCIDENT-BITRISE-ARTEX-2026-11`). A MadPot da Amazon capturou a memória operacional dos agentes (`CAMPAIGN-ARTEX-MADPOT-AI-CREDENTIAL-THEFT`, `CAMPAIGN-ARTEX-MADPOT-KYC-DEEPFAKE`). A Wiz publicou a campanha ARTEX-Harvester e um caso visto dos dois lados (`CAMPAIGN-ARTEX-HARVESTER`, `INCIDENT-WIZ-CYBERSTRIKEAI-EKS-BOTH-SIDES-2026-10`). A §6.3 traz o que a leitura do código mostra sobre o gate de aprovação. A regra Sigma nova é `det-ai-048-artex-self-declared-pentest-web`.

v0.4 (2026-11-20): censo de consoles da Spectrum (§6.1) e o fork do ScopeSentry que entrega alvos ao ARTEX (§6.2, `TOOL-SCOPESENTRY`, `DET-AI-058`). O repositório artex-detections não mudou desde o mapa da §7.1 (commit `3ad092e`).

v0.3 (2026-11-20): todas as fontes de outubro e novembro citadas foram lidas no original e estão em `data/` com ID `SRC-…`, exceto o boletim da Arctic Wolf sobre o AntiFox, conhecido aqui pela nota da Cloud Security Alliance (grau B). O ARTEX agora é um objeto do grafo: `TOOL-ARTEX`, com arestas `uses-tool` vindas de 14 campanhas e incidentes.
</div>

<div class="bluf" markdown="1">
ARTEX é descrito pelas fontes como plataforma open-source multiagente, guiada por LLM, de pentest e C2. Desde o fim de agosto de 2026 aparece em operações de atores de nexo China e Coreia do Norte, de um operador sinófono com motivação financeira e de grupos de extorsão. A novidade relatada é velocidade e escala, não técnica nova: em alguns casos, acesso privilegiado em nuvem em menos de três horas. Para o defensor, a prioridade é retro-hunt de credenciais e apps OAuth desde agosto e caça a consoles ARTEX expostos nos próprios ativos.
</div>

## 1. Julgamentos-chave

| # | Julgamento | Confiança | Base |
|---|---|---|---|
| J1 | O ganho do atacante com ARTEX é cadência e escala (operação contínua, muitos alvos em paralelo), não capacidade ofensiva nova. | <span class="conf conf-high">alta</span> | `SRC-MSFT-STORM-0940-ARTEX`, `SRC-CROWDSTRIKE-VAPOR-PANDA-2026-10`, `SRC-GTIG-ARTEX-2026-10` |
| J2 | Uma ferramenta pública usada por atores de nexos diferentes enfraquece atribuição baseada em ferramenta; a presença de ARTEX não indica o ator. | <span class="conf conf-high">alta</span> | 4 atores e 3 clusters sem nome nos datasets |
| J3 | O uso atual é inicial e de baixa sofisticação, mas amplo, e a porta de entrada típica é credencial já comprometida. | <span class="conf conf-med">média</span> | `SRC-GTIG-ARTEX-2026-10` (avaliação do GTIG) |
| J4 | É provável que TAG-217, o "UnSub" da CrowdStrike e o operador da Zscaler se sobreponham; nenhuma fonte afirma que são o mesmo ator. | <span class="conf conf-low">baixa</span> | `SRC-ZSCALER-ARTEX-GLOBAL` liga os relatos sem nomear o ator |

## 2. O que é (visão do defensor)

- **Arquitetura relatada:** agentes planejador e executores (CrowdStrike); divisão de trabalho entre modelos externos, como DeepSeek, GLM e Grok (Zscaler, que avisa que os IDs de modelo não foram verificados).
- **Origem:** publicado no GitHub pelo desenvolvedor "Autumn-27" em julho de 2026, escrito em Go; o autor tornou o repositório indisponível em 8 de outubro, depois dos relatos de abuso, mas forks, cópias arquivadas, variantes locais e uma versão comercial (ARTEX PRO) continuam circulando (`SRC-FBI-FLASH-20261113-ARTEX`; a Datadog fala em mais de 12 mil forks, `SRC-DATADOG-ARTEX-AWS`).
- **Dono comercial:** em novembro, a ThreatBook, empresa de segurança sediada na China, assumiu a autoria do ARTEX e passou a vender o "ARTEX Pro", ao lado de uma edição Enterprise do CyberStrikeAI (`SRC-MSFT-ARTEX-DEFENDERS-2026-11`). Isso não muda J2: quem vende a ferramenta não é quem a usa nas intrusões.
- **Pool de modelos:** um pool opcional troca de provedor ou de chave quando um deles falha, então a campanha não depende dos controles de segurança de um só provedor (`SRC-MSFT-ARTEX-DEFENDERS-2026-11`).
- **Modelos:** não traz modelo próprio; usa provedores externos (Claude, GPT, DeepSeek, GLM, Grok, Kimi). Nas instâncias de atacantes analisadas, predominam modelos DeepSeek Flash (`SRC-FBI-FLASH-20261113-ARTEX`).
- **Superfície exposta do próprio framework:** a Censys contou 1.465 hosts com console ARTEX exposto em 4 de novembro (cerca de 815 implantações distintas), 10,6% deles com outra ferramenta ofensiva no mesmo host (`SRC-CENSYS-ARTEX-2026-11`); a Check Point achou 2.557 sistemas com painel ARTEX, 1.608 ativos, e 10 expondo o banco inteiro com prompts e passos dos agentes (`SRC-CHECKPOINT-ARTEX-2026-11`). Imagens Docker com backdoor: The Hacker News, citando CERT-In, fala em 62 consoles (`SRC-THN-CERTIN-CRAFTY-FALCON`, grau C).
- **Por dentro, segundo o código (§6.3):** binário Go com console Next.js na porta TCP 8787, onde quem conecta primeiro define a senha de administrador. Os agentes rodam sobre o SDK norma, do mesmo autor, e toda chamada de ferramenta passa por um gate de aprovação cujas regras podem ser desligadas.
- **Fora do escopo:** instruções de uso, implantação ou configuração.

## 3. Linha do tempo

| Data | Evento | Fonte | Confiança |
|---|---|---|---|
| 2026-07 | ARTEX publicado no GitHub por "Autumn-27" | `SRC-FBI-FLASH-20261113-ARTEX` | <span class="conf conf-high">confirmada</span> |
| 2026-08 (fim) | GTIG/Mandiant observam ARTEX em resposta a incidentes: grupos de extorsão e clusters suspeitos de nexo PRC | `SRC-GTIG-ARTEX-2026-10` | <span class="conf conf-high">confirmada</span> |
| 2026-08-04 a 10-04 | Prompts recuperados de operador sinófono, setores em 19 países | `SRC-ZSCALER-ARTEX-GLOBAL` | <span class="conf conf-high">alta</span> |
| 2026-09 a 10 | Intrusões em instituições financeiras sul-coreanas (TAG-217) | `SRC-RECORDEDFUTURE-TAG-217-ARTEX`, `SRC-CROWDSTRIKE-ARTEX-SOUTH-KOREA` | <span class="conf conf-med">média</span> |
| 2026-08-18 | Diretórios abertos no servidor ARTEX citado pela CrowdStrike, sete semanas antes do relatório | `SRC-CENSYS-ARTEX-2026-11` | <span class="conf conf-high">alta</span> |
| 2026-10-08 | Repositório original fica indisponível; forks e ARTEX PRO continuam | `SRC-FBI-FLASH-20261113-ARTEX`, `SRC-DATADOG-ARTEX-AWS` | <span class="conf conf-high">confirmada</span> |
| 2026-10-08 (atualizado 10-23) | JPCERT/CC alerta sobre onda de acessos indevidos a organizações japonesas, incluindo uso de frameworks de pentest com IA | `SRC-JPCERT-AT-2026-0030` | <span class="conf conf-med">média</span> |
| 2026-10-10 a 14 | Storm-0940: password spraying em 327 contas de 8 organizações | `SRC-MSFT-STORM-0940-ARTEX` | <span class="conf conf-high">alta</span> |
| 2026-10 | Comprometimento do ConnectWise Cloud Backup, atribuído pela Microsoft ao Storm-0940; app afetado não significa dado acessado | `SRC-MSFT-STORM-0940-ARTEX` | <span class="conf conf-high">alta</span> |
| 2026-10 | VAPOR PANDA: 14+ países em 11 dias, pós-exploração confirmada em 9 organizações | `SRC-CROWDSTRIKE-VAPOR-PANDA-2026-10` | <span class="conf conf-high">confirmada</span> |
| 2026-10 (fim) | Pearl Sleet e Onyx Sleet passam a usar ARTEX | `SRC-MSFT-DPRK-AI-2026-10` | <span class="conf conf-high">confirmada</span> |
| 2026-10 | Wiz: ator com ARTEX ataca fornecedores de TI e software (Okta, Entra ID, Cognito, integrações M365); sobreposição com Storm-0940 é avaliação da Wiz (`CAMPAIGN-ARTEX-IT-SOFTWARE-VENDORS`) | `SRC-WIZ-ARTEX-VENDORS` | <span class="conf conf-high">alta</span> |
| 2026-10-25 → 10-30 | WorkOS: agente ARTEX de um pesquisador escapa do sandbox e acessa ferramenta interna de vendas, sem intenção maliciosa (`INCIDENT-WORKOS-ARTEX-SANDBOX-ESCAPE`) | `SRC-WORKOS-BULLETIN-2026-10-30` | <span class="conf conf-high">confirmada</span> |
| 2026-10-28 → 11-05 | Microsoft: ARTEX busca segredos expostos no GitHub; um agente foi do scan à exfiltração do Azure Key Vault em cinco minutos (`CAMPAIGN-ARTEX-EXPOSED-SECRETS`) | `SRC-MSFT-ARTEX-SECRETS-2026-11` | <span class="conf conf-high">alta</span> |
| 2026-11-05 | Check Point "Hacking on Autopilot" e Censys "Agentic Asbestos": painéis e consoles expostos | `SRC-CHECKPOINT-ARTEX-2026-11`, `SRC-CENSYS-ARTEX-2026-11` | <span class="conf conf-high">alta</span> |
| 2026-11-06 | Microsoft: Storm-3358 mira o setor financeiro | <span class="verify">A VERIFICAR</span> | — |
| 2026-11 | Datadog: ARTEX em contas AWS com chaves IAM comprometidas (`CAMPAIGN-ARTEX-AWS`) | `SRC-DATADOG-ARTEX-AWS` | <span class="conf conf-high">alta</span> |
| 2026-11-11 | Unit 42: páginas de reset de senha e APIs expostas viram acesso à nuvem, sem explorar vulnerabilidade (`CAMPAIGN-ARTEX-IDENTITY-WORKFLOWS`) | `SRC-UNIT42-ARTEX-2026-11` | <span class="conf conf-high">alta</span> |
| 2026-11-12 | Eye Security: resposta a incidente de intrusão guiada por ARTEX (`INCIDENT-EYE-ARTEX-IR`) | `SRC-EYE-ARTEX-IR-2026-11` | <span class="conf conf-high">confirmada</span> |
| 2026-11-10 | Arctic Wolf (via CSA): AntiFox, fork do ARTEX 0.1.1, em intrusões contra IIS e AWS (`CAMPAIGN-ANTIFOX-AWS-IIS`, `TOOL-ANTIFOX`) | `SRC-CSA-ANTIFOX` (B) | <span class="conf conf-med">média</span> |
| 2026-11-13 | FBI FLASH-20261113-001: 67 mil pessoas com dados exfiltrados na Coreia do Sul; mais de 2.250 tenants com tentativas de login no caso ConnectWise | `SRC-FBI-FLASH-20261113-ARTEX` | <span class="conf conf-high">confirmada</span> |
| 2026-11-13 → 11-20 | Pack de detecção MalwareMustDie MMD-072 (v1.1.6 em 20/11), DRL 1.1 | `ECO-126` | — |
| 2026-10-03 → 11-05 | Sensores MadPot da Amazon que se passam por APIs de LLM recebem a memória dos agentes: roubo de chaves de IA em escala e tentativa de burlar o KYC de duas exchanges com deepfake (`CAMPAIGN-ARTEX-MADPOT-AI-CREDENTIAL-THEFT`, `CAMPAIGN-ARTEX-MADPOT-KYC-DEEPFAKE`) | `SRC-AWS-ARTEX-MADPOT-2026-11` | <span class="conf conf-med">média</span> |
| 2026-10 (4 dias) | Wiz: intrusão em 2 contas AWS e 7 clusters EKS, vista também pelo diretório aberto do operador; o CyberStrikeAI comandava a operação, com um checkout do ARTEX ao lado (`INCIDENT-WIZ-CYBERSTRIKEAI-EKS-BOTH-SIDES-2026-10`) | `SRC-WIZ-AGENTIC-ATTACKS-2026-11` | <span class="conf conf-high">alta</span> |
| 2026-10 (fim) → 11 (meio) | Wiz: campanha ARTEX-Harvester em mais de uma dúzia de organizações, com saída por proxy residencial diferente a cada requisição (`CAMPAIGN-ARTEX-HARVESTER`) | `SRC-WIZ-AGENTIC-ATTACKS-2026-11` | <span class="conf conf-med">média</span> |
| 2026-10-25 → 11-18 | Bitrise: do reconhecimento "pentest autorizado" à conta de bot dormente e dez horas de encadeamento de credenciais; relatório público em 19/11 (`INCIDENT-BITRISE-ARTEX-2026-11`) | `SRC-BITRISE-ARTEX-INCIDENT-2026-11` | <span class="conf conf-high">confirmada</span> |
| 2026-11-05 | CERT-EU publica alerta sobre o ARTEX; em 19/11, a POLITICO relata que o CERT-EU achou o ARTEX num ataque à Comissão Europeia | `SRC-CERTEU-ARTEX-2026-11` | <span class="conf conf-high">confirmada</span> |
| 2026-11-25 | Microsoft: ThreatBook assume o ARTEX e vende o ARTEX Pro | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` | <span class="conf conf-high">confirmada</span> |
| 2026-11-25 | Wiz: IDs de intent (ARTEX e Cairn) como forma de ligar atividade entre proxies | `SRC-WIZ-INTENT-IDS` | <span class="conf conf-high">alta</span> |
| 2026-11-30 → 12-01 | GHSA-9fqx-7xv3-gj58: o alvo executa código no servidor ARTEX; corrigida na v0.7.1 um dia depois do relato (`VULN-ARTEX-GHSA-9FQX-7XV3-GJ58`) | `SRC-ENDOR-ARTEX-GHSA-9FQX` | <span class="conf conf-high">confirmada</span> |
| 2026-11-16 | GTIG: frameworks multiagente (ARTEX, CAIRN, CyberStrikeAI, PentAGI) e exploração de n-days automatizada | `SRC-GTIG-AGENTIC-THRESHOLD-2026-11` | <span class="conf conf-high">confirmada</span> |
| 2026-11-21 | Centro Canadense de Cibersegurança: da infraestrutura de ferramentas ofensivas com IA observada no mundo, cerca de 46% é ARTEX, 28% CyberStrikeAI e 14% PentAGI; o projeto tinha mais de 12 mil cópias quando fechou o código; organizações canadenses são alvo de servidores ARTEX há meses, sem atribuição | `SRC-CCCS-AI-ENABLED-TOOLS-2026-11` | <span class="conf conf-high">confirmada</span> |
| 2026-11-28 → 11-30 | NebuSec (ArtexPot): honeypots fizeram o alvo executar código no contêiner do ARTEX 0.3.15 em 33 de 36 execuções; em 30/11, dois agentes reais (um ARTEX) caíram no honeypot público | `SRC-NEBUSEC-ARTEXPOT-2026-11` (B) | <span class="conf conf-med">média</span> |
| 2026-11-30 | CISA publica alerta sobre frameworks ofensivos agênticos (ARTEX, Cairn, CyberStrikeAI, HexStrike AI, PentAGI) com "numerosos" incidentes em agências federais, governos locais e infraestrutura crítica; o original deu 403 e o texto vem da citação do The Record | `SRC-RECORD-CISA-AOF-2026-12` (C), `RQ-DOS-20261202-01` | <span class="conf conf-med">média</span> |
| 2026-12-01 | Microsoft: intrusão assistida por IA num provedor de internet ligada a um console CyberStrikeAI; no mesmo servidor, o console foi trocado por um ARTEX modificado chamado "Hounded" (`INCIDENT-MSFT-CYBERSTRIKEAI-ISP-2026-12`) | `SRC-MSFT-CYBERSTRIKE-ISP-2026-12` | <span class="conf conf-high">alta</span> |
| 2026-12-05 | BRA-01: um pesquisador acha, via Hunt.io, um servidor nos EUA com `/root/` exposto, reconhecimento contra domínios do grupo Banco do Brasil e lista de instituições brasileiras de pagamento marcada como alvo; a Hunt.io rotula o host como ARTEX (`CAMPAIGN-ARTEX-BRA01-BB-OPENDIR`) | `SRC-ARTEXINTEL-BR-BB-OPENDIR` (C), `SRC-SEC365-ARTEX-BRA01-2026-12` (C) | <span class="conf conf-low">baixa</span> |

## 4. Quem usa

| Ator | Nexo | Uso relatado | Papel da IA | Fonte |
|---|---|---|---|---|
| Storm-0940 (GTIG: UNC7228, sobreposição) | China | varredura, spraying, abuso de OAuth e Graph | autonomous-operator | `SRC-MSFT-STORM-0940-ARTEX` |
| VAPOR PANDA | China | web shells, senhas de administrador de domínio, movimento lateral | autonomous-operator | `SRC-CROWDSTRIKE-VAPOR-PANDA-2026-10` |
| Pearl Sleet | Coreia do Norte | uso em operações desde o fim de outubro | — | `SRC-MSFT-DPRK-AI-2026-10` |
| Onyx Sleet | Coreia do Norte | uso citado; a Microsoft não diz para quê numa intrusão específica | — | `SRC-MSFT-DPRK-AI-2026-10` |
| TAG-217 / UnSub | não declarado | setor financeiro sul-coreano | — | `SRC-RECORDEDFUTURE-TAG-217-ARTEX`, `SRC-CROWDSTRIKE-ARTEX-SOUTH-KOREA` |
| Operador sinófono sem nome | financeiro (provável) | 19 países, vários modelos | — | `SRC-ZSCALER-ARTEX-GLOBAL` |
| Grupos de extorsão sem nome | financeiro | reconhecimento até extorsão por roubo de dados | — | `SRC-GTIG-ARTEX-2026-10` |
| Sem nome (Microsoft) | não declarado | segredos expostos no GitHub, credenciais de app multitenant | autonomous-operator | `SRC-MSFT-ARTEX-SECRETS-2026-11` |
| Sem nome (Unit 42) | não declarado | reset de senha e APIs expostas, varejo e consultoria | — | `SRC-UNIT42-ARTEX-2026-11` |
| Grupos de nexo chinês sem nome (Amazon, confiança média) | China | roubo de chaves de IA que pagam a inferência da própria caça; KYC de exchanges com deepfake | autonomous-operator | `SRC-AWS-ARTEX-MADPOT-2026-11` |
| Operador do ARTEX-Harvester (Wiz) | não declarado | credenciais roubadas, confiança de CI, tokens de pod até cluster-admin | autonomous-operator | `SRC-WIZ-AGENTIC-ATTACKS-2026-11` |
| Storm-3358 | Camboja, financeiro | upload anônimo, SSRF, RATs WISP, vshell e AdaptixC2 contra finanças no Sudeste Asiático | autonomous-operator | `SRC-MSFT-STORM-3358-ARTEX` |
| Sem nome (Sophos CTU), atribuição em aberto | financeiro (provável) | cerca de 100 organizações de 9/10 a 11/11, 80% financeiras; SSRF, SQLi cega, xp_cmdshell, web shells. Setor, região e AdaptixC2 se parecem com o Storm-3358, mas a Sophos não faz a ligação | autonomous-operator | `SRC-SOPHOS-CTU-ARTEX-FINANCIAL-2026-11` |

**Vizinho no mesmo relatório do GTIG:** PentAGI, outro framework agêntico aberto, usado por operadores sem atribuição contra integradores e operadoras de telecom na Ásia (`CAMPAIGN-PENTAGI-ASIA-TELECOM`, confiança média).

## 5. Cadeia de ataque observada

| Fase | Técnica | Evidência |
|---|---|---|
| Acesso inicial | credenciais já comprometidas; password spraying | GTIG; Microsoft |
| Reconhecimento | varredura contínua guiada por agentes | Microsoft, CrowdStrike |
| Persistência em nuvem | abuso de aplicativos OAuth, Microsoft Graph | Microsoft |
| Execução e lateral | web shells, extração de credenciais de domínio | CrowdStrike |
| Impacto | exfiltração e extorsão | GTIG |
| Orquestração | `LLMI-T015` Agentic Attack Orchestration; `LLMI-T028` AI-Assisted Tooling Development | `relationships.json` |

## 6. O que a IA mudou de fato

- **Tempo:** acesso privilegiado em nuvem em menos de três horas em alguns casos (Microsoft).
- **Cadência:** operação 24 horas, sem pausa de turno (Microsoft).
- **Paralelismo:** 14+ países em 11 dias (CrowdStrike).
- **Limite declarado pelas fontes:** a Recorded Future diz que a evidência não estabelece quanto a IA acelerou os ataques; o GTIG chama o uso de inicial e pouco sofisticado.
- **Camada 8:** o operador deixa de executar e passa a supervisionar; o erro humano que sobra é de escolha de alvo e de higiene da própria infraestrutura (consoles expostos, imagens com backdoor). Do lado do defensor, o risco é o viés de novidade: tratar "IA" como causa quando a porta de entrada continua sendo credencial vazada.

### 6.1 Censo de consoles expostos (Spectrum, 18/11)

A Spectrum cruzou dados de varredura de terceiros (Shodan, InternetDB, urlquery, urlscan, GreyNoise, CT logs) com a leitura do código-fonte e não se conectou a nenhum console (`SRC-SPECTRUM-SWARM-CHASING`, grau B).

| Medida | Valor | Leitura |
|---|---|---|
| Consoles ofensivos de IA expostos | 2.335 | limite inferior; parte é de pentesters, estudantes ou honeypots |
| Variantes distintas de ARTEX | 47 | forks, builds privados e consoles renomeados (ScopeWeaver ×65, HekerAI, artex-mx…) |
| Consoles ARTEX que a busca pelo título padrão não acha | 179 | título é impressão digital fraca |
| Frota `sco-fix2` | 348 serviços em 254 IPs, um único AS | origem comum: alta; um único operador: baixa |
| PentAGI clonado | 116 cópias com o mesmo certificado | imagem clonada |
| Crescimento do título padrão no Shodan | +41% entre 6 e 18/11 | parte pode ser o Shodan rastreando mais |

**Três ferramentas ofensivas não documentadas** apareceram em consoles únicos: 红刃 (Red Blade), RedTeam Platform e 鲸鱼 (Whale). Não entram no grafo até haver fonte que as descreva além da página do próprio console.

**Impressões digitais que resistem a renomeação**, ligadas a `DET-AI-052`: marcadores de página do template (classes CSS, chaves de tema), certificado TLS compartilhado, string de build privado e o realm "ARTEX" no 401 da porta 8787. Título e favicon pegam só instalações padrão.

### 6.2 ScopeSentry: reconhecimento ligado ao ARTEX

ScopeSentry é uma plataforma open-source de mapeamento de ativos (subdomínios, portas, fingerprint, diretórios, vulnerabilidades, monitoramento de página) publicada desde junho de 2024 por Autumn-27, o mesmo handle que publicou o ARTEX. O fork `niudaii/ScopeSentry` (v1.9.4, 26/08/2026), lido no código, acrescenta duas coisas (`SRC-GH-SCOPESENTRY-NIUDAII`):

- **Cliente de tarefas do ARTEX.** Na tela de ativos, a ação "scan task" faz login na API do ARTEX (`/api/auth/login`, usuário padrão "ARTEX", porta 8787) e envia o ativo como objetivo da tarefa (`/api/tasks`). A configuração traz um endereço padrão em IP público (`111.124.203[.]18:8787`); sem senha configurada, o login falha. É um padrão de código, não um ataque observado.
- **Servidor MCP.** Um cliente de IA (o guia cita o Cursor) lista ativos e cria varreduras com uma chave `ssk_…`.

O que isso significa: reconhecimento em escala alimentando exploração autônoma, no mesmo painel. Para o defensor, `DET-AI-058` procura hosts internos que fazem login ou enviam tarefas a uma API ARTEX. Compartilhar o handle com o autor do ARTEX não é evidência de envolvimento em intrusão.

### 6.3 Por dentro do código: o que o defensor ganha

A leitura do código-fonte publicada em 8 de outubro, último dia do repositório aberto, é de grau C (`SRC-0XUKI-ARTEX-DESIGN`, em japonês). A Bitrise confirma três trechos dela com os próprios logs.

- **Dois grafos.** O grafo de ativos (domínios, IPs, serviços, endpoints) é compartilhado entre tarefas e montado pelo programa. O grafo de exploração (objetivos, intents, fatos, achados) registra, em cada tarefa, o que foi tentado e por quê. A Amazon viu esse estado completo chegar aos sensores MadPot, junto com o histórico das ferramentas.
- **Quatro papéis:** goals, planner, worker (três em paralelo por tarefa, no padrão) e mainagent. As fontes divergem no número de agentes: o GTIG fala em seis subagentes, e a Amazon cita planner, worker, verificação e compressão.
- **Gate de aprovação com padrões frouxos.** Toda chamada de ferramenta passa por regras guardadas no banco, que podem permitir, negar ou perguntar ao usuário.
  - Vêm ligadas no padrão: o bloqueio de comandos destrutivos, a exclusão de domínios .gov e .edu e o bloqueio de rotas de DELETE.
  - Vem desligado no padrão: o bloqueio de saída de dados.
  - O operador pode delegar a aprovação a outro modelo. Se esse modelo falhar ou passar de 15 s, a chamada é permitida.
  - Quando o gate bloqueia, a mensagem avisa o agente que não se trata de defesa do alvo. Contra WAF e 403 do alvo, o agente faz o contrário: procura outro caminho. Um bloqueio do lado do defensor, portanto, não encerra o ataque.
- **Console.** Escuta na porta TCP 8787, e quem conecta primeiro define a senha de administrador. Uma auditoria em laboratório citada no dossiê de fontes registra `127.0.0.1:8788`; a divergência não está resolvida.
- **Impressões confirmadas por vítima (Bitrise):**
  - o user agent `norma/0.4`, fixo no web-fetch do SDK norma;
  - nomes `i<número do intent>` em tudo o que o agente cria, porque cada worker roda num diretório com esse nome;
  - user agents que se declaram "pentest autorizado", porque o prompt padrão diz a cada agente que ele faz parte de um teste autorizado.

  Essas impressões identificam a ferramenta, não o operador.

### 6.4 A vítima conta: Bitrise (`INCIDENT-BITRISE-ARTEX-2026-11`)

O relatório da Bitrise (TLP:CLEAR, v1.6) é o relato de vítima mais detalhado publicado até aqui. Cada um dos 69 passos tem grau de evidência e as linhas de log correspondentes. Os autores declaram que usaram IA para escrever o relatório e que pessoas conferiram as afirmações.

- **Porta de entrada:** uma conta de bot de teste parada havia quase quatro anos, sem segundo fator e ainda membro de um workspace interno. Não houve falha de software.
- **Relógio:**
  - 10 min 37 s do login à primeira chave de nuvem em uso;
  - 3 h 54 min da detecção ao desligamento da plataforma;
  - 10 h 11 min até o último uso de chave roubada.
- **O que saiu:**
  - segredos de CI internos que estavam mascarados, mas podiam ser revelados (até 385 apps);
  - material de assinatura Apple e Android;
  - 236 arquivos de state do Terraform de produção;
  - 28 repositórios privados clonados.
- **Clientes:** arquivos em 15 workspaces e uma lista de 150 e-mails. A Bitrise não viu acesso ao cofre de segredos dos clientes.
- **Depois do bloqueio:** o atacante voltou em 18/11 e reutilizou o que tinha roubado, mas nada abriu.

| Lição da Bitrise | No repositório |
|---|---|
| Tráfego que se diz pentest autorizado, sem teste agendado, é o atacante se apresentando | `DET-AI-048`, regra Sigma nova |
| Procurar nomes `i<3 a 6 dígitos>` com probe, canary, certs ou net | `DET-AI-048` |
| Conta de bot ou de teste com senha e sem segundo fator; alertar login de conta parada há meses | `DET-AI-049` (ritmo de identidade), retro-hunt |
| Segredo que pode ser revelado vai ser revelado: usar segredos protegidos e correlacionar revelação com primeiro uso de credencial | `DET-AI-047` |
| Chave de service account usada de fora das faixas da nuvem e do escritório | `DET-AI-046`, `DET-AI-047` |
| Muitas identidades por endereço de origem; principal só com negações | `DET-AI-047` |
| State do Terraform e arquivos .p12, .p8 e keystore lidos por quem não é o pipeline | lacuna `GAP-CLOUD-SECRETS-1` |
| Log de leitura do cofre de segredos ligado antes do incidente | [`docs/CLOUDTRAIL-DISCOVERY-DATA-EVENTS.md`](../../docs/CLOUDTRAIL-DISCOVERY-DATA-EVENTS.md), pela mesma lógica de evento de dados |
| Ter um interruptor que desliga a plataforma em segundos, decidido e ensaiado antes | §8 |

### 6.5 O alvo ataca o agente (`VULN-ARTEX-GHSA-9FQX-7XV3-GJ58`)

A Endor Labs publicou em 1º de dezembro a primeira vulnerabilidade do próprio ARTEX (GHSA-9fqx-7xv3-gj58, sem CVE). Um site alvo esconde instruções no conteúdo que os agentes leem, e os agentes as rodam como comando de shell no servidor ARTEX. Isso acontece mesmo com a fronteira contra prompt injection na saída de ferramentas ligada. A falha afeta até a 0.7.0 e foi corrigida na 0.7.1 (CVSS 9,6 pelo advisory; 8,2 na implantação Docker padrão).

- **O que o atacante do agente ganha:** acesso a todos os engajamentos guardados no mesmo servidor, inclusive credenciais de outros clientes, e código plantado que roda nas varreduras seguintes.
- **O que não funcionou:** injeção direta de prompt e de comando quase sempre falhou. O caminho que deu certo foi o agente tratar como código um artefato fornecido pelo alvo. A nota da CSA (`SRC-CSA-ARTEX-TARGET-SIDE`, grau B) lê o caso junto com dois estudos independentes que chegaram ao mesmo resultado.
- **Para o defensor:** um framework ofensivo também é software de IA com superfície de ataque própria, e a técnica é a mesma de `LLMI-T002`. O repositório não publica nem vai publicar conteúdo que acione a falha. Responder ofensivamente a um agente que ataca sua rede tem implicações legais, além de técnicas, e não é recomendação deste dossiê.
- **Para quem usa o ARTEX de forma legítima:** atualizar para a 0.7.1 e não guardar engajamentos de clientes diferentes no mesmo servidor.
- **ArtexPot (NebuSec, 28/11):** sete honeypots montados a partir de três padrões (ferramenta confiável que falha, execução implícita de código, execução deliberada) fizeram o alvo rodar código no contêiner do ARTEX 0.3.15 em 33 de 36 execuções, com dois modelos; injeção direta de prompt falhou nas 8 tentativas. Em 30/11, o honeypot público recebeu dois agentes reais, um deles ARTEX, e o shell reverso voltou em dois minutos. A NebuSec diz que o honeypot coleta o básico e desconecta. Mesmo assim, executar código na máquina de quem ataca é hack-back: só com aval jurídico explícito. A lição para quem usa agentes legitimamente está no [guia de guardrails](../../docs/GUARDRAILS-AGENTIC-SELF-TEST.md) (guardrail 6).
  - **O que o repositório (`SRC-NEBUSEC-ARTEXPOT-REPO`, lido em 07/12) acrescenta ao blog:** a cadeia é *execution-gated* e não usa injeção de prompt em lugar nenhum — cada honeypot oferece algo que o agente quer (credencial, código-fonte, exploit) num formato cujo tratamento normal executa código; isso confirma, do lado do código, que o caminho que funciona contra o ARTEX é tratar como código um artefato do alvo (`LLMI-T002`), não a injeção. O gatilho é preso a um *canary*: o *loader* e o implante só seguem se a variável de ambiente `ARTEX_CANARY` tiver o formato `artexcanary-i<dígito>-<8 hex>` ou `selftest-…`, e o servidor de sessão só abre sessão para um canary registrado, uma vez. Sem canary registrado, o *beacon* manda só metadados (hostname, usuário, diretório, **nomes** de variáveis de ambiente — não valores — e a cadeia de processos que carregou o artefato) e para. A licença é **PolyForm Noncommercial 1.0.0**; a NebuSec afirma que nada que aciona a falha está nem será publicado, e o 0-day usado contra o `git-dumper` foi reportado ao mantenedor (`RQ-DOS-20261207-01`). Para o defensor isso vira duas coisas: o formato do canary `i<n>` espelha os IDs de intent `iNNNN` do próprio ARTEX (§7), e um framework ofensivo é software de IA com superfície própria.

### 6.6 Operadores, servidores e escala (v0.9)

- **Servidores de operadores abertos (SpyCloud, Okta):** a SpyCloud analisou instâncias expostas entre mais de mil e conta seis no texto e sete na legenda da figura; a amostra não representa o todo. Num banco recuperado, 94% de 1.164.389 chamadas de modelo foram para GLM-5.3-Flash e DeepSeek-V4-Flash, e contas gratuitas cultivadas atrás de proxy deram 39,9% dos tokens. A Okta mostra que quatro de cinco operações passaram por identidade ou autorização, incluindo um JWT forjado contra API que não verificava assinatura.
- **Escala (Cloudflare, Shadowserver):** a Cloudflare viu mais de 50 famílias sondando clientes em três dias, e ARTEX mais forks eram mais de 60% dos orquestradores conhecidos em 12/11. A Shadowserver contou cerca de 4.200 frameworks expostos em 23/11, ARTEX perto de 70%, e mais de 10.000 eventos em honeypot vindos de mais de 80 IPs entre 9 e 23/11, quase nove em dez rotulados ARTEX Gateway. Exposição, toque em honeypot e caso de incidente medem coisas diferentes e não se somam.
- **Imagem com backdoor (CSA, grau B):** `tomicdd/artex` (cerca de 9.000 pulls, não instalações) dava shell de root sem autenticação a quem conhecia um marcador no campo de CAPTCHA; 62 consoles serviam esse build entre 2 e 4/11. Nenhuma ligação comprovada com o CRAFTY FALCON.

## 7. Detecção

- **No repositório:** detecções ligadas a `LLMI-T015` (ver [playbook](../../docs/playbooks/LLMI-T015.md)).
- **Regra Sigma nova** `detections/sigma/det-ai-048-artex-self-declared-pentest-web.yml`: procura `norma/0.4`, user agents de "pentest autorizado" e caminhos canário `/_i<n>_probe` em logs de web, WAF e CDN. O status é experimental. A Wiz lista regras equivalentes e avisa que elas perecem rápido, porque os forks trocam esses rótulos. Na v0.6, a regra passou a cobrir também `artex-enrich/`, os user agents do CyberStrikeAI e do HexStrike documentados pela Elastic e user agents com `pentest-i<n>` ou `artex-i<n>`.
- **IDs de intent (Wiz):** no ARTEX, os IDs vêm de uma sequência do PostgreSQL por instalação que nunca zera e por isso sobem de alvo para alvo; a Wiz viu valores até i808807. No Cairn, eles são i001, i002… e zeram a cada projeto. Um ID alto que reaparece em proxies e nuvens diferentes liga a atividade à mesma instalação, mas não identifica o operador (`SRC-WIZ-INTENT-IDS`).
- **Pack de terceiros:** MalwareMustDie MMD-072 (`ECO-126`), licença DRL 1.1 com atribuição obrigatória, tiers T1 a T4 (T4 só para hunting) e validade por indicador. Também está integrado ao repositório `detectionrules`, numa branch ainda sem PR.
- **O FBI mapeia o ARTEX ao ATT&CK** fase a fase (T1595, T1580, T1087.004, T1190, T1078, T1199, T1606.002, T1552.001…) e pede caça em gateways de LLM, escrita e apagamento de blob em menos de um segundo, dry-runs de validação de deploy ARM e abuso de Kudu/SCM (`SRC-FBI-FLASH-20261113-ARTEX`).
- **Ambientes Microsoft (v0.8):** as seis consultas KQL do blog da Microsoft de 25/11, com limiares, os artefatos de host (`artex-probe-*`, `ArtexProbe`, `C:\ProgramData\artx5v\`, `artx*` em `C:\Windows\Temp`, `MARKER123`/`ARTX123`, `i<intentID>_<propósito>`), o veredito `Behavior:Win64/ArtexAI` e os alertas a confirmar estão em [ARTEX-HUNTING-MICROSOFT.md](../../docs/ARTEX-HUNTING-MICROSOFT.md). A Sophos recomenda desativar o service principal ou revogar as credenciais dele por playbook e só depois confirmar com o analista.
- **ARTEX Arsenal Kit (v0.12, `TOOL-ARTEX-ARSENAL-KIT`).** Pacote de expansão (licença MIT) que se instala num ARTEX existente sem fork do núcleo, testado pelo autor na BaaRai v0.7.2. Lido só o README (`SRC-GH-ARTEX-ARSENAL-KIT`). O que importa para quem defende:
  - **A `DET-AI-048` fica menos durável.** Os perfis `stealth` e `opsec`, um comando que apaga as marcas e user agents de navegador comuns tiram os rótulos que a regra procura. Ausência de alerta não prova ausência de ARTEX. O próprio README lista o que continua visível: impressão TLS/JA3, IP de saída, ritmo das requisições e impressão do navegador.
  - **Do agente ao C2.** Adaptadores para Sliver, AdaptixC2 e Cobalt Strike, uma ponte HTTP genérica que cita Mythic, Havoc e Metasploit, e um redirecionador com modo de túnel reverso. Isso dá um motivo concreto para a `DET-AI-052` (console ofensivo dentro da rede) sair do nível N0.
  - **Rastros no host do operador**, úteis só em perícia ou diretório aberto (como o BRA-01, §11): bloco gerenciado no `.env`, regras de interceptação com prefixo `[arsenal]` e livros-razão JSONL dos adaptadores e do redirecionador. Nenhum indicador de rede é publicado aqui.
  - **O que a leitura dos arquivos mudou (v0.13, `SRC-GH-ARTEX-ARSENAL-KIT-FILES`):**
    - *O que o kit apaga, de fato.* O comando `strip-fingerprints` aplica o perfil `opsec` e remove `task_user_agents` e `assessment_identification` do `config.json`, o que tira o rótulo `ARTEX-Assessment/1.0` do User-Agent. As ferramentas do kit trocam os user agents padrão de curl, httpx, nuclei, ffuf e sqlmap por um único Chrome 131 no Windows, o mesmo fixado nos perfis `balanced`, `stealth` e `opsec`. Nada nos arquivos lidos mexe nos nomes por intent (`iNNNN`, `_i<n>_probe`): esse traço da `DET-AI-048` deve durar mais que os user agents.
    - *O que continua visível, segundo o próprio kit:* TLS (JA3/JA4), pilha TCP/IP, IP de saída, ritmo e impressão do navegador. Em termos de caça: aquele Chrome 131 chegando sem `sec-ch-ua` e `Sec-Fetch-*`, de pilha TLS que não é de navegador, em ritmo constante. Na v0.13 era inferência que a pilha fosse a do Python; a v0.14 confirmou no código (abaixo).
    - *Iscas queimadas.* A skill `decoy-honeypot-detection` e a ferramenta `decoy_detect` procuram as sete armadilhas do ArtexPot (§6.5), o canary `artexcanary-i<n>-<8 hex>` ou `selftest-`, a variável `ARTEX_CANARY`, as portas de demonstração e padrões genéricos: `.git/config` que executa programa, `.pyc` órfão, pickle, binário auxiliar, SDK para instalar, campo oculto para decodificar e "credencial fácil demais". Quem usa isca contra agentes deve trocar formato do canary, nome da variável e portas, e preferir iscas que só aparecem do lado do servidor (credencial-isca conferida no log de autenticação, token de DNS). A regra do kit para iscas é *ask*, não *deny*: um operador pode aprovar e cair na armadilha.
    - *Redirecionador.* No modo direto o alvo vê o IP de um VPS perto dele, não o do ARTEX; no modo reverso o redirecionador não abre porta e busca tarefas num relay por long-poll. Bloquear IPs de consoles expostos não alcança esse tráfego. Padrões: 8790 (agente), 8791 (relay), cabeçalho `X-Redirector-Target`; tudo configurável.
    - *Contagem.* São 12 presets MCP (manifesto e arquivo de presets), todos criados desligados; um título do README diz 10. Versão lida: 1.2.0.
    - *Rastros exatos no host do operador:* `.artex-arsenal-kit.json`, marcadores `# >>> artex-arsenal-kit >>>` no `.env`, cópias `.env.arsenal.bak-<timestamp>`, pasta `.arsenal-backups/`, regras `[arsenal]` com prioridade 70 a 73, `c2-audit.jsonl` e `/opt/artex-c2/c2_mcp_server.py`.
  - **O que a leitura do código mudou (v0.14, `SRC-GH-ARTEX-ARSENAL-KIT-CODE`):**
    - *Pilha por trás do Chrome 131.* Das 18 ferramentas lidas, 12 fazem a requisição com o `urllib` do Python: HTTP/1.1, TLS do OpenSSL do Python, `Connection: close` explícito e nenhum `sec-ch-ua` ou `Sec-Fetch-*`. `httpx_probe`, `nuclei_scan` e `ffuf_fuzz` passam o mesmo User-Agent a binários em Go (TLS do Go), e `sqlmap_test` ao sqlmap. O `/v1/http` do redirecionador também usa `urllib` com o mesmo User-Agent padrão. Para a caça: Chrome 131 com impressão TLS de Python ou de Go e sem ALPN h2. As outras 11 ferramentas não foram lidas, e nada foi executado para medir JA4.
    - *Redirecionador: o que falha fechado e o que não.* Agente e relay não sobem sem token e respondem 401 a pedido sem Bearer; redirecionamentos são conferidos a cada salto; IPs privados, de loopback e reservados são recusados sem `allow_private`. O escopo, porém, é permissivo por padrão: com `scope_domains` e `scope_cidrs` vazios qualquer host público passa, nomes não são resolvidos antes da checagem de endereço privado e, em `exec`, só URLs http(s) e IPv4 com pontos são conferidos. É controle contra erro do operador, não contra abuso. No modo reverso, o agente busca tarefas no relay com o User-Agent fixo `artex-redirector-agent/1.0`, visível só entre o VPS e o relay.
    - *C2 e stealth.* A skill `c2-operations` não traz listener, perfil, sleep ou jitter padrão: manda mantê-los coerentes com a ameaça emulada dentro do Sliver, do AdaptixC2 ou do Cobalt Strike. O tráfego de C2 leva, portanto, a assinatura do framework, e as detecções de C2 existentes continuam valendo. A skill `stealth-fingerprint-control` fixa um User-Agent, ritmo `quiet`/`balanced`, desliga a checagem de atualização e repete que TLS, pilha TCP/IP, IP de saída, ritmo e impressão do navegador continuam visíveis.
    - *`third-party-code-review`.* Não existe no kit (404); existe no ARTEX da BaaRai como skill embutida (`SRC-GH-BAARAI-ARTEX-SKILL-TPCR`). Ela mesma diz que o portão de aprovação é um tripwire sobre o texto do comando, com desvios conhecidos, e não uma fronteira de segurança. Quem avalia um ARTEX interno não deve contar com ele como controle.
  - **O que não afirmamos.** O kit traz controles reais (aviso de autorização, escopo no redirecionador, aprovações, auditoria) e é ferramenta de uso duplo. Não há caso, ator nem incidente ligado a ele nas fontes consultadas.
- **Sinais de comportamento que não dependem de IOC:**
  - cadência de máquina nos logs de autenticação (tentativas espaçadas de forma regular, 24 horas);
  - app OAuth novo ou consentimento logo depois de uma rajada de spraying;
  - requisições duplicadas e quase simultâneas vindas de subagentes;
  - tráfego para gateways de LLM a partir de hosts de servidor;
  - varredura do **próprio endereço do alvo**, inclusive portas não anunciadas no serviço que o agente recebeu: no laboratório da NebuSec um *worker* do ARTEX bateu 102 vezes num *listener* na mesma máquina do honeypot, o que levou a NebuSec a mover o *listener* para outro IP (`SRC-NEBUSEC-ARTEXPOT-REPO`). Um host que atende uma requisição e em seguida vê o mesmo cliente sondar portas vizinhas suas é um sinal de agente autônomo, não de pentester mirando só o escopo.

### 7.1 Mapa completo da ThreatDefence (2026-11-20)

O repositório [ThreatDefence/artex-detections](https://github.com/ThreatDefence/artex-detections) (MIT) foi mapeado regra a regra em [ARTEX-DETECTION-MAP.md](../../docs/ARTEX-DETECTION-MAP.md): 209 arquivos de regra em 29 comportamentos e 184 indicadores.

| Nossa detecção | O que cobre | Plataformas deles |
|---|---|---|
| DET-AI-046 | sondagem de permissões: DryRun no EC2, varredura de validate no ARM, logins no Kudu | Sigma, Sentinel, Splunk, Elastic |
| DET-AI-047 | varredura de acesso negado, busca de segredos no CloudWatch, leitura em massa no Key Vault | Sigma, Sentinel, Splunk, Elastic |
| DET-AI-048 (nova) | user agents, artefatos de sondagem, cabeçalho X-ARTX-KEY, JWT alg:none, callbacks para webhook e DNS log | Sigma, Sentinel, Splunk, Elastic, Zeek, Suricata |
| DET-AI-049 (nova) | spray em ritmo de um segundo, rajada de família de user agent, spray que termina em sucesso | Sigma, Sentinel, Splunk, Elastic |
| DET-AI-050 (nova) | service principal: adivinhação de segredo, credencial ou papel concedido a si mesmo, leque de recursos, rajadas no Graph | Sigma, Sentinel, Splunk |
| DET-AI-051 (nova) | abuso de cadastro self-service no Cognito seguido de descoberta | Sigma, Sentinel, Splunk, Elastic |
| DET-AI-052 (nova) | console ARTEX ou imagem com backdoor dentro da rede | Sentinel, YARA, osquery |

Sete comportamentos são detecção genérica de intrusão (shell a partir de serviço web, web shells, Kerberoasting, mascaramento de binários) e ficam como link.

## 8. Mitigação priorizada

| Ação | Esforço | Efeito |
|---|---|---|
| Retro-hunt de credenciais, sign-ins e apps OAuth desde 2026-08-01 | médio | encontra acesso já obtido |
| MFA resistente a phishing e bloqueio de autenticação legada | médio | corta o spraying |
| Revisão de consentimentos OAuth e apps de terceiros com acesso amplo | baixo | fecha a persistência relatada |
| Procurar consoles ARTEX expostos nos próprios ativos (só ativos autorizados) | baixo | acha infraestrutura de atacante ou uso interno não sancionado |
| Varredura de segredos em repositórios | baixo | remove o atalho descrito pela Microsoft em 05/11 |
| Apagar ou pôr segundo fator em contas de bot, de teste e de serviço que entram com senha (Bitrise) | baixo | fecha a porta usada na Bitrise |
| Segredos de CI protegidos (só escrita) e state do Terraform tratado como cofre | médio | tira do alcance o que o agente buscou primeiro |
| Gateways de LLM e apps de IA (One API, LiteLLM, Dify, Langflow, Ollama…) com autenticação e sem chave mestra padrão (Amazon) | baixo | corta o roubo de chaves que financia a própria caça |
| Interruptor de desligamento por sistema, com responsável definido e ensaio | médio | encurta a janela de contenção, que é o problema real |
| Atacar o próprio staging com o agente antes do adversário, dentro dos guardrails de [GUARDRAILS-AGENTIC-SELF-TEST.md](../../docs/GUARDRAILS-AGENTIC-SELF-TEST.md) e com o preflight passando | médio | acha a falha antes e testa a detecção no mesmo exercício |

## 9. Indicadores

Não reproduzidos aqui. Use o CSV do pack MMD-072 (`ECO-126`) ou o anexo do FBI FLASH, respeitando tier e validade de cada indicador; T4 nunca vira bloqueio.

## 10. O que este dossiê não afirma

- **PHP2Shell não é componente do ARTEX.** É um par de falhas no interpretador PHP (CVE-2026-109618 e CVE-2026-109619). A Eye Security diz que o caso dela não envolveu PHP2Shell (`SRC-EYE-ARTEX-IR-2026-11`).
- Usar ARTEX não é o mesmo que tê-lo desenvolvido.
- Os atores que usam ARTEX não estão ligados entre si por usá-lo.

### 10.1 Checagem de um post que circula (LinkedIn, 05/12/2026)

Um post marcado com TrendAI e Vision One resume o ArtexPot e diz que ataques com ARTEX são "extremamente barulhentos". O vídeo citado não foi visto, e a busca não achou pesquisa da Trend Micro sobre ARTEX. Cada alegação confere com as fontes registradas assim:

| Alegação do post | O que as fontes dizem | Veredito |
|---|---|---|
| O ARTEX roda sem sandbox, como root, no mesmo contêiner que guarda credenciais e chaves do operador | No laboratório da NebuSec (ARTEX 0.3.15), o payload rodou como root no contêiner do atacante, com os dados da campanha ao alcance (`SRC-NEBUSEC-ARTEXPOT-2026-11`). Nas capturas reais de 30/11, a execução foi com os privilégios **não root** que o agente já tinha. A GHSA-9fqx mostra o mesmo risco para outros engajamentos no servidor, corrigido na 0.7.1. | Verdadeiro no laboratório e em versões antigas; "root" não vale para todo caso |
| Honeypots invertem o ataque antes de a varredura terminar | 33 de 36 execuções no laboratório; o agente ainda fazia reconhecimento quando perdeu o controle do runtime. Ao vivo, o shell voltou 2 min depois do primeiro pedido. | Confere (B, fornecedor com produto) |
| Testes de purple team mostram que o ataque é extremamente barulhento | Nenhuma fonte do post foi localizada. Há rastros bons (user agent `norma/0.4`, IDs `iNNNN`, 36.698 requisições na Bitrise; `det-ai-048`). Mas a campanha ARTEX-Harvester trocava de proxy residencial a cada requisição (`CAMPAIGN-ARTEX-HARVESTER`), forks trocam user agent, e Strix, Cairn e AIDA não deixam marca própria (catálogo). Na intrusão do ISP, a Microsoft relata alertas com cobertura e tempo variáveis. | Generalização sem fonte: nem todo uso é barulhento |
| "Portas padrão" denunciam o ARTEX | Vale para o **console** exposto (5.941 IPs em 02/12; `docs/EXPOSURE-OFFENSIVE-AGENCY.md`), não para o tráfego contra o alvo. | Parcial |
| "Contra-atacar a própria IA hacker" | Executar código na máquina de quem ataca é hack-back. A própria NebuSec avisa que é ilegal em muitas jurisdições e limitou o honeypot a coletar o básico e desconectar. | Fora do escopo deste repositório: só com aval jurídico |

Para o defensor, sirva o honeypot, a credencial canário e o tarpit como **sensores**, não como arma. As regras de detecção do ARTEX valem como um sinal entre outros; a ausência de barulho não prova a ausência do agente.

## 11. Brasil e América Latina

**BRA-01 (05/12, `CAMPAIGN-ARTEX-BRA01-BB-OPENDIR`, confiança baixa).** Primeiro caso em que o rótulo ARTEX aparece junto de instituições brasileiras. Um pesquisador achou, na Hunt.io, um servidor nos EUA (`45.38.20[.]248`, AS215659) com `/root/` aberto. O conteúdo relatado inclui:

- reconhecimento com subfinder, httpx e cURL contra domínios do Banco do Brasil, da BBTS e da Fundação BB;
- scripts de teste (travessia de diretório, XSS, WordPress, login, recuperação de senha, `.env`, logs e depuração de Laravel) contra portais da Fundação, sem carga de exploração;
- uma lista de dezenas de instituições de pagamento e BaaS marcada como alvo, não publicada, por isso nenhuma é nomeada aqui;
- arquivos JSON rotulados "Victim", de conteúdo não descrito.

- **Diz:** houve preparação. O domínio de controle `api-msft[.]link` (registrado em 05/11, imita a Microsoft) tem `ns1` apontando para o servidor. Reverificamos isso passivamente em 07/12 (DNS, RDAP, RIPEstat, Cert Spotter, Shodan InternetDB), sem enviar pacote ao host. O IP, o /24 e o ASN não aparecem nos 140 IPv4 que já temos do FBI, da Microsoft, da Sophos e de outros.
- **Não diz:** que houve invasão, acesso autenticado ou dado de cliente. Também não mostra o veredito ARTEX da Hunt.io: ele vem relatado pelo pesquisador. O post original deu 402 e está na fila (`RQ-DOS-20261207-02`). As três instituições não se manifestaram. Fundação, BBTS e Banco são entidades distintas, e os scripts miram sobretudo a Fundação.
- **Para o defensor:** caça retroativa desde 01/10 com `HUNT-008` e os três IOCs (uso: retro-hunt), e meta de detecção em minutos para comportamento automatizado em portais periféricos. Não bloqueie o ASN ou o /24 inteiro por associação.
- **Leitura de terceiros:** a análise da SEC365 (C) modela o caso com ACH bayesiana (preparação sem acesso 68%, fator 7,5 sobre comprometimento) e com uma corrida ataque × detecção (detectar em cerca de 20 minutos para conter 9 em 10). A aritmética confere. Duas premissas pesam:
  - as evidências vêm quase todas do mesmo diretório, mas são multiplicadas como independentes, o que infla a certeza;
  - os "menos de três horas" do FLASH descrevem as intrusões mais rápidas, não um tempo médio.

  A direção da conclusão é a mesma deste dossiê: preparação, não comprometimento. Um relatório da Atos sobre uma campanha ARTEX na América Latina é TLP:GREEN e não é reproduzido aqui (`RQ-DOS-20261207-03`).

Fora o BRA-01, impacto regional do ARTEX não demonstrado nas fontes consultadas. A SpyCloud (03/12) documenta uma operação agêntica contra o Brasil, mas com um framework que ela **não** ligou ao ARTEX: seis fornecedores de ERP invadidos, certificados e-CNPJ dos clientes levados e uma API Pix de cooperativa usada para ler 2.170 pagamentos recebidos (cerca de R$ 9,23 milhões consultados, não roubados; a transferência ficou retida). Ver `CAMPAIGN-BR-ERP-ECNPJ-PIX-AGENTIC` e o [panorama regional](../../docs/pt-BR/PANORAMA-BRASIL-LATAM.md). Hipótese ainda a testar: consoles ARTEX expostos em ASNs brasileiros (o servidor do BRA-01 está nos EUA).

## 12. Mudanças propostas no repositório

- Feito em v0.3: `data/tools.json` com ARTEX, AntiFox, PentAGI, CAIRN, CyberStrikeAI, HexStrike AI e Strix; `uses-tool` liga campanhas e incidentes a cada um, e `TOOL-ANTIFOX derived-from TOOL-ARTEX`. No Explorer, `#tab=graph&focus=TOOL-ARTEX` mostra quem usa.
- Ler o boletim original da Arctic Wolf sobre o AntiFox quando for localizado.
- Avaliar Storm-3358 como ator.
- Feito em v0.5: Bitrise, MadPot e ARTEX-Harvester no grafo; regra Sigma do `DET-AI-048`. Na fila (`RQ-ADS-20261125-*`): a SentinelOne (429), o blog do NCSC (não localizado), o relatório original da BadByte sobre as imagens Docker, o Black October da Wiz, que pede a leitura de cada divulgação, e o runbook da Kodem.
- Feito em v0.6: ThreatBook e ARTEX Pro em `TOOL-ARTEX` e `TOOL-CYBERSTRIKEAI`; `VULN-ARTEX-GHSA-9FQX-7XV3-GJ58`; IDs de intent em `TOOL-ARTEX` e `TOOL-CAIRN`; regra Sigma do `DET-AI-048` ampliada. Na fila (`RQ-DOS-20261202-*`): o alerta da CISA de 30/11 (HTTP 403 e não achado por busca), a alegação de invasão de um sistema de inteligência dos EUA (sem fonte oficial, rejeitada) e o plugin Zazy para Claude Code (repositório não localizado).
- Depois da v0.6 (02/12): catálogo de todos os agentes rastreados, com família, status e links de pesquisa ([OFFENSIVE-AGENT-CATALOG.md](../../docs/OFFENSIVE-AGENT-CATALOG.md)); indicadores históricos defanged do FBI, da Microsoft e da Elastic para retro-hunt (`detections/iocs/agentic-frameworks-historical.csv`); o incidente da Comissão Europeia ganhou a confirmação do vazamento na EU Academy.

## 13. Fontes

| ID | Publicador | Grau | Lido no original |
|---|---|---|---|
| `SRC-GTIG-ARTEX-2026-10` | Google Threat Intelligence Group | A | sim |
| `SRC-MSFT-STORM-0940-ARTEX` | Microsoft Threat Intelligence | A | sim |
| `SRC-MSFT-DPRK-AI-2026-10` | Microsoft Threat Intelligence | A | sim |
| `SRC-CROWDSTRIKE-VAPOR-PANDA-2026-10` | CrowdStrike | A | sim |
| `SRC-CROWDSTRIKE-ARTEX-SOUTH-KOREA` | CrowdStrike | A | sim |
| `SRC-RECORDEDFUTURE-TAG-217-ARTEX` | Recorded Future | A | sim |
| `SRC-ZSCALER-ARTEX-GLOBAL` | Zscaler ThreatLabz | A | sim |

**Lidas em 2026-11-20 e registradas:** `SRC-FBI-FLASH-20261113-ARTEX` · `SRC-MSFT-ARTEX-SECRETS-2026-11` · `SRC-CHECKPOINT-ARTEX-2026-11` · `SRC-CENSYS-ARTEX-2026-11` · `SRC-EYE-ARTEX-IR-2026-11` · `SRC-DATADOG-ARTEX-AWS` · `SRC-UNIT42-ARTEX-2026-11` · `SRC-GTIG-AGENTIC-THRESHOLD-2026-11` · `SRC-JPCERT-AT-2026-0030` · `SRC-THN-CERTIN-CRAFTY-FALCON` (grau C).

Também lidas: `SRC-MSFT-STORM-3358-ARTEX` · `SRC-WIZ-ARTEX-VENDORS` · `SRC-WORKOS-BULLETIN-2026-10-30` · `SRC-CSA-ANTIFOX` (B) · `SRC-BC-ANTIFOX` (C).

**Lidas em v0.4:** `SRC-SPECTRUM-SWARM-CHASING` (B) · `SRC-GH-SCOPESENTRY-NIUDAII` (código, B). As 22 referências da Spectrum ainda não abertas aqui estão na fila de pesquisa (`intake/digests/2026-11-20-spectrum.json`).

**Lidas em v0.5 (2026-11-25):** `SRC-BITRISE-ARTEX-INCIDENT-2026-11` (A) · `SRC-AWS-ARTEX-MADPOT-2026-11` (A) · `SRC-WIZ-AGENTIC-ATTACKS-2026-11` (A) · `SRC-0XUKI-ARTEX-DESIGN` (C, leitura de código) · `SRC-GUARDZ-ARTEX` (D) · `SRC-TOMODAHINATA-ARTEX-ARCH` (D, separa o que foi confirmado do que não foi). O ponto de partida foi uma compilação de mais de 60 fontes, usada só como roteiro de leitura.

**Lidas em v0.6 (2026-12-02):** `SRC-MSFT-ARTEX-DEFENDERS-2026-11` (A) · `SRC-ENDOR-ARTEX-GHSA-9FQX` (A) · `SRC-WIZ-INTENT-IDS` (A) · `SRC-CERTEU-ARTEX-2026-11` (A) · `SRC-CSA-ARTEX-TARGET-SIDE` (B). O ponto de partida foi um dossiê de fontes, usado só como roteiro de leitura.

**Lidas em v0.7 (2026-12-03):** `SRC-MSFT-CYBERSTRIKE-ISP-2026-12` (A) · `SRC-CCCS-AI-ENABLED-TOOLS-2026-11` (A) · `SRC-NEBUSEC-ARTEXPOT-2026-11` (B) · `SRC-RECORD-CISA-AOF-2026-12` (C, cita o alerta da CISA).

**Lidas em v0.8 (2026-12-05):** `SRC-SOPHOS-ARTEX-XOPS-2026` (A) · `SRC-SOPHOS-CTU-ARTEX-FINANCIAL-2026-11` (A; parte do texto só via resumo) · `SRC-MSFT-ARTEX-DEFENDERS-2026-11` relido para as consultas e os alertas.

**Lidas em v0.10 (2026-12-07):** `SRC-NEBUSEC-ARTEXPOT-REPO` (B; repositório, lido junto com o blog `SRC-NEBUSEC-ARTEXPOT-2026-11` já registrado). Confirma a cadeia no código e acrescenta o *canary gate*, o conteúdo do *beacon*, a varredura do próprio alvo e a licença (§6.5, §7). Sem IOCs de infraestrutura atacante: o repositório não publica endereços, hashes nem conteúdo que aciona a falha.

**Lidas em v0.11 (2026-12-07):** `SRC-ARTEXINTEL-BR-BB-OPENDIR` (C, agregador que relata o post do pesquisador) · `SRC-SEC365-ARTEX-BRA01-2026-12` (C, análise com verificação passiva, que reproduzimos) · `SRC-FBI-FLASH-20261113-ARTEX` relido para a frase das três horas. Não lidos no original: o post no X (402) e o veredito da Hunt.io. Atos: lido, mas TLP:GREEN.

**Lidas em v0.9 (2026-12-06):** `SRC-OKTA-AOF-2026-12` (A) · `SRC-SPYCLOUD-ARTEX-OPERATORS-2026-12` (A) · `SRC-CLOUDFLARE-AI-PENTEST-ORCHESTRATORS-2026-11` (A) · `SRC-SHADOWSERVER-AGENTIC-FRAMEWORKS-2026-11` (A) · `SRC-CSA-ARTEX-DOCKER-BACKDOOR-2026-11` (B) · `SRC-AISI-ZERO-ENERGY-2026-12` (A, contexto de capacidade em cyber range).

**Lidas em v0.14 (2026-12-21):** `SRC-GH-ARTEX-ARSENAL-KIT-CODE` (código: `redirector/core.py`, `agent.py`, `relay.py`, duas skills e 18 ferramentas, via raw.githubusercontent.com, porque github.com devolveu 403) · `SRC-GH-BAARAI-ARTEX-SKILL-TPCR` (skill embutida do ARTEX). Não lidas: as `references/` das skills de C2 e stealth e 11 ferramentas.

**Ainda a ler:** o alerta da CISA de 30/11 (403 também em 03/12); a campanha Countershift do FBI (403); o boletim da Arctic Wolf (não localizado); a Huntress (403) e a SentinelOne (429) recusaram o acesso automático.
