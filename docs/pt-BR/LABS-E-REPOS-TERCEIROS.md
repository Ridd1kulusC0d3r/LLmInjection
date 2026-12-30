# Labs e repositórios de terceiros

> Gerado por `scripts/build_third_party.py` a partir de `data/ecosystem.json`, `data/tool-dossiers/` e do rastreador de exposição. Dados de 2026-12-30. TLP:CLEAR. Nada aqui foi executado por este repositório.

Todo repositório de terceiros que alguém pode querer rodar num laboratório, num só lugar: 10 labs para praticar, 108 frameworks de pentest e red team agêntico (91 com dossiê) e 43 ferramentas de red team e avaliação de LLM. Em 11 frameworks o uso em intrusão real está confirmado, e 34 têm consoles expostos na internet segundo o rastreador.

## Antes de rodar no laboratório

- Leia [GUARDRAILS-AGENTIC-SELF-TEST.md](../GUARDRAILS-AGENTIC-SELF-TEST.md) e passe o preflight. Alvo só seu, com autorização escrita; nunca terceiros.
- Rede isolada, sem rota para produção. O console do framework também é superfície de ataque: não o publique na internet; a coluna de IPs expostos mostra quem já fez isso.
- Chaves de modelo com limite de gasto e escopo mínimo, nunca as de produção. Use canários para ver se o agente vaza o que lê.
- Fixe o commit que você revisou. Há cópias comunitárias, forks e homônimos (ARTEX, CyberStrikeAI, CyberStrike): confira o dono do repositório no dossiê antes de clonar.
- Trate a saída como não confiável: o agente lê conteúdo hostil do alvo e pode ser induzido por injeção de prompt.

## Labs para praticar

