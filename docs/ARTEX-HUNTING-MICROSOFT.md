# Caça ao ARTEX em ambientes Microsoft

> Tabela de caça para Defender, Sentinel e Entra, conferida item a item nas fontes originais. Ela partiu de um infográfico que circulou no LinkedIn em dezembro de 2026 (`RQ-DIG-20261205-05`). Os números e limiares abaixo vêm das fontes citadas em cada linha, e não do infográfico. Quando o infográfico diz algo que a fonte não diz, isso aparece na última seção.
>
> **Indicador é pista, não prova.** Um sinal isolado não prova ARTEX, e uma caça vazia não prova que ninguém entrou. Os forks trocam rótulos (`CyberStrikeAI` → "Hounded", AntiFox), e os mesmos comportamentos aparecem com outras ferramentas.

Complementa o [mapa de detecções da ThreatDefence](ARTEX-DETECTION-MAP.md) e a §7 do [dossiê](../reports/dossiers/artex.md).

## Ritmo: o que distingue o agente

| Medida | Valor | Fonte |
|---|---|---|
| Acesso privilegiado depois do primeiro contato | menos de três horas, em várias intrusões do Storm-0940 | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` |
| Spray contra o Entra | mais de 151.000 falhas de login, pico de 2.900 por minuto | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` |
| Sondagem de permissões na AWS | 27 eventos em 23 segundos | `SRC-GTIG-ARTEX-2026-10` |
| Rajadas de execução | cerca de 2 a 25 s cada | `SRC-GTIG-ARTEX-2026-10` |
| Teste de escrita em blob do Azure | escrita e apagamento em cerca de 330 a 400 ms | `SRC-GTIG-ARTEX-2026-10` |

O ritmo não é constante. A CrowdStrike viu um operador humano decidindo nos pontos de escolha do VAPOR PANDA (`SRC-CROWDSTRIKE-VAPOR-PANDA-2026-10`), então há pausas longas entre as rajadas. Regra que exige velocidade o tempo todo perde essa atividade. Correlacione as rajadas no tempo e não espere uma taxa fixa.

## As seis consultas da Microsoft

Os limiares estão no código KQL do blog de 25/11 (`SRC-MSFT-ARTEX-DEFENDERS-2026-11`). A própria Microsoft pede que eles sejam ajustados ao ambiente.

| # | Consulta (título original) | Telemetria | Dispara quando | Ajuste |
|---|---|---|---|---|
| 1 | Web server processes running bursts of shell commands | MDE `DeviceProcessEvents` | processo web (w3wp, httpd, apache2, nginx, lighttpd, java, node, php*) abre shell ou ferramenta de download (sh, bash, cmd, PowerShell, curl, wget, nc, certutil, python3, perl) com **10 ou mais linhas de comando distintas em 5 min** | exclua servidores de build e automação que rodam shell sob Java ou Node.js |
| 2 | Script files written to web folders by web or database server processes | MDE `DeviceFileEvents` | .php, .jsp, .jspx, .asp, .aspx, .ashx, .phtml ou .asmx escritos por processo web ou de banco; **qualquer escrita por mysqld, mariadbd, postgres ou sqlservr**, ou **3 ou mais arquivos em 10 min** | inclui o banco que teve o log redirecionado para a pasta web |
| 3 | Commands that read several kinds of credential and secret files | MDE `DeviceProcessEvents` | **3 ou mais tipos** em 10 min entre /etc/shadow, .env, chaves SSH, .aws/credentials, .azure/, .kube/config, .git-credentials, .pgpass, .my.cnf, wp-config.php, web.config e appsettings.json | |
| 4 | Service principal sign-ins for several applications from one IP address | `EntraIdSpnSignInEvents` (exige Entra ID P2), sem identidades gerenciadas | um IP entra como **3 ou mais service principals em 1 h**, com pelo menos um sucesso e uma falha, ou usa user agent do ARTEX | erros **7000215** e **7000222** (segredo inválido ou expirado) mostram tentativa com credencial do app; sucesso depois deles, do mesmo endereço, pede investigação imediata |
| 5 | Machine-speed web request bursts and default ARTEX user agents | `W3CIISLog`, `AppServiceHTTPLogs`, `AGWAccessLogs` | um IP pede **100 ou mais caminhos distintos com 50 ou mais erros 4xx em 1 min**, ou qualquer pedido com user agent do ARTEX | |
| 6 | Application credential changes and role assignments by the same identity | `AuditLogs` | a mesma identidade faz, na mesma hora, "Add service principal credentials" (ou gestão de certificados e segredos) **e** "Add member to role" ou "Add app role assignment to service principal" | a consulta não testa o papel; o caso do app que se deu Global Administrator (Storm-0940) é coberto pelo alerta do Defender XDR abaixo |

