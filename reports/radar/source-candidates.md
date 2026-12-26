# Fontes candidatas: agentes ofensivos

Gerado por `scripts/source_discovery.py` em 2026-12-25 20:23 UTC; 21 sites conferidos.

> Descoberta automática de fontes sobre agentes ofensivos. Uma fonte proposta não entra no radar sozinha: um analista lê, dá o grau (docs/SOURCE-GRADING.md) e liga o feed em data/radar-feeds.json numa mudança separada. Marque status rejected ou added para a fonte não voltar.

## Com feed proposto

| Fonte | Feed | Itens | Mais novo | Frameworks | Por onde |
|---|---|---|---|---|---|
| [blog.thinkst.com](https://blog.thinkst.com/2026/12/ask-artex-to-shut-itself-down.html) | https://blog.thinkst.com/feed | 10 | 2026-12-16 | artex | hacker-news |
| [cybersixt.com](https://cybersixt.com/originals/vimms-lair-hacked-malware) | https://cybersixt.com/rss.xml | 59 | 2026-12-25 | pentestcode | manual-sweep |
| [forethreat.com](https://forethreat.com/news/censys-pentestcode-ai-agent-download-hijacks-dec-2026/) | https://forethreat.com/rss.xml | 30 | 2026-12-25 | pentestcode | manual-sweep |
| [hermesradar.io](https://hermesradar.io/) | https://hermesradar.io/rss.xml | 60 | 2026-12-25 | hermes-agent | hacker-news |
| [hol.org](https://hol.org/blog/ai-agent-pentestcode-download-malware) | https://hol.org/rss.xml | 50 | 2026-12-25 | pentestcode | manual-sweep |
| [intel.threadlinqs.com](https://intel.threadlinqs.com/threat/TL-2026-8964) | https://intel.threadlinqs.com/feed.xml | 50 | 2026-12-25 | pentestcode | manual-sweep |
| [openattacks.ai](https://openattacks.ai/attacks/csirt-italia-ai-agent-compromise-campaigns-2026-11/) | https://openattacks.ai/rss.xml | 390 | 2026-12-22 | artex, cyberstrikeai, pentagi | manual-sweep |
| [redtigersecurity.com](https://www.redtigersecurity.com/advisory/italy-switzerland-ai-agent-attacks) | https://redtigersecurity.com/feed/ | 100 | 2026-12-25 | artex, cyberstrikeai, pentagi | manual-sweep |
| [safedep.io](https://safedep.io/blog/artex-in-the-wild) | https://safedep.io/rss.xml | 186 | 2026-12-24 | artex | hacker-news |
| [sdarchitect.blog](https://sdarchitect.blog/2026/12/18/your-tech-debt-just-got-sold-by-artex-to-a-collections-agency/) | https://sdarchitect.blog/feed/ | 10 | 2026-12-24 | artex | hacker-news |
| [strix.ai](https://www.strix.ai/blog/pymilvus-pypi-supply-chain-attack) | https://strix.ai/feed.xml | 25 | 2026-12-23 | strix | hacker-news |
| [wired.com](https://www.wired.com/story/artex-ai-hacking-tools/) | https://www.wired.com/feed/rss | 50 | 2026-12-25 | artex | hacker-news |
| [wpnews.pro](https://wpnews.pro/news/eclypsium-report-15-of-22-flaws-cisa-flagged-dec-16-were-earlier-tied-to-ai) | https://wpnews.pro/feed/rss | 20 | 2026-12-25 | artex, cyberstrikeai, pentagi | manual-sweep |

## Sem feed ou ainda não conferidas

| Fonte | Status | Frameworks | Menções | Exemplo |
|---|---|---|---|---|
| dragos.com | `no-feed` |  | 2 | [AI-assisted ICS attack on a water utility (Dragos)](https://www.dragos.com/blog/ai-assisted-ics-attack-water-utility) |
| 7ai.com | `no-feed` | artex | 1 | [Preparing for Autonomous AI Attacks: Lessons from Artex](https://7ai.com/research/artex) |
| csirt.gov.it | `no-feed` | artex, cyberstrikeai, pentagi | 1 | [CSIRT Italia BL01/261123: agentes de IA em campanhas de comprometiment](https://csirt.regione.toscana.it/impiego-di-agenti-di-ia-in-campagne-di-compromissione-automatizzate-bl01-261123-csirt-ita/) |
| eventbrite.co.uk | `no-feed` | openclaw | 1 | [Live Workshop: Detecting Unauthorized AI Agents (OpenClaw) in Microsof](https://www.eventbrite.co.uk/e/mastering-ai-powered-endpoint-management-with-microsoft-intune-and-security-tickets-2003425817551) |
| shadowserver.org | `no-feed` | artex, cyberstrikeai, pentagi, pentestcode | 1 | [Agentic AI Attack Frameworks in the Wild: What Our Scans and Honeypots](https://www.shadowserver.org/news/agentic-ai-attack-frameworks-in-the-wild-what-our-scans-and-honeypots-show/) |
| tactwell.amplify.app | `no-feed` | openclaw | 1 | [Show HN: Tactwell – Home Assistant that asks before it acts (the anti-](https://tactwell.amplify.app/) |
| altchan.org | `robots-disallowed` | artex | 3 | [ARTEX is not a new class of attack](https://altchan.org/hh/67) |
| wsj.com | `robots-disallowed` | artex | 3 | [Artex Became the Open-Source Weapon for Global Hackers](https://www.wsj.com/tech/cybersecurity/how-artex-became-the-open-source-weapon-for-global-hackers-543613fc) |

## Repositórios novos de pentest agêntico (candidatos a dossiê)

| Repositório | ★ | Criado | Descrição |
|---|---|---|---|
| [Limbo0x01/osm](https://github.com/Limbo0x01/osm) | 118 | 2026-12-21 | AI bug bounty agent for your terminal (bugbounty, pentesting, CTF). Does recon, hunts for bugs and proves IDOR, XSS and SSRF with real evidence. Sandboxed, stays in scope, any model: Claude, GPT, Gem… |
| [Escape-Technologies/clewless](https://github.com/Escape-Technologies/clewless) | 27 | 2026-12-20 | An open-source deception layer that sends autonomous pentest agents chasing a version of your app that does not exist. |
| [b44x/mir4ge-nginx](https://github.com/b44x/mir4ge-nginx) | 21 | 2026-12-16 | nginx module that sets honeypot traps for web scanners and AI pentest agents: believable decoy files, 404-burst detection, payload signatures and silent tarpit bans. |
| [willygailo/artex-0.7.2-linux-arm64](https://github.com/willygailo/artex-0.7.2-linux-arm64) | 6 | 2026-12-19 | Autonomous penetration testing that keeps its receipts. Self-hosted multi-agent offensive security. A planner explores, workers run real tools, and every finding stays bound to the assets and HTTP tr… |
| [hackingtools-ai/hacking-tools](https://github.com/hackingtools-ai/hacking-tools) | 3 | 2026-12-19 | Curated list of 300+ hacking tools, cybersecurity tools and penetration testing tools in 20 categories, with one-line summaries, pricing and open source labels. Updated automatically from hackingtool… |

## Já decididas

- eclypsium.com: `added`
