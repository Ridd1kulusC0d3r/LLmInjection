# A02 · LinkedIn: 83 detecções, nenhuma validada em telemetria real

- **Público:** analistas de SOC e engenheiros de detecção
- **Data e hora sugeridas:** 2026-12-23 (quarta-feira), 09h00 (America/Sao_Paulo), depois da edição semanal das 8h
- **Tema:** maturidade de detecção para ataques a sistemas de IA; começar pelas regras de comportamento
- **TLP:** TLP:CLEAR
- **Registros usados:** `DET-AI-053`, `DET-AI-011`, `DET-AI-048`, `data/detections.json`, `lab-results/replay/synthetic-rules.json`
- **Seções usadas:** relatório principal, seções 1 (KJ12), 2 (detecções), 16 (telemetria, regras por produto, maturidade e cobertura por fonte de log) e 21 (R6); `docs/pt-BR/MATURIDADE-DETECCAO.md`

## Texto do post

O LLMInjection tem 83 detecções para ataques a sistemas de IA. Nenhuma está validada em telemetria real.
Escrever mais regras não fecha essa lacuna.

A contagem por nível de maturidade é esta: 54 em N0 (especificação), 4 em N1 (regra escrita), 25 em N2 (testada com fixtures no CI), nenhuma em N3 (validada em telemetria real) e nenhuma em N4 (em produção, com taxa de falso positivo medida).

O replay sintético ajuda, mas não sobe ninguém de nível: 16 das 25 regras testadas passam, com eventos montados a partir das strings da própria regra.

Onde a coleta existe e a regra não: 42 detecções dependem de logs de agentes e chamadas de ferramenta MCP, e 18 têm regra. Em identidade são 19, com 7 regras e 4 testadas.

Por onde começar? Pelo comportamento, não pela assinatura. Assinaturas por CVE envelhecem em semanas, e avaliamos como provável, com confiança moderada, que detecções por user agent e título de console percam eficácia até março de 2027. Duas regras em N2 cobrem a falha que ainda não tem CVE:
- DET-AI-053: processo de serviço de IA (gateway, construtor de agentes, MLOps) gerando shell ou utilitário de rede.
- DET-AI-011: arquivo de configuração de assistente ou IDE escrito por processo que não é o editor.

Falso positivo esperado: servidores MCP STDIO legítimos e scripts de bootstrap do time. Mantenha uma allowlist.

Ação: escolha uma dessas duas regras, rode na sua telemetria por duas semanas e registre data, ambiente e resultado. É isso que separa N2 de N3. Se quiser, devolva o resultado ao projeto por issue.

Matriz de detecções, com nível e fonte de log de cada uma:
https://ridd1kulusc0d3r.github.io/LLmInjection/#tab=detection

#DetectionEngineering #SOC #CiberSegurança #SegurançaDeIA

## Imagem sugerida

- **Arquivo:** `assets/coverage-matrix.svg` (matriz de cobertura por técnica, exportar em PNG).
- **Texto alternativo:** "Matriz de cobertura do LLMInjection por técnica: evidência, testes, detecções, controles e ferramentas. A nota diz que só 29 das 83 detecções existem como arquivo de regra; as demais são especificações."
- Conferência: 29 = 4 em N1 + 25 em N2, consistente com a seção 16.

## Fontes e verificação

| Afirmação no post | Onde está no repositório |
| --- | --- |
| 83 detecções; N0 54, N1 4, N2 25, N3 0, N4 0 | Relatório principal, seção 1 ("A base em números") e seção 16 ("Maturidade e cobertura por fonte de log"); `data/detections.json`, campo `maturity_level`; `docs/pt-BR/MATURIDADE-DETECCAO.md` |
| Definição de N3 (campo `validation` com data, ambiente e resultado) e N4 (`fp_rate`) | Relatório principal, seção 16, tabela de níveis |
| Replay sintético: 16 de 25 passam; não sobe a N3 | Relatório principal, seção 16; `lab-results/replay/synthetic-rules.json`; `scripts/synthetic_replay.py` |
| Agentes e MCP: 42 dependem, 18 com regra; identidade: 19, 7, 4 | Relatório principal, seção 16, tabela por fonte de log |
| Assinaturas por CVE envelhecem em semanas | Relatório principal, seção 16, parágrafo de abertura |
| Detecções por user agent e título de console perdem eficácia até março de 2027: provável, moderada | Relatório principal, seção 1, KJ12; `DET-AI-048` |
| DET-AI-053 e DET-AI-011 em N2 | `data/detections.json` (`DET-AI-053`, `DET-AI-011`, `maturity_level: N2`); relatório, seção 21, R6 |
| Falsos positivos esperados (MCP STDIO, bootstrap) | Relatório principal, seção 16, "Regras por produto", coluna de falso positivo |
| Link: página de detecções | `site/index.html` (`<section id="detection">`), grupo "hunting" em `TAB_GROUPS` de `site/app.js` |
