# Agentic offensive frameworks: coverage gaps

Generated 2026-12-21 from 19 public catalogs of agentic offensive frameworks (AOFs), compared with the dossiers in `data/tool-dossiers/` and the tools in `data/tools.json`.

- Distinct frameworks across the catalogs: 185.
- Without a dossier or tool entry: 129.
- Repos below are as the catalogs give them; they were not opened, so nothing here is promoted to `data/`.
- Priority high: named in a malicious-use report or by two or more catalogs. Score ranks within a priority (10 per malicious-use report, 2 per threat-intel catalog, 1 per curated list, minus 3 for commercial products).
- Candidates with a malicious-use claim are also in `data/research-queue.json` (RQ-AOF-20261221-*).

## Catalogs

| Source | Publisher | Date | Names | Read in original |
|---|---|---|---|---|
| [SRC-THREATDEFENCE-AAD](https://github.com/ThreatDefence/agentic-attack-detections) | ThreatDefence (GitHub repo agentic-attack-detections, formerly artex-detections) | 2026-12-14 | 91 | sim |
| [SRC-HUNTIO-FIELDGUIDE](https://hunt.io/blog/hunting-ai-offensive-frameworks) | Hunt.io | 2026-12-16 | 30 | sim |
| [SRC-OPSWAT-2026-12-18](https://www.opswat.com/blog/agentic-offensive-frameworks-the-emerging-threat-landscape) | OPSWAT | 2026-12-18 | 40 | sim |
| [SRC-SEKOIA-AITW](https://ai-threat.watch/aof) | Sekoia (AI Threat Watch) | 2026-12-21 | 48 | sim |
| [SRC-GITGUARDIAN-BEYOND-ARTEX](https://dev.to/gitguardian/beyond-artex-45-agentic-attack-frameworks-what-they-hunt-for-and-how-to-find-them-4g6h) | GitGuardian (dev.to mirror of blog.gitguardian.com) | 2026-11-17 | 45 | sim |
| [SRC-OFFENSIVE-AGENCY](https://offensive.agency/) | offensive.agency (data by ONYPHE) | 2026-12-21 | 12 | sim |
| [SRC-ELASTIC-2026-11-13](https://www.elastic.co/security-labs/threat-command/agentic-offensive-frameworks-detection-artex) | Elastic Security Labs | 2026-11-13 | 16 | sim |
| [SRC-OKTA-2026-12-01](https://www.okta.com/blog/threat-intelligence/how-attackers-use-agentic-offensive-frameworks/) | Okta Threat Intelligence | 2026-12-01 | 6 | sim |
| [SRC-SOCRADAR-GLOSSARY](https://socradar.io/glossary/agentic-offensive-framework/) | SOCRadar | 2026-12-02 | 7 | sim |
| [SRC-CIS-MSISAC](https://www.cisecurity.org/insights/blog/the-rise-of-agentic-offensive-frameworks-in-threat-campaigns) | Center for Internet Security / MS-ISAC CTI | 2026-12 (u | 5 | sim |
| [SRC-SHADOWSERVER-LDS](https://letsdatascience.com/news/shadowserver-finds-4200-exposed-ai-attack-framework-servers-6a1c16da) | Shadowserver Foundation (via Let's Data Science coverage; primary report not rea | 2026-11-23 | 10 | não |
| [SRC-THREADLINQS-TL-2026-8907](https://intel.threadlinqs.com/threat/TL-2026-8907) | Threadlinqs (summarising Microsoft, 2026-12-21) | 2026-12-21 | 6 | sim |
| [SRC-ACRONIS-BOSSAI](https://www.acronis.com/en/tru/posts/bossai-inside-the-ai-attack-mesh-that-targeted-taiwans-emergency-services) | Acronis TRU (via secondary coverage; primary not read in full) | 2026-11-04 | 3 | não |
| [SRC-AWESOME-YETI791](https://github.com/Yeti-791/Awesome-Offensive-AI-Agentic-Landscape) | Yeti-791 (GitHub awesome list, partly Chinese) | 2026-11-25 | 60 | sim |
| [SRC-AWESOME-INSIDETRUST](https://github.com/insidetrust/awesome-ai-pentest) | insidetrust (GitHub awesome list) | 2026-11-27 | 50 | sim |
| [SRC-AWESOME-SKYVANGUARD](https://github.com/skyvanguard/awesome-ai-pentesting) | skyvanguard (GitHub awesome list) | 2026-12 | 46 | sim |
| [SRC-AWESOME-EVANTHOMASLUKE](https://github.com/EvanThomasLuke/Awesome-AI-Hacking-Agents) | EvanThomasLuke (GitHub awesome list) | 2026 (late | 94 | sim |
| [SRC-ARXIV-2604.05719](https://arxiv.org/html/2604.05719) | Peng et al., "Hackers or Hallucinators?" (arXiv) | 2026-04-07 | 11 | sim |
| [SRC-DEVTO-DARKMOON-FIELDGUIDE](https://dev.to/darkmoonx/open-source-autonomous-ai-pentesting-tools-in-2026-an-honest-field-guide-3ad0) | Mehdi Boutayeb (DarkMoon author), dev.to | 2026-07-13 | 9 | sim |

## Frameworks without coverage

| Framework | Kind | Priority | Score | Named by | Repo (as reported) |
|---|---|---|---|---|---|
| Agent Zero | general-agent | high | 16 | 3 | github[.]com/agent0ai/agent-zero |
| OpenClaw | general-agent | high | 14 | 2 |  |
| hackingBuddyGPT | research-prototype | high | 13 | 9 | github[.]com/ipa-lab/hackingBuddyGPT |
| CLPZ | offensive-framework | high | 12 | 1 | github[.]com/clpzbug/clpzcode |
| exploit_agent | offensive-framework | high | 12 | 1 |  |
| Hounded | offensive-framework | high | 12 | 1 |  |
| Apex (Pensar) | offensive-framework | high | 9 | 6 | github[.]com/pensarai/apex |
| HackSynth | research-prototype | high | 9 | 6 | github[.]com/aielte-research/HackSynth |
| VulnBot | research-prototype | high | 9 | 6 | github[.]com/KHenryAegis/VulnBot |
| pentest-ai | offensive-framework | high | 8 | 6 | github[.]com/0xSteph/pentest-ai |
| AutoPT | research-prototype | high | 7 | 4 | github[.]com/Dizzy-K/AutoPT |
| Pojun | offensive-framework | high | 7 | 4 | github[.]com/chu0119/Pojun |
| Ares | offensive-framework | high | 6 | 3 | github[.]com/dreadnode/ares |
| CTF Agent | research-prototype | high | 6 | 5 | github[.]com/verialabs/ctf-agent |
| echidna | homonym-unclear | high | 6 | 3 | github[.]com/0xrdi/echidna |
| Incalmo | research-prototype | high | 6 | 3 | github[.]com/cylabcyberautonomy/Incalmo |
| pentest-ai-agents | offensive-framework | high | 6 | 4 | github[.]com/0xSteph/pentest-ai-agents |
| Sage (Mythic) | offensive-framework | high | 6 | 3 | github[.]com/MythicAgents/sage |
| virga | offensive-framework | high | 6 | 3 | github[.]com/r74tech/virga |
| Agentic Bug Hunter | offensive-framework | high | 5 | 4 | github[.]com/awarexone/Agentic-Bug-Hunter |
| ARTEMIS | research-prototype | high | 5 | 4 | github[.]com/Stanford-Trinity/ARTEMIS |
| AutoRedTeam-Orchestrator | offensive-framework | high | 5 | 3 | github[.]com/Coff0xc/AutoRedTeam-Orchestrator |
| guardian-cli | homonym-unclear | high | 5 | 4 | github[.]com/zakirkun/guardian-cli |
| MAPTA | research-prototype | high | 5 | 4 | github[.]com/arthurgervais/mapta |
| CHYing-agent | research-prototype | high | 4 | 3 | github[.]com/yhy0/CHYing-agent |
| Claude-Red | offensive-framework | high | 4 | 2 |  |
| Clearwing | offensive-framework | high | 4 | 3 | github[.]com/Lazarus-ai-OSS/clearwing |
| Cochise | research-prototype | high | 4 | 3 | github[.]com/andreashappe/cochise |
| FORANG | offensive-framework | high | 4 | 2 | github[.]com/F0ran9/forang |
| Mergen MCP | homonym-unclear | high | 4 | 2 |  |
| RedAI | offensive-framework | high | 4 | 3 | github[.]com/kpolley/redai |
| ycode | offensive-framework | high | 4 | 2 | github[.]com/2561769445/ycode-auto-pentest |
| 0security | offensive-framework | high | 3 | 2 | github[.]com/0sec-labs/0 |
| AutoPentester | offensive-framework | high | 3 | 2 | github[.]com/YasodGinige/AutoPentester |
| BreachWeave | offensive-framework | high | 3 | 2 | github[.]com/m-sec-org/BreachWeave |
| burp-ai-agent | offensive-framework | high | 3 | 2 | github[.]com/six2dez/burp-ai-agent |
| Cyber-AutoAgent-ng | offensive-framework | high | 3 | 2 | github[.]com/double16/cyber-autoagent-ng |
| LazyOwn | offensive-framework | high | 3 | 2 | github[.]com/grisuno/LazyOwn |
| Mitsu | offensive-framework | high | 3 | 2 | github[.]com/ARCANGEL0/Mitsu |
| numasec | offensive-framework | high | 3 | 2 | github[.]com/FrancescoStabile/numasec |
| nyuctf_agents | research-prototype | high | 3 | 3 | github[.]com/NYU-LLM-CTF/nyuctf_agents |
| tinyctfer | research-prototype | high | 3 | 3 | github[.]com/chainreactors/tinyctfer |
| Zen-AI-Pentest | offensive-framework | high | 3 | 3 | github[.]com/SHAdd0WTAka/Zen-Ai-Pentest |
| AutoPentest-DRL | research-prototype | high | 2 | 2 | github[.]com/crond-jaist/AutoPentest-DRL |
| BoxPwnr | research-prototype | high | 2 | 2 | github[.]com/0ca/BoxPwnr |
| communitytools | offensive-framework | high | 2 | 2 | github[.]com/transilienceai/communitytools |
| Cruiser | research-prototype | high | 2 | 2 | github[.]com/TJR181/Cruiser_public |
| ctfSolver | research-prototype | high | 2 | 2 | github[.]com/passer-W/ctfSolver |
| Cyber-Zero | research-prototype | high | 2 | 2 | github[.]com/amazon-science/Cyber-Zero |
| EVA | homonym-unclear | high | 2 | 2 | github[.]com/ARCANGEL0/EVA |
| newmapta | research-prototype | high | 2 | 2 | github[.]com/HUST-JYHLab/newmapta |
| Reaper | homonym-unclear | high | 2 | 2 | github[.]com/ghostsecurity/reaper |
| SickHackShark | research-prototype | high | 2 | 2 | github[.]com/SickHackPark/SickHackShark |
| sub-agent-autopt | research-prototype | high | 2 | 2 | github[.]com/yyy1mu/sub-agent-autopt |
| xbow-competition | research-prototype | high | 2 | 2 | github[.]com/m-sec-org/xbow-competition |
| Horizon3 NodeZero | commercial | high | -1 | 2 |  |
| XBOW | commercial | high | -1 | 2 |  |
| ARIA-X | offensive-framework | med | 2 | 1 |  |
| Blitz Strike | offensive-framework | med | 2 | 1 |  |
| codex-redteam-mode | offensive-framework | med | 2 | 1 |  |
| dsh RedTeam console | offensive-framework | med | 2 | 1 |  |
| Hexstrike-redteam | offensive-framework | med | 2 | 1 |  |
| kali-pentest | offensive-framework | med | 2 | 1 |  |
| KaliGPT | homonym-unclear | med | 2 | 1 |  |
| MCP for Security | offensive-framework | med | 2 | 1 |  |
| MCP Kali Server | offensive-framework | med | 2 | 1 |  |
| openclaw pentest-orchestrator | offensive-framework | med | 2 | 1 |  |
| Pentest Agent Suite | offensive-framework | med | 2 | 1 |  |
| pentest-agent-framework | offensive-framework | med | 2 | 1 |  |
| pentest-agent-os | offensive-framework | med | 2 | 1 |  |
| pentest-agent-v3 | offensive-framework | med | 2 | 1 |  |
| RedTeam-MCP | offensive-framework | med | 2 | 1 |  |
| vibe-pentest | offensive-framework | med | 2 | 1 |  |
| ARTEX PRO | commercial | med | -1 | 1 |  |
| CyberStrikeAI Pro | commercial | med | -1 | 1 |  |
| agent-smith | offensive-framework | low | 1 | 1 | github[.]com/0x0pointer/Agent-smith |
| AgenticRed | research-prototype | low | 1 | 1 | github[.]com/yuanjiayiy/AgenticRed |
| AI-OPS | offensive-framework | low | 1 | 1 | github[.]com/antoninoLorenzo/AI-OPS |
| AI-VAPT | offensive-framework | low | 1 | 1 | github[.]com/vikramrajkumarmajji/AI-VAPT |
| aracne | research-prototype | low | 1 | 1 | github[.]com/stratosphereips/aracne |
| ARTEX-Ultra | offensive-framework | low | 1 | 1 | github[.]com/markmini1234/ARTEX-Ultra |
| auto-exploits | offensive-framework | low | 1 | 1 | github[.]com/Valmarelox/auto-exploits |
| autopentest | homonym-unclear | low | 1 | 1 | github[.]com/JuliusHenke/autopentest |
| autopentest-ai | offensive-framework | low | 1 | 1 | github[.]com/bhavsec/autopentest-ai |
| AutoPentestX | offensive-framework | low | 1 | 1 | github[.]com/Gowtham-Darkseid/AutoPentestX |
| blacksmith | offensive-framework | low | 1 | 1 | github[.]com/yohannesgk/blacksmith |
| BreachSeek | research-prototype | low | 1 | 1 |  |
| BruteForceAI | offensive-framework | low | 1 | 1 | github[.]com/MorDavid/BruteForceai |
| buglight | offensive-framework | low | 1 | 1 | github[.]com/SpectreHQ-sec/buglight |
| BUUCTF_Agent | research-prototype | low | 1 | 1 | github[.]com/MuWinds/BUUCTF_Agent |
| claude-mythos | offensive-framework | low | 1 | 1 | github[.]com/anshug/claude-mythos |
| crossbow-agent | offensive-framework | low | 1 | 1 | github[.]com/harishsg993010/crossbow-agent |
| deep-eye | offensive-framework | low | 1 | 1 | github[.]com/zakirkun/deep-eye |
| dsh-purge | offensive-framework | low | 1 | 1 | github[.]com/YuJunZhiXue/dsh-purge |
| Excalibur | research-prototype | low | 1 | 1 |  |
| Executioner | offensive-framework | low | 1 | 1 | github[.]com/dbx0/executioner |
| floki | general-agent | low | 1 | 1 | github[.]com/Cyb3rWard0g/floki |
| ghostcrew | offensive-framework | low | 1 | 1 | github[.]com/shakenetwork/ghostcrew |
| hackerai | general-agent | low | 1 | 1 | github[.]com/hackerai-tech/hackerai |
| Halberd | homonym-unclear | low | 1 | 1 | github[.]com/vectra-ai-research/Halberd |
| Inferno | homonym-unclear | low | 1 | 1 | github[.]com/Adem035/Inferno |
| intercode | research-prototype | low | 1 | 1 | github[.]com/PalisadeResearch/intercode |
| mantis | homonym-unclear | low | 1 | 1 | github[.]com/insidetrust/mantis |
| offense | homonym-unclear | low | 1 | 1 | github[.]com/offense-research/offense |
| OWASP Nettacker | general-agent | low | 1 | 1 | github[.]com/OWASP/Nettacker |
| PenAgent | research-prototype | low | 1 | 1 | github[.]com/lcz24/PenAgent |
| pentest-agents (H-mmer) | offensive-framework | low | 1 | 1 | github[.]com/H-mmer/pentest-agents |
| PhrakAgent | offensive-framework | low | 1 | 1 | github[.]com/AleksaZatezalo/PhrakAgent |
| praxis | offensive-framework | low | 1 | 1 | github[.]com/originsec/praxis |
| pwner | offensive-framework | low | 1 | 1 | github[.]com/0x45dd/pwner |
| RapidPen | research-prototype | low | 1 | 1 |  |
| ReaperAI | offensive-framework | low | 1 | 1 | github[.]com/tac01337/ReaperAI |
| red-run | offensive-framework | low | 1 | 1 | github[.]com/blacklanternsecurity/red-run |
| RiskVoid Security Agent Kit | offensive-framework | low | 1 | 1 | github[.]com/RiskVoid/Security-Agent-Kit |
| seclab-taskflow-agent | general-agent | low | 1 | 1 | github[.]com/GitHubSecurityLab/seclab-taskflow-agent |
| swarm (ack3-ai) | homonym-unclear | low | 1 | 1 | github[.]com/ack3-ai/swarm |
| Syd | homonym-unclear | low | 1 | 1 | github[.]com/Sydsec/syd |
| TARS | homonym-unclear | low | 1 | 1 | github[.]com/osgil-defense/TARS |
| TermiAgent | research-prototype | low | 1 | 1 |  |
| Violin | offensive-framework | low | 1 | 1 | github[.]com/Strategic-Automation/violin |
| xOffense | research-prototype | low | 1 | 1 |  |
| Big Sleep | commercial | low | -2 | 1 |  |
| Hacktron | commercial | low | -2 | 1 |  |
| MindFort | commercial | low | -2 | 1 |  |
| Novee | commercial | low | -2 | 1 |  |
| Penligent | commercial | low | -2 | 1 |  |
| Pentera | commercial | low | -2 | 1 |  |
| RunSybil | commercial | low | -2 | 1 |  |
| Terra Security | commercial | low | -2 | 1 |  |

Regional impact of the uncovered frameworks: Impacto regional não demonstrado nas fontes consultadas, except where a research-queue claim says otherwise (CLPZ: a Brazilian government agency, per ThreatDefence; primary not read).
