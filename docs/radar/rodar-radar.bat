@echo off
rem Radar de fontes do LLMInjection: demonstração sem internet e, se você quiser, a coleta de verdade.
cd /d "%~dp0..\.."
if not exist dist mkdir dist
echo == Demonstracao (respostas gravadas, sem internet) ==
py -3 scripts\source_radar.py --config tests\fixtures\radar\config.json --fixture tests\fixtures\radar\responses.json --state dist\radar-demo.json --report dist\radar-demo.md --publish dist\radar-demo-site --now 2026-12-20T12:00:00Z
echo Relatorio da demonstracao: dist\radar-demo.md
set /p ans=Rodar a coleta de verdade agora (atualiza data\radar.json)? [s/N] 
if /i "%ans%"=="s" (py -3 scripts\source_radar.py & echo Relatorio: reports\intake\radar-latest.md)
pause
