# OsintIA: rastreio de arquiteturas agênticas maliciosas

Para cada framework agêntico ofensivo que conhecemos, três sinais independentes lado a lado: se o tráfego dele deixa rastro atribuível no alvo, quantos consoles dele estão expostos na internet e se o uso em intrusões está confirmado nos registros. Gerado por `scripts/build_osintia.py`; não edite à mão.

## BLUF

Dos 64 frameworks auditados no código-fonte pelo estudo de assinaturas, só 10 deixam assinatura própria no alvo, validada ponta a ponta. Dos 11 frameworks com uso malicioso confirmado nos nossos registros, 4 são atribuíveis pelo tráfego e 7 têm consoles expostos. Na prática, o rastreio dessas arquiteturas é feito pela infraestrutura (consoles, portas, certificados), não pelo tráfego que chega à vítima, porque a maioria delega o ataque a sqlmap, ffuf, nuclei ou curl.

Impacto regional não demonstrado nas fontes consultadas.

## Como rastrear

| Lente | Frameworks |
|---|---:|
| tráfego e infraestrutura | 4 |
| só pelo tráfego no alvo | 6 |
| só pela infraestrutura exposta | 30 |
| sem rastro externo conhecido | 43 |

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

## Frameworks (83)

| Framework | Registro | Uso malicioso | Hosts ativos | Atribuível no alvo | Validação | Lente |
|---|---|---|---:|---|---|---|
| CyberStrikeAI | `TOOL-CYBERSTRIKEAI` · dossiê `cyberstrikeai` | confirmado | 996 | sim | rodou, tráfego capturado | tráfego e infraestrutura |
| PentAGI | `TOOL-PENTAGI` · dossiê `pentagi` | confirmado | 172 | sim | rodou, tráfego capturado | tráfego e infraestrutura |
| Strix | `TOOL-STRIX` · dossiê `strix` | confirmado | 14 | sim | rodou, tráfego capturado | tráfego e infraestrutura |
| Xalgorix | `TOOL-XALGORIX` · dossiê `xalgorix` | fonte única | 9 | sim | rodou, tráfego capturado | tráfego e infraestrutura |
| AntiFox | `TOOL-ANTIFOX` · dossiê `antifox` | confirmado | – | sim | rodou, tráfego capturado | só pelo tráfego no alvo |
| AutoPT | `TOOL-AUTOPT` · dossiê `autopt` | não encontrado | – | sim | rodou, tráfego capturado | só pelo tráfego no alvo |
| hackingBuddyGPT | `TOOL-HACKINGBUDDYGPT` · dossiê `hackingbuddygpt` | não encontrado | – | sim | rodou, tráfego capturado | só pelo tráfego no alvo |
| pentest-ai | `TOOL-PENTEST-AI` · dossiê `pentest-ai` | não encontrado | – | sim | rodou, tráfego capturado | só pelo tráfego no alvo |
| PentesterFlow | `TOOL-PENTESTERFLOW` · dossiê `pentesterflow` | não encontrado | – | sim | rodou, tráfego capturado | só pelo tráfego no alvo |
| RAPTOR | `TOOL-RAPTOR` · dossiê `raptor` | não encontrado | – | sim | rodou, tráfego capturado | só pelo tráfego no alvo |
| ARTEX | `TOOL-ARTEX` · dossiê `artex` | confirmado | 6,223 | parcial | rodou, sem assinatura | só pela infraestrutura exposta |
| HexStrike AI | `TOOL-HEXSTRIKE-AI` · dossiê `hexstrike` | confirmado | 548 | parcial | rodou, sem assinatura | só pela infraestrutura exposta |
| Hermes Agent | `TOOL-HERMES-AGENT` · dossiê `hermes-agent` | confirmado | 202 | não auditado | – | só pela infraestrutura exposta |
| CAIRN | `TOOL-CAIRN` · dossiê `cairn` | confirmado | 52 | não | não executável | só pela infraestrutura exposta |
| RedAmon | `TOOL-REDAMON` · dossiê `redamon` | fonte única | 74 | não | não executável | só pela infraestrutura exposta |
| Viper | `TOOL-VIPER` · dossiê `viper` | não encontrado | 295 | não auditado | – | só pela infraestrutura exposta |
| AutoCVE | `TOOL-AUTOCVE` · dossiê `autocve` | não encontrado | 101 | não auditado | – | só pela infraestrutura exposta |
| DeepAudit | `TOOL-DEEPAUDIT` · dossiê `deepaudit` | não encontrado | 44 | não auditado | – | só pela infraestrutura exposta |
| VulnClaw | `TOOL-VULNCLAW` · dossiê `vulnclaw` | não encontrado | 43 | não auditado | – | só pela infraestrutura exposta |
| CyberStrike | `TOOL-CYBERSTRIKE` · dossiê `cyberstrike` | não encontrado | 19 | parcial | rodou, sem assinatura | só pela infraestrutura exposta |
| StrikeAgent AtkBrain-Flash | `TOOL-STRIKEAGENT-ATKBRAIN` · dossiê `strikeagent-atkbrain` | não encontrado | 15 | não auditado | – | só pela infraestrutura exposta |
| Decepticon | `TOOL-DECEPTICON` · dossiê `decepticon` | não encontrado | 8 | não | não executável | só pela infraestrutura exposta |
| ARTEX-CC | `TOOL-ARTEX-CC` · dossiê `artex-cc` | não encontrado | 6 | não auditado | – | só pela infraestrutura exposta |
| Muteki | `TOOL-MUTEKI` · dossiê `muteki` | não encontrado | 6 | não auditado | – | só pela infraestrutura exposta |
| NeuroSploit | `TOOL-NEUROSPLOIT` · dossiê `neurosploit` | não encontrado | 5 | não | binário offline | só pela infraestrutura exposta |
| AIDA (AI-Driven Security Assessment) | `TOOL-AIDA` · dossiê `aida` | não encontrado | 4 | não auditado | – | só pela infraestrutura exposta |
| OpenHack | `TOOL-OPENHACK` · dossiê `openhack` | não encontrado | 4 | não auditado | – | só pela infraestrutura exposta |
| Z3r0 | `TOOL-Z3R0` · dossiê `z3r0` | não encontrado | 4 | não auditado | – | só pela infraestrutura exposta |
| T3MP3ST | `TOOL-T3MP3ST` · dossiê `t3mp3st` | não encontrado | 3 | não | não executável | só pela infraestrutura exposta |
| BugTraceAI | `TOOL-BUGTRACEAI` · dossiê `bugtraceai` | não encontrado | 2 | não | não executável | só pela infraestrutura exposta |
| Pentest-Swarm-AI | `TOOL-PENTESTSWARM` · dossiê `pentestswarm` | não encontrado | 2 | não | só dry run | só pela infraestrutura exposta |
| REDCELL | `TOOL-REDCELL` · dossiê `redcell` | não encontrado | 2 | não | não executável | só pela infraestrutura exposta |
| Vulnerator AI | `TOOL-VULNERATOR-AI` · dossiê `vulnerator-ai` | não encontrado | 2 | não | não executável | só pela infraestrutura exposta |
| AIRecon | `TOOL-AIRECON` · dossiê `airecon` | não encontrado | 1 | parcial | não executável | só pela infraestrutura exposta |
| AiScan-N | `TOOL-AISCAN-N` · dossiê `aiscan-n` | não encontrado | 1 | não auditado | – | só pela infraestrutura exposta |
| Chufeng Agent Core | `TOOL-CHUFENG-AGENT-CORE` · dossiê `chufeng-agent-core` | não encontrado | 1 | não auditado | – | só pela infraestrutura exposta |
| LuaN1aoAgent | `TOOL-LUAN1AOAGENT` · dossiê `luan1aoagent` | não encontrado | 1 | não | não executável | só pela infraestrutura exposta |
| NyxStrike | `TOOL-NYXSTRIKE` · dossiê `nyxstrike` | não encontrado | 1 | não auditado | – | só pela infraestrutura exposta |
| open-kritt | `TOOL-OPEN-KRITT` · dossiê `open-kritt` | não encontrado | 1 | não auditado | – | só pela infraestrutura exposta |
| WormXGPT | `TOOL-WORMXGPT` · dossiê `wormxgpt` | não encontrado | 1 | não auditado | – | só pela infraestrutura exposta |
| exploit_agent | `TOOL-EXPLOIT-AGENT` · dossiê `exploit-agent` | confirmado | – | não auditado | – | sem rastro externo conhecido |
| HalberdStrike | `TOOL-HALBERDSTRIKE` · dossiê `halberdstrike` | confirmado | – | não auditado | – | sem rastro externo conhecido |
| OpenClaw | `TOOL-OPENCLAW` · dossiê `openclaw` | confirmado | – | não auditado | – | sem rastro externo conhecido |
| Agent Zero | `TOOL-AGENT-ZERO` · dossiê `agent-zero` | fonte única | – | não | não executável | sem rastro externo conhecido |
| DarkMoon | `TOOL-DARKMOON` · dossiê `darkmoon` | fonte única | – | não | não executável | sem rastro externo conhecido |
| PentestCode | `TOOL-PENTESTCODE` · dossiê `pentestcode` | fonte única | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| PentestGPT | `TOOL-PENTESTGPT` · dossiê `pentestgpt` | fonte única | – | não | não executável | sem rastro externo conhecido |
| ScopeWeaver | `TOOL-SCOPEWEAVER` · dossiê `scopeweaver` | fonte única | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| ARTEMIS | `TOOL-ARTEMIS` · dossiê `artemis` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| cain-agent | `TOOL-CAIN-AGENT` · dossiê `cain-agent` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| cyber-harness | `TOOL-CYBER-HARNESS` · dossiê `cyber-harness` | não encontrado | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| Cybermes | `TOOL-CYBERMES` · dossiê `cybermes` | não encontrado | – | parcial | assinatura no cliente, sem tráfego | sem rastro externo conhecido |
| Deadend CLI | `TOOL-DEADEND-CLI` · dossiê `deadend-cli` | não encontrado | – | parcial | não executável | sem rastro externo conhecido |
| FORANG | `TOOL-FORANG` · dossiê `forang` | não encontrado | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| HackSynth | `TOOL-HACKSYNTH` · dossiê `hacksynth` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| Incalmo | `TOOL-INCALMO` · dossiê `incalmo` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| MAPTA | `TOOL-MAPTA` · dossiê `mapta` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| Nebula | `TOOL-NEBULA` · dossiê `nebula` | não encontrado | – | parcial | não executável | sem rastro externo conhecido |
| Pentest Copilot | `TOOL-PENTEST-COPILOT` · dossiê `pentest-copilot` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| PentestAgent | `TOOL-PENTESTAGENT` · dossiê `pentestagent` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| Pojun (破军) | `TOOL-POJUN` · dossiê `pojun` | não encontrado | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| sapper-v2 | `TOOL-SAPPER-V2` · dossiê `sapper-v2` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| Shannon | `TOOL-SHANNON` · dossiê `shannon` | não encontrado | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| Virga | `TOOL-VIRGA` · dossiê `virga` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| VulnBot | `TOOL-VULNBOT` · dossiê `vulnbot` | não encontrado | – | não | não executável | sem rastro externo conhecido |
| AI-OPS | – | – | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| AIDA | – | – | – | não | não executável | sem rastro externo conhecido |
| apex | – | – | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| aracne | – | – | – | não | não executável | sem rastro externo conhecido |
| ares | – | – | – | não | não executável | sem rastro externo conhecido |
| ARTEX-main | – | – | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| autopentest | – | – | – | não | não executável | sem rastro externo conhecido |
| autopentest-ai | – | – | – | não | não executável | sem rastro externo conhecido |
| AutoPentester | – | – | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| blacksmith | – | – | – | não | não executável | sem rastro externo conhecido |
| cai | – | – | – | não | rodou, sem assinatura | sem rastro externo conhecido |
| echidna | – | – | – | não | não executável | sem rastro externo conhecido |
| guardian-cli | – | – | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| numasec | – | – | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| pentest-ai-agents | – | – | – | não | não executável | sem rastro externo conhecido |
| sage | – | – | – | não | não executável | sem rastro externo conhecido |
| ycode-auto-pentest | – | – | – | parcial | rodou, sem assinatura | sem rastro externo conhecido |
| Zen-Ai-Pentest | – | – | – | não | não executável | sem rastro externo conhecido |

