# B02 · LinkedIn: o gateway LLM é um cofre, e as chaves viraram mercadoria

- **Público:** engenheiros de IA/ML e MLOps (gateways LLM, serving de modelos, chaves de provedor)
- **Data e hora sugeridas:** 2027-01-13 (quarta-feira), 08h30 (America/Sao_Paulo)
- **Tema:** separar identidade de inferência e de administração, e tratar chave de modelo como credencial de alto valor
- **TLP:** TLP:CLEAR
- **Registros usados:** `VULN-LITELLM-CVE-2026-42271`, `CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026`, `CAMPAIGN-WIZ-BLACK-OCTOBER-AI-DEV-PLATFORMS-2026`, `INCIDENT-FIREWORKS-AI-BREACH-2026`, `DET-AI-080`
- **Seções usadas:** relatório principal, seções 1 (KJ3, "O que decidir agora", item 3), 3 ("Acesso a modelos e infraestrutura de IA"), 6 (tabela de camadas), 7 ("LiteLLM: o caso mais grave da tabela"), 15 (fronteira F2) e 18 ("Controles por camada", plano de controle)

## Texto do post

Quem tem uma chave de inferência só chama modelo, certo?
Em 2026 essa suposição custou caro a quem roda gateway LLM.

No LiteLLM, que acumulou quatro entradas no catálogo KEV da CISA em seis meses, os endpoints de teste de MCP aceitavam uma configuração completa e a executavam como subprocesso. Qualquer chave válida bastava, inclusive a de um usuário interno de baixo privilégio. Depois vieram web shell, coleta de variáveis de ambiente e movimento lateral em Kubernetes.

O objetivo do atacante quase sempre é o mesmo: as chaves.

GTIG e Mandiant viram atores financeiros tomarem acesso corporativo a modelos, sobretudo com tokens de identidade de nuvem expostos ou roubados. Eles habilitavam serviços de modelo que a vítima nunca tinha usado, criavam chaves extras e revendiam o acesso. Houve custo acima de US$ 100 mil num único dia. Observado, confiança moderada (um publicador).

A Wiz tabulou divulgações de mais de 17 plataformas de desenvolvimento e hospedagem de IA entre 06/10 e 08/11. Todas descrevem caça a variáveis de ambiente que dão acesso a IA. Duas chaves corporativas roubadas foram testadas em até 30 minutos depois da invasão do fornecedor.

Nosso julgamento: chaves e identidades de IA viraram ativo de revenda, e o roubo delas é o dano típico de uma intrusão em infraestrutura de IA (muito provável, confiança moderada).

E no Brasil? Impacto regional não demonstrado nas fontes consultadas.

Ação para esta sprint: separe as identidades. A chave de inferência não administra usuários, rotas, guardrails nem servidores MCP. Tire da internet as rotas administrativas e crie um alerta para quando um serviço de modelo for habilitado ou uma chave for criada fora da infraestrutura como código.

Fronteiras de confiança e controles por camada:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=threatmodel

#MLOps #LLMSecurity #SegurançaEmNuvem #EngenhariaDeIA

## Imagem sugerida

- **Arquivo:** captura de tela da página "Modelagem de ameaças" do site (rota `#tab=threatmodel`), na parte das fronteiras de confiança. Exportar em 1200×627.
- **Texto alternativo:** "Página de modelagem de ameaças do LLMInjection com as fronteiras de confiança de uma stack de IA, entre elas a que separa a chave de inferência das funções administrativas do gateway."

## Fontes e verificação

| Afirmação no post | Onde está no repositório |
| --- | --- |
| LiteLLM com quatro entradas KEV em seis meses | relatório, seção 7, "LiteLLM: o caso mais grave da tabela"; seção 6, tabela de camadas ("4 entradas KEV") |
| Endpoints de teste de MCP executavam a configuração como subprocesso; qualquer chave válida bastava; web shell, variáveis de ambiente, movimento lateral em Kubernetes | relatório, seção 7, item CVE-2026-42271; registro `VULN-LITELLM-CVE-2026-42271` em `data/vulnerabilities.json` |
| Tokens de identidade de nuvem; serviços de modelo nunca usados habilitados; chaves extras; revenda; mais de US$ 100 mil num único dia | `CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026` (`data/campaigns.json`, `summary`); relatório, seção 3, "LLMjacking" |
| Observado, confiança moderada, um publicador | `CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026` (`evidence_status: observed`, `confidence: moderate`, um `source_id`) |
| Mais de 17 plataformas entre 06/10 e 08/11; caça a variáveis de ambiente; duas chaves testadas em até 30 minutos | `CAMPAIGN-WIZ-BLACK-OCTOBER-AI-DEV-PLATFORMS-2026` (`summary`); relatório, seção 3, "Plataformas de IA invadidas" |
| Julgamento sobre chaves como ativo de revenda, muito provável, confiança moderada | relatório, seção 1, KJ3 |
| Frase sobre o Brasil | nenhum dos registros acima cita vítima no Brasil; frase padrão do repositório |
| Ação: separar identidades, tirar rotas administrativas da internet, alerta para serviço habilitado ou chave criada fora do IaC | relatório, seção 1, item 3; seção 15, fronteira F2; seção 18, plano de controle; detecção `DET-AI-080` (em especificação, nível N0) |

Nota de redação: o post não cita a chave de exemplo da documentação do gateway, os endpoints exatos nem o corpo da requisição, para não servir de receita.
