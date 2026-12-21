---
title: "Alerta: <produto ou caso> · AAAA-MM-DD"
---

![Masthead](../../assets/reports/masthead-report.svg)

<p class="rpt-head"><span>LLMI-AL-AAAAMMDD-NN</span><span class="tlp">TLP:CLEAR</span><span>Publicado AAAA-MM-DD HH:MM BRT</span></p>

<div class="injected" markdown="1">
Para o que não pode esperar a edição semanal: entrada nova no KEV de software de IA, exploração em massa, pacote malicioso em circulação. Uma página, publicada no mesmo dia. Vira item da edição semanal seguinte.

Não comece do zero: `python scripts/build_product_lines.py flash VULN-… --date AAAA-MM-DD` gera o alerta a partir do registro (vulnerabilidade, incidente ou campanha) em `reports/flash/`, com fontes, detecções, controles e os julgamentos já publicados sobre o caso. Revise e complete só o que o registro não tem.
</div>

**Consumidor:** quem precisa agir (SOC, gestão de vulnerabilidades, dono do sistema)  
**Decisão apoiada:** corrigir, isolar, caçar ou rotacionar hoje  
**PIR atendidas:** `PIR-…`

> Probabilidade em termos do ICD 203 (quase sem chance 01-05% … quase certo 95-99%) e confiança (baixa, moderada, alta) separadas.

<div class="bluf" markdown="1">
O que aconteceu, quem precisa agir e o que fazer nas próximas 24 horas.
</div>

## 1. O que aconteceu

| Campo | Valor |
|---|---|
| Produto e versões afetadas | … |
| Identificador | CVE, GHSA ou nome do caso |
| Estado | exploração confirmada / PoC público / divulgado |
| Evidência | KEV (data), aviso do fornecedor, relato de terceiros com grau |

## 2. Você está exposto?
Como conferir versão e exposição, em comandos de leitura.

## 3. Faça agora
1. Corrigir ou isolar: versão mínima e alternativa se não der para atualizar.
2. Rotacionar: quais credenciais o produto guarda.
3. Procurar: a hipótese de hunting e a janela.

## 4. Detecção

| Detecção (`DET-AI-…`) | Onde procurar | O que confirma |
|---|---|---|

## 5. Indicadores

| Tipo | Valor (desarmado) | Tier | Válido até | Fonte |
|---|---|---|---|---|

## 5b. Julgamentos

| Julgamento | Probabilidade (ICD 203 e faixa) | Confiança | Origem |
|---|---|---|---|

Só julgamentos já publicados (data/predictions.json, dossiês, Diamond Model). Sem julgamento, escreva que o alerta relata fatos.

## 6. Brasil e América Latina
Evidência regional, ou a frase padrão de ausência.

## 7. Fontes e retroalimentação

| ID | Publicador | Grau | Data |
|---|---|---|---|

Registros criados: `VULN-…`, `INCIDENT-…`. Entra na edição semanal AAAA-Www.
