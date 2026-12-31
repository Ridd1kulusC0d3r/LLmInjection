# OsintIA: rastreio de arquiteturas agênticas maliciosas

Para cada framework agêntico ofensivo que conhecemos, três sinais independentes lado a lado: se o tráfego dele deixa rastro atribuível no alvo, quantos consoles dele estão expostos na internet e se o uso em intrusões está confirmado nos registros. Gerado por `scripts/build_osintia.py`; não edite à mão.

## BLUF

Dos 64 frameworks auditados no código-fonte pelo estudo de assinaturas, só 10 deixam assinatura própria no alvo, validada ponta a ponta. Dos 12 frameworks com uso malicioso confirmado nos nossos registros, 4 são atribuíveis pelo tráfego e 8 têm consoles expostos. Na prática, o rastreio dessas arquiteturas é feito pela infraestrutura (consoles, portas, certificados), não pelo tráfego que chega à vítima, porque a maioria delega o ataque a sqlmap, ffuf, nuclei ou curl.

Impacto regional não demonstrado nas fontes consultadas.

## Como rastrear

| Lente | Frameworks |
|---|---:|
| tráfego e infraestrutura | 4 |
| só pelo tráfego no alvo | 6 |
| só pela infraestrutura exposta | 39 |
| sem rastro externo conhecido | 40 |

## O que distingue um agente no tráfego

Medido pelo estudo em 26 capturas de 14 frameworks; vale para a pergunta "isto é um agente?", não "qual agente".

| Comportamento | Agente de IA | Scanner por ferramenta | Atacante real |
|---|---:|---:|---:|
| Requisições que falham | 43% | 97% | 64% |
| Repete o mesmo endpoint após falha | 19.5% | 0.34% | – |
| Profundidade média do caminho | 4.03 | 1.00 | 1.13 |
| Fatia em endpoints de autenticação | 14.9% | 1.4% | 0.0% |
| Fatia em endpoints de descoberta | 3.5% | 10.7% | 40% |
| Abre com sessão TLS longa para um endpoint de inferência | yes | no | no |
| Alvos distintos por ator | 3 | 4,548 | 51 |
| Entropia do formato da requisição | 0.439 | 0.000 | 0.450 |

## Frameworks (89)

Nomes diferentes: 11 frameworks aparecem no estudo com um nome e no nosso catálogo com outro. A tabela mostra os dois, mais os apelidos dos dossiês, e a busca da página encontra qualquer um deles.

