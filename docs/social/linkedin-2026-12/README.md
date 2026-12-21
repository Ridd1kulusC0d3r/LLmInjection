# Posts de LinkedIn: dezembro de 2026 e janeiro de 2027

TLP:CLEAR. Catorze peças em português do Brasil (treze posts e um carrossel), uma por público e por dia, escritas a partir do relatório principal (`reports/intel/2026-11-20-vulnerabilidades-e-incidentes-ia.md`, corte 2026-12-21), de `data/` e de `docs/`. Cada arquivo traz o texto pronto, hashtags, imagem sugerida com texto alternativo e a tabela "Fontes e verificação" com o registro ou a seção de cada número.

Estes rascunhos ficam em `docs/social/` de propósito: tudo em `reports/` entra na aba Relatórios do site e no feed.

Horários em America/Sao_Paulo. A janela preferida é de terça a quinta pela manhã (`docs/NEWSLETTER.md`); as quartas do lote A ficam às 9h para não coincidir com a edição semanal das 8h. As exceções (vésperas de feriado, uma sexta) estão explicadas no cabeçalho de cada arquivo.

| Data | Hora | Arquivo | Público | Tema |
| --- | --- | --- | --- | --- |
| 2026-12-22 (ter) | 08h30 | [A01-ciso-plano-de-controle-de-ia.md](A01-ciso-plano-de-controle-de-ia.md) | CISO e lideranças que reportam ao conselho | Plano de controle de IA como alvo de 2026; três indicadores para o comitê de risco |
| 2026-12-23 (qua) | 09h00 | [A02-soc-maturidade-de-deteccao.md](A02-soc-maturidade-de-deteccao.md) | Analistas de SOC e engenheiros de detecção | 83 detecções, nenhuma em N3; começar pelas regras de comportamento |
| 2026-12-24 (quinta) | 10h00 | [B04-estudantes-como-ler-o-repositorio.md](B04-estudantes-como-ler-o-repositorio.md) | Estudantes e pessoas em transição para CTI e segurança de IA | Exercício de leitura de registros: status de evidência, confiança ICD 203 e regra do publicador único |
| 2026-12-29 (ter) | 08h30 | [A03-hunting-persistencia-em-configuracao-de-agente.md](A03-hunting-persistencia-em-configuracao-de-agente.md) | Threat hunters | Hipótese H7: hooks e tarefas plantados em configuração de agente (AI Hulud) |
| 2026-12-30 (qua) | 09h00 | [A04-cloud-llmjacking-e-chaves-de-modelo.md](A04-cloud-llmjacking-e-chaves-de-modelo.md) | Engenharia de nuvem e de plataforma | LLMjacking a partir de token de nuvem; alerta DET-AI-080; saída de rede de avaliações |
| 2026-12-31 (quinta) | 09h00 | [B07-carrossel-ano-da-ia-agentica-no-crime.md](B07-carrossel-ano-da-ia-agentica-no-crime.md) | Público amplo de segurança | Carrossel de 10 slides: o ano da IA agêntica no crime, 10 fatos com fonte |
| 2027-01-05 (ter) | 08h30 | [A05-fraude-financeira-brasil-latam.md](A05-fraude-financeira-brasil-latam.md) | Prevenção a fraude e segurança financeira, Brasil e América Latina | Pix, boleto e CNAB: o que foi visto, o que é avaliado e o que não está demonstrado |
| 2027-01-06 (qua) | 09h00 | [A06-cti-metodo-premissas-e-indicadores.md](A06-cti-metodo-premissas-e-indicadores.md) | Analistas de CTI | ICD 203, Admiralty em duas dimensões, publicador único, I&W e checagem de premissas |
| 2027-01-07 (qui) | 08h30 | [A07-media-empresa-primeiros-30-dias.md](A07-media-empresa-primeiros-30-dias.md) | Lideranças de segurança em médias empresas brasileiras | Primeiros 30 dias, semana a semana, com o recorte brasileiro |
| 2027-01-08 (sexta) | 09h00 | [B05-imprensa-o-que-e-real-e-o-que-e-exagero.md](B05-imprensa-o-que-e-real-e-o-que-e-exagero.md) | Jornalistas e público em geral | O que as fontes sustentam sobre IA no crime e como a confiança funciona |
| 2027-01-12 (terça) | 08h30 | [B01-appsec-configuracao-de-agente-e-codigo.md](B01-appsec-configuracao-de-agente-e-codigo.md) | Desenvolvimento e AppSec | Skills e arquivos de configuração de agente como código executável |
| 2027-01-13 (quarta) | 08h30 | [B02-mlops-gateway-e-chaves-de-modelo.md](B02-mlops-gateway-e-chaves-de-modelo.md) | Engenharia de IA/ML e MLOps | Gateway LLM como cofre de chaves; LLMjacking; separar inferência de administração |
| 2027-01-14 (quinta) | 08h30 | [B03-grc-o-que-exigir-de-fornecedores-de-ia.md](B03-grc-o-que-exigir-de-fornecedores-de-ia.md) | GRC, risco e jurídico | O que exigir de fornecedores de agentes de IA e como pesar a evidência |
| 2027-01-19 (terça) | 08h30 | [B06-red-team-panorama-de-ferramentas-ofensivas.md](B06-red-team-panorama-de-ferramentas-ofensivas.md) | Red team e segurança ofensiva | Ferramentas ofensivas agênticas por peso (dossiês, exposição, grafo) e guardrails de engajamento |

## Antes de publicar

- Abrir cada link do site e conferir se os números não mudaram depois do corte de 2026-12-21. `make check` compara o relatório com `data/`, mas não estes posts.
- B06: os números de exposição vêm de `docs/EXPOSURE-OFFENSIVE-AGENCY.md`, que muda todo dia; o post cita o dia de referência 2026-12-20.
- Nenhum post cita pessoa física, contato privado ou item TLP:GREEN/AMBER; indicadores aparecem defangados.