## Artefatos que o próprio agente deixa

| Artefato | Onde procurar | Fonte |
|---|---|---|
| User agent `artex-enrich/*` (GET curto a cada ativo web novo) e `norma/*` (busca web interna do agente) | logs web, WAF, CDN | `SRC-MSFT-ARTEX-DEFENDERS-2026-11`; regra [`det-ai-048`](../detections/sigma/det-ai-048-artex-self-declared-pentest-web.yml) |
| Veredito antivírus `Behavior:Win64/ArtexAI` | Defender Antivirus | `SRC-MSFT-ARTEX-DEFENDERS-2026-11` |
| Arquivos `artex-probe-NNNNN` (números quase sequenciais) e contas com `ArtexProbe` no nome | storage, buckets, diretório de usuários, cadastro self-service | `SRC-GTIG-ARTEX-2026-10` |
| Pasta `C:\ProgramData\artx5v\`; parâmetros com `artx` ou `artex`; papéis de nuvem com prefixo `artx`; comentários `art18-` em comandos de administração | MDE, Activity Log | `SRC-CROWDSTRIKE-VAPOR-PANDA-2026-10` |
| Arquivos e caminhos começando com `artx`, sobretudo em `C:\Windows\Temp` | MDE `DeviceFileEvents` | `SRC-SOPHOS-ARTEX-XOPS-2026` |
| Marcadores `MARKER123` e `ARTX123` em saídas e arquivos de teste | arquivos, linhas de comando, corpo de requisição | `SRC-SOPHOS-ARTEX-XOPS-2026` |
| Ferramentas temporárias `i<intentID>[variante]_<propósito>.<ext>`, por exemplo `i12345_b2.ps1` | MDE | `SRC-SOPHOS-ARTEX-XOPS-2026`; o ID de intent sobe de alvo para alvo (`SRC-WIZ-INTENT-IDS`) |

Esses rótulos são os mais baratos de caçar e os primeiros a sumir num fork. Use-os para retro-hunt desde agosto de 2026, não como a única regra viva.

## Outras telemetrias

- **Active Directory:** os alertas do Defender for Identity da Microsoft cobrem Kerberoasting, DCSync, spray e enumeração de contas. Nos logs do controlador de domínio, isso corresponde aos eventos 4769 (Kerberoasting) e 4662 (DCSync), e a contas novas (4720). O FLASH do FBI (13/11, relido em 06/12) descreve, numa intrusão, mais de 110.000 objetos do AD enumerados, leitura de senhas do LAPS e inventário de máquinas sem sensor de EDR (`SRC-FBI-FLASH-20261113-ARTEX`).
- **Azure:** dry-run de deploy no ARM (8 s de validate em 11 tipos de recurso, segundo o GTIG), escrita e apagamento de blob de teste, login no Kudu/SCM, pico de leitura no Key Vault. O FBI pede caça a esses mesmos sinais (`SRC-FBI-FLASH-20261113-ARTEX`), e `DET-AI-046` e `DET-AI-047` os cobrem.
- **Saída de servidores para gateways de LLM e serviços de callback:** o FBI pede caça em gateways de LLM. Host de servidor falando com API de modelo ou com webhook e DNS log merece olhar, com a ressalva de que uma API de modelo legítima é contexto, não alerta. O FBI lista chamadas inesperadas a api.anthropic.com, api.deepseek.com, open.bigmodel.cn e api.x.ai (de um relatório da Zscaler) e saída de comandos enviada a endpoints rotativos do webhook.site. Investigue essas chamadas junto com outra atividade suspeita; sozinhas, elas não dizem nada.

## Alertas para confirmar que estão ligados

A Microsoft lista estes alertas como possíveis sinais da atividade, não como alertas específicos do ARTEX. Vale conferir se o produto está licenciado, o conector ligado e a regra ativa, porque alerta desligado não aparece no painel de status.

| Produto | Alertas mais ligados ao comportamento do ARTEX |
|---|---|
| Defender for Endpoint | Suspicious shell execution from PHP application; Possible Web Server compromise activity; Suspicious access of sensitive files; Suspicious process executed by network service; Possible reverse shell; Suspicious curl behavior |
| Defender for Identity | Possible Kerberoasting attack (e variantes por LDAP); DCSync attack; Suspected password spray attack; Possible service principal account secret leak; Suspicious service principal sign-in following credential addition; Suspicious Entra Graph API query observed |
| Defender XDR | Multiple Service Principal Sign-ins from Single IP; Application self-assigned Global Administrator role; Account compromised following a password-spray attack; Graph API activity from a Microsoft threat intelligence IP address |
| Defender for Cloud Apps e App governance | Suspicious addition of application role assignments by service principal to itself; Activities from suspicious user agents; Application initiating multiple failed KeyVault read activity with no success; App accessed from unusual location made anomalous Graph calls post certificate update |
| Defender for Cloud | Suspicious secret listing and query in a key vault; High volume of operations in a key vault; Unusual amount of data extracted from a storage account; Azure Resource Manager operation from suspicious IP address; Potential SQL injection; Suspicious user agent detected (proteção de IA) |
| Entra ID Protection (workload identities) | Leaked Credentials; Suspicious Sign-ins; Anomalous service principal activity; Malicious application |
| Sentinel (analytics) | Password spray attack against Microsoft Entra ID application; Malformed user agent |

A lista completa, com mais de 100 nomes, está no blog da Microsoft.

## Resposta

- **Service principal comprometido:** a Sophos recomenda um playbook que desativa o SP ou revoga as credenciais dele assim que o sinal dispara, e só depois o analista confirma (`SRC-SOPHOS-ARTEX-XOPS-2026`). Num ataque que chega ao privilégio em menos de três horas, esperar a triagem humana antes de conter custa caro. Teste o playbook antes, porque desativar um SP de produção derruba o que depende dele.
- **Retro-hunt:** a Sophos também pede auditoria de service principals, segredos e consentimentos criados desde setembro de 2026, e Conditional Access para identidades de workload.
- **Não contra-ataque.** Responder ofensivamente ao agente é hack-back, e este repositório não cobre isso (§10.1 do dossiê).

## O que o infográfico diz e as fontes não dizem

| Item do infográfico | O que a fonte diz |
|---|---|
| "Under three hours" como regra geral | A Microsoft diz "less than three hours" em várias intrusões do Storm-0940, não em todas. |
| "Six groups" | Não está no texto da Microsoft lido em 05/12. |
| Itens atribuídos ao FBI (LAPS, 110.000+ objetos, lista de destinos de saída) | Confirmados no PDF do FBI em 06/12. |
| Global Administrator na sequência credencial → papel | É um alerta do Defender XDR e uma observação do Storm-0940. A consulta 6 não testa o papel. |
| "3+ files in 10 minutes" | Está no código da consulta 2; o texto fala só em "several files in a short time". |
| Recorte só Microsoft | Os comentários do post já apontam o risco: os comportamentos acima pegam outras ferramentas agênticas, e focar só no nome ARTEX deixa o resto passar. |
