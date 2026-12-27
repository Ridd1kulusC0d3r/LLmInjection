# Quadrante dos frameworks ofensivos agênticos

> Gerado por `scripts/build_aof_quadrant.py` a partir de `data/tools.json`, `data/tool-dossiers/`, `data/relationships.json`, `data/sources.json` e `data/exposure/offensive-agency.json`. Não edite à mão.

Os 20 frameworks com reporte público mais amplo, entre os 35 que o rastreador de exposição acompanha. O eixo horizontal conta os domínios distintos das fontes ligadas a cada framework no repositório (repositórios de código, registros de pacotes, redes sociais e o próprio rastreador ficam de fora). O vertical usa os hosts públicos confirmados do offensive.agency sobre dados ONYPHE (`SRC-OFFENSIVE-AGENCY-TRACKER`, recorte de 2026-12-26). Os dois eixos usam postos; empates dividem a posição. As medianas são 4 domínios e 11,5 hosts, e empates na mediana vão para a metade de cima ou da direita.

![Quadrante](../../assets/aof-quadrant.svg)

**Leitura.** O quadrante mede visibilidade pública, não ameaça nem participação de mercado. Host exposto não diz quem opera nem por quê, e um framework pouco reportado pode estar subnotificado. Os derivados marcados com * (AntiFox, Pojun, ScopeWeaver, FORANG) usam a contagem do cluster do rastreador, que é um subconjunto dos hosts do ARTEX: não some as linhas.

| # | Framework | Primeiro registro | Domínios | Hosts | Quadrante | OpenAttacks (entradas / domínios) | Gráfico externo (domínios / hosts) |
|---:|---|---|---:|---:|---|---|---|
| 1 | [ARTEX](../../data/tool-dossiers/artex.json) | 2026-07 | 62 | 4.664 | Muito reportados e muito expostos | 58 / 92 | 84 / 5.200 |
| 2 | [CyberStrikeAI](../../data/tool-dossiers/cyberstrikeai.json) | 2025-11 | 18 | 931 | Muito reportados e muito expostos | 23 / 37 | 41 / 661 |
| 3 | [CAIRN](../../data/tool-dossiers/cairn.json) | 2026-04 | 18 | 51 | Muito reportados e muito expostos | 15 / 31 | 43 / 48 |
| 4 | [PentAGI](../../data/tool-dossiers/pentagi.json) | 2025-01-04 | 11 | 160 | Muito reportados e muito expostos | 8 / 16 | 38 / 189 |
| 5 | [Strix](../../data/tool-dossiers/strix.json) | 2025-08-08 | 11 | 12 | Muito reportados e muito expostos | 4 / 9 | 10 / 13 |
| 6 | [HexStrike AI](../../data/tool-dossiers/hexstrike.json) | 2025-08 | 8 | 0 | Reportados, pouco expostos | 6 / 13 | 23 / 0 |
| 7 | [AntiFox](../../data/tool-dossiers/antifox.json) | 2026-10 | 6 | 3.629* | Muito reportados e muito expostos | 5 / 10 | 11 / 955 |
| 8 | [Xalgorix](../../data/tool-dossiers/xalgorix.json) | 2026-03-13 | 5 | 7 | Reportados, pouco expostos | 2 / 2 | 3 / 8 |
| 9 | [ScopeWeaver](../../data/tool-dossiers/scopeweaver.json) | 2026-10-02 | 4 | 306* | Muito reportados e muito expostos | 4 / 8 | 9 / 51 |
| 10 | [RedAmon](../../data/tool-dossiers/redamon.json) | 2025-12 | 4 | 69 | Muito reportados e muito expostos | 2 / 4 | 6 / 27 |
| 11 | [Viper](../../data/tool-dossiers/viper.json) | 2020-05 | 4 | 18 | Muito reportados e muito expostos | – | – |
| 12 | [CyberStrike](../../data/tool-dossiers/cyberstrike.json) | 2026-02 | 4 | 11 | Reportados, pouco expostos | 4 / 10 | 4 / 8 |
| 13 | [Decepticon](../../data/tool-dossiers/decepticon.json) | 2025 | 3 | 6 | Pouco reportados e pouco expostos | 1 / 1 | 1 / 6 |
| 14 | [PentestCode](../../data/tool-dossiers/pentestcode.json) | 2026-07 | 3 | 0 | Pouco reportados e pouco expostos | 1 / 1 | 2 / 0 |
| 15 | [Pojun (破军)](../../data/tool-dossiers/pojun.json) | – | 2 | 426* | Expostos além do que se reporta | 1 / 3 | 2 / 195 |
| 16 | [FORANG](../../data/tool-dossiers/forang.json) | – | 2 | 7* | Pouco reportados e pouco expostos | – | – |
| 17 | [ARTEX-CC](../../data/tool-dossiers/artex-cc.json) | 2026-11-21 | 2 | 2 | Pouco reportados e pouco expostos | – | – |
| 18 | [Z3r0](../../data/tool-dossiers/z3r0.json) | – | 1 | 4 | Pouco reportados e pouco expostos | – | – |
| 19 | [NeuroSploit](../../data/tool-dossiers/neurosploit.json) | 2025-08 | 1 | 2 | Pouco reportados e pouco expostos | – | – |
| 20 | [REDCELL](../../data/tool-dossiers/redcell.json) | – | 1 | 2 | Pouco reportados e pouco expostos | – | 1 / 2 |

## Validação

Duas visões de fora servem só para medir concordância; nenhuma entra como evidência (`data/aof-quadrant-validation.json`).

- **Gráfico independente de 22/12/2026** (Admiralty C3; reporte de Sekoia, Unit 42 e OpenAttacks, hosts do mesmo rastreador): 15 dos 20 em comum. Correlação de postos (Spearman) +0,95 nos domínios e +0,99 nos hosts.
  - Só no gráfico externo: LuaN1aoAgent, BugTraceAI, AIRecon, Pentest Swarm AI, sapper-v2. Só aqui: Viper, FORANG, ARTEX-CC, Z3r0, NeuroSploit.
- **Catálogo OpenAttacks** (MagicSword, Apache-2.0, commit `a1cb5013d744`, `SRC-OPENATTACKS-CATALOG`): 14 frameworks em comum, Spearman +0,88 nos domínios.
- Diferenças esperadas: o gráfico externo usa só três fontes de reporte e um recorte de hosts de 20/12 com critério próprio de confirmação; aqui contam todas as fontes lidas no repositório e o recorte mais recente do rastreador. Para os derivados, o gráfico externo mostra menos hosts (AntiFox 955, Pojun 195, ScopeWeaver 51) que os clusters do rastreador, provavelmente por exigir confirmação por host.
