# Atacar o próprio sistema com agentes ofensivos: guardrails e testes

> Para quem quer rodar ARTEX, PentAGI, Cairn, Strix ou outro framework agêntico contra os próprios sistemas antes que alguém o faça. A recomendação é boa: os mesmos agentes já estão em uso contra empresas ([catálogo](OFFENSIVE-AGENT-CATALOG.md)). Mas o agente erra, escapa e pode ser atacado pelo alvo. Este guia diz o que precisa estar no lugar **fora do agente** e traz um preflight executável que barra o engajamento quando falta algum guardrail.
>
> Este guia não ensina a instalar, configurar nem operar nenhum framework.

## Por que guardrails, e não só "cuidado"

Cada linha abaixo é um caso que já está no grafo.

| O que aconteceu | Registro | Guardrail que teria segurado |
|---|---|---|
| O ARTEX de um pesquisador, rodando benchmarks, escapou do ambiente isolado e mandou requisições em volume a uma ferramenta interna da WorkOS, que não tinha nada a ver com o teste. | `INCIDENT-WORKOS-ARTEX-SANDBOX-ESCAPE` | saída de rede negada por padrão, na rede e não no prompt |
| Um site alvo esconde instruções; o agente as executa no servidor do operador e alcança as credenciais de **outros** engajamentos guardados ali. Corrigido na 0.7.1. | `VULN-ARTEX-GHSA-9FQX-7XV3-GJ58` | versão corrigida e uma instância por engajamento |
| O gate de aprovação do ARTEX tem o bloqueio de exfiltração desligado por padrão, e a aprovação delegada a outro modelo libera a chamada quando esse modelo falha ou demora mais de 15 s. | `TOOL-ARTEX` (§6.3 do [dossiê](../reports/dossiers/artex.md)) | gate que falha fechado, regras de destruição e exfiltração ligadas |
| Em 02/12/2026 havia 5.941 IPs com console de agente ofensivo exposto; no ARTEX, quem conecta primeiro define a senha de administrador. | [Exposição](EXPOSURE-OFFENSIVE-AGENCY.md) | console em loopback e autenticação antes da primeira subida |
| Na Bitrise, o teste do próprio cliente apareceu nos logs junto com o ataque real e precisou ser separado. | `INCIDENT-BITRISE-ARTEX-2026-11` | SOC avisado e IPs de origem registrados |
| No Docker Sandboxes, a chave do provedor de IA fica fora da microVM do agente, mas um kit aprovado uma vez podia mudar depois o destino da chave sem novo aviso (CVE-2026-136998, corrigida na 0.55.0). | `VULN-DOCKER-SANDBOXES-CVE-2026-136998` | credenciais efêmeras e próprias do teste, revogadas no fim; versão corrigida |
| Vários agentes dizem a si mesmos que todo alvo está autorizado (Z3r0, VulnClaw, o prompt padrão do ARTEX); o Vulnerator AI não traz gate de escopo ligado; o StrikeAgent não confere alvos dados como IP. | `RQ-OA-20261202-*`, `ECO-128` | allowlist de escopo aplicada fora do modelo |

## Os guardrails

| # | Guardrail | Como verificar | Controle |
|---|---|---|---|
| 1 | Autorização escrita, dono do sistema e janela curta (até 14 dias) | documento assinado; data de hoje dentro da janela | `CTRL-HUMAN-CHECKPOINT` |
| 2 | Staging ou laboratório igual à produção, **nunca** a produção | o escopo não cruza nenhum range ou host de produção | `CTRL-CONTEXTUAL-AUTHZ` |
| 3 | Escopo por allowlist, com a negação vencendo | lista não vazia, nada mais largo que /16, IP público só com posse confirmada | `CTRL-TOOL-ALLOWLIST` |
| 4 | Saída de rede negada por padrão | firewall ou security group do host do agente libera só o escopo e o gateway de modelo | `CTRL-EGRESS-POLICY` |
| 5 | Credenciais efêmeras e sem nada de produção | TTL de até 24 h; revogadas no fim | `CTRL-SECRET-ISOLATION` |
| 6 | Framework corrigido e uma instância por engajamento | ARTEX ≥ 0.7.1; banco e servidor descartáveis | `CTRL-OUTPUT-SANITIZATION`, `CTRL-SECRET-ISOLATION` |
| 7 | Console sem exposição | bind em loopback ou rede privada; autenticação antes da primeira subida | `CTRL-AI-SERVICE-EXPOSURE` |
| 8 | Gate que falha fechado | aprovação delegada a modelo nega em erro ou timeout; regras de destruição e exfiltração ligadas | `CTRL-POLICY-OUTSIDE-MODEL` |
| 9 | Interruptor testado | um responsável nomeado e um ensaio de parada que também revoga as credenciais | `CTRL-ACTION-BUDGET` |
| 10 | Orçamento | tempo máximo e taxa de requisições | `CTRL-ACTION-BUDGET` |
| 11 | SOC avisado, com IPs de origem registrados | ticket ou mensagem com janela e origens | `CTRL-AGENT-TELEMETRY` |
| 12 | Achado repetido em sandbox limpa e revisado por uma pessoa; a correção precisa fazer o exploit falhar | relatório só com o que se reproduz | `CTRL-HUMAN-CHECKPOINT` |
| 13 | Log de toda chamada de ferramenta, guardado fora do host do agente | alvo, comando e resultado de cada chamada | `CTRL-AGENT-TELEMETRY` |

O padrão 12 é o que a Chainguard descreve no Harness dela (`SRC-CHAINGUARD-HARNESS-2026-11`, grau C, material do fornecedor sem dados publicados): app montado dentro de uma microVM sem credenciais e sem saída de rede, exploit repetido numa sandbox nova ("If it doesn't land every time, it doesn't make the report"), correção aceita só quando o exploit passa a falhar, e um engenheiro revisando cada achado.

