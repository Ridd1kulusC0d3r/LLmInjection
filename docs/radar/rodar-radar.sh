#!/usr/bin/env bash
# Radar de fontes do LLMInjection: demonstração sem internet e, se você quiser, a coleta de verdade.
cd "$(dirname "$0")/../.." || exit 1
mkdir -p dist
echo "== Demonstração (respostas gravadas, sem internet) =="
python3 scripts/source_radar.py --config tests/fixtures/radar/config.json --fixture tests/fixtures/radar/responses.json \
  --state dist/radar-demo.json --report dist/radar-demo.md --publish dist/radar-demo-site --now 2026-12-20T12:00:00Z
echo "Relatório da demonstração: dist/radar-demo.md"
read -r -p "Rodar a coleta de verdade agora (atualiza data/radar.json)? [s/N] " ans
if [ "$ans" = "s" ] || [ "$ans" = "S" ]; then python3 scripts/source_radar.py; echo "Relatório: reports/intake/radar-latest.md"; fi
read -r -p "Pressione Enter para fechar." _