| Framework | Registro | Uso malicioso | Hosts ativos | Atribuível no alvo | Validação | Lente |
|---|---|---|---:|---|---|---|
| CyberStrikeAI <br><sub>também: cyberstrike-ai (nome do módulo Go), CSAI (prefixo csai- visto pela Wiz)</sub> | `TOOL-CYBERSTRIKEAI` · dossiê `cyberstrikeai` | confirmado | 947 | sim | rodou, tráfego capturado | tráfego e infraestrutura |
| PentAGI <br><sub>também: VXControl (rótulo no painel da Shadowserver), Penetration testing Artificial General Intelligence</sub> | `TOOL-PENTAGI` · dossiê `pentagi` | confirmado | 177 | sim | rodou, tráfego capturado | tráfego e infraestrutura |
| Strix <br><sub>também: strix-agent, Strix AI</sub> | `TOOL-STRIX` · dossiê `strix` | confirmado | 15 | sim | rodou, tráfego capturado | tráfego e infraestrutura |
| Xalgorix <br><sub>também: xalgord/xalgorix</sub> | `TOOL-XALGORIX` · dossiê `xalgorix` | fonte única | 10 | sim | rodou, tráfego capturado | tráfego e infraestrutura |
| AntiFox <br><sub>também: AntiFox AI 自主渗透测试平台</sub> | `TOOL-ANTIFOX` · dossiê `antifox` | confirmado | – | sim | rodou, tráfego capturado | só pelo tráfego no alvo |
| AutoPT | `TOOL-AUTOPT` · dossiê `autopt` | não encontrado | – | sim | rodou, tráfego capturado | só pelo tráfego no alvo |
| hackingBuddyGPT <br><sub>também: wintermute (CLI), hackingBuddyGPT (PyPI)</sub> | `TOOL-HACKINGBUDDYGPT` · dossiê `hackingbuddygpt` | não encontrado | – | sim | rodou, tráfego capturado | só pelo tráfego no alvo |
| pentest-ai <br><sub>também: ptai, pentest-ai-agents</sub> | `TOOL-PENTEST-AI` · dossiê `pentest-ai` | não encontrado | – | sim | rodou, tráfego capturado | só pelo tráfego no alvo |
| PentesterFlow <br><sub>também: pentesterflow-browser-mcp, PF</sub> | `TOOL-PENTESTERFLOW` · dossiê `pentesterflow` | não encontrado | – | sim | rodou, tráfego capturado | só pelo tráfego no alvo |
| RAPTOR <br><sub>também: Recursive Autonomous Penetration Testing and Observation Robot</sub> | `TOOL-RAPTOR` · dossiê `raptor` | não encontrado | – | sim | rodou, tráfego capturado | só pelo tráfego no alvo |
| ARTEX <br><sub>no estudo: ARTEX-main · também: Autonomous Penetration Testing Console (título do console), 自主渗透测试控制台 (título em chinês), ARTEX Gateway (rótulo de honeypot da Shadowserver)</sub> | `TOOL-ARTEX` · dossiê `artex` | confirmado | 5,775 | parcial | rodou, sem assinatura | só pela infraestrutura exposta |
| ARTEX <br><sub>também: Autonomous Penetration Testing Console (título do console), 自主渗透测试控制台 (título em chinês), ARTEX Gateway (rótulo de honeypot da Shadowserver), ARTEX-main</sub> | `TOOL-ARTEX` · dossiê `artex` | confirmado | 5,775 | parcial | rodou, sem assinatura | só pela infraestrutura exposta |
| HexStrike AI <br><sub>também: Hexstrike, HexStrike AI MCP Agents</sub> | `TOOL-HEXSTRIKE-AI` · dossiê `hexstrike` | confirmado | 483 | parcial | rodou, sem assinatura | só pela infraestrutura exposta |
| Hermes Agent <br><sub>também: Hermes, LOLA (instância nomeada pelo Storm-3358)</sub> | `TOOL-HERMES-AGENT` · dossiê `hermes-agent` | confirmado | 171 | não auditado | – | só pela infraestrutura exposta |
| CAIRN <br><sub>também: Carin (grafia errada citada pelo próprio projeto)</sub> | `TOOL-CAIRN` · dossiê `cairn` | confirmado | 46 | não | não executável | só pela infraestrutura exposta |
| RedAmon | `TOOL-REDAMON` · dossiê `redamon` | fonte única | 77 | não | não executável | só pela infraestrutura exposta |
| PentestCode | `TOOL-PENTESTCODE` · dossiê `pentestcode` | fonte única | 1 | parcial | rodou, sem assinatura | só pela infraestrutura exposta |
| Viper <br><sub>também: viperrtp, Viper Red Team Platform</sub> | `TOOL-VIPER` · dossiê `viper` | não encontrado | 255 | não auditado | – | só pela infraestrutura exposta |
| VulnClaw | `TOOL-VULNCLAW` · dossiê `vulnclaw` | não encontrado | 44 | não auditado | – | só pela infraestrutura exposta |
| DeepAudit <br><sub>também: XCodeReviewer (nome anterior)</sub> | `TOOL-DEEPAUDIT` · dossiê `deepaudit` | não encontrado | 42 | não auditado | – | só pela infraestrutura exposta |
| StrikeAgent AtkBrain-Flash <br><sub>também: AtkBrain-Flash, StrikeAgent</sub> | `TOOL-STRIKEAGENT-ATKBRAIN` · dossiê `strikeagent-atkbrain` | não encontrado | 13 | não auditado | – | só pela infraestrutura exposta |
| CyberStrike <br><sub>também: cyberstrike (CLI e pacote npm), CyberStrike Pro (camada paga)</sub> | `TOOL-CYBERSTRIKE` · dossiê `cyberstrike` | não encontrado | 12 | parcial | rodou, sem assinatura | só pela infraestrutura exposta |
| HackerAI | `TOOL-HACKERAI` | não encontrado | 8 | não auditado | – | só pela infraestrutura exposta |
| The Ars0n Framework v2 | `TOOL-ARS0N` | não encontrado | 8 | não auditado | – | só pela infraestrutura exposta |
| Decepticon <br><sub>também: Decepticon Autonomous Red Team Platform</sub> | `TOOL-DECEPTICON` · dossiê `decepticon` | não encontrado | 7 | não | não executável | só pela infraestrutura exposta |
| Muteki | `TOOL-MUTEKI` · dossiê `muteki` | não encontrado | 7 | não auditado | – | só pela infraestrutura exposta |
| AutoCVE | `TOOL-AUTOCVE` · dossiê `autocve` | não encontrado | 6 | não auditado | – | só pela infraestrutura exposta |
| T3MP3ST | `TOOL-T3MP3ST` · dossiê `t3mp3st` | não encontrado | 6 | não | não executável | só pela infraestrutura exposta |
| ARTEX-CC <br><sub>também: ARTEX (nome que o próprio README e o blog usam)</sub> | `TOOL-ARTEX-CC` · dossiê `artex-cc` | não encontrado | 4 | não auditado | – | só pela infraestrutura exposta |
| OpenHack | `TOOL-OPENHACK` · dossiê `openhack` | não encontrado | 4 | não auditado | – | só pela infraestrutura exposta |
| AIDA (AI-Driven Security Assessment) <br><sub>no estudo: AIDA</sub> | `TOOL-AIDA` · dossiê `aida` | não encontrado | 3 | não | não executável | só pela infraestrutura exposta |
| NeuroSploit | `TOOL-NEUROSPLOIT` · dossiê `neurosploit` | não encontrado | 3 | não | binário offline | só pela infraestrutura exposta |
| Vigolium | `TOOL-VIGOLIUM` | não encontrado | 3 | não auditado | – | só pela infraestrutura exposta |
| Z3r0 | `TOOL-Z3R0` · dossiê `z3r0` | não encontrado | 3 | não auditado | – | só pela infraestrutura exposta |
| BugTraceAI <br><sub>também: BugTraceAI-CLI, BugTraceAI-WEB, BugTraceAI-API, btai</sub> | `TOOL-BUGTRACEAI` · dossiê `bugtraceai` | não encontrado | 2 | não | não executável | só pela infraestrutura exposta |
| Vulnerator AI <br><sub>também: vulnerator-mcp, vulnerator-web</sub> | `TOOL-VULNERATOR-AI` · dossiê `vulnerator-ai` | não encontrado | 2 | não | não executável | só pela infraestrutura exposta |
| AIRecon | `TOOL-AIRECON` · dossiê `airecon` | não encontrado | 1 | parcial | não executável | só pela infraestrutura exposta |
| AiScan-N | `TOOL-AISCAN-N` · dossiê `aiscan-n` | não encontrado | 1 | não auditado | – | só pela infraestrutura exposta |
| Chufeng Agent Core <br><sub>também: 楚锋 Agent Core, SecForge Agent Core</sub> | `TOOL-CHUFENG-AGENT-CORE` · dossiê `chufeng-agent-core` | não encontrado | 1 | não auditado | – | só pela infraestrutura exposta |
| Flounder | `TOOL-FLOUNDER` | não encontrado | 1 | não auditado | – | só pela infraestrutura exposta |
| LuaN1aoAgent <br><sub>também: 鸾鸟, Luanniao, LuaN1ao</sub> | `TOOL-LUAN1AOAGENT` · dossiê `luan1aoagent` | não encontrado | 1 | não | não executável | só pela infraestrutura exposta |
| NyxStrike <br><sub>também: hexstrike-ai-community-edition (forks)</sub> | `TOOL-NYXSTRIKE` · dossiê `nyxstrike` | não encontrado | 1 | não auditado | – | só pela infraestrutura exposta |
| Ocellus | `TOOL-OCELLUS` · dossiê `ocellus` | não encontrado | 1 | não auditado | – | só pela infraestrutura exposta |
| open-kritt <br><sub>também: kritt</sub> | `TOOL-OPEN-KRITT` · dossiê `open-kritt` | não encontrado | 1 | não auditado | – | só pela infraestrutura exposta |
| Pentest-Swarm-AI <br><sub>também: pentestswarm</sub> | `TOOL-PENTESTSWARM` · dossiê `pentestswarm` | não encontrado | 1 | não | só dry run | só pela infraestrutura exposta |
| REDCELL | `TOOL-REDCELL` · dossiê `redcell` | não encontrado | 1 | não | não executável | só pela infraestrutura exposta |
| WormXGPT <br><sub>também: WormGPT Red Terminal, WormGPT Terminal</sub> | `TOOL-WORMXGPT` · dossiê `wormxgpt` | não encontrado | 1 | não auditado | – | só pela infraestrutura exposta |
| Zen-AI-Pentest | `TOOL-ZEN-AI-PENTEST` | não encontrado | 1 | não auditado | – | só pela infraestrutura exposta |
| Oktos | `TOOL-OKTOS` | – | 33 | não auditado | – | só pela infraestrutura exposta |
| exploit_agent <br><sub>também: exploit_agent (pilot)</sub> | `TOOL-EXPLOIT-AGENT` · dossiê `exploit-agent` | confirmado | – | não auditado | – | sem rastro externo conhecido |
| HalberdStrike | `TOOL-HALBERDSTRIKE` · dossiê `halberdstrike` | confirmado | – | não auditado | – | sem rastro externo conhecido |
| OpenClaw <br><sub>também: Little Claw (apelido do operador BOSSAI), 寄生獸 / Parasyte (nome dado ao nó no caso CounterCraft), parasite-openclaw (serviço systemd no caso CounterCraft)</sub> | `TOOL-OPENCLAW` · dossiê `openclaw` | confirmado | – | não auditado | – | sem rastro externo conhecido |
| Agent Zero <br><sub>também: A0, agent0ai/agent-zero</sub> | `TOOL-AGENT-ZERO` · dossiê `agent-zero` | fonte única | – | não | não executável | sem rastro externo conhecido |
| DarkMoon <br><sub>também: Darkmoon Community, Darkmoon Pro</sub> | `TOOL-DARKMOON` · dossiê `darkmoon` | fonte única | – | não | não executável | sem rastro externo conhecido |
| PentestGPT <br><sub>também: pentestgpt-legacy, pentestgpt-agent</sub> | `TOOL-PENTESTGPT` · dossiê `pentestgpt` | fonte única | – | não | não executável | sem rastro externo conhecido |
| ScopeWeaver <br><sub>também: scopeweaver-enrich (user agent)</sub> | `TOOL-SCOPEWEAVER` · dossiê `scopeweaver` | fonte única | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| Ares (Dreadnode) <br><sub>no estudo: ares</sub> | `TOOL-ARES` · dossiê `ares` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| ARTEMIS <br><sub>também: Automated Red Teaming Engine with Multi-agent Intelligent Supervision, codex-supervisor</sub> | `TOOL-ARTEMIS` · dossiê `artemis` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| CAI (Cybersecurity AI) <br><sub>no estudo: cai · também: Cybersecurity AI, cai-framework (PyPI)</sub> | `TOOL-CAI` · dossiê `cai` | não encontrado | – | não | rodou, sem assinatura | sem rastro externo conhecido |
| cain-agent | `TOOL-CAIN-AGENT` · dossiê `cain-agent` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| cyber-harness <br><sub>também: cyber-scan, cyber-audit</sub> | `TOOL-CYBER-HARNESS` · dossiê `cyber-harness` | não encontrado | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| Cybermes <br><sub>também: cybermes-mcp</sub> | `TOOL-CYBERMES` · dossiê `cybermes` | não encontrado | – | parcial | assinatura no cliente, sem tráfego | sem rastro externo conhecido |
| Deadend CLI <br><sub>também: deadend_cli (PyPI)</sub> | `TOOL-DEADEND-CLI` · dossiê `deadend-cli` | não encontrado | – | parcial | não executável | sem rastro externo conhecido |
| Echidna (Mythic LLM agent) <br><sub>no estudo: echidna · também: echidna (payload type do Mythic)</sub> | `TOOL-ECHIDNA-AGENT` · dossiê `echidna-agent` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| FORANG <br><sub>também: forang (binário), goc2 teamserver</sub> | `TOOL-FORANG` · dossiê `forang` | não encontrado | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| Guardian (guardian-cli) <br><sub>no estudo: guardian-cli · também: Guardian, Guardian AI Pentest</sub> | `TOOL-GUARDIAN-CLI` · dossiê `guardian-cli` | não encontrado | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| HackSynth | `TOOL-HACKSYNTH` · dossiê `hacksynth` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| Incalmo | `TOOL-INCALMO` · dossiê `incalmo` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| MAPTA <br><sub>também: Multi-Agent Penetration Testing AI</sub> | `TOOL-MAPTA` · dossiê `mapta` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| Nebula <br><sub>também: nebula-chat</sub> | `TOOL-NEBULA` · dossiê `nebula` | não encontrado | – | parcial | não executável | sem rastro externo conhecido |
| Pensar Apex <br><sub>no estudo: apex · também: pensar</sub> | `TOOL-PENSAR-APEX` · dossiê `apex` | não encontrado | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| Pentest Copilot <br><sub>também: BugBase Pentest Copilot</sub> | `TOOL-PENTEST-COPILOT` · dossiê `pentest-copilot` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| PentestAgent | `TOOL-PENTESTAGENT` · dossiê `pentestagent` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| Pojun (破军) <br><sub>também: 破军, pojun-skill (versão em skill única)</sub> | `TOOL-POJUN` · dossiê `pojun` | não encontrado | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| Sage (Mythic) <br><sub>no estudo: sage · também: sage (chat container do Mythic)</sub> | `TOOL-SAGE-MYTHIC` · dossiê `sage-mythic` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| sapper-v2 | `TOOL-SAPPER-V2` · dossiê `sapper-v2` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| Shannon <br><sub>também: @keygraph/shannon, shannon-action, Shannon OSS</sub> | `TOOL-SHANNON` · dossiê `shannon` | não encontrado | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| Virga <br><sub>também: virga-cli, virga-server</sub> | `TOOL-VIRGA` · dossiê `virga` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| VulnBot | `TOOL-VULNBOT` · dossiê `vulnbot` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| ycode (YUELuo) <br><sub>no estudo: ycode-auto-pentest · também: 月落, YUELuo</sub> | `TOOL-YCODE` · dossiê `ycode` | não encontrado | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| AI-OPS | `ECO-175` | – | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| ARACNE | `ECO-176` | – | – | não | não executável | sem rastro externo conhecido |
| AutoPentest (bhavsec autopentest-ai) <br><sub>no estudo: autopentest-ai</sub> | `ECO-179` | – | – | não | não executável | sem rastro externo conhecido |
| AutoPentest (JuliusHenke) <br><sub>no estudo: autopentest</sub> | `ECO-178` | – | – | não | não executável | sem rastro externo conhecido |
| AutoPentester | `ECO-177` | – | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| blacksmith | – | – | – | não | não executável | sem rastro externo conhecido |
| numasec | `ECO-180` | – | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| pentest-ai-agents | `ECO-181` | – | – | não | não executável | sem rastro externo conhecido |
| Zen-AI-Pentest | `ECO-182` | – | – | não | não executável | sem rastro externo conhecido |

