# A01 · LinkedIn: o plano de controle de IA na pauta do conselho

- **Público:** CISO e lideranças de segurança que reportam ao conselho
- **Data e hora sugeridas:** 2026-12-22 (terça-feira), 08h30 (America/Sao_Paulo)
- **Tema:** o alvo de 2026 é a infraestrutura que guarda as chaves dos agentes, e a confiança dos julgamentos ficou mais honesta
- **TLP:** TLP:CLEAR
- **Registros usados:** `SRC-CISA-KEV-CATALOG`, `VULN-LITELLM-CVE-2026-42208`, `VULN-LANGFLOW-CVE-2026-33017`, `data/stats.json`
- **Seções usadas:** relatório principal, seções 1 (BLUF, julgamentos-chave KJ1, KJ3 e KJ8, resumo gerencial), 2 (regra do publicador único) e 20 (indicadores para acompanhar)

## Texto do post

Em 2026, 15 falhas de software de IA entraram no catálogo de vulnerabilidades exploradas da CISA (KEV).
O alvo não é o modelo. É o servidor que guarda todas as chaves juntas.

Gateways LLM, construtores de agentes e plataformas de MLOps concentram, num só lugar, chaves de todos os provedores de modelo e credenciais de nuvem. No relatório anual do LLMInjection, avaliamos como quase certo, com confiança alta, que esse plano de controle continuará sendo o alvo preferido de exploração em massa.

A janela entre aviso e exploração foi medida em horas: cerca de 36 h no LiteLLM e cerca de 20 h no Langflow. Cada medida vem de um único fornecedor, por isso o julgamento é provável, com confiança moderada.

O dano típico também mudou. Avaliamos como muito provável, com confiança moderada, que chaves e identidades de IA viraram ativo de revenda.

Um aviso sobre a régua: 89% dos atores, campanhas e incidentes da base dependem de um único publicador. Por isso a maioria dos julgamentos fica em confiança moderada. Os fatos não mudaram; o rótulo ficou honesto. Para um conselho isso é útil, porque mostra onde a decisão se apoia em evidência corroborada e onde não.

Ação para esta semana: leve ao próximo comitê de risco três indicadores, cada um com dono e data.
1. Serviços de IA com interface administrativa alcançável pela internet. Meta: zero.
2. Tempo entre a entrada no KEV e a correção em software de IA. Meta: até 72 horas.
3. Agentes com dono, inventário de ferramentas e modelo de ameaça. Meta: 100%.

Resumo gerencial, julgamentos e plano de 90 dias no relatório:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=reports&report=reports%2Fintel%2F2026-11-20-vulnerabilidades-e-incidentes-ia.md

#CiberSegurança #GestãoDeRiscos #InteligênciaArtificial #CISO

## Imagem sugerida

- **Arquivo:** `assets/reports/ia-2026-vulnerabilidades-incidentes.svg` (masthead do relatório, exportar em PNG 1200×627).
- **Texto alternativo:** "Capa do relatório de inteligência do LLMInjection, IA 2026: vulnerabilidades e incidentes, marcada TLP:CLEAR, com o subtítulo: um achado, julgamentos com confiança, o que fazer."

## Fontes e verificação

| Afirmação no post | Onde está no repositório |
| --- | --- |
| 15 falhas de software de IA no CISA KEV em 2026 | Relatório principal, seção 1 (BLUF e KJ1, número gerado de `data/stats.json`, chave `v.kev2026`); `SRC-CISA-KEV-CATALOG` |
| Gateways, construtores de agentes e MLOps guardam chaves de provedores e credenciais de nuvem | Relatório principal, seção 1, resumo gerencial ("Qual é o risco para o negócio?") |
| Plano de controle como alvo preferido: quase certo, confiança alta | Relatório principal, seção 1, KJ1 |
| Cerca de 36 h no LiteLLM e cerca de 20 h no Langflow, cada uma de um único fornecedor; provável, moderada | Relatório principal, seção 1, KJ8; `VULN-LITELLM-CVE-2026-42208`, `VULN-LANGFLOW-CVE-2026-33017`; seção 8 (cronologia, Langflow "cerca de 20 horas") |
| Chaves e identidades de IA como ativo de revenda: muito provável, moderada | Relatório principal, seção 1, KJ3 |
| 89% dos atores, campanhas e incidentes com um só publicador | Relatório principal, seções 1 e 2 (gerado de `data/stats.json`, `single_publisher`) |
| "Os fatos não mudaram; o rótulo ficou honesto" | Relatório principal, seção 1, resumo gerencial ("O que mudou em dezembro?") |
| Os três indicadores e as metas (0; até 72 horas; 100%) | Relatório principal, seção 20, "Indicadores para acompanhar" |
| Link: aba Relatórios com o relatório principal aberto | `site/app.js` (parâmetro `report` em `#tab=reports`), `site/spaces.js` |
