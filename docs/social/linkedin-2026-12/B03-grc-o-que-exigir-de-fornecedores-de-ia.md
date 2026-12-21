# B03 · LinkedIn: o que exigir de um fornecedor de agente de IA, e como pesar a prova

- **Público:** GRC, risco, compliance e jurídico
- **Data e hora sugeridas:** 2027-01-14 (quinta-feira), 08h30 (America/Sao_Paulo)
- **Tema:** cláusulas e evidências mínimas para contratar agentes de IA; qualidade da evidência acima da promessa
- **TLP:** TLP:CLEAR
- **Registros usados:** `INCIDENT-FIREWORKS-AI-BREACH-2026`, `data/stats.json` (fontes por confiabilidade)
- **Seções usadas:** relatório principal, seções 2 ("A regra do publicador único", "Notas das fontes: Admiralty em duas dimensões"), 6 ("Governança atrasada"), 15 (fronteira F9), 18 ("Identidade e SaaS") e 19 ("O que os números dizem", "Harness de avaliação e de pesquisa", "Critérios mínimos antes de produção")

## Texto do post

Antes de contratar um agente de IA, pergunte ao fornecedor como ele para o agente.
Na pesquisa da Salt Security, só 17,5% das organizações conseguem parar um agente automaticamente.

O mesmo levantamento traz que 12,5% rastreiam a atividade de agentes de forma consistente. E a IBM atribui 92% das violações ligadas a IA à falta de controle de acesso. O risco está menos no modelo e mais no que o agente pode fazer e em quem consegue ver isso.

Seis pontos que cabem num questionário de fornecedor, tirados dos critérios mínimos do relatório:

1. Dono nomeado e inventário das ferramentas que o agente alcança.
2. Saída de rede negada por padrão, testada de dentro do ambiente.
3. Credenciais de curta duração, revogáveis com um único comando.
4. Log de chamadas de ferramenta que reconstrói 30 dias de atividade.
5. Procedimento de parada testado, com data do último ensaio.
6. Prazo e canal de notificação a clientes. Num incidente descrito no relatório, o aviso a um governo levou 84 dias e saiu por uma caixa de e-mail pública.

Peça também a qualidade da prova. Um resultado de benchmark estático pode enganar por duas ordens de grandeza: na compilação da host0, uma defesa que deixa passar 2% em teste estático deixa passar 96% sob ataque adaptativo. Peça o número contra atacante adaptativo e a taxa de tarefas legítimas concluídas.

Na nossa régua, a divulgação da própria parte afetada é fonte primária. Já duas notas do mesmo fornecedor contam como uma só.

Ação para este trimestre: inclua esses seis pontos e a exigência de teste adaptativo no próximo questionário de due diligence de IA, e registre a resposta com a evidência anexada, não só o "sim".

Critérios e números na seção 19 do relatório:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=reports&report=reports%2Fintel%2F2026-11-20-vulnerabilidades-e-incidentes-ia.md

#GRC #GestãoDeRiscos #Compliance #GovernançaDeIA

## Imagem sugerida

- **Arquivo:** captura de tela da página "Método e confiança" do site (rota `#tab=method`), na parte que separa status de evidência e confiança. Exportar em 1200×627.
- **Texto alternativo:** "Página de método do LLMInjection que explica a diferença entre o que aconteceu, o status de evidência, e quanto se confia no julgamento, na escala alta, moderada e baixa."

## Fontes e verificação

| Afirmação no post | Onde está no repositório |
| --- | --- |
| 17,5% conseguem parar um agente automaticamente; 12,5% rastreiam a atividade de forma consistente (Salt Security) | relatório, seção 6, "Governança atrasada" |
| IBM: 92% das violações ligadas a IA por falta de controle de acesso | relatório, seção 6, "Governança atrasada" |
| Os seis pontos do questionário (dono e inventário, egresso negado e testado, credenciais revogáveis por um comando, log de 30 dias, parada testada) | relatório, seção 19, "Critérios mínimos antes de produção"; o item 6 (notificação) vem da seção 19, "Harness de avaliação e de pesquisa"; revogação em massa e escopo de OAuth na seção 18, "Identidade e SaaS", e fronteira F9 da seção 15 |
| Aviso a um governo levou 84 dias, por caixa de e-mail pública | relatório, seção 19, "Harness de avaliação e de pesquisa" ("O aviso ao governo australiano levou 84 dias") |
| Benchmark estático engana por duas ordens de grandeza; 2% estático contra 96% adaptativo | relatório, seção 19, "O que os números dizem" (tabela compilada pela host0) |
| Divulgação da própria parte afetada é fonte primária; dois relatórios do mesmo fornecedor contam como um | relatório, seção 2, "A regra do publicador único"; `docs/TRADECRAFT.md`, seção 2; exemplo de divulgação própria em confiança alta: `INCIDENT-FIREWORKS-AI-BREACH-2026` (`observed`, `high`) |
| Ação: questionário de due diligence com evidência anexada | síntese do analista a partir da seção 19; não é número |

Nota de redação: o post não nomeia a defesa medida na tabela da seção 19 para não virar comparação de produto; o número está na fonte citada.