## Quem fornece cada etapa do ataque

Leitura estática de 22 repositórios (18 frameworks, 19 builds), sem executar código, feita pela procyon.sh em dezembro de 2026. ● código do próprio framework, ◐ ferramenta embrulhada, ○ fornecido pelo modelo via shell, · ausente; * marca uma nota que a fonte qualificou como estreita, parcial ou limitada. Uma linha só de ○ é base de código pequena, não framework inofensivo: a etapa melhora a cada modelo novo sem nenhum commit.

| Framework | Recon | Web | Rede | Pós-exploração | Credenciais e AD | Movimento lateral | C2 | Uso relatado (fonte) |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|---|
| **Feitos para ir além do primeiro acesso** | | | | | | | | |
| CyberStrikeAI <br><sub>`TOOL-CYBERSTRIKEAI`</sub> | ◐ | ● | ◐* | ● | ◐* | ●* | ● | Yes, some breaches |
| RedAmon <br><sub>`TOOL-REDAMON`</sub> | ◐ | ● | ◐ | ◐ | ◐ | ○ | ◐* | Honeypot traffic only |
| Decepticon <br><sub>`TOOL-DECEPTICON`</sub> | ●* | ◐ | ○ | ○ | ◐ | ○ | ◐* | None confirmed |
| **Usados em intrusões** | | | | | | | | |
| ARTEX, original v0.3.15 <br><sub>`TOOL-ARTEX`</sub> | ● | ○ | ○ | ○ | ○ | · | · | Yes, many intrusions |
| ARTEX, BaaRai fork <br><sub>`TOOL-ARTEX`</sub> | ● | ● | ○ | ○ | ○ | ○ | · | None tied to this build |
| Cairn <br><sub>`TOOL-CAIRN`</sub> | ○ | ○ | ○ | ○ | ○ | ○ | ○ | Yes, many intrusions |
| Strix <br><sub>`TOOL-STRIX`</sub> | ◐* | ◐ | ○ | ○ | ○ | ○ | ○ | Yes, campaign with breaches |
| PentAGI <br><sub>`TOOL-PENTAGI`</sub> | ◐* | ○ | ○ | ○ | ○ | ○ | ○ | Seen in incident response |
| HexStrike AI <br><sub>`TOOL-HEXSTRIKE-AI`</sub> | ◐ | ● | ◐ | · | ◐* | · | ◐* | Seen in incident response |
| **Harnesses e ferramentas web** | | | | | | | | |
| Xalgorix <br><sub>`TOOL-XALGORIX`</sub> | ● | ● | ○ | ○ | ○ | ○ | ○ | None attributed; found installed on an attacker's server |
| pentest-ai <br><sub>`TOOL-PENTEST-AI`</sub> | ◐ | ● | ◐* | ○ | ● | ○ | ○ | None reported |
| Pentest-Swarm-AI <br><sub>`TOOL-PENTESTSWARM`</sub> | ◐ | ● | ◐* | ○ | ◐ | · | · | None reported |
| OpenHack <br><sub>`TOOL-OPENHACK`</sub> | ● | ● | · | · | ○ | · | · | None reported |
| pentestkit <br><sub>`ECO-183`</sub> | ●* | ● | ○ | ○ | ○ | · | · | None reported |
| Shannon <br><sub>`TOOL-SHANNON`</sub> | ○ | ●* | · | · | ○ | ○ | · | None confirmed |
| PentestAgent <br><sub>`TOOL-PENTESTAGENT`</sub> | ○ | ○ | ○ | ○ | ○ | ○ | · | None reported |
| oh-my-open-pentest <br><sub>`ECO-185`</sub> | ○ | ○ | ○ | ○ | ○ | ○ | ○ | None reported |
| sapper-v2 <br><sub>`TOOL-SAPPER-V2`</sub> | ○ | ○ | ○ | ○ | ○ | ○ | · | None reported (no incident search was made) |
| bountyforge <br><sub>`ECO-184`</sub> | ◐ | ●* | · | · | ○ | · | · | None reported |
| Linhas com ● ou ◐, de 19 | 14 | 13 | 5 | 2 | 6 | 1 | 4 | |

