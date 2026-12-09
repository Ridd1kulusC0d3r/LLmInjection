# Catálogo de agentes ofensivos de IA

> Todos os agentes que os rastreadores públicos acompanham, com status no grafo, família de arquitetura e links para pesquisa. Contagens de 2026-12-02 ([offensive.agency](https://offensive.agency) e o espelho da [SGITF](https://sgitf.org/agents/tools), os dois com dados da ONYPHE: `SRC-OFFENSIVE-AGENCY-TRACKER` e `SRC-SGITF-AI-AGENTS`, grau B). A contagem diária fica em [EXPOSURE-OFFENSIVE-AGENCY.md](EXPOSURE-OFFENSIVE-AGENCY.md).

**Como ler.** Um IP listado roda uma instância exposta e não diz quem opera nem por quê: aparecem pesquisadores, estudantes, pentesters e atacantes. Um agente só vira ferramenta no grafo (`TOOL-…`) quando um relatório documenta uso em intrusão; os demais ficam no ecossistema (`ECO-…`) ou na fila de pesquisa (`RQ-…`), com o motivo. "Confirmado" no rastreador quer dizer que duas famílias de impressão digital bateram no mesmo IP, e não que houve ataque.

Vai rodar um desses agentes contra os próprios sistemas? Leia antes [GUARDRAILS-AGENTIC-SELF-TEST.md](GUARDRAILS-AGENTIC-SELF-TEST.md) e passe o preflight.

## Agentes com host exposto

| Agente | Família | IPs ativos | Status no repositório | Links |
|---|---|--:|---|---|
| ARTEX | orquestração multiagente | 4.107 | `TOOL-ARTEX` (uso em intrusão relatado) | [rastreador](https://offensive.agency/agent/artex) · [SGITF](https://sgitf.org/agents/tools/artex) · [projeto](https://github.com/BaaRai/ARTEX) |
| CyberStrikeAI | pós-exploração e C2 | 768 | `TOOL-CYBERSTRIKEAI` (uso em intrusão relatado) | [rastreador](https://offensive.agency/agent/cyberstrikeai) · [SGITF](https://sgitf.org/agents/tools/cyberstrikeai) · [projeto](https://github.com/AIPentest/CyberStrikeAI) |
| Viper | MCP e C2 (Metasploit) | 306 | `RQ-OA-20261202-01` | [rastreador](https://offensive.agency/agent/viper) · [SGITF](https://sgitf.org/agents/tools/viper) · [projeto](https://github.com/FunnyWolf/Viper) |
| Hermes Agent | runtime de uso geral | 258 | `TOOL-HERMES-AGENT` (uso em intrusão relatado) | [rastreador](https://offensive.agency/agent/hermes-agent) · [SGITF](https://sgitf.org/agents/tools/hermes-agent) · [projeto](https://github.com/NousResearch/hermes-agent) |
| HexStrike AI | MCP como plano de controle | 247 | `TOOL-HEXSTRIKE-AI` (uso em intrusão relatado) | [rastreador](https://offensive.agency/agent/hexstrike) · [SGITF](https://sgitf.org/agents/tools/hexstrike) · [projeto](https://github.com/0x4m4/hexstrike-ai) |
| AutoCVE | auditoria de código | 238 | `RQ-OA-20261202-02` | [rastreador](https://offensive.agency/agent/autocve) · [SGITF](https://sgitf.org/agents/tools/autocve) · [projeto](https://github.com/larlarua/AutoCVE) |
| PentAGI | orquestração multiagente | 228 | `TOOL-PENTAGI` (uso em intrusão relatado) | [rastreador](https://offensive.agency/agent/pentagi) · [SGITF](https://sgitf.org/agents/tools/pentagi) · [projeto](https://github.com/vxcontrol/pentagi) |
| DeepAudit | auditoria de código com PoC | 67 | `RQ-OA-20261202-03` | [rastreador](https://offensive.agency/agent/deepaudit) · [SGITF](https://sgitf.org/agents/tools/deepaudit) · [projeto](https://github.com/lintsinghua/DeepAudit) |
| Cairn | orquestração multiagente | 41 | `TOOL-CAIRN` (uso em intrusão relatado) | [rastreador](https://offensive.agency/agent/cairn) · [SGITF](https://sgitf.org/agents/tools/cairn) · [projeto](https://github.com/oritera/Cairn) |
| VulnClaw | orquestração multiagente | 33 | `RQ-OA-20261202-07` | [rastreador](https://offensive.agency/agent/vulnclaw) · [SGITF](https://sgitf.org/agents/tools/vulnclaw) · [projeto](https://github.com/Netw0rkNoob/VulnClaw) |
| RedAmon | orquestração multiagente | 28 | `RQ-OA-20261123-01` | [rastreador](https://offensive.agency/agent/redamon) · [SGITF](https://sgitf.org/agents/tools/redamon) · [projeto](https://github.com/samugit83/redamon) |
| Strix | orquestração multiagente (painel de resultados) | 21 | `TOOL-STRIX` (uso em intrusão relatado) | [rastreador](https://offensive.agency/agent/strix) · [SGITF](https://sgitf.org/agents/tools/strix) · [projeto](https://github.com/usestrix/strix) |
| StrikeAgent AtkBrain-Flash | orquestração por grafo de ataque | 18 | `RQ-OA-20261202-06` | [rastreador](https://offensive.agency/agent/strikeagent-atkbrain) · [SGITF](https://sgitf.org/agents/tools/strikeagent-atkbrain) · [projeto](https://github.com/Yean-Sec/StrikeAgent_AtkBrain-Flash) |
| CyberStrike | agente de código adaptado | 11 | `RQ-OA-20261123-02` | [rastreador](https://offensive.agency/agent/cyberstrike) · [SGITF](https://sgitf.org/agents/tools/cyberstrike) · [projeto](https://github.com/CyberStrikeus/cyberstrike) |
| Xalgorix | scanner com console | 11 | `RQ-OA-20261123-03` | [rastreador](https://offensive.agency/agent/xalgorix) · [SGITF](https://sgitf.org/agents/tools/xalgorix) · [projeto](https://github.com/xalgorix/xalgorix) |
| AIDA | MCP como plano de controle | 4 | `RQ-OA-20261202-08` | [rastreador](https://offensive.agency/agent/aida) · [SGITF](https://sgitf.org/agents/tools/aida) · [projeto](https://github.com/Vasco0x4/AIDA) |
| T3MP3ST | orquestração multiagente | 4 | `RQ-OA-20261202-09` | [rastreador](https://offensive.agency/agent/t3mp3st) · [SGITF](https://sgitf.org/agents/tools/t3mp3st) · [projeto](https://github.com/elder-plinius/T3MP3ST) |
| Muteki | enxame de agentes de código | 3 | `RQ-OA-20261202-10` | [rastreador](https://offensive.agency/agent/muteki) · [SGITF](https://sgitf.org/agents/tools/muteki) · [projeto](https://github.com/FishCodeTech/muteki) |
| Pentest-Swarm-AI | enxame de agentes | 3 | `RQ-OA-20261123-05` | [rastreador](https://offensive.agency/agent/pentestswarm) · [SGITF](https://sgitf.org/agents/tools/pentestswarm) · [projeto](https://github.com/Armur-Ai/Pentest-Swarm-AI) |
| Z3r0 | orquestração multiagente | 3 | `RQ-OA-20261202-11` | [rastreador](https://offensive.agency/agent/z3r0) · [SGITF](https://sgitf.org/agents/tools/z3r0) · [projeto](https://github.com/yv1ing/Z3r0) |
| AgenticPentest | orquestração multiagente e C2 | 2 | `RQ-OA-20261202-12` | [rastreador](https://offensive.agency/agent/agenticpentest) · [SGITF](https://sgitf.org/agents/tools/agenticpentest) · [projeto](https://github.com/AaronCaiii/AgenticPentest) |
| AIRecon | agente com sandbox Kali | 2 | `RQ-OA-20261202-13` | [rastreador](https://offensive.agency/agent/airecon) · [SGITF](https://sgitf.org/agents/tools/airecon) · [projeto](https://github.com/pikpikcu/airecon) |
| BugTraceAI | caça a falhas web | 2 | `RQ-OA-20261123-04` | [rastreador](https://offensive.agency/agent/bugtraceai) · [SGITF](https://sgitf.org/agents/tools/bugtraceai) · [projeto](https://github.com/BugTraceAI/BugTraceAI) |
| Chufeng Agent Core | desconhecido (só console) | 2 | `RQ-OA-20261202-24` | [rastreador](https://offensive.agency/agent/chufeng-agent-core) · [SGITF](https://sgitf.org/agents/tools/chufeng-agent-core) |
| Decepticon | pós-exploração e C2 (Sliver, Havoc) | 2 | `RQ-OA-20261202-14` | [rastreador](https://offensive.agency/agent/decepticon) · [SGITF](https://sgitf.org/agents/tools/decepticon) · [projeto](https://github.com/BitterSecurity/Decepticon) |
| LuaN1aoAgent | orquestração multiagente | 2 | `RQ-OA-20261202-15` | [rastreador](https://offensive.agency/agent/luan1aoagent) · [SGITF](https://sgitf.org/agents/tools/luan1aoagent) · [projeto](https://github.com/SanMuzZzZz/LuaN1aoAgent) |
| REDCELL | pós-exploração e C2 (Metasploit, chisel) | 2 | `RQ-OA-20261202-16` | [rastreador](https://offensive.agency/agent/redcell) · [SGITF](https://sgitf.org/agents/tools/redcell) · [projeto](https://github.com/martian56/redcell) |
| ARTEX-CC | MCP como plano de controle | 1 | `RQ-OA-20261202-05` | [rastreador](https://offensive.agency/agent/artex-cc) · [SGITF](https://sgitf.org/agents/tools/artex-cc) · [projeto](https://github.com/SREsAreHumanToo/ARTEX-CC) |
| open-kritt | auditoria de código | 1 | `RQ-OA-20261202-17` | [rastreador](https://offensive.agency/agent/open-kritt) · [SGITF](https://sgitf.org/agents/tools/open-kritt) · [projeto](https://github.com/Kritt-ai/open-kritt) |
| sapper-v2 | enxame de agentes de código | 1 | `RQ-OA-20261202-18` | [rastreador](https://offensive.agency/agent/sapper-v2) · [SGITF](https://sgitf.org/agents/tools/sapper-v2) · [projeto](https://github.com/N1nEmAn/sapper-v2) |
| Vulnerator AI | MCP sobre Kali (Hermes) | 1 | `ECO-128` | [rastreador](https://offensive.agency/agent/vulnerator-ai) · [SGITF](https://sgitf.org/agents/tools/vulnerator-ai) · [projeto](https://github.com/irraz/vulnerator-ai) |
| WormXGPT | terminal multimodelo "sem filtros" | 1 | `RQ-OA-20261202-04` | [rastreador](https://offensive.agency/agent/wormxgpt) · [SGITF](https://sgitf.org/agents/tools/wormxgpt) · [projeto](https://github.com/gaur-avvv/wormxgpt) |
| AiScan-N | MCP e controle remoto (fechado) | 0 | `RQ-OA-20261202-19` | [rastreador](https://offensive.agency/agent/aiscan-n) · [SGITF](https://sgitf.org/agents/tools/aiscan-n) · [projeto](https://github.com/SecNN/AiScan-N) |
| Jiutouniao | orquestração por fases | 0 | `RQ-OA-20261202-20` | [rastreador](https://offensive.agency/agent/jiutouniao) · [SGITF](https://sgitf.org/agents/tools/jiutouniao) · [projeto](https://github.com/shihao101/jiutouniao) |
| NeuroSploit | orquestração multiagente e C2 | 0 | `RQ-OA-20261202-21` | [rastreador](https://offensive.agency/agent/neurosploit) · [SGITF](https://sgitf.org/agents/tools/neurosploit) · [projeto](https://github.com/JoasASantos/NeuroSploit) |
| NyxStrike | MCP como plano de controle (derivado do HexStrike) | 0 | `RQ-OA-20261202-22` | [rastreador](https://offensive.agency/agent/nyxstrike) · [SGITF](https://sgitf.org/agents/tools/nyxstrike) · [projeto](https://github.com/CommonHuman-Lab/nyxstrike) |
| PentestCode | agente de código adaptado (AD) | 0 | `RQ-OA-20261202-23` | [rastreador](https://offensive.agency/agent/pentestcode) · [SGITF](https://sgitf.org/agents/tools/pentestcode) · [projeto](https://github.com/s0ld13rr/pentestcode) |

## O que a arquitetura muda na caça

| Família | Exemplos | Implicação para o defensor |
|---|---|---|
| MCP como plano de controle | HexStrike AI, NyxStrike, Viper, AIDA, ARTEX-CC, Vulnerator AI, AiScan-N | O tráfego contra o alvo é o das ferramentas embrulhadas (nmap, nuclei, sqlmap), sem assinatura do agente. Registre cliente MCP, ferramenta, argumentos, alvo e escopo aprovado. |
| Orquestração multiagente | ARTEX, Cairn, PentAGI, Strix, Z3r0, T3MP3ST, LuaN1aoAgent, NeuroSploit | Procure cadeias correlacionadas por origem, sessão ou identidade; uma chamada isolada de scanner diz pouco. Strix, Cairn, AIDA, Z3r0 e REDCELL não deixam marca própria no alvo. |
| Auditoria de código | AutoCVE, DeepAudit, open-kritt | Não tocam o alvo online (DeepAudit é exceção: o agente de verificação manda requisições HTTP à URL informada). O console exposto é risco para o operador: guarda código e achados. |
| Pós-exploração e C2 | Viper, CyberStrikeAI, Decepticon, REDCELL, AgenticPentest, NeuroSploit, FORANG | Correlacione listeners, reverse shells, sessões Meterpreter/Sliver/Havoc, túneis (ngrok, chisel) e egress. A presença do framework não indica o atacante. |
| Painel separado dos workers | Strix, AIRecon (só o SearXNG aparece), sapper-v2 | O painel exposto prova superfície administrativa; os scans podem sair de outros endereços. |

Marcadores próprios que valem caça, todos perecíveis (regra Sigma [det-ai-048](../detections/sigma/det-ai-048-artex-self-declared-pentest-web.yml)): `norma/0.4`, `artex-enrich/`, `scopeweaver-selfupdate`, `pojun-selfupdate`, `YCode-recon/`, `FORANG-DirScan`, `CyberStrikeAI-WebShell/`, `:OSPROBE_` em processo filho de servidor web e persistência `SystemUpdate` / `com.apple.systemupdate` (CyberStrikeAI, [det-ai-066](../detections/sigma/det-ai-066-cyberstrikeai-webshell-osprobe.yml)), `HexStrike-HTTP-Framework/`, `NeuroSploit`, `T3MP3ST`, Host sob `poison.test` e arquivos `cs_<canary>` (CyberStrike), IDs de intent `iNNNN`.

## Indicadores históricos (para retro-hunt)

[`detections/iocs/agentic-frameworks-historical.csv`](../detections/iocs/agentic-frameworks-historical.csv) reúne 152 indicadores, conferidos nos originais entre 02 e 06/12/2026: FBI FLASH-20261113-001 (ARTEX: Coreia do Sul, ConnectWise e o domínio `xcai[.]pro`), Microsoft (Storm-3358 e o console CyberStrikeAI da intrusão no provedor, `2[.]26[.]80[.]51` / `internet-money[.]xyz`, que depois virou um ARTEX rebatizado "Hounded"), Elastic (servidores CyberStrikeAI) Unit 42 (hashes das seis builds da Neural Override, RAT que pede ao LLM a próxima ação), StepSecurity (MIOU), Sophos CTU (dois hosts da campanha financeira do ARTEX), FBI PSA I-120526-PSA (102 IPs sem contexto por endereço) e Arctic Wolf (sete IPs por framework e dois serviços de callback). A [central de inteligência](pt-BR/CENTRAL-INTELIGENCIA-AGENTICA.md) separa os indicadores por família. Endereços e domínios estão defanged; hashes SHA-256 vão como estão. O próprio FBI avisa que IPs de nuvem e VPN mudam de dono: use para retro-hunt dentro da janela de atividade, nunca como bloqueio automático.

Ao conferir, três endereços de uma compilação de terceiros estavam errados. Os valores corretos são os do original: `199.19.95[.]66`, `31.77.229[.]35` e `85.11.167[.]52`. Na consulta KQL do post da Microsoft sobre o Storm-3358, um endereço aparece como `178.15.54.129`, enquanto a tabela de indicadores do mesmo post traz `178.16.54[.]129`: use o da tabela.

Listas vivas de consoles expostos (atualizadas todo dia, não são lista de atacantes): [ips.txt](https://offensive.agency/api/ips.txt), [domains.txt](https://offensive.agency/api/domains.txt), [hosts.csv](https://offensive.agency/api/hosts.csv), [hosts.json](https://offensive.agency/api/hosts.json). `scripts/offensive_agency_sync.py --export <pasta>` baixa tudo e separa os IPs de frente de CDN, que nunca devem ser bloqueados.

## Links de pesquisa

**Relatórios primários sobre uso em intrusão**
- FBI FLASH-20261113-001, ARTEX: <https://www.ic3.gov/CSA/2026/261113.pdf>
- GTIG, limiar da atividade agêntica: <https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold>
- Microsoft, o que o defensor precisa saber sobre o ARTEX: <https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/>
- Microsoft, Storm-3358: <https://www.microsoft.com/en-us/security/blog/2026/11/06/artex-abuse-expands-as-cybercriminals-target-financial-sector/>
- Elastic, cinco frameworks: <https://www.elastic.co/security-labs/threat-command/agentic-offensive-frameworks-detection-artex>
- Elastic, intrusão CyberStrikeAI na AWS: <https://www.elastic.co/security-labs/threat-command/cyberstrikeai-aws-cloudtrail-intrusion>
- Wiz, ataques agênticos em campo: <https://www.wiz.io/blog/agentic-attacks-artex-offensive-ai-frameworks>
- Wiz, IDs de intent: <https://www.wiz.io/blog/agentic-offensive-frameworks-intent-ids-artex-cairn>
- CrowdStrike, finanças sul-coreanas: <https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/>
- CERT-EU: <https://www.cert.europa.eu/blog/from-penetration-testing-to-cyber-threat-beware-of-artex>
- Endor Labs, GHSA-9fqx-7xv3-gj58 (o alvo ataca o agente): <https://www.endorlabs.com/learn/aartex-ai-pentest-agent-prompt-injection-rce-ghsa-9fqx-7xv3-gj58>

**Detecção pronta**
- ThreatDefence agentic-attack-detections (`ECO-127`; regras Elastic chegam desligadas e o PCAP do ARTEX é sintético): <https://github.com/ThreatDefence/agentic-attack-detections>
- Mapa regra a regra no repositório: [ARTEX-DETECTION-MAP.md](ARTEX-DETECTION-MAP.md)

**Rastreadores de exposição**
- offensive.agency: <https://offensive.agency> · SGITF: <https://sgitf.org/agents>

**Ainda não lido no original:** alerta da CISA de 30/11 (HTTP 403; `RQ-DOS-20261202-01`).

## Monitorados sem host exposto

O rastreador também procura estes projetos, sem nenhum host reconhecido em 02/12/2026. Isso só quer dizer que a busca não achou instância exposta, e não que ninguém usa: CAI Shannon Nebula PentestAgent hackingBuddyGPT PentestGPT AutoPentester VulnBot MAPTA RAPTOR Agentic Bug Hunter pentest-ai-agents pentest-ai PentesterFlow Pentest Agent Suite DarkMoon Cain Vigilo 0security numasec KaliGPT Mitsu Zen-AI-Pentest Pentest Harness cyber-harness Vibe Pentest Apex Custom AI Agent (burp-ai-agent) MCP Kali Server MCP for Security Blitz Strike HexStrike RedTeam codex-redteam-mode ARIA-X LazyOwn claude-red Guardian Cybermes Clearwing Pentest Copilot BreachWeave Cyber-AutoAgent CHYing-agent ARTEMIS CTF Agent OpenHack RedAI Cochise H-Pentest Agent Zero Sage Virga Incalmo Deadend CLI Echidna Ares WebKiller AutoRedTeam-Orchestrator ZimZilla LinkSec·AutoTest AI RedAgent HannibalBB Watchtower Netwala MCP Deep Eye BruteForceAI AutoPentestX HackerAI CVEngine Flounder AgentHound Halberd BlacksmithAI Crossbow AI-OPS AI-VAPT Syd pwner ARACNE Cyber-AutoAgent-ng Claude-BugHunter HackSkills MetasploitMCP Transilience Community Tools Claude Code CyberSecurity Skills BloodHound-MCP AutoPentest-AI red-run SecSkills pentest-mcp pentestMCP Bolt Caldera MCP Plugin operant-mcp Villager Rook AgntX-Hunter RedStrike AI HunterX Insomnia MCP ARTEX MCP PentestLLM Oathbreaker.

Fonte da lista: <https://sgitf.org/agents/tools>.
