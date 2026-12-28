# Comece aqui: radar de fontes

O radar lê todo dia 76 fontes ativas (91 cadastradas) sobre ameaças a IA, LLMs e agentes, junta o que se repete, dá uma nota para cada pista
e aponta sites e repositórios que o LLMInjection ainda não conhece. Tudo é pista, não evidência.

1. **Ver funcionando sem internet:** dê dois cliques em `rodar-radar.sh` (Linux), `rodar-radar.command` (macOS) ou
   `rodar-radar.bat` (Windows), ou rode `make radar-demo`. O relatório sai em `dist/radar-demo.md`.
2. **Ligar no GitHub:** depois do merge, o workflow **Source radar (review only)** roda sozinho às 06h23 (Brasília) e
   abre um PR `chore: review source radar leads`. Para rodar na hora: Actions › Source radar › Run workflow.
3. **Ler o resultado:** no PR (relatório), no site em `static/radar.html` (link **Radar** no topo do Explorer) ou
   assinando `radar.xml` num leitor de RSS.
4. **Promover uma fonte nova:** avalie com `docs/SOURCE-GRADING.md`, inclua em `data/sources.json` e, se quiser
   vigiar, em `data/radar-feeds.json`.

Manual ilustrado: [manual.html](manual.html) · Documentação técnica: [../SOURCE-RADAR.md](../SOURCE-RADAR.md) ·
Testes: [RELATORIO-DE-TESTES.md](RELATORIO-DE-TESTES.md)
