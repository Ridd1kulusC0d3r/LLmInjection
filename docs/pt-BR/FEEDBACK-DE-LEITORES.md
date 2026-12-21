# Feedback de leitores e revisão das PIRs

TLP:CLEAR. Como a opinião de quem lê os produtos chega à revisão trimestral das [PIRs](../../data/pirs.json) (próxima: 2027-03-01).

## Como o leitor responde

- Cada relatório aberto no Explorer, cada página de registro (ator, campanha, incidente, ferramenta, vulnerabilidade, detecção) e cada registro analítico (indicadores e alertas, premissas-chave, lacunas de coleta, vitimologia) tem o link **Isto foi útil?**.
- O link abre o formulário de issue [`feedback-inteligencia.yml`](../../.github/ISSUE_TEMPLATE/feedback-inteligencia.yml) com o campo **Produto ou página** já preenchido pelo parâmetro `produto` da URL. Nada mais vai na URL.
- Campos: produto ou página; PIR que a leitura ajudou a responder (lista fixa, gerada de `data/pirs.json`); se foi útil (sim, em parte, não); que decisão informou; o que faltou.

## O que não coletamos

- Nenhum e-mail, nome ou contato: o formulário não pede e o validador (`scripts/cti_products.py`, chamado por `scripts/validate_intel.py`) falha se aparecer um endereço de e-mail no modelo.
- Nenhum rastreamento: o link é um `<a href>` comum para o GitHub, sem script de analytics, pixel, cookie ou identificador de sessão. O site não sabe quem clicou.
- A issue é pública; o próprio formulário avisa para não colar dado interno, credencial ou indicador sem desarmar.

## Como o feedback entra na revisão das PIRs

As issues ficam com os rótulos `feedback` e `pir-review`. Na revisão trimestral, o analista:

1. **Conta por PIR** as respostas sim / em parte / não. PIR com respostas "não" recorrentes, ou sem nenhuma resposta no trimestre, vai para a pauta: a pergunta ainda tem consumidor? A regra de `data/pirs.json` vale aqui: PIR sem consumidor é removida.
2. **Lê "que decisão isto informou"**. Decisão citada vira evidência de que a PIR tem consumidor; ela pode subir de prioridade. Nenhuma decisão citada não derruba a PIR sozinha, mas pede contato com o consumidor declarado.
3. **Lê "o que faltou"**. Cada falta que não estiver já em [lacunas de coleta](INDICADORES-PREMISSAS-LACUNAS.md#3-registro-de-lacunas-de-coleta) vira uma entrada `CG-###` nova (`data/collection-gaps.json`) com `origin` apontando a issue (`kind: analyst`), a PIR marcada e o tipo de coleta que a fecharia. Falta que repete uma lacuna existente só reforça a prioridade dela.
4. **Revê os indicadores e premissas** da PIR. Se o leitor diz que um julgamento não serviu porque uma premissa não vale no contexto dele, a premissa (`KA-###`) é reavaliada e, se for o caso, cai para "com ressalvas" ou "frágil".
5. **Registra o resultado** no [changelog de inteligência](../INTELLIGENCE-CHANGELOG.md) (o que mudou nas PIRs e por quê, citando as issues pelo número) e, se mudar a lógica de avaliação, numa nota de versão em `data/release-notes.json`.

Feedback não muda dado de ameaça. Um leitor que discorda de uma atribuição ou de um número abre o caminho normal: fonte nova lida no original, registro atualizado, changelog.