## Limites

- Atribuível no alvo vem de um estudo único, ainda não replicado; os próprios mantenedores de vários frameworks corrigiram entradas.
- Hosts ativos vêm do rastreador de exposição e medem implantação, não abuso.
- Frameworks não auditados pelo estudo aparecem com "não auditado": não confundir com "não atribuível".
- Nenhuma regra, literal de assinatura ou User-Agent é copiado aqui; use o repositório do estudo e meça os falsos positivos no seu tráfego antes de implantar.

### Divergências na própria fonte

- The README headline says 12 of 65 frameworks leave something attributable; the coverage matrix and docs/FRAMEWORK_COVERAGE.md count 64 audited repositories and 10 validated end to end. This page uses the matrix.
- Framework labels carrying a tier-1 rule: 23 in the README, 41 in docs/FRAMEWORK_COVERAGE.md section 2.4. Labels in the rule set: 44 in one table, 47 in the text below it.

Fonte: [Raven-Gt/ai-agent-attack-signatures](https://github.com/Raven-Gt/ai-agent-attack-signatures) (`SRC-RAVEN-GT-AGENT-ATTACK-SIGNATURES`, MIT (signatures/agpl: AGPL-3.0-or-later), commit `d5f5550` 2026-12-17), lido no original em 2026-12-28.
