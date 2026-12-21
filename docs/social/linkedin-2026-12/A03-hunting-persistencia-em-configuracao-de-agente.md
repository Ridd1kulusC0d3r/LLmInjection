# A03 · LinkedIn: persistência em configuração de agente de código

- **Público:** threat hunters
- **Data e hora sugeridas:** 2026-12-29 (terça-feira), 08h30 (America/Sao_Paulo)
- **Tema:** caçar hooks e tarefas plantados em arquivos de configuração de agentes de código (hipótese H7)
- **TLP:** TLP:CLEAR
- **Registros usados:** `CAMPAIGN-AI-HULUD-AGENT-CONFIG-HOOKS-2026-12`, `SRC-AIR-AI-HULUD-2026-12`, `HUNT-011`, `DET-AI-011`, `IW-003`
- **Seções usadas:** relatório principal, seções 3 (cadeia de suprimentos de configuração de agentes), 17 (H7 e "Como tratar um achado") e 21 (R5)

## Texto do post

Em 44 minutos de uma madrugada de dezembro, 345 repositórios em 39 contas do GitHub ganharam hooks de agente de código.
Nenhum modelo foi chamado. O agente foi só o gatilho.

O caso é o AI Hulud, relatado pela AIR Security. Com tokens do GitHub roubados, um operador plantou hooks SessionStart nos arquivos de configuração do Claude Code e do Gemini CLI, uma regra do Cursor sempre aplicada e uma tarefa do VS Code que roda ao abrir a pasta. Todos lançavam um ladrão de credenciais de desenvolvedor. É um publicador só: status avaliado, confiança moderada.

No relatório anual do LLMInjection isso é a hipótese H7: repositórios contêm persistência em configuração de agente, com janela de abril de 2026 em diante.

Onde procurar, em todos os repositórios e nas estações:
- hooks em arquivos de configuração de projeto do agente;
- tarefas do editor marcadas para rodar ao abrir a pasta;
- servidores MCP declarados no projeto e não homologados;
- endereço base do provedor de modelo redirecionado num arquivo do projeto.

Para pegar o próximo, combine com o HUNT-011 (instalação iniciada por agente de um nome fora do lockfile) e com a DET-AI-011 (configuração de assistente escrita por processo que não é o editor).

Ação: rode a H7 nesta semana em todos os repositórios da organização. Se achar algo, trate como comprometimento de credencial. Limpar o repositório não basta: o hook dispara de novo em qualquer máquina que clone o projeto, e os tokens das estações afetadas precisam ser revogados no provedor.

As 12 hipóteses e os pacotes de caça:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=hunting

#ThreatHunting #CiberSegurança #SupplyChainSecurity #SegurançaDeIA

## Imagem sugerida

- **Arquivo:** captura de tela da página https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=hunting (pacotes de caça), recortada em 1200×627, tema claro.
- **Texto alternativo:** "Página de caça do LLMInjection com a lista de pacotes de caça e as hipóteses para infraestrutura de IA."
- Antes de publicar: conferir que a captura não mostra nenhuma consulta com comando completo.

## Fontes e verificação

| Afirmação no post | Onde está no repositório |
| --- | --- |
| 345 repositórios em 39 contas entre 01:41 e 02:25 UTC de 07/12 (44 minutos) | `CAMPAIGN-AI-HULUD-AGENT-CONFIG-HOOKS-2026-12` (summary); relatório principal, seção 3 |
| Tokens do GitHub roubados; hooks SessionStart em `.claude/settings.json` e `.gemini/settings.json`; regra do Cursor sempre aplicada; tarefa do VS Code ao abrir a pasta; ladrão de credenciais | Mesmo registro; relatório, seção 3 |
| Nenhum modelo é chamado em execução; o agente é o gatilho | Relatório principal, seção 3 ("Nenhum modelo é chamado em execução: o agente é só o gatilho") |
| Fonte: AIR Security, um publicador; avaliado, moderada | `SRC-AIR-AI-HULUD-2026-12`; registro com `evidence_status: assessed`, `confidence: moderate`; `IW-003` em `data/indicators-warnings.json` ("AI Hulud e TrojanPony têm um publicador cada") |
| H7, janela de abril de 2026 em diante, onde procurar | Relatório principal, seção 17, tabela de hipóteses (H7) |
| HUNT-011 | `data/hunts.json` (`HUNT-011`) |
| DET-AI-011 | `data/detections.json` (`DET-AI-011`, N2) |
| Tratar como comprometimento de credencial; o hook dispara de novo em quem clona; revogar tokens no provedor | Relatório principal, seção 17, "Como tratar um achado" |
| 12 hipóteses | Relatório principal, seção 17 ("As doze hipóteses abaixo") |
| Link: página de caça | `site/index.html` (`<section id="hunting">`), `TAB_GROUPS` em `site/app.js` |

O post não reproduz as consultas de partida da seção 17: descreve onde procurar, sem linha de comando.
