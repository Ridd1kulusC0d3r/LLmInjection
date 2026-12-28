# Vigia de agentes ofensivos

Gerado por `scripts/radar_pipeline.py` a partir do radar de 2026-12-28. Os nomes vêm dos 85 dossiês em `data/tool-dossiers/`; um nome só conta quando o texto também traz uma palavra de ataque. Método: [docs/RADAR-AGENTS.md](../../docs/RADAR-AGENTS.md).

> Pistas, não fatos: cada linha pede leitura da fonte antes de mudar um dossiê.

## Dossiês com pista mais nova que o dossiê

| Framework | Dossiê de | Uso malicioso no dossiê | Pista mais nova |
|---|---|---|---|
| ARTEX | 2026-12-25 | confirmada | 2026-12-28: [GatedRelay: Your Server, Their Relay](https://flare.io/learn/resources/blog/gatedrelay-relay-servers-intrusion) |
| CyberStrikeAI | 2026-12-24 | confirmada | 2026-12-28: [28th December- Threat Intelligence Report](https://research.checkpoint.com/2026/28th-december-threat-intelligence-report-2/) |
| PentestCode | 2026-12-25 | relatada por fonte única | 2026-12-28: [CaravanCrawler: AI Agents Break Into Systems Across Uzbekistan in 16 Hours](https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/) |
| PentAGI | 2026-12-24 | confirmada | 2026-12-28: [How we traced an AWS intrusion to three CyberStrikeAI hosts](https://www.elastic.co/security-labs/threat-command/cyberstrikeai-aws-intrusion-infrastructure) |
| Cairn | 2026-12-24 | confirmada | 2026-12-25: [JoasASantos/Stop-Artex-Against: Open defences against Agentic Offensive Frameworks (ARTEX,](https://github.com/JoasASantos/Stop-Artex-Against) |
| HexStrike AI | 2026-12-24 | confirmada | 2026-12-25: [JoasASantos/Stop-Artex-Against: Open defences against Agentic Offensive Frameworks (ARTEX,](https://github.com/JoasASantos/Stop-Artex-Against) |
| Strix | 2026-12-24 | confirmada | 2026-12-25: [JoasASantos/Stop-Artex-Against: Open defences against Agentic Offensive Frameworks (ARTEX,](https://github.com/JoasASantos/Stop-Artex-Against) |
| AntiFox | 2026-12-21 | confirmada | 2026-12-25: [ARTEX Agents Against U.S. Government Networks](https://socradar.io/research/artex-agents-us-government-networks/) |

## Fontes que escreveram sobre esses frameworks e o radar não lê

A busca diária de fontes (`scripts/source_discovery.py`, 12h de Brasília) procura feed para estas e propõe as que tiverem.

| Fonte | Menções | Frameworks | No catálogo | Em sources.json |
|---|---|---|---|---|
| [bitdefender.com](https://openattacks.ai/attacks/bitdefender-cynet-nemesiis-artex-fleet-2026-12/) | 2 | artex | não | sim |
| [xcai.pro](https://www.zscaler.com/blogs/security-research/inside-global-ai-assisted-hacking-campaign) | 2 | artex | não | não |
| [aof.s4.nz](https://aof.s4.nz/) | 1 | artex | não | sim |
| [api.deepseek.com](https://www.zscaler.com/blogs/security-research/inside-global-ai-assisted-hacking-campaign) | 1 | artex | não | não |
| [cynet.com](https://openattacks.ai/attacks/bitdefender-cynet-nemesiis-artex-fleet-2026-12/) | 1 | artex | não | não |
| [fofa.info](https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack) | 1 | cairn | não | não |
| [isc.sans.edu](https://openattacks.ai/attacks/bitdefender-cynet-nemesiis-artex-fleet-2026-12/) | 1 | artex | não | sim |
| [norforge.com](https://openattacks.ai/attacks/norforge-camouflaged-artex-fake-webshop-2026-12/) | 1 | artex | não | sim |
