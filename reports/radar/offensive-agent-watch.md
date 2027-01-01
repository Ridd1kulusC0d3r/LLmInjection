# Vigia de agentes ofensivos

Gerado por `scripts/radar_pipeline.py` a partir do radar de 2027-01-01. Os nomes vêm dos 85 dossiês em `data/tool-dossiers/`; um nome só conta quando o texto também traz uma palavra de ataque. Método: [docs/RADAR-AGENTS.md](../../docs/RADAR-AGENTS.md).

> Pistas, não fatos: cada linha pede leitura da fonte antes de mudar um dossiê.

## Dossiês com pista mais nova que o dossiê

| Framework | Dossiê de | Uso malicioso no dossiê | Pista mais nova |
|---|---|---|---|
| ARTEX | 2026-12-31 | confirmada | 2027-01-01: [ARTEX Used Our Honeypot as an AI Model for a Month](https://beelzebub.ai/blog/what-an-ai-hacking-agent-told-our-honeypot) |
| CyberStrikeAI | 2026-12-24 | confirmada | 2026-12-31: [Hyflock Ransomware: Behind the Mask](https://ransom-isac.org/blog/hyflock-behind-the-mask/) |
| OpenHack | 2026-12-21 | não encontrada | 2026-12-31: [BountyForge, OpenHack pentest harness, STIX ranges and Windows paths (#177)](https://github.com/ThreatDefence/agentic-attack-detections/commit/7078bdb41785187f26bafcb38e269e9416fe4977) |
| NeuroSploit | 2026-12-24 | não encontrada | 2026-12-31: [eWeek: AI-powered penetration testing and NeuroSploit](https://www.eweek.com/news/ai-powered-penetration-testing-offensive-cybersecurity/) |
| HexStrike AI | 2026-12-24 | confirmada | 2026-12-30: [HexStrike AI: From Pentest Tool to Attacker Toolkit](https://socradar.io/blog/hexstrike-ai-attacker-toolkit/) |
| PentestCode | 2026-12-25 | relatada por fonte única | 2026-12-28: [CaravanCrawler: AI Agents Break Into Systems Across Uzbekistan in 16 Hours](https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/) |
| PentAGI | 2026-12-24 | confirmada | 2026-12-28: [How we traced an AWS intrusion to three CyberStrikeAI hosts](https://www.elastic.co/security-labs/threat-command/cyberstrikeai-aws-intrusion-infrastructure) |

## Fontes que escreveram sobre esses frameworks e o radar não lê

A busca diária de fontes (`scripts/source_discovery.py`, 12h de Brasília) procura feed para estas e propõe as que tiverem.

| Fonte | Menções | Frameworks | No catálogo | Em sources.json |
|---|---|---|---|---|
| [xcai.pro](https://www.zscaler.com/blogs/security-research/inside-global-ai-assisted-hacking-campaign) | 2 | artex | não | não |
| [aof.s4.nz](https://aof.s4.nz/) | 1 | artex | não | sim |
| [api.deepseek.com](https://www.zscaler.com/blogs/security-research/inside-global-ai-assisted-hacking-campaign) | 1 | artex | não | não |
| [cloud.google.com](https://cloud.google.com/transform/defending-retail-operations-against-machine-speed-agentic-intrusions) | 1 | artex, cairn, cyberstrikeai | sim | sim |
| [eweek.com](https://www.eweek.com/news/ai-powered-penetration-testing-offensive-cybersecurity/) | 1 | neurosploit | não | não |
| [fofa.info](https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack) | 1 | cairn | não | não |
| [hackersec.com](https://hackersec.com/blog/benchmark-yaga-vs-artex-en) | 1 | artex | não | não |
| [ivanti.com](https://www.ivanti.com/) | 1 | artex | não | não |
| [offensive.agency](https://www.offensive.agency/agents) | 1 | artex, artex-cc, bugtraceai, deepaudit | não | sim |
| [okta.com](https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/) | 1 | artex | não | sim |
| [pushsecurity.com](https://pushsecurity.com/blog/installfix-campaign-teardown-fake-install-pages-bing-seo-poisoning) | 1 | hermes-agent | não | sim |
