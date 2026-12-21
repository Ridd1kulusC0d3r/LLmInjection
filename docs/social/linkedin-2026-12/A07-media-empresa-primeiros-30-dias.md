# A07 · LinkedIn: 30 dias para conter o risco de agentes de IA numa média empresa

- **Público:** lideranças de segurança em médias empresas brasileiras
- **Data e hora sugeridas:** 2027-01-07 (quinta-feira), 08h30 (America/Sao_Paulo)
- **Tema:** plano prático dos primeiros 30 dias, com o recorte do que as fontes mostram para o Brasil
- **TLP:** TLP:CLEAR
- **Registros usados:** `DET-AI-053`, `DET-AI-011`, `CAMPAIGN-BR-ERP-ECNPJ-PIX-AGENTIC`, `CAMPAIGN-BREEZE-COMET-PAYMENTS`
- **Seções usadas:** relatório principal, seções 1 ("O que decidir agora"), 17 (H1 a H7), 20 ("Matriz de priorização de patch" e "Primeiros 30 dias: conter") e 23 ("Leitura para o defensor brasileiro")

## Texto do post

Seu time de segurança é pequeno e a empresa já usa agentes de IA?
Dá para conter o principal em 30 dias, com o que você já tem.

O roteiro vem da seção 20 do relatório anual do LLMInjection. Adaptei a ordem para quem tem pouca gente.

Semana 1: inventário. Liste todo gateway LLM, construtor de agentes, servidor de MLOps e servidor MCP, inclusive os que ninguém homologou. Para cada um, responda: está acessível pela internet?

Semana 2: correção e exposição. Aplique as correções de prioridade P0 em até 72 horas e tire da internet toda interface administrativa de IA. Se algo esteve exposto, presuma comprometimento e troque as credenciais.

Semana 3: caça e detecção. Rode as hipóteses de caça H1 a H7 do relatório. Ative duas detecções de comportamento: serviço de IA abrindo shell e arquivo de configuração de agente escrito por algo que não é o editor.

Semana 4: cadeia de suprimentos e acessos. Fixe as ações de CI por SHA, tire segredos de workflows acionados por conteúdo de terceiros e revogue concessões OAuth amplas ou dormentes dadas a aplicativos de IA.

O recorte brasileiro: o risco regional mais demonstrado é fraude contra Pix, boleto e CNAB, com scripts acelerados por IA. Por isso, chame o financeiro para a semana 1: quem guarda os certificados e-CNPJ e os tokens de API Pix? Já para exploração de gateways LLM e servidores MCP contra empresas da região: Impacto regional não demonstrado nas fontes consultadas. A exposição existe onde esses produtos estão acessíveis pela internet.

Ação para amanhã: nomeie um dono para o inventário e marque a revisão da semana 1 na agenda.

Checklist completo, matriz de patch e os dias 31 a 90:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=reports&report=reports%2Fintel%2F2026-11-20-vulnerabilidades-e-incidentes-ia.md

#CiberSegurança #SegurançaDaInformação #PME #InteligênciaArtificial

## Imagem sugerida

- **Arquivo:** captura de tela da seção 20 do relatório na aba Relatórios (link acima), com a lista "Primeiros 30 dias: conter" visível, recortada em 1200×627.
- **Texto alternativo:** "Trecho do relatório do LLMInjection com a lista de verificação dos primeiros 30 dias: inventariar serviços de IA, aplicar correções P0 e P1, rodar as hipóteses de caça, implantar duas detecções de comportamento, fixar ações de CI e revisar concessões OAuth."
- Alternativa sem captura: `assets/llminjection-banner.svg`, com o mesmo texto alternativo adaptado ao banner.

## Fontes e verificação

| Afirmação no post | Onde está no repositório |
| --- | --- |
| Os seis passos (inventário, P0 e P1 e interfaces fora da internet, H1 a H7 e rotação, duas detecções de comportamento, ações de CI por SHA e segredos fora de workflows de terceiros, revisão de OAuth) | Relatório principal, seção 20, "Primeiros 30 dias: conter". A divisão por semanas é adaptação editorial do post, não está no relatório. |
| P0 em até 72 horas; presumir comprometimento se esteve exposto | Relatório principal, seção 20, "Matriz de priorização de patch" (linha P0) |
| Tirar da internet interfaces administrativas de IA | Relatório principal, seção 1, "O que decidir agora", item 1; seção 20 |
| Hipóteses H1 a H7 | Relatório principal, seção 17 |
| Duas detecções de comportamento | Relatório principal, seções 16 e 20; `DET-AI-053`, `DET-AI-011` em `data/detections.json` |
| Risco regional mais demonstrado: fraude contra Pix, boleto e CNAB | Relatório principal, seção 23, "Leitura para o defensor brasileiro"; `CAMPAIGN-BREEZE-COMET-PAYMENTS` |
| Certificados e-CNPJ e tokens de API Pix como ativo a mapear | `CAMPAIGN-BR-ERP-ECNPJ-PIX-AGENTIC` (certificados e-CNPJ levados de clientes de ERP e usados para obter token Pix); relatório, seção 23 |
| Gateways LLM e MCP na região: sem impacto regional demonstrado; exposição onde acessíveis pela internet | Relatório principal, seção 23, último parágrafo |
| Dias 31 a 90 | Relatório principal, seção 20 |
| Link: relatório na aba Relatórios | `site/app.js` (parâmetro `report`), `site/spaces.js` |
