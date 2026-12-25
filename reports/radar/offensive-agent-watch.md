# Vigia de agentes ofensivos

Gerado por `scripts/radar_pipeline.py` a partir do radar de 2026-12-25. Os nomes vêm dos 85 dossiês em `data/tool-dossiers/`; um nome só conta quando o texto também traz uma palavra de ataque. Método: [docs/RADAR-AGENTS.md](../../docs/RADAR-AGENTS.md).

> Pistas, não fatos: cada linha pede leitura da fonte antes de mudar um dossiê.

## Dossiês com pista mais nova que o dossiê

| Framework | Dossiê de | Uso malicioso no dossiê | Pista mais nova |
|---|---|---|---|
| ARTEX | 2026-12-23 | confirmada | 2026-12-25: [Collapsed Attribution: Shared Agentic Tooling and Its Downstream Consequences](https://labs.cloudsecurityalliance.org/research/csa-research-note-agentic-tooling-attribution-collapse-20261/) |
| PentestCode | 2026-12-23 | relatada por fonte única | 2026-12-25: [Agent-Driven Download-Site Hijacking: Censys Recovers an AI Operator’s Task Logs](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-agent-download-site-hijack-20261225-csa/) |

## Fontes que escreveram sobre esses frameworks e o radar não lê

A busca diária de fontes (`scripts/source_discovery.py`, 12h de Brasília) procura feed para estas e propõe as que tiverem.

| Fonte | Menções | Frameworks | No catálogo | Em sources.json |
|---|---|---|---|---|
| [xcai.pro](https://www.zscaler.com/blogs/security-research/inside-global-ai-assisted-hacking-campaign) | 2 | artex | não | não |
| [api.deepseek.com](https://www.zscaler.com/blogs/security-research/inside-global-ai-assisted-hacking-campaign) | 1 | artex | não | não |
| [flare.io](https://flare.io/learn/resources/blog/lola-ai-agent-storm-3358-artex-driven-bank-intrusions) | 1 | artex, hermes-agent | não | sim |
| [fofa.info](https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack) | 1 | cairn | não | não |
| [hackersec.com](https://hackersec.com/blog/benchmark-yaga-vs-artex-en) | 1 | artex | não | não |
| [infostealers.com](https://www.infostealers.com/article/introducing-cavaliers-new-threat-feeds-deep-dive-into-artex-and-other-offensive-ai-frameworks/) | 1 | artex, cyberstrikeai, pentagi | não | sim |
| [offensive.agency](https://www.offensive.agency/agents) | 1 | artex, artex-cc, bugtraceai, deepaudit | não | sim |
| [okta.com](https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/) | 1 | artex | não | sim |
| [security.com](https://www.security.com/blog-post/mooncrack-ai-gateway-credential-theft) | 1 | artex | não | sim |
