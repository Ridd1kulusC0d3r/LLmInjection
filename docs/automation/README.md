# Automação do LLmInjection

| Tarefa agendada | Quando | Prompt |
|---|---|---|
| Threat Landscape diário v2 | todo dia, 06:41 (America/Sao_Paulo) | [PROMPT-DIARIO-v2.md](PROMPT-DIARIO-v2.md) |
| Tendências semanais + landscape mensal | segunda, 07:17; mensal na 1ª segunda | [PROMPT-SEMANAL-MENSAL.md](PROMPT-SEMANAL-MENSAL.md) |

O que cada execução produz: edição em Markdown + JSON do digest, PR com fila de pesquisa, detecções Sigma, regras Wazuh regeneradas (`scripts/build_wazuh.py`), defesa em `examples/`, propostas, e o painel (artifact Data) com dados novos (`scripts/build_dashboard_data.py`).

## Para ligar o PR automático (uma vez)

As tarefas só conseguem fazer push se o repositório estiver autorizado nelas. Isso só se faz numa conversa nova no claude.ai. Cole lá:

> Adicione o repositório Ridd1kulusC0d3r/LLmInjection com acesso de escrita. Depois crie duas tarefas agendadas com os prompts de docs/automation/PROMPT-DIARIO-v2.md (todo dia 06:41, America/Sao_Paulo) e docs/automation/PROMPT-SEMANAL-MENSAL.md (segunda 07:17), ambas com esse repositório, e desative a tarefa antiga "LLmInjection Threat Landscape IA (daily)".
