# LLMInjection no Wazuh

Regras e listas para usar as detecções do repositório num manager Wazuh. Tudo em `detections/wazuh/` é gerado por `scripts/build_wazuh.py` a partir das regras Sigma (`detections/sigma/`) e dos IOCs (`detections/iocs/*.csv`). Não edite à mão: rode `make wazuh`.

**Status:** experimental. A lógica foi conferida contra as fixtures Sigma (`tests/test_wazuh_rules.py`): toda fixture positiva dispara e nenhuma negativa dispara. Ainda **não** foi validada em `wazuh-logtest` num manager real. Esse é o primeiro passo no seu lab.

## O que entra

| Arquivo | Conteúdo |
|---|---|
| `llminjection_rules.xml` | Regras 100800+ convertidas do Sigma, filhas dos grupos Sysmon (`sysmon_event1`, `sysmon_event_11`, `sysmon_event3`) |
| `llminjection_ioc_rules.xml` | Regras 100990+ que consultam as listas CDB (IP de destino, consulta DNS, IP de origem em log web) e uma regex para domínios de callback OAST |
| `lists/llminjection-ip`, `-domain`, `-sha256` | Listas CDB `chave:fonte`, já sem defang |
| `COVERAGE.md` | Regra por regra: convertida ou não, e o motivo |

A conversão cobre o Sysmon no Windows. Regras de Linux (auditd), proxy, web server, CloudTrail e harness de agente ficam de fora, porque o Wazuh não tem decoder padrão com esses campos. O `COVERAGE.md` diz o motivo de cada uma.

## Instalação no manager

```bash
sudo cp detections/wazuh/llminjection_*.xml /var/ossec/etc/rules/
sudo cp detections/wazuh/lists/llminjection-* /var/ossec/etc/lists/
# em /var/ossec/etc/ossec.conf, dentro de <ruleset>:
#   <list>etc/lists/llminjection-ip</list>
#   <list>etc/lists/llminjection-domain</list>
#   <list>etc/lists/llminjection-sha256</list>
sudo chown wazuh:wazuh /var/ossec/etc/rules/llminjection_*.xml /var/ossec/etc/lists/llminjection-*
sudo systemctl restart wazuh-manager
```

O agente Windows precisa encaminhar o canal `Microsoft-Windows-Sysmon/Operational`, com os eventos 1, 3, 11 e 22 habilitados na configuração do Sysmon.

## Teste rápido (DET-AI-068, agente iniciado por PowerShell oculto)

Rode `sudo /var/ossec/bin/wazuh-logtest` e cole um evento de processo do Sysmon no formato do eventchannel, por exemplo:

```json
{"win":{"system":{"providerName":"Microsoft-Windows-Sysmon","eventID":"1","channel":"Microsoft-Windows-Sysmon/Operational"},"eventdata":{"image":"C:\\\\Users\\\\lab\\\\AppData\\\\Local\\\\PDFViewer\\\\ai\\\\opencode.exe","parentImage":"C:\\\\Windows\\\\System32\\\\WindowsPowerShell\\\\v1.0\\\\powershell.exe","parentCommandLine":"powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\\\\Users\\\\lab\\\\AppData\\\\Local\\\\PDFViewer\\\\run-ai.ps1","commandLine":"opencode.exe run"}}}
```

O resultado esperado é a regra 1008xx com a descrição `LLMInjection DET-AI-068`. Se nada disparar, confira primeiro se o evento casa a regra base do Sysmon (`sysmon_event1`) da sua versão do ruleset.

## Fluxo de trabalho

1. Nova detecção: escreva a Sigma e as fixtures em `tests/sigma/`.
2. `make wazuh` regenera o XML e as listas; `make check` falha se esquecer.
3. Valide no `wazuh-logtest` e só depois suba para o manager de produção.
