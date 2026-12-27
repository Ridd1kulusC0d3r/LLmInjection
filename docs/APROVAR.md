# Aprovar um PR com `/aprovar`

O GitHub não deixa o autor aprovar o próprio PR, e todos os PRs deste repositório saem pela conta do dono. Para aprovar pelo celular ou a partir do site, comente no PR, sozinho na primeira linha:

```
/aprovar
```

O workflow `.github/workflows/approve-command.yml` então:

1. reage com 👀 ao comentário;
2. confere que o comentário é do dono do repositório, que o PR está aberto, não é rascunho e vem de um branch deste repositório (nunca de fork);
3. confere que o GitHub não vê conflito e que todos os checks do commit atual terminaram com sucesso;
4. mescla exatamente esse commit (um push feito depois do comentário não entra) e dispara o deploy do site.

Se algo falhar, ele comenta no PR dizendo o quê, e nada é mesclado. Comentários de outras pessoas e textos como `/aprovarX` são ignorados.