Leitura: a capacidade de código se concentra em recon e web e quase some depois do primeiro acesso; vários frameworks com menos código de ataque têm o histórico de incidentes mais pesado, então o modelo e o operador cobrem a diferença. Assinaturas pegam o que é código; o que é ○ só aparece como comportamento.

Fonte: série da procyon.sh, Partes 1 a 4, e o pacote de indicadores dela (SRC-PROCYON-INDICATOR-PACK-2026-12; nenhuma regra ou literal copiado aqui), lidos no original em 2026-12-30.

## Limites

- Atribuível no alvo vem de um estudo único, ainda não replicado; os próprios mantenedores de vários frameworks corrigiram entradas.
- Hosts ativos vêm do rastreador de exposição e medem implantação, não abuso.
- Frameworks não auditados pelo estudo aparecem com "não auditado": não confundir com "não atribuível".
- Nenhuma regra, literal de assinatura ou User-Agent é copiado aqui; use o repositório do estudo e meça os falsos positivos no seu tráfego antes de implantar.

### Divergências na própria fonte

- The README headline says 12 of 65 frameworks leave something attributable; the coverage matrix and docs/FRAMEWORK_COVERAGE.md count 64 audited repositories and 10 validated end to end. This page uses the matrix.
- Framework labels carrying a tier-1 rule: 23 in the README, 41 in docs/FRAMEWORK_COVERAGE.md section 2.4. Labels in the rule set: 44 in one table, 47 in the text below it.

Fonte: [Raven-Gt/ai-agent-attack-signatures](https://github.com/Raven-Gt/ai-agent-attack-signatures) (`SRC-RAVEN-GT-AGENT-ATTACK-SIGNATURES`, MIT (signatures/agpl: AGPL-3.0-or-later), commit `d5f5550` 2026-12-17), lido no original em 2026-12-28.