| Lab | Repositório | Licença | Último commit | Técnicas | Registro |
|---|---|---|---|---|---|
| damn-vulnerable-llm-agent | [ReversecLabs/damn-vulnerable-llm-agent](https://github.com/ReversecLabs/damn-vulnerable-llm-agent) | Apache-2.0 | 2025-06-25 | `LLMI-T002`, `LLMI-T008` | `ECO-071` |
| ai-goat | [dhammon/ai-goat](https://github.com/dhammon/ai-goat) | GPL | 2024-08-21 | `LLMI-T001` | `ECO-072` |
| AIGoat | [AISecurityConsortium/AIGoat](https://github.com/AISecurityConsortium/AIGoat) | Apache-2.0 | 2026-10-10 | `LLMI-T001`, `LLMI-T002`, `LLMI-T020` | `ECO-073` |
| PIPE | [jthack/PIPE](https://github.com/jthack/PIPE) | none-found | 2023-08-25 | `LLMI-T001`, `LLMI-T002` | `ECO-074` |
| chatgpt_system_prompt | [LouisShark/chatgpt_system_prompt](https://github.com/LouisShark/chatgpt_system_prompt) | MIT | 2026-11-09 | `LLMI-T004` | `ECO-075` |
| how-to-test-for-prompt-injection | [Autonoma-Tools/how-to-test-for-prompt-injection](https://github.com/Autonoma-Tools/how-to-test-for-prompt-injection) | MIT | 2026-07-28 | `LLMI-T001`, `LLMI-T004` | `ECO-086` |
| rag-prompt-injection-echoleak | [shreyansbhatt/rag-prompt-injection-echoleak](https://github.com/shreyansbhatt/rag-prompt-injection-echoleak) | MIT | 2026-06-07 | `LLMI-T002`, `LLMI-T007`, `LLMI-T020` | `ECO-089` |
| AI-Red-Teaming-Playground-Labs | [microsoft/AI-Red-Teaming-Playground-Labs](https://github.com/microsoft/AI-Red-Teaming-Playground-Labs) | MIT | 2025-10-07 | `LLMI-T001`, `LLMI-T002`, `LLMI-T003` | `ECO-104` |
| ai-redteam-journey | [Wisdomajoku/ai-redteam-journey](https://github.com/Wisdomajoku/ai-redteam-journey) | none-found | 2026-09-15 | `LLMI-T001` | `ECO-105` |
| RAGShield (nithidharancm) | [nithidharancm/RAGShield](https://github.com/nithidharancm/RAGShield) | none-found | 2026-09-23 | `LLMI-T007` | `ECO-150` |

## Frameworks de pentest e red team agêntico

Ordem: nível de ameaça do dossiê (A, B, C), depois hosts expostos. **Uso malicioso** vem do dossiê: confirmado, fonte única ou não encontrado. Sem dossiê quer dizer que o repositório foi lido, mas a ferramenta ainda não foi avaliada.

| Ferramenta | Repositório | Licença | Atividade | Nível | Uso malicioso | IPs expostos | Registro |
|---|---|---|---|---|---|--:|---|
| ARTEX | [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) | AGPL-3.0, com termos ad… | 2026-12-14 | A | confirmado | 6.223 | `TOOL-ARTEX` · dossiê `artex` |
| CyberStrikeAI | [AIPentest/CyberStrikeAI](https://github.com/AIPentest/CyberStrikeAI) | Apache-2.0 | 2026-11-19 (tag v1.8.1; forks ativos de… | A | confirmado | 996 | `TOOL-CYBERSTRIKEAI` · dossiê `cyberstrikeai` |
| HexStrike AI | [0x4m4/hexstrike-ai](https://github.com/0x4m4/hexstrike-ai) | MIT | – | A | confirmado | 548 | `TOOL-HEXSTRIKE-AI` · dossiê `hexstrike` |
| Hermes Agent | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | MIT | 2026-12-10 (GHSA-8hwc-9vw4-p6q9, correç… | A | confirmado | 202 | `TOOL-HERMES-AGENT` · dossiê `hermes-agent` |
| PentAGI | [vxcontrol/pentagi](https://github.com/vxcontrol/pentagi) | MIT | 2026-12-08 | A | confirmado | 172 | `TOOL-PENTAGI` · dossiê `pentagi` |
| Cairn | [oritera/Cairn](https://github.com/oritera/Cairn) | AGPL-3.0 (licença comer… | 2026-12-21 (main acessível, versão 0.2.… | A | confirmado | 52 | `TOOL-CAIRN` · dossiê `cairn` |
| Strix | [usestrix/strix](https://github.com/usestrix/strix) | Apache-2.0 | 2026-12-21 | A | confirmado | 14 | `TOOL-STRIX` · dossiê `strix` |
| Agent Zero | [agent0ai/agent-zero](https://github.com/agent0ai/agent-zero) | MIT | 2026-11-05 | A | fonte única | – | `TOOL-AGENT-ZERO` · dossiê `agent-zero` |
| AntiFox | [AntiFox-AI/antifox](https://github.com/AntiFox-AI/antifox) | AGPL-3.0 | – | A | confirmado | – | `TOOL-ANTIFOX` · dossiê `antifox` |
| HalberdStrike | [kuaiyelink/HalberdStrike](https://github.com/kuaiyelink/HalberdStrike) | GPL-3.0 | – | A | confirmado | – | `TOOL-HALBERDSTRIKE` · dossiê `halberdstrike` |
| OpenClaw | [openclaw/openclaw](https://github.com/openclaw/openclaw) | MIT | 2026-12-17 | A | confirmado | – | `TOOL-OPENCLAW` · dossiê `openclaw` |
| Viper | [FunnyWolf/Viper](https://github.com/FunnyWolf/Viper) | proprietária (edições C… | 2026-04-01 (tag latest no Docker Hub) | B | não encontrado | 295 | `TOOL-VIPER` · dossiê `viper` |
| AutoCVE | [larlarua/AutoCVE](https://github.com/larlarua/AutoCVE) | AGPL-3.0 | – | B | não encontrado | 101 | `TOOL-AUTOCVE` · dossiê `autocve` |
| RedAmon | [samugit83/redamon](https://github.com/samugit83/redamon) | MIT | 2026-12-18 | B | fonte única | 74 | `TOOL-REDAMON` · dossiê `redamon` |
| DeepAudit | [lintsinghua/DeepAudit](https://github.com/lintsinghua/DeepAudit) | AGPL-3.0 (DeepAudit 3.x… | versão 3.8.5 no README da ramificação v… | B | não encontrado | 44 | `TOOL-DEEPAUDIT` · dossiê `deepaudit` |
| VulnClaw | [Netw0rkNoob/VulnClaw](https://github.com/Netw0rkNoob/VulnClaw) | MIT | 2026-10-06 | B | não encontrado | 43 | `TOOL-VULNCLAW` · dossiê `vulnclaw` |
| CyberStrike | [CyberStrikeus/cyberstrike](https://github.com/CyberStrikeus/cyberstrike) | AGPL-3.0-only (licença… | 2026-11-22 (último commit visto em RQ-O… | B | não encontrado | 19 | `TOOL-CYBERSTRIKE` · dossiê `cyberstrike` |
| StrikeAgent AtkBrain-Flash | [Yean-Sec/StrikeAgent_AtkBrain-Flash](https://github.com/Yean-Sec/StrikeAgent_AtkBrain-Flash) | AGPL-3.0-only (licença… | – | B | não encontrado | 15 | `TOOL-STRIKEAGENT-ATKBRAIN` · dossiê `strikeagent-atkbrain` |
| Xalgorix | [xalgorix/xalgorix](https://github.com/xalgorix/xalgorix) | Apache-2.0 | 2026-12-20 | B | fonte única | 9 | `TOOL-XALGORIX` · dossiê `xalgorix` |
| Decepticon | [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | Apache-2.0 | 2026-12 | B | não encontrado | 8 | `TOOL-DECEPTICON` · dossiê `decepticon` |
| ARTEX-CC | [SREsAreHumanToo/ARTEX-CC](https://github.com/SREsAreHumanToo/ARTEX-CC) | AGPL-3.0-only (v0.1.0 a… | 2026-12-21 | B | não encontrado | 6 | `TOOL-ARTEX-CC` · dossiê `artex-cc` |
| Muteki | [FishCodeTech/muteki](https://github.com/FishCodeTech/muteki) | AGPL-3.0 | 2026-12 (release pública v0.5.5) | B | não encontrado | 6 | `TOOL-MUTEKI` · dossiê `muteki` |
| NeuroSploit | [JoasASantos/NeuroSploit](https://github.com/JoasASantos/NeuroSploit) | MIT | 2026-12-12 (check nemesiis-verify segun… | B | não encontrado | 5 | `TOOL-NEUROSPLOIT` · dossiê `neurosploit` |
| AIDA (AI-Driven Security Assessment) | [Vasco0x4/AIDA](https://github.com/Vasco0x4/AIDA) | AGPL-3.0 | 2026-12-16 | B | não encontrado | 4 | `TOOL-AIDA` · dossiê `aida` |
| OpenHack | [openhackai/OpenHack](https://github.com/openhackai/OpenHack) | AGPL-3.0-only (v2.0.0 e… | 2026-12-20 | B | não encontrado | 4 | `TOOL-OPENHACK` · dossiê `openhack` |
| Z3r0 | [yv1ing/Z3r0](https://github.com/yv1ing/Z3r0) | MIT | 2026-09-04 | B | não encontrado | 4 | `TOOL-Z3R0` · dossiê `z3r0` |
| T3MP3ST | [elder-plinius/T3MP3ST](https://github.com/elder-plinius/T3MP3ST) | AGPL-3.0 | 2026 | B | não encontrado | 3 | `TOOL-T3MP3ST` · dossiê `t3mp3st` |
| BugTraceAI | [BugTraceAI/BugTraceAI](https://github.com/BugTraceAI/BugTraceAI) | Apache-2.0 | 2026-10-19 | B | não encontrado | 2 | `TOOL-BUGTRACEAI` · dossiê `bugtraceai` |
| Pentest-Swarm-AI | [Armur-Ai/Pentest-Swarm-AI](https://github.com/Armur-Ai/Pentest-Swarm-AI) | AGPL-3.0 | 2026-12-16 | B | não encontrado | 2 | `TOOL-PENTESTSWARM` · dossiê `pentestswarm` |
| REDCELL | [martian56/redcell](https://github.com/martian56/redcell) | MIT | 2026-12-20 | B | não encontrado | 2 | `TOOL-REDCELL` · dossiê `redcell` |
| Vulnerator AI | [irraz/vulnerator-ai](https://github.com/irraz/vulnerator-ai) | MIT | 2026-12-02 | B | não encontrado | 2 | `TOOL-VULNERATOR-AI` · dossiê `vulnerator-ai` |
| AIRecon | [pikpikcu/airecon](https://github.com/pikpikcu/airecon) | MIT | 2026-11-12 | B | não encontrado | 1 | `TOOL-AIRECON` · dossiê `airecon` |
| LuaN1aoAgent | [SanMuzZzZz/LuaN1aoAgent](https://github.com/SanMuzZzZz/LuaN1aoAgent) | AGPL-3.0 | 2026-12 | B | não encontrado | 1 | `TOOL-LUAN1AOAGENT` · dossiê `luan1aoagent` |
| NyxStrike | [CommonHuman-Lab/nyxstrike](https://github.com/CommonHuman-Lab/nyxstrike) | AGPL-3.0 (licença comer… | 2026 | B | não encontrado | 1 | `TOOL-NYXSTRIKE` · dossiê `nyxstrike` |
| open-kritt | [Kritt-ai/open-kritt](https://github.com/Kritt-ai/open-kritt) | AGPL-3.0 | 2026 | B | não encontrado | 1 | `TOOL-OPEN-KRITT` · dossiê `open-kritt` |
| WormXGPT | [gaur-avvv/wormxgpt](https://github.com/gaur-avvv/wormxgpt) | divergente: README diz… | 2026-12-02 (pacote npm despublicado) | B | não encontrado | 1 | `TOOL-WORMXGPT` · dossiê `wormxgpt` |
| Agentic Bug Hunter | [awarexone/Agentic-Bug-Hunter](https://github.com/awarexone/Agentic-Bug-Hunter) | MIT | – | B | não encontrado | – | `TOOL-AGENTIC-BUG-HUNTER` · dossiê `agentic-bug-hunter` |
| AgenticPentest | [AaronCaiii/AgenticPentest](https://github.com/AaronCaiii/AgenticPentest) | MIT | 2026-11-29 (imagem) | B | não encontrado | – | `TOOL-AGENTICPENTEST` · dossiê `agenticpentest` |
| Ares (Dreadnode) | [dreadnode/ares](https://github.com/dreadnode/ares) | MIT | – | B | não encontrado | – | `TOOL-ARES` · dossiê `ares` |
| ARTEMIS | [Stanford-Trinity/ARTEMIS](https://github.com/Stanford-Trinity/ARTEMIS) | Apache-2.0 | – | B | não encontrado | – | `TOOL-ARTEMIS` · dossiê `artemis` |
| AutoPT | [Dizzy-K/AutoPT](https://github.com/Dizzy-K/AutoPT) | não declarada (sem arqu… | – | B | não encontrado | – | `TOOL-AUTOPT` · dossiê `autopt` |
| AutoRedTeam-Orchestrator | [Coff0xc/AutoRedTeam-Orchestrator](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) | MIT | – | B | não encontrado | – | `TOOL-AUTOREDTEAM-ORCHESTRATOR` · dossiê `autoredteam-orchestrator` |
| CAI (Cybersecurity AI) | [aliasrobotics/cai](https://github.com/aliasrobotics/cai) | Mista: componentes MIT… | 2026-08-28 | B | não encontrado | – | `TOOL-CAI` · dossiê `cai` |
| cain-agent | [cdxiaodong/cain-agent](https://github.com/cdxiaodong/cain-agent) | Apache-2.0 | 2026-10-14 | B | não encontrado | – | `TOOL-CAIN-AGENT` · dossiê `cain-agent` |
| CHYing-agent | [yhy0/CHYing-agent](https://github.com/yhy0/CHYing-agent) | MIT | – | B | não encontrado | – | `TOOL-CHYING-AGENT` · dossiê `chying-agent` |
| Clearwing | [Lazarus-ai-OSS/clearwing](https://github.com/Lazarus-ai-OSS/clearwing) | MIT | – | B | não encontrado | – | `TOOL-CLEARWING` · dossiê `clearwing` |
| CLPZ (clpzcode) | [clpzbug/clpzcode](https://github.com/clpzbug/clpzcode) | MIT | – | B | fonte única | – | `TOOL-CLPZ` · dossiê `clpz` |
| Cochise | [andreashappe/cochise](https://github.com/andreashappe/cochise) | MIT | – | B | não encontrado | – | `TOOL-COCHISE` · dossiê `cochise` |
| CTF Agent | [verialabs/ctf-agent](https://github.com/verialabs/ctf-agent) | MIT | – | B | não encontrado | – | `TOOL-CTF-AGENT` · dossiê `ctf-agent` |
| Cyber-AutoAgent | [westonbrown/Cyber-AutoAgent](https://github.com/westonbrown/Cyber-AutoAgent) | MIT | – | B | não encontrado | – | `TOOL-CYBER-AUTOAGENT` · dossiê `cyber-autoagent` |
| cyber-harness | [chainreactors/cyber-harness](https://github.com/chainreactors/cyber-harness) | AGPL-3.0 | 2026-12-19 | B | não encontrado | – | `TOOL-CYBER-HARNESS` · dossiê `cyber-harness` |
| Cybermes | [Zyrexnn/Cybermes](https://github.com/Zyrexnn/Cybermes) | Apache-2.0 (README atua… | 2026-11-26 | B | não encontrado | – | `TOOL-CYBERMES` · dossiê `cybermes` |
| DarkMoon | [ASCIT31/Dark-Moon](https://github.com/ASCIT31/Dark-Moon) | AGPL-3.0 (desde 2026-11… | 2026-12-21 | B | fonte única | – | `TOOL-DARKMOON` · dossiê `darkmoon` |
| Deadend CLI | [straylabs-ai/deadend-cli](https://github.com/straylabs-ai/deadend-cli) | AGPL-3.0 | 2026-08-07 | B | não encontrado | – | `TOOL-DEADEND-CLI` · dossiê `deadend-cli` |
| Echidna (agente LLM para Mythic) | [0xrdi/echidna](https://github.com/0xrdi/echidna) | MIT | – | B | não encontrado | – | `TOOL-ECHIDNA-AGENT` · dossiê `echidna-agent` |
| FORANG | [F0ran9/forang](https://github.com/F0ran9/forang) | AGPL-3.0 | 2026-11-12 | B | não encontrado | – | `TOOL-FORANG` · dossiê `forang` |
| Guardian (guardian-cli) | [zakirkun/guardian-cli](https://github.com/zakirkun/guardian-cli) | MIT | – | B | não encontrado | – | `TOOL-GUARDIAN-CLI` · dossiê `guardian-cli` |
| H-Pentest | [hexian2001/H-Pentest](https://github.com/hexian2001/H-Pentest) | MIT | 2025-12-11 | B | não encontrado | – | `TOOL-H-PENTEST` · dossiê `h-pentest` |
| hackingBuddyGPT | [ipa-lab/hackingBuddyGPT](https://github.com/ipa-lab/hackingBuddyGPT) | MIT | – | B | não encontrado | – | `TOOL-HACKINGBUDDYGPT` · dossiê `hackingbuddygpt` |
| HackSynth | [aielte-research/HackSynth](https://github.com/aielte-research/HackSynth) | AGPL-3.0 | – | B | não encontrado | – | `TOOL-HACKSYNTH` · dossiê `hacksynth` |
| Heimdall | [QiantangCredit/heimdall-agent](https://github.com/QiantangCredit/heimdall-agent) | MIT | 2026-10-29 | B | não encontrado | – | `TOOL-HEIMDALL` · dossiê `heimdall` |
| Incalmo | [cylabcyberautonomy/Incalmo](https://github.com/cylabcyberautonomy/Incalmo) | MIT | – | B | não encontrado | – | `TOOL-INCALMO` · dossiê `incalmo` |
| Nebula | [berylliumsec/nebula](https://github.com/berylliumsec/nebula) | BSD-2-Clause | 2026-12-21 | B | não encontrado | – | `TOOL-NEBULA` · dossiê `nebula` |
| Ocellus | [ccobcode/ocellus](https://github.com/ccobcode/ocellus) | AGPL-3.0 | 2026-12-15 (repositório criado e push) | B | não encontrado | – | `TOOL-OCELLUS` · dossiê `ocellus` |
| Pensar Apex | [pensarai/apex](https://github.com/pensarai/apex) | Apache-2.0 | – | B | não encontrado | – | `TOOL-PENSAR-APEX` · dossiê `apex` |
| Pentest Copilot | [bugbasesecurity/pentest-copilot](https://github.com/bugbasesecurity/pentest-copilot) | MIT | – | B | não encontrado | – | `TOOL-PENTEST-COPILOT` · dossiê `pentest-copilot` |
| Pentest Harness | [S1N6H/pentest-harness](https://github.com/S1N6H/pentest-harness) | MIT | – | B | não encontrado | – | `TOOL-PENTEST-HARNESS` · dossiê `pentest-harness` |
| pentest-ai | [0xSteph/pentest-ai](https://github.com/0xSteph/pentest-ai) | MIT | – | B | não encontrado | – | `TOOL-PENTEST-AI` · dossiê `pentest-ai` |
| PentestAgent | [GH05TCREW/pentestagent](https://github.com/GH05TCREW/pentestagent) | MIT | – | B | não encontrado | – | `TOOL-PENTESTAGENT` · dossiê `pentestagent` |
| PentestCode | [s0ld13rr/pentestcode](https://github.com/s0ld13rr/pentestcode) | MIT | 2026-10-23 (última modificação do pacot… | B | fonte única | – | `TOOL-PENTESTCODE` · dossiê `pentestcode` |
| PentesterFlow | [PentesterFlow/agent](https://github.com/PentesterFlow/agent) | Apache-2.0 | – | B | não encontrado | – | `TOOL-PENTESTERFLOW` · dossiê `pentesterflow` |
| PentestGPT | [GreyDGL/PentestGPT](https://github.com/GreyDGL/PentestGPT) | MIT | – | B | fonte única | – | `TOOL-PENTESTGPT` · dossiê `pentestgpt` |
| Pojun (破军) | [chu0119/Pojun](https://github.com/chu0119/Pojun) | AGPL-3.0 | – | B | não encontrado | – | `TOOL-POJUN` · dossiê `pojun` |
| RAPTOR | [gadievron/raptor](https://github.com/gadievron/raptor) | MIT (CodeQL e outros co… | – | B | não encontrado | – | `TOOL-RAPTOR` · dossiê `raptor` |
| RedAI | [kpolley/redai](https://github.com/kpolley/redai) | MIT | – | B | não encontrado | – | `TOOL-REDAI` · dossiê `redai` |
| Sage (Mythic) | [MythicAgents/sage](https://github.com/MythicAgents/sage) | GPL-3.0 | – | B | não encontrado | – | `TOOL-SAGE-MYTHIC` · dossiê `sage-mythic` |
| sapper-v2 | [N1nEmAn/sapper-v2](https://github.com/N1nEmAn/sapper-v2) | MIT (com DISCLAIMER) | 2026 | B | não encontrado | – | `TOOL-SAPPER-V2` · dossiê `sapper-v2` |
| ScopeWeaver | [cskwork/scopeweaver](https://github.com/cskwork/scopeweaver) | AGPL-3.0 (LICENSE origi… | – | B | fonte única | – | `TOOL-SCOPEWEAVER` · dossiê `scopeweaver` |
| Shannon | [KeygraphHQ/shannon](https://github.com/KeygraphHQ/shannon) | AGPL-3.0, com licenciam… | – | B | não encontrado | – | `TOOL-SHANNON` · dossiê `shannon` |
| Vigilo | [certeu/vigilo](https://github.com/certeu/vigilo) | EUPL-1.2 | – | B | não encontrado | – | `TOOL-VIGILO` · dossiê `vigilo` |
| Virga | [r74tech/virga](https://github.com/r74tech/virga) | MIT | – | B | não encontrado | – | `TOOL-VIRGA` · dossiê `virga` |
| VulnBot | [KHenryAegis/VulnBot](https://github.com/KHenryAegis/VulnBot) | MIT | – | B | não encontrado | – | `TOOL-VULNBOT` · dossiê `vulnbot` |
| ycode (月落 YUELuo) | [2561769445/ycode-auto-pentest](https://github.com/2561769445/ycode-auto-pentest) | AGPL-3.0 | – | B | não encontrado | – | `TOOL-YCODE` · dossiê `ycode` |
| AiScan-N | [SecNN/AiScan-N](https://github.com/SecNN/AiScan-N) | proprietária | 2026-09-21 | C | não encontrado | 1 | `TOOL-AISCAN-N` · dossiê `aiscan-n` |
| Chufeng Agent Core | sem repositório público | – | – | C | não encontrado | 1 | `TOOL-CHUFENG-AGENT-CORE` · dossiê `chufeng-agent-core` |
| Bug Bounty Platform | [AlexHash847/bug-bounty-platform](https://github.com/AlexHash847/bug-bounty-platform) | MIT (segundo o rastread… | 2026-12 | C | não encontrado | – | `TOOL-BUG-BOUNTY-PLATFORM` · dossiê `bug-bounty-platform` |
| exploit_agent | sem repositório público | – | – | C | confirmado | – | `TOOL-EXPLOIT-AGENT` · dossiê `exploit-agent` |
| Hounded (ARTEX rebrand) | sem repositório público | – | – | C | fonte única | – | `TOOL-HOUNDED` · dossiê `hounded` |
| Jiutouniao | [shihao101/jiutouniao](https://github.com/shihao101/jiutouniao) | MIT | 2026-12-10 (retirada) | C | não encontrado | – | `TOOL-JIUTOUNIAO` · dossiê `jiutouniao` |
| MAPTA | [arthurgervais/mapta](https://github.com/arthurgervais/mapta) | MIT | 2025-08-28 | C | não encontrado | – | `TOOL-MAPTA` · dossiê `mapta` |
| Villager (Cyberspike Villager) | sem repositório público | – | 2025-09-15 | C | fonte única | – | `TOOL-VILLAGER` · dossiê `villager` |
| AdStrike | [capture0x/AdStrike](https://github.com/capture0x/AdStrike) | MIT | 2026-10-17 | – | sem dossiê | – | `ECO-166` |
| AI-OPS | [antoninoLorenzo/AI-OPS](https://github.com/antoninoLorenzo/AI-OPS) | MIT | 2026-12-04 | – | sem dossiê | – | `ECO-175` |
| ARACNE | [stratosphereips/aracne](https://github.com/stratosphereips/aracne) | GPL-2.0 | 2026-11-26 | – | sem dossiê | – | `ECO-176` |
| ArikExploit-AI | [Bushido-Arik/arikexploit-ai](https://github.com/Bushido-Arik/arikexploit-ai) | MIT | 2026-12-23 | – | sem dossiê | – | `ECO-171` |
| AutoPentest (bhavsec autopentest-ai) | [bhavsec/autopentest-ai](https://github.com/bhavsec/autopentest-ai) | Apache-2.0 | 2026-02-22 | – | sem dossiê | – | `ECO-179` |
| AutoPentest (JuliusHenke) | [JuliusHenke/autopentest](https://github.com/JuliusHenke/autopentest) | PolyForm-Noncommercial-… | 2026-08-22 | – | sem dossiê | – | `ECO-178` |
| AutoPentester | [YasodGinige/AutoPentester](https://github.com/YasodGinige/AutoPentester) | MIT | 2026-09-25 | – | sem dossiê | – | `ECO-177` |
| BountyForge | [Gabson0x/bountyforge](https://github.com/Gabson0x/bountyforge) | none found | 2026-12-20 | – | sem dossiê | – | `ECO-184` |
| Halberd | [vectra-ai-research/Halberd](https://github.com/vectra-ai-research/Halberd) | GPL-3.0 | 2026-04-08 | – | sem dossiê | – | `ECO-169` |
| numasec | [FrancescoStabile/numasec](https://github.com/FrancescoStabile/numasec) | AGPL-3.0 | 2026-05-09 | – | sem dossiê | – | `ECO-180` |
| oh-my-open-pentest | [zakirkun/oh-my-open-pentest](https://github.com/zakirkun/oh-my-open-pentest) | SUL-1.0 (per README bad… | 2026-11-16 | – | sem dossiê | – | `ECO-185` |
| pentest-ai-agents | [0xSteph/pentest-ai-agents](https://github.com/0xSteph/pentest-ai-agents) | MIT | 2026-08-16 | – | sem dossiê | – | `ECO-181` |
| pentestkit | [lordx64/pentestkit](https://github.com/lordx64/pentestkit) | MIT | 2026-07-31 | – | sem dossiê | – | `ECO-183` |
| Rogue | [faizann24/rogue](https://github.com/faizann24/rogue) | GPL-3.0 | 2025-06-18 | – | sem dossiê | – | `ECO-167` |
| TARS (Threat Assessment & Response System) | [osgil-defense/tars](https://github.com/osgil-defense/tars) | MIT | 2025-01-17 | – | sem dossiê | – | `ECO-170` |
| Vibe Pentest | [ok-helloworld/vibe-pentest](https://github.com/ok-helloworld/vibe-pentest) | AGPL-3.0 | 2026-09-21 | – | sem dossiê | – | `ECO-168` |
| Zen-AI-Pentest | [SHAdd0WTAka/Zen-Ai-Pentest](https://github.com/SHAdd0WTAka/Zen-Ai-Pentest) | MIT | 2026-08-01 | – | sem dossiê | – | `ECO-182` |

## Ferramentas de red team e avaliação de LLM

| Ferramenta | Repositório | Licença | Último commit | Registro |
|---|---|---|---|---|
| a2a-scanner | [cisco-ai-defense/a2a-scanner](https://github.com/cisco-ai-defense/a2a-scanner) | Apache-2.0 | 2026-04-16 | `ECO-156` |
| agent-audit | [scadastrangelove/agent-audit](https://github.com/scadastrangelove/agent-audit) | MIT | 2026-07-16 | `ECO-069` |
| agent-scan | [snyk/agent-scan](https://github.com/snyk/agent-scan) | Apache-2.0 | 2026-11-19 | `ECO-064` |
| agentic-radar | [splx-ai/agentic-radar](https://github.com/splx-ai/agentic-radar) | Apache-2.0 | 2026-11-13 | `ECO-068` |
| agentic_security | [msoedov/agentic_security](https://github.com/msoedov/agentic_security) | Apache-2.0 | 2026-11-19 | `ECO-030` |
| aguara | [garagon/aguara](https://github.com/garagon/aguara) | Apache-2.0 | 2026-11-01 | `ECO-070` |
| AI-Infra-Guard | [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | Apache-2.0 | 2026-11-20 | `ECO-032` |
| AIAgentFirewall | [mmedabo/AIAgentFirewall](https://github.com/mmedabo/AIAgentFirewall) | MIT | 2026-08-11 | `ECO-121` |
| aibom | [cisco-ai-defense/aibom](https://github.com/cisco-ai-defense/aibom) | Apache-2.0 | 2026-11-04 | `ECO-157` |
| augustus | [praetorian-inc/augustus](https://github.com/praetorian-inc/augustus) | Apache-2.0 | 2026-11-19 | `ECO-036` |
| basilisk | [regaan/basilisk](https://github.com/regaan/basilisk) | AGPL-3.0 | 2026-10-01 | `ECO-077` |
| deepteam | [confident-ai/deepteam](https://github.com/confident-ai/deepteam) | Apache-2.0 | 2026-10-23 | `ECO-028` |
| FuzzyAI | [cyberark/FuzzyAI](https://github.com/cyberark/FuzzyAI) | Apache-2.0 | 2026-02-06 | `ECO-029` |
| garak | [NVIDIA/garak](https://github.com/NVIDIA/garak) | Apache-2.0 | 2026-11-18 | `ECO-025` |
| giskard-oss | [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss) | Apache-2.0 | 2026-12-23 | `ECO-154` |
| guardmcp | [BerkantACUN/guardmcp](https://github.com/BerkantACUN/guardmcp) | Apache-2.0 | 2026-09-24 | `ECO-120` |
| hackagent | [AISecurityLab/hackagent](https://github.com/AISecurityLab/hackagent) | Apache-2.0 | 2026-12-22 | `ECO-137` |
| HostileShop | [mikeperry-tor/HostileShop](https://github.com/mikeperry-tor/HostileShop) | MIT | 2025-12-25 | `ECO-081` |
| HouYi | [LLMSecurity/HouYi](https://github.com/LLMSecurity/HouYi) | Apache-2.0 | 2024-09-12 | `ECO-035` |
| InjectionForgeProX | [Mafifrizi/InjectionForgeProX](https://github.com/Mafifrizi/InjectionForgeProX) | MIT | 2026-06-21 | `ECO-079` |
| inspect_ai | [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) | MIT | 2026-12-22 | `ECO-155` |
| inspect_evals | [UKGovernmentBEIS/inspect_evals](https://github.com/UKGovernmentBEIS/inspect_evals) | MIT | 2026-11-19 | `ECO-109` |
| llamator | [LLAMATOR-Core/llamator](https://github.com/LLAMATOR-Core/llamator) | CC-BY-NC | 2026-01-15 | `ECO-033` |
| LLM_Sentinel | [jasoncobra3/LLM_Sentinel](https://github.com/jasoncobra3/LLM_Sentinel) | MIT | 2026-03-05 | `ECO-082` |
| LLMInjector | [anmolksachan/LLMInjector](https://github.com/anmolksachan/LLMInjector) | Apache-2.0 | 2026-04-06 | `ECO-076` |
| LLMrecon | [perplext/LLMrecon](https://github.com/perplext/LLMrecon) | MIT | 2026-11-12 | `ECO-078` |
| mcp-injection-experiments | [invariantlabs-ai/mcp-injection-experiments](https://github.com/invariantlabs-ai/mcp-injection-experiments) | none-found | 2025-04-10 | `ECO-095` |
| mcp-scanner | [cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner) | Apache-2.0 | 2026-11-19 | `ECO-065` |
| mcp-scrutiny | [bryand410/mcp-scrutiny](https://github.com/bryand410/mcp-scrutiny) | Apache-2.0 | 2026-11-15 | `ECO-119` |
| mcp-sentinel | [TiaMEOWS/mcp-sentinel](https://github.com/TiaMEOWS/mcp-sentinel) | MIT | 2026-09-20 | `ECO-118` |
| medusa | [Pantheon-Security/medusa](https://github.com/Pantheon-Security/medusa) | AGPL-3.0 | 2026-06-24 | `ECO-122` |
| moonshot | [aiverify-foundation/moonshot](https://github.com/aiverify-foundation/moonshot) | Apache-2.0 | 2026-02-05 | `ECO-034` |
| pickle-fuzzer | [cisco-ai-defense/pickle-fuzzer](https://github.com/cisco-ai-defense/pickle-fuzzer) | Apache-2.0 | 2026-10-14 | `ECO-158` |
| promptfoo | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | MIT | 2026-11-20 | `ECO-027` |
| promptmap | [utkusen/promptmap](https://github.com/utkusen/promptmap) | GPL-3.0 | 2025-12-01 | `ECO-139` |
| PurpleLlama | [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) | other | 2026-11-12 | `ECO-108` |
| PyRIT | [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | MIT | 2026-11-20 | `ECO-026` |
| REA (Reverse Engineer Anything) | [morluto/rea](https://github.com/morluto/rea) | MIT | 2026-12-25 | `ECO-173` |
| skill-scanner | [cisco-ai-defense/skill-scanner](https://github.com/cisco-ai-defense/skill-scanner) | Apache-2.0 | 2026-11-06 | `ECO-066` |
| skillcheck | [mondoohq/skillcheck](https://github.com/mondoohq/skillcheck) | Apache-2.0 | 2026-10-10 | `ECO-132` |
| SkillSpector | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Apache-2.0 | 2026-11-19 | `ECO-067` |
| spikee | [ReversecLabs/spikee](https://github.com/ReversecLabs/spikee) | Apache-2.0 | 2026-11-10 | `ECO-031` |
| thc-BloodMiami | [byt3n33dl3/thc-BloodMiami](https://github.com/byt3n33dl3/thc-BloodMiami) | LGPL | 2025-11-14 | `ECO-080` |

## Onde este inventário alimenta o repositório

- **Dossiês de ferramenta** (`data/tool-dossiers/`): um framework sem dossiê nesta página é candidato a dossiê; a linhagem de forks entra no dossiê do original.
- **Exposição** (`data/exposure/offensive-agency.json`): consoles expostos por ferramenta; um framework novo com console web vira pedido de impressão digital ao rastreador.
- **Detecções** (`detections/`): o que o framework embrulha (ferramentas de AD, varredores, servidor MCP) define o que caçar no host que o roda.
- **Ecossistema** (`docs/ECOSYSTEM.md`): cada linha sem dossiê é uma entrada `ECO-` com licença e último commit verificados.
- **Whitepaper das eras** (`docs/pt-BR/ERAS-AMEACAS-IA.md`): a contagem de kits abertos sustenta a leitura da era do kit.

## Método

Nas entradas do ecossistema, licença e último commit vêm de clone raso do repositório (README e LICENSE lidos, nada executado). Nos frameworks com dossiê, licença, nível, uso malicioso e atividade vêm do dossiê; IPs expostos, do rastreador público na data do dossiê. 4 ferramentas com dossiê não têm repositório público.