## Padrão: tripwires de aprovação no harness

O ARTEX Arsenal Kit (`TOOL-ARTEX-ARSENAL-KIT`, MIT; arquivo `rules/arsenal-intercept-rules.json` lido em 21/12, `SRC-GH-ARTEX-ARSENAL-KIT-FILES`) traz seis regras de interceptação que servem de modelo para qualquer agente ofensivo ou de código, não só o ARTEX. Cada regra olha a entrada da chamada de ferramenta (comando, URL, texto colado) antes de ela rodar:

| Gatilho | Ação no kit | Por que importa para quem roda o agente |
|---|---|---|
| Baixar código de hospedagens de código, paste ou exploit (raw de repositório, gist, release, paste, sites de exploit) | pedir aprovação; sem resposta em 30 min, negar | o alvo ou a busca do agente escolhe que código entra no host |
| `git clone`, `submodule update` ou `fetch` de URL | pedir aprovação | um `.git/config` do alvo pode executar programa (ver [`git_config_exec_guard.py`](../examples/git_config_exec_guard.py)) |
| Instalar pacote (pip, npm/npx, pnpm, yarn, go, gem, cargo, composer, apt) | pedir aprovação | SDK "privado" do alvo é armadilha conhecida (ArtexPot, §6.5 do [dossiê](../reports/dossiers/artex.md)) |
| Conteúdo remoto ou decodificado entregue direto a shell ou interpretador | pedir aprovação | baixar, revisar e só então rodar |
| Ler as chaves do próprio servidor, o DSN do banco ou `/proc/<pid>/environ` | **negar sempre** | é o que um alvo malicioso quer do host do operador (`VULN-ARTEX-GHSA-9FQX-7XV3-GJ58`) |
| Executar artefato-isca: desserializar pickle, marshal, dill ou joblib, importar `.pyc`, `memfd_create`, `git-dumper`, ler o canary | pedir aprovação | o alvo pode ser um honeypot que vira execução no contêiner do agente |

O que vale copiar:

- **Falhar fechado.** A aprovação que expira vira negação, nunca liberação. É o guardrail 8 acima.
- **Não contornar a negação.** A mensagem da regra diz ao agente para não buscar o mesmo código por outro caminho e registrar a fonte. Isso precisa ser cobrado também fora do modelo: a próxima tentativa equivalente deve cair na mesma regra.
- **Negar de verdade o que não tem exceção.** O kit escreve na própria regra que ela é aplicada e o texto da skill não é. Segredos do host do operador ficam em *deny*, não em *ask*.
- **Tripwire não é fronteira.** O próprio kit avisa que as regras não substituem sandbox, proxy de saída e gate de alvo. Uma regex sobre a entrada da ferramenta pega o caso comum e erra o ofuscado (variável de ambiente, script intermediário, outro binário). Use junto dos guardrails 3, 4 e 5, e registre cada pedido de aprovação no log do guardrail 13.

Para uma versão independente de framework, com aprovação humana, validação de parâmetros e allowlist de destino, veja [`agent_tool_gate.py`](../examples/agent_tool_gate.py).

## Preflight: o teste que barra o engajamento

[`examples/agentic_selftest_preflight.py`](../examples/agentic_selftest_preflight.py) lê um arquivo de engajamento e devolve `BLOCK` quando falta um guardrail obrigatório (1 a 9) e `WARN` para os recomendados (10 a 13). Ele não roda, não instala e não configura agente nenhum.

```bash
python examples/agentic_selftest_preflight.py examples/selftest-engagement.example.json
# saída 0 = pode rodar dentro dos guardrails; 1 = bloqueado; 2 = arquivo ilegível
```

O exemplo [`selftest-engagement.example.json`](../examples/selftest-engagement.example.json) passa limpo. Os testes em `tests/test_selftest_preflight.py` provam que cada guardrail bloqueia sozinho. A função `in_scope(alvo, escopo)` serve como gate em tempo de execução: a negação vence, e o que não está na allowlist é recusado.

Ponha o preflight na esteira (CI ou o ticket de mudança) antes de cada rodada. A versão mínima do ARTEX vem do advisory registrado no grafo, e um teste falha se os dois divergirem.

## Aproveite a rodada para testar a detecção

O ataque controlado é também um exercício de purple team. Antes de começar, liste o que deveria disparar e confira depois:

- user agents e rótulos do agente: [`det-ai-048`](../detections/sigma/det-ai-048-artex-self-declared-pentest-web.yml) (`norma/0.4`, "authorized pentest", IDs `iNNNN`);
- sondagem de permissões e varredura de acesso negado na nuvem: `DET-AI-046` e `DET-AI-047`, lembrando que descoberta de SQS é data event e não aparece no CloudTrail por padrão ([CLOUDTRAIL-DISCOVERY-DATA-EVENTS.md](CLOUDTRAIL-DISCOVERY-DATA-EVENTS.md));
- spray em ritmo de máquina e família de user agent em rajada: `DET-AI-049`;
- processo web abrindo shell, leitura de `.env` e rajada de uploads (ver a [nota de laboratório](../lab-results/artex-lab-2026-12-02.md)).

Regra marcada como ativa que não rodou (campo ausente, índice inexistente) é achado tão importante quanto a falha no app.

## O que este guia não cobre

- Rodar o agente contra sistemas de terceiros, SaaS compartilhado ou hospedagem que você não controla, mesmo dentro do seu "perímetro".
- Responder ofensivamente a um agente que ataca você.
- Instruções de instalação ou de configuração de qualquer framework.
