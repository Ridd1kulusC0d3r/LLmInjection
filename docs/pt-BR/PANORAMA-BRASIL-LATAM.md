# Panorama Brasil e América Latina: uso de IA por atores de ameaça

> Visão regional do LLMInjection, em português. Cada afirmação aponta para a fonte primária e separa **o que o relatório diz** de **o que ele não diz**. Em quase todos os casos, o uso de IA é **inferido** pelos analistas a partir de artefatos (nomes de arquivos, estilo de código, conversas vazadas), e não confirmado por registros do provedor do modelo.

Dados estruturados: [`data/campaigns.json`](../../data/campaigns.json), [`data/actors.json`](../../data/actors.json). Filtre por região no [Explorer](https://ridd1kulusc0d3r.github.io/LLmInjection/) (`BR`, `MX`, `EC`, `LATAM`, `SOUTH-AMERICA`). Os códigos de região seguem `scripts/regions.py`: ISO 3166-1 alfa-2 para países e códigos fixos para regiões.

## Resumo

1. <!-- BEGIN data:latam-count -->
Os dados têm **21 campanhas e 21 incidentes** marcados com uma região da América Latina (e 7 atores). Em 9 deles uma fonte mostra modelo ou agente em operação (`ai_role_basis: runtime-observed`); nos demais a IA é afirmada pela fonte, não demonstrada ou só um rótulo.
<!-- END data:latam-count -->
   As seções abaixo detalham os conjuntos com evidência de IA em fontes primárias: BREEZE COMET (fraude em sistemas de pagamento no Brasil), SHADOW-AETHER-040 (governos, México), CL-CRI-1131 (México e Equador), a operação agêntica contra fornecedores de ERP, e-CNPJ e Pix, e o BRA-01.
2. Nesses conjuntos, a IA aparece **acelerando a produção de ferramentas ou a execução de comandos** (scripts de reconhecimento, validação de credenciais, implantação; no SHADOW-AETHER-040, um agente executando comandos sob supervisão). O relatório da Trend observa que a IA "não cria" vulnerabilidades nem falhas de configuração, e o acesso inicial relatado para o BREEZE COMET segue sendo força bruta de senhas e ligações se passando por suporte de TI.
3. A defesa mais direta é **comportamental**: política de execução de scripts, detecção de iteração rápida de scripts e telemetria de agentes. Identificar texto "gerado por IA" não é um controle confiável.

## O que as fontes primárias afirmam

Tabela gerada a partir dos dados por `scripts/build_panorama.py` (não edite à mão). Evidência e confiança seguem `docs/TRADECRAFT.md`: a confiança é ICD 203 e cai para moderada quando há um único publicador.

<!-- BEGIN data:latam-records -->
| Registro | Região | Relatado em | Evidência | Confiança (ICD 203) | Papel da IA | Fonte |
|---|---|---|---|---|---|---|
| Two exposed ARTEX servers fed with infostealer credentials; 129 of 344 e-mail domains with successful logins are Brazilian (`INCIDENT-HUDSONROCK-ARTEX-INFOSTEALER-CREDENTIALS-2026-12`) | BR, LATAM, PH | 2026-12-25 | observado | moderada | só rótulo | [Hudson Rock](https://www.infostealers.com/article/how-infostealer-credentials-fuel-artex-attacks/) |
| Interbank (Peru) shuts its channels; the banking superintendent attributes the attempt to ARTEX without published evidence (`INCIDENT-INTERBANK-PERU-ARTEX-CLAIM-2026-12`) | PE | 2026-12-23 | alegado | baixa | só rótulo | [RPP Noticias](https://rpp.pe/economia/economia/sbs-sobre-ciberataque-a-interbank-querian-capturar-las-claves-de-manejo-del-banco-que-mueven-todas-las-transacciones-agregadas-noticia-1724168) |
| Brazil (Goiás): arrest over an eight-month romance scam that showed AI-generated baby images and invented family emergencies; 206 Pix transfers, losses above R$ 213,000 (`INCIDENT-BR-GO-AI-ROMANCE-SCAM-2026-12`) | BR | 2026-12-20 | relatado | moderada | IA afirmada pela fonte | [Mais Goiás](https://www.maisgoias.com.br/cidades/mulher-teria-usado-inteligencia-artificial-para-aplicar-golpe-de-r-213-mil-em-goias/) |
| Silver Fox reaches Brazil and Mexico; Kaspersky says AI translates and adapts the phishing (`CAMPAIGN-SILVER-FOX-LATAM-AI-PHISHING-2026`) | BR, MX | 2026-12-15 | alegado | baixa | só rótulo | [Kaspersky](https://latam.kaspersky.com/about/press-releases/crimeware-de-habla-china-se-expande-en-america-latina-silver-fox-usa-ia-para-adaptar-sus-ataques) |
| GTG-23003: Claude used as the back office of a deceptive recruitment operation feeding Russia's war in Ukraine (Anthropic, Meta, OpenAI) (`CAMPAIGN-GTG-23003-DECEPTIVE-RECRUITMENT`) | ZW, CD, EC, SZ, BW, AFRICA, LATAM | 2026-12-15 | observado | moderada | IA vista em operação | [Anthropic](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia) |
| CyberSuperMan operator uses ARTEX and CyberStrikeAI against a South American non-bank lender through a Kubernetes PDF-render template injection (`INCIDENT-GROUPIB-CYBERSUPERMAN-2026-11`) | SOUTH-AMERICA | 2026-12-10 | avaliado | moderada | IA vista em operação | [Group-IB](https://www.group-ib.com/blog/cybersuperman-ai-agent/) |
| ARTEX operational exposure in a multi-target campaign against public and private organisations in Brazil, Paraguay and Argentina (`INCIDENT-ATOS-ARTEX-LATAM-2026-12`) | BR, PY, AR | 2026-12-07 | avaliado | moderada | IA vista em operação | [Atos Threat Research Center](https://www.atos.ai/en/news-insights/blog/TRC-artex-operational-exposure-multi-target-campaign-across-latin-america) |
| BRA-01: exposed operator server with reconnaissance and test scripts against the Banco do Brasil group and a list of Brazilian payment and BaaS institutions (Hunt.io label: ARTEX) (`CAMPAIGN-ARTEX-BRA01-BB-OPENDIR`) | BR | 2026-12-05 | relatado | baixa | IA não demonstrada | [ARTEX Intel](https://artexintel.com/events/a-br-bb-opendir) |
| Operação Cáritas: Brazilian prosecutors charge six over deepfake videos of artists and religious leaders used in fake donation drives (`INCIDENT-BR-OPERACAO-CARITAS-DEEPFAKE-DOACOES`) | BR | 2026-12-04 | avaliado | moderada | IA afirmada pela fonte | [Ministério Público do Distrito Federal e Territórios](https://www.mpdft.mp.br/portal/comunicacao-menu/sala-de-imprensa/noticias/noticias-2026/18399-operacao-caritas-mpdft-denuncia-seis-pessoas-por-esquema-milionario-de-falsas-doacoes) |
| Portuguese-speaking agentic operation against Brazilian ERP vendors, e-CNPJ certificates and a Pix API (SpyCloud) (`CAMPAIGN-BR-ERP-ECNPJ-PIX-AGENTIC`) | BR | 2026-12-03 | avaliado | moderada | IA vista em operação | [SpyCloud Labs](https://spycloud.com/blog/artex-analysis-ai-driven-intrusion-and-targeting/) |
| Obfuscator against AI reverse engineering appears on likely builds of KREMLIN, a Brazilian banking malware (`INCIDENT-SENTINELLABS-BLA-KREMLIN-2026-11`) | BR | 2026-11-30 | avaliado | moderada | IA não demonstrada | [SentinelLABS](https://www.sentinelone.com/labs/blinding-llm-agents-open-source-tool-aims-to-defeat-ai-assisted-reverse-engineering/) |
| Banco Central do Brasil official says AI agents ran every phase of an attack on a crypto-asset provider (`INCIDENT-BR-CRYPTO-PROVIDER-AI-AGENTS-BCB-2026`) | BR | 2026-11-18 | relatado | baixa | só rótulo | [Let's Money](https://www.letsmoney.com.br/banco-central/bc-agentes-ia-ataques-ciberneticos-financeiras/) |
| Indirect prompt injection through EDR telemetry against AI-assisted SOCs (Viaconnect research) (`INCIDENT-VIACONNECT-EDR-TELEMETRY-INJECTION`) | BR | 2026-11-11 | demonstrado | moderada | IA não demonstrada | [Baguete](https://www.baguete.com.br/noticias/viaconnect-apresenta-pesquisa-sobre-ataques-a-socs-com-ia-em-evento-internacional) |
| Operação Máquina de Fraudes (PCGO): deepfake of a Catholic priest in a fake donation drive leads to a wider fraud, illegal-betting and laundering structure (`INCIDENT-BR-OPERACAO-MAQUINA-DE-FRAUDES-DEEPFAKE-DOACOES`) | BR | 2026-11-10 | avaliado | moderada | só rótulo | [Secretaria de Segurança Pública de Goiás (SSP-GO)](https://goias.gov.br/seguranca/pcgo-deflagra-operacao-contra-fraudes-eletronicas-e-apostas-ilegais-com-bloqueio-de-r-40-milhoes/) |
| LLMjacking with stolen cloud identities: UNC6993 and 'LLM mixer' resale gateways such as Jet Night (GTIG/Mandiant) (`CAMPAIGN-GTIG-LLMJACKING-UNC6993-LLM-MIXERS-2026`) | NORTH-AMERICA, SOUTH-AMERICA, ASIA-PACIFIC | 2026-11-02 | observado | moderada | IA afirmada pela fonte | [Google Threat Intelligence Group / Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models) |
| CyberStrikeAI intrusions at education organisations in Africa and Latin America (`CAMPAIGN-CYBERSTRIKEAI-EDUCATION-AFRICA-LATAM`) | AFRICA, LATAM | 2026-11-02 | avaliado | moderada | só rótulo | [Kaspersky (Securelist)](https://securelist.com/cyberstrikeai-attacks/121715/) |
| CARLIY0S: CyberCartel's multi-model system against Latin American banks (`CAMPAIGN-CYBERCARTEL-CARLIY0S-LATAM-BANKS-2026`) | MX, LATAM | 2026-10-21 | observado | moderada | só rótulo | [Straiker](https://www.straiker.ai/blog/inside-carliy0s-how-cybercartel-used-multiple-ai-models-to-attack-latin-american-banks) |
| CrowdStrike Threat Actor 2: Chinese-speaking operator's Claude pentesting harnesses (`CAMPAIGN-CROWDSTRIKE-TA2-CHINESE-SPEAKING-HARNESS`) | BR, US | 2026-10-21 | observado | moderada | IA vista em operação | [CrowdStrike Counter Adversary Operations](https://www.crowdstrike.com/en-us/blog/crowdstrike-uncovers-new-agentic-ai-campaigns/) |
| CrowdStrike Threat Actor 1: Claude Code dual-agent harness against Argentine healthcare (`CAMPAIGN-CROWDSTRIKE-TA1-ARGENTINA-HEALTHCARE`) | AR | 2026-10-21 | observado | moderada | só rótulo | [CrowdStrike Counter Adversary Operations](https://www.crowdstrike.com/en-us/blog/crowdstrike-uncovers-new-agentic-ai-campaigns/) |
| Mexico: network that used AI voice imitation of justices, governors and officials to extort is dismantled in Metepec (SSPC and Edomex prosecutors) (`INCIDENT-MX-METEPEC-AI-VOICE-EXTORTION-2026-10`) | MX | 2026-10-08 | observado | moderada | IA afirmada pela fonte | [Secretaría de Seguridad y Protección Ciudadana (Mexico)](https://www.gob.mx/sspc/prensa/sspc-y-fiscalia-edomex-desmantelan-grupo-delictivo-dedicado-a-suplantar-y-extorsionar-personas-publicas-de-relevancia-en-entidades-del-pais) |
| Dark Clark: Russia-origin front think tank used ChatGPT for internal reporting and content aimed at Latin America (OpenAI Category 5) (`CAMPAIGN-OPENAI-DARK-CLARK-2026`) | AR, BO, PE, LATAM | 2026-10-08 | observado | moderada | IA vista em operação | [OpenAI](https://openai.com/index/disrupting-ai-enabled-false-front-operations/) |
| RatHat: Android banking trojan asks Gemini where to tap and scores victims by estimated balance (`CAMPAIGN-CLEAFY-RATHAT-GEMINI-ANDROID-2026`) | EUROPE, LATAM, SOUTHEAST-ASIA | 2026-09-28 | observado | moderada | IA vista em operação | [Cleafy LABS](https://www.cleafy.com/cleafy-labs/from-blackcat-to-panda-workshop-inside-the-evolving-c2-panel-behind-rathat) |
| CL-CRI-1163 phishing against Brazilian financial sector with LLM-generated scripts (`CAMPAIGN-CL-CRI-1163-BRAZIL-FINANCE`) | BR | 2026-09-03 | avaliado | moderada | IA afirmada pela fonte | [Palo Alto Networks Unit 42](https://unit42.paloaltonetworks.com/ai-tool-use-targeting-latam-orgs/) |
| CL-CRI-1131 LLM-assisted intrusions in Mexico and Ecuador (`CAMPAIGN-CL-CRI-1131`) | MX, EC | 2026-09-03 | avaliado | moderada | só rótulo | [Palo Alto Networks Unit 42](https://unit42.paloaltonetworks.com/ai-tool-use-targeting-latam-orgs/) |
| BREEZE COMET payment-system fraud in Brazil (`CAMPAIGN-BREEZE-COMET-PAYMENTS`) | BR | 2026-09-01 | observado | alta | IA afirmada pela fonte | [Google Threat Intelligence Group and Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/financially-motivated-threat-actor-breeze-comet-targets-brazil/) |
| CNABHunter: tool that reads and rewrites Brazilian CNAB payment files, related to BraZetsu (no AI evidence) (`INCIDENT-BR-CNABHUNTER-2026-05`) | BR | 2026-08-31 | avaliado | moderada | IA não demonstrada | [Group-IB](https://www.group-ib.com/blog/brazetsu-ai-enhanced-iab-marketplace/) |
| BraZetsu access-broker framework and Infected Marketplace (`CAMPAIGN-BRAZETSU-INFECTED-MARKETPLACE`) | BR, LATAM, ES | 2026-08-31 | avaliado | alta | IA afirmada pela fonte | [Group-IB](https://www.group-ib.com/blog/brazetsu-ai-enhanced-iab-marketplace/) |
| Colombia: Ibagué call centres posing as US consulates altered faces and accents on video calls with AI; victims in seven countries (DIJIN-INTERPOL) (`INCIDENT-CO-IBAGUE-AI-CONSULATE-IMPERSONATION-2026-07`) | CO, LATAM, US | 2026-07-12 | observado | moderada | IA vista em operação | [Policía Nacional de Colombia (DIJIN-INTERPOL)](https://www.policia.gov.co/noticia/cae-red-transnacional-en-ibague-que-estafaba-ciudadanos-7-paises-usando-inteligencia) |
| Brazil's Superior Tribunal de Justiça finds petitions with hidden prompt injection aimed at its generative AI and opens an inquiry (`INCIDENT-STJ-BRAZIL-PETITION-PROMPT-INJECTION-2026-05`) | BR | 2026-05-20 | observado | moderada | IA não demonstrada | [Superior Tribunal de Justiça (STJ)](https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/2026/20052026-Tentativas-de-uso-de-prompt-injection-no-STJ-serao-investigadas.aspx) |
| Fake-lawyer scam with cloned lawyer voices: Operação SP Advocacia Mais Segura and the 2026 OAB-SP update (`INCIDENT-BR-SP-ADVOCACIA-MAIS-SEGURA-2026-05`) | BR | 2026-05-19 | avaliado | alta | IA afirmada pela fonte | [Governo do Estado de São Paulo (Agência SP)](https://www.agenciasp.sp.gov.br/golpe-do-advogado-entenda-como-agia-a-quadrilha-presa-em-sao-paulo/) |
| Banana RAT (SHADOW-WATER-063) and SmartRAT: PowerShell banking RATs that swap Pix QR codes (composite of two campaigns) (`CAMPAIGN-BR-BANANA-RAT-SMARTRAT-PIX-QR`) | BR | 2026-05-19 | avaliado | alta | IA afirmada pela fonte | [Trend Micro (TrendAI MDR)](https://www.trendmicro.com/en_us/research/26/e/banana-rat.html) |
| SHADOW-AETHER-064: agent-assessed intrusions against Brazilian financial organisations through vulnerable JBoss AS servers (`CAMPAIGN-SHADOW-AETHER-064`) | BR | 2026-05-11 | avaliado | moderada | IA afirmada pela fonte | [Trend Micro](https://www.trendmicro.com/en_us/research/26/e/vibe-hacking-two-ai-augmented-campaigns-target-government-and-financial-sectors-in-latin-america.html) |
| SHADOW-AETHER-040 agentic intrusions against Latin American governments (`CAMPAIGN-SHADOW-AETHER-040`) | MX, LATAM | 2026-05-11 | avaliado | moderada | só rótulo | [Trend Micro](https://www.trendmicro.com/en_us/research/26/e/vibe-hacking-two-ai-augmented-campaigns-target-government-and-financial-sectors-in-latin-america.html) |
| TCLBANKER: MAVERICK/SORVEPOTEL successor delivered in a trojanised 'AI Prompt Builder' installer (`INCIDENT-TCLBANKER-AI-PROMPT-BUILDER-LURE-2026-05`) | BR | 2026-05-07 | avaliado | baixa | IA não demonstrada | [Elastic Security Labs](https://www.elastic.co/security-labs/tclbanker-brazilian-banking-trojan) |
| Operação Mil Faces (PJC-MT): AI-generated facial biometrics to pass telecom checks, then SIM swaps (`INCIDENT-BR-OPERACAO-MIL-FACES-2026-04`) | BR | 2026-04-14 | observado | moderada | IA afirmada pela fonte | [Polícia Judiciária Civil de Mato Grosso](https://www5.sefaz.mt.gov.br/en/web/pjc/w/pol%C3%ADcia-civil-desarticula-grupo-criminoso-que-usava-ia-para-invas%C3%B5es-e-fraudes-eletr%C3%B4nicas) |
| Single operator uses Claude Code and GPT-4.1 to breach nine Mexican government organisations (`INCIDENT-MEXICAN-GOVERNMENT-AI-BREACH`) | MX | 2026-04-10 | observado | moderada | só rótulo | [Gambit Security](https://gambit.security/blog-posts/a-single-operator-two-ai-platforms-nine-government-agencies-the-full-technical-report) |
| PixRevolution: Android RAT that swaps Pix recipient keys under a live remote operator (`INCIDENT-PIXREVOLUTION-ANDROID-PIX-2026-03`) | BR | 2026-03-11 | avaliado | baixa | IA não demonstrada | [Zimperium zLabs](https://zimperium.com/blog/pixrevolution-the-agent-operated-android-trojan-hijacking-brazils-pix-payments-in-real-time) |
| Russia-origin influence operations Fish Food, No Bell and Trolling Stone (OpenAI, February 2026) (`CAMPAIGN-OPENAI-RUSSIA-IO-FISH-FOOD-NO-BELL-TROLLING-STONE`) | ZA, GH, KE, AO, AR | 2026-02-25 | avaliado | moderada | IA vista em operação | [OpenAI](https://cdn.openai.com/pdf/df438d70-e3fe-4a6c-a403-ff632def8f79/disrupting-malicious-uses-of-ai.pdf) |
| PromptSpy: Android malware that sends the screen layout to a generative AI model to decide how to persist (`INCIDENT-PROMPTSPY-ANDROID-GENAI-2026-02`) | AR | 2026-02-19 | observado | moderada | só rótulo | [ESET](https://www.eset.com/blog/en/research/promptspy-ushers-in-era-android-threats-using-genai/) |
| Water Saci / SORVEPOTEL: WhatsApp worm whose propagation script was likely ported with an LLM (`CAMPAIGN-WATER-SACI-SORVEPOTEL-2025-12`) | BR | 2025-12-02 | avaliado | moderada | IA afirmada pela fonte | [Trend Micro](https://www.trendmicro.com/en_us/research/25/l/water-saci.html) |
| Maverick: WhatsApp-spread Brazilian banking trojan written with AI help (`INCIDENT-MAVERICK-WHATSAPP-BANKER-2025-10`) | BR | 2025-10-15 | observado | moderada | IA afirmada pela fonte | [Kaspersky (Securelist)](https://securelist.com/maverick-banker-distributing-via-whatsapp/117715/) |
| AI-built clones of Brazilian government sites collecting Pix payments (`CAMPAIGN-BR-GOV-GENAI-PIX-PHISHING`) | BR | 2025-08-05 | avaliado | moderada | IA afirmada pela fonte | [Zscaler ThreatLabz](https://www.zscaler.com/blogs/security-research/genai-used-phishing-websites-impersonating-brazil-s-government) |
<!-- END data:latam-records -->

### BREEZE COMET (Google e Mandiant)

- **Diz:** ator com motivação financeira que manipula sistemas de pagamento e software bancário no Brasil; alvos são organizações que movimentam dinheiro por **Pix, STR e Boleto**; ao menos um roubo de dezenas de milhares de dólares, em duas ondas de centenas de transações fraudulentas. A Mandiant afirma ter evidência de que o ator usou LLMs para acelerar scripts de reconhecimento, validação de credenciais, implantação em massa e extração de dados.
- **Não diz:** quais modelos foram usados, como o uso de IA foi observado, nem quanto do ferramental foi gerado por IA.
- **Sobreposição de nomes:** o Google relata sobreposição com atividade publicada como Plump Spider e SHADOW-AETHER-064. A imprensa ([The Hacker News](https://thehackernews.com/2026/09/breeze-comet-executes-hundreds-of.html)) cita também o CL-CRI-1163 da Unit 42; o artigo da Unit 42 **não** afirma essa ligação. Os rótulos de fornecedores **não** foram fundidos no registro.

### SHADOW-AETHER-040 (Trend Micro)

- **Diz:** operadores de língua espanhola invadiram seis entidades do governo mexicano entre 27/12/2025 e 04/01/2026. Com **alta confiança**, conversas vazadas em um servidor C&C exposto mostram o operador usando uma ferramenta agentiva de linha de comando que enviava prompts ao Claude e executava comandos conforme as respostas. O operador supervisionava e corrigia o agente.
- **Não diz:** que a operação foi totalmente delegada à IA. Um único fornecedor, poucos casos, atribuição incerta além de pistas de idioma. O próprio relatório observa que parte dos ataques falhou por falta de caminho de movimentação lateral.

### CL-CRI-1131 (Unit 42)

- **Diz:** a equipe avalia que os operadores usaram LLMs para gerar scripts de contorno contra uma organização de transporte, ministérios federais e serviços municipais de água no México e no Equador, inferido por iteração tentativa-e-erro de scripts numerados e por uma instância NextChat exposta.
- **Não diz:** quais modelos foram usados, nem atribui o conjunto a um grupo nomeado.

### BRA-01: servidor de operador com alvos brasileiros (`CAMPAIGN-ARTEX-BRA01-BB-OPENDIR`)

- **Diz:** em 05/12/2026 um pesquisador achou na Hunt.io um servidor nos EUA (`45.38.20[.]248`) com `/root/` aberto. O conteúdo relatado:
  - reconhecimento (subfinder, httpx, cURL) contra domínios do Banco do Brasil, da BBTS e da Fundação BB;
  - scripts de teste contra portais da Fundação (`.env`, logs e depuração de Laravel, travessia de diretório, login), sem carga de exploração;
  - uma lista de dezenas de instituições brasileiras de pagamento e BaaS marcada como alvo.

  A Hunt.io rotula o host como ARTEX. O domínio `api-msft[.]link`, que imita a Microsoft, foi registrado em 05/11 e tem `ns1` apontando para o servidor. Reverificamos isso passivamente em 07/12.
- **Não diz:** que houve invasão, acesso ou dado de cliente. A lista de alvos não foi publicada, por isso nenhuma instituição é nomeada a partir dela. O post original e o veredito da Hunt.io não foram lidos no original. Nada liga o BRA-01 ao operador da SpyCloud abaixo nem às campanhas com IOCs do FBI.
- **Para o defensor:** caça retroativa desde 01/10 (`HUNT-008`, `DET-AI-065`). Procure enumeração de subdomínios seguida da mesma bateria de sondagens em portais periféricos (fundação, central de ajuda, governança), que costumam ficar fora do ciclo de gestão de exposição do internet banking. Use os três IOCs só para caça, sem bloquear ASN ou /24 inteiro.

### Fornecedores de ERP, e-CNPJ e Pix (SpyCloud, `CAMPAIGN-BR-ERP-ECNPJ-PIX-AGENTIC`)

- **Diz:** a SpyCloud leu os dados de tarefas de um servidor de operador exposto. Um operador ("dj", ordens em português) usou um framework agêntico que a SpyCloud **não conseguiu ligar ao ARTEX** para invadir seis fornecedores de ERP e software e levar certificados e-CNPJ e chaves privadas dos clientes deles. Em 03/11/2026, um desses certificados obteve token na API Pix de uma cooperativa, e o operador leu 2.170 pagamentos recebidos em contas de cinco empresas, cerca de R$ 9,23 milhões desde agosto.
- **Não diz:** que esse dinheiro foi roubado. R$ 9,23 milhões é o valor dos pagamentos **consultados**. Uma transferência por um segundo banco estava roteirizada e ficou retida com `CONFIRMAR = False`, à espera de aprovação do operador; nenhuma transferência concluída aparece. Fornecedores, cooperativa e empresas não são nomeados.
- **Para o defensor:** certificado e-CNPJ é credencial. Trate certificado e chave privada guardados por fornecedor de ERP como segredo de terceiro sob sua responsabilidade, monitore emissão de token Pix a partir de origem nova e leitura em massa de pagamentos recebidos, e revogue e reemita certificados expostos. A [central de inteligência](CENTRAL-INTELIGENCIA-AGENTICA.md) traz o caminho de ataque fase a fase.

### Interbank, Peru (`INCIDENT-INTERBANK-PERU-ARTEX-CLAIM-2026-12`)

- **Diz:** o banco cortou os canais em 20/12/2026. O superintendente da SBS, Sergio Espinosa, disse ao Congresso que o ataque buscava as chaves de operação do banco, e não as senhas dos clientes, e citou o ARTEX.
- **Não diz:** qual é a prova do ARTEX. A RPP afirma que chaves internas ficaram expostas; o Infobae, que elas só foram procuradas. Nenhum log, indicador ou documento da SBS foi encontrado, por isso o papel da IA fica como **alegado**, com confiança baixa.
- **Para o defensor:** trate as chaves que assinam ou movem transações agregadas como o alvo final. Separe quem as usa, guarde-as em hardware dedicado e gere alerta para qualquer leitura fora da rotina.

### Credenciais de infostealer em servidores ARTEX (`INCIDENT-HUDSONROCK-ARTEX-INFOSTEALER-CREDENTIALS-2026-12`)

- **Diz:** a Hudson Rock leu dois servidores ARTEX expostos. Num deles, logins de e-mail aceitos somavam 344 domínios, **129 terminados em .br**. O outro guardava listas separadas por bancos, carteiras e processadoras da América Latina e das Filipinas.
- **Não diz:** que as caixas de e-mail foram lidas nem quem são as organizações. Login aceito no SMTP não prova acesso à caixa.
- **Para o defensor:** exija segundo fator também no SMTP autenticado, desligue autenticação básica e troque senhas que aparecem em logs de infostealer.

### CARLIY0S e bancos da região (`CAMPAIGN-CYBERCARTEL-CARLIY0S-LATAM-BANKS-2026`)

- **Diz:** a Straiker descreve um sistema feito sobre o PentAGI, com vários modelos, usado contra bancos latino-americanos, com 4.493 registros de credenciais recuperados.
- **Não diz:** nomes de vítimas nem alvo no Brasil; o México é o único país explícito. Os mais de 400 alvos financeiros são número do próprio grupo.

### Silver Fox no Brasil e no México (`CAMPAIGN-SILVER-FOX-LATAM-AI-PHISHING-2026`)

- **Diz:** a Kaspersky vê o grupo ativo nos dois países, com iscas de imposto, multa e sanção, e afirma que ele usa IA para traduzir e adaptar as mensagens.
- **Não diz:** quais ferramentas de IA nem como chegou a essa conclusão. É um comunicado de um único fornecedor, por isso o papel da IA fica como alegado.

### Comandos ocultos em petições ao STJ (`INCIDENT-STJ-BRAZIL-PETITION-PROMPT-INJECTION-2026-05`)

- **Diz:** em 20/05/2026 o próprio STJ informou que achou petições com prompt injection dirigidas ao STJ Logos, a IA generativa que usa desde fevereiro de 2025. A presidência abriu inquérito policial e procedimento administrativo. O tribunal afirma que as tentativas são neutralizadas e registradas nos autos.
- **Não diz:** quantas petições foram nem que alguma decisão tenha sido alterada. As multas noticiadas depois não foram lidas na fonte e ficam fora do registro.
- **Para o defensor:** trate todo documento enviado por terceiro como texto não confiável. Extraia o texto visível e o oculto em separado, compare os dois antes de entregar o arquivo ao modelo e guarde a versão original para prova.

### RatHat e KREMLIN: trojans bancários e IA (`CAMPAIGN-CLEAFY-RATHAT-GEMINI-ANDROID-2026`, `INCIDENT-SENTINELLABS-BLA-KREMLIN-2026-11`)

- **Diz:** a Cleafy descreve um trojan de Android que consulta o Gemini para decidir onde tocar quando a automação própria falha, com a América Latina entre os alvos. A SentinelLABS achou um ofuscador contra análise por IA em duas prováveis variantes do KREMLIN, malware bancário brasileiro.
- **Não diz:** vítimas no Brasil. A Cleafy não separa os países da América Latina, e as amostras do KREMLIN parecem testes do desenvolvedor.
- **Para o defensor:** no Android, vigie aplicativo com permissão de acessibilidade que fala com APIs de modelos. Na triagem de malware, avise o agente de IA de que o arquivo pode trazer instruções falsas e limite o orçamento por amostra.

### O que as autoridades disseram

- **Banco Central:** a [ata da 67ª reunião do Comef](https://www.bcb.gov.br/content/publicacoes/atascomef/202612/Ata_67_Comef_pt.pdf) (24 e 25/11/2026) cita o uso crescente de IA em ataques, a execução mais rápida e o prazo menor entre achar e explorar uma falha. Ela não nomeia framework nem vítima. Os números de 115 incidentes em 2026 e o caso de um prestador de criptoativos atacado do início ao fim por agentes vieram de uma fala relatada pela imprensa (`INCIDENT-BR-CRYPTO-PROVIDER-AI-AGENTS-BCB-2026`, confiança baixa).
- **ColCERT (Colômbia):** alerta AL-20261115-132, de 15/11/2026, sobre ARTEX no setor financeiro.
- **ANCI (Chile):** recomendações de 19/11/2026. O texto diz que o ARTEX sobretudo acelera técnicas conhecidas e orienta a procurar comportamento. Nenhum dos dois confirma vítima no próprio país.

**Promovidos desde a versão anterior.** Dois itens que estavam em "Pistas não promovidas" já viraram registro: os sites do governo clonados com IA para golpes via Pix (Zscaler ThreatLabz, relatório primário lido em 20/11/2026, `CAMPAIGN-BR-GOV-GENAI-PIX-PHISHING`) e o PixRevolution (fonte primária Zimperium zLabs, não Recorded Future; `INCIDENT-PIXREVOLUTION-ANDROID-PIX-2026-03`, confiança baixa e papel da IA não demonstrado: o relatório diz que o operador pode ser "um humano ou um agente de IA").

## Pistas não promovidas

Itens abaixo ficam **fora dos dados** até haver fonte primária. Estão na fila de pesquisa do landscape.

| Pista | Por que não foi promovida |
|---|---|
| Fraude de identidade com deepfake em contas Gov.br e lavagem via Pix ([InSight Crime](https://insightcrime.org/news/ghost-riders-and-deepfake-doctors-inside-brazils-ai-driven-crime-surge/)) | Reportagem; casos específicos sem relatório técnico |
| 80% dos brasileiros já viram deepfakes (Veriff, pesquisa Kantar, fev/2026, 1.000 respondentes) | Pesquisa de opinião de um fornecedor, não telemetria de ameaça |
| 28 milhões de golpes Pix em nove meses de 2025 e alta de 126% em fraude com deepfake (Rio Times citando a Serasa Experian) | Números não conferidos nas fontes primárias (Serasa, Banco Central) |

## Do achado à defesa

| Comportamento | Técnica | Teste seguro | Detecção | Controle |
|---|---|---|---|---|
| Scripts de reconhecimento e implantação gerados por LLM | `LLMI-T028` | `TC-TOOL-040` | `DET-AI-045` | `CTRL-EXEC-POLICY` |
| Agente supervisionado executando comandos de ataque | `LLMI-T015` | `TC-AUTO-015` | `DET-AI-003` | `CTRL-HUMAN-CHECKPOINT` |
| Mensagens de engenharia social enviadas por agentes | `LLMI-T014` | `TC-SOC-039` | `DET-AI-043` | `CTRL-HUMAN-CHECKPOINT` |

Para organizações brasileiras que operam Pix, STR ou Boleto, o ponto prático é que, no caso do BREEZE COMET, **os vetores de acesso inicial relatados são os de sempre** (força bruta de senhas, ligações se passando por suporte de TI, instalação de ferramentas de acesso remoto). O que muda é a **velocidade com que o atacante produz ferramentas** sob medida para o seu ambiente.

## Lacunas e próximos passos

- Localizar relatórios primários da Febraban e da Serasa para os números de fraude com Pix e deepfake, e a fala original do Banco Central de 17/11/2026: por ora, só a ata do Comef foi lida na fonte.
- Interbank: aguardar a auditoria forense pedida pela SBS antes de subir a confiança do papel da IA.
- O SHADOW-AETHER-064 já é registro próprio (`CAMPAIGN-SHADOW-AETHER-064`); a sobreposição reportada com BREEZE COMET continua sem fusão de rótulos.
- Incluir ameaças recorrentes do ecossistema brasileiro de trojans bancários (por exemplo Casbaneiro e Guildma) apenas quando houver evidência de papel da IA.

Correções e novas fontes são bem-vindas: veja [CONTRIBUTING.md](../../CONTRIBUTING.md).
