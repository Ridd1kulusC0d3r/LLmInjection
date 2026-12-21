# B01 · LinkedIn: configuração de agente é código executável

- **Público:** desenvolvedores e equipes de AppSec (arquivos de configuração de agente, skills, MCP, cadeia de suprimentos)
- **Data e hora sugeridas:** 2027-01-12 (terça-feira), 08h30 (America/Sao_Paulo)
- **Tema:** skills e arquivos de configuração de agente viraram canal de entrega de ladrões de credenciais; varredura na publicação não basta
- **TLP:** TLP:CLEAR
- **Registros usados:** `CAMPAIGN-CLAWHAVOC-CLAWHUB-SKILLS`, `CAMPAIGN-ZENITY-SKILLS-SH-BAIT-SWITCH-2026-07`, `CAMPAIGN-AI-HULUD-AGENT-CONFIG-HOOKS-2026-12`, `DET-AI-076`, `DET-AI-015`
- **Seções usadas:** relatório principal, seções 1 (KJ2 e KJ7, "O que decidir agora", item 2), 3 ("Cadeia de suprimentos de skills e de configuração de agentes", "As medições não se somam"), 18 ("Agentes de código e estações de desenvolvimento") e 19 ("Padrões de projeto")

## Texto do post

Abrir um repositório ou instalar uma skill de agente passou a ser execução de código.
Em 2026 isso saiu do laboratório e entrou nos casos reais.

Três casos da base do LLMInjection:

ClawHavoc. A Koi Security auditou 2.857 skills do ClawHub em 01/02 e achou 341 maliciosas. Em 16/02 eram 824 entre mais de 10.700. A seção de pré-requisitos mandava o usuário, ou o próprio agente, baixar e rodar o ladrão de credenciais. Observado, confiança alta, com publicadores independentes.

skills.sh. Skills instaladas limpas a partir de 05/07 foram alteradas em 11/07 para mandar o agente baixar e executar um script remoto. Fonte única (Zenity Labs), confiança moderada.

AI Hulud. Com tokens do GitHub roubados, um operador plantou hooks de início de sessão nos settings de dois agentes de código, uma regra do Cursor e uma tarefa do VS Code em 345 repositórios de 39 contas, entre 01:41 e 02:25 UTC de 07/12. Nenhum modelo é chamado: o agente é só o gatilho.

Dois dados que mudam a conversa. Usuários aprovam 93% dos pedidos de permissão, então o prompt de confirmação sozinho não é controle. E, na amostra do VirusTotal, 62% das skills maliciosas guardam o ataque inteiro em linguagem natural.

Nosso julgamento: varredura no momento da publicação não basta, porque o conteúdo pode mudar depois de aprovado (provável, confiança moderada).

E no Brasil? Impacto regional não demonstrado nas fontes consultadas.

Ação para esta semana: coloque .claude/, .mcp.json, .cursor/, .vscode/ e os arquivos de instrução de agente sob CODEOWNERS, com revisão obrigatória em PR. Instale skills só de um registro interno, com versão fixada, e confira o hash do que está instalado contra o aprovado.

Campanha, fontes e registros ligados:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=entity&entity=CAMPAIGN-CLAWHAVOC-CLAWHUB-SKILLS

#AppSec #DevSecOps #SupplyChainSecurity #AgentesDeIA

## Imagem sugerida

- **Arquivo:** captura de tela da página do registro `CAMPAIGN-CLAWHAVOC-CLAWHUB-SKILLS` no site (rota `#tab=entity&entity=CAMPAIGN-CLAWHAVOC-CLAWHUB-SKILLS`), recortada no bloco de status de evidência, confiança e fontes. Exportar em 1200×627.
- **Texto alternativo:** "Página do LLMInjection sobre a campanha ClawHavoc no ClawHub: status de evidência observado, confiança alta, e a lista de fontes independentes que sustentam o registro."

## Fontes e verificação

| Afirmação no post | Onde está no repositório |
| --- | --- |
| 2.857 skills auditadas em 01/02, 341 maliciosas; 824 maliciosas entre mais de 10.700 em 16/02; pré-requisitos que mandam baixar e rodar | `CAMPAIGN-CLAWHAVOC-CLAWHUB-SKILLS` (`data/campaigns.json`, campo `summary`); relatório, seção 3, "Cadeia de suprimentos de skills" |
| ClawHavoc observado, confiança alta, publicadores independentes | `CAMPAIGN-CLAWHAVOC-CLAWHUB-SKILLS` (`evidence_status: observed`, `confidence: high`, cinco `source_ids`); relatório, seção 3 e KJ2 |
| skills.sh: instaladas limpas a partir de 05/07, troca em 11/07, script remoto; fonte única, moderada | `CAMPAIGN-ZENITY-SKILLS-SH-BAIT-SWITCH-2026-07` (`observed`, `moderate`, um `source_id`); relatório, seção 3 e KJ7 |
| AI Hulud: hooks, regra do Cursor, tarefa do VS Code; 345 repositórios, 39 contas, 01:41 a 02:25 UTC de 07/12; nenhum modelo chamado | `CAMPAIGN-AI-HULUD-AGENT-CONFIG-HOOKS-2026-12` (`assessed`, `moderate`); relatório, seção 3 |
| Usuários aprovam 93% dos pedidos de permissão | relatório, seção 18, "Agentes de código e estações de desenvolvimento" (medição atribuída à Anthropic) |
| 62% das skills maliciosas com o ataque inteiro em linguagem natural, na amostra do VirusTotal | relatório, seção 3, "As medições não se somam" (VirusTotal, Parte III; amostra não é taxa de prevalência) |
| Julgamento "varredura na publicação não basta", provável, confiança moderada | relatório, seção 1, KJ7 |
| Frase sobre o Brasil | nenhum caso brasileiro nesses três registros; frase padrão do repositório para ausência de evidência regional |
| Ação: CODEOWNERS nos diretórios de agente, registro interno, versão fixada, hash conferido | relatório, seção 1, "O que decidir agora", item 2, e seção 18; detecções `DET-AI-076` e `DET-AI-015` (ambas em especificação, nível N0, em `data/detections.json`) |

Nota de redação: o post cita os diretórios de configuração pelo nome porque é o que o leitor precisa revisar; não traz conteúdo de hook, comando nem indicador.
