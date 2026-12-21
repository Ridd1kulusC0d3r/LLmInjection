# Painel LLmInjection (artifact Claude, tipo Data)

Painel com pressão × cobertura por técnica, fila de pesquisa, histórico do digest, IOCs e detecções (Sigma/Wazuh).

- Artifact: https://claude.ai/artifact/RTBFeT3KAUTK2p1wcnUXYj (slug `c602fbf4-2b9b-4c3e-b3bf-5a8ea26736d0`, privado ao dono até ser compartilhado)
- Página: `index.html` desta pasta é a cópia versionada de `files/index.html` do artifact.
- Dados: anexos CSV gerados por `scripts/build_dashboard_data.py` (o painel não lê o GitHub direto).

| Dataset do painel | Arquivo |
|---|---|
| `counts` | `dataset_counts.csv` |
| `techniques` | `techniques.csv` |
| `intake` | `digest_intake.csv` |
| `queue` | `queue_status.csv` |
| `detections` | `detections.csv` |
| `items` | `digest_items.csv` |
| `iocs` | `iocs_by_type.csv` |

## Atualizar

1. `python3 scripts/build_dashboard_data.py --out dist/dashboard`
2. Subir os 7 CSVs ao artifact (`upload_asset`) e, para cada dataset, `update` em `datasets/<id>` com o novo `source.url` e `updated: {at: <agora em ISO com Z>, by: ...}`.

A tarefa agendada diária faz isso depois do digest.
