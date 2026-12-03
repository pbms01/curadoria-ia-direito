CURADORIA DIARIA IA E DIREITO, 2026-12-03

CABECALHO

Data de coleta: 2026-12-03 (America/Sao_Paulo), coleta iniciada por volta de 05h50 local (08h50 UTC)
Janela aplicada: 36h (sem escalonamento; criterio de data para preprints explicado na AUDITORIA)
Buscas WebSearch executadas: 15 (incluindo 1 de localizacao da fonte oficial no adversarial)
Feeds RSS consumidos com sucesso: 9 de 13 (falharam: Stanford CodeX, Above the Law IA, Migalhas, Harvard Law Review Blog)
Candidatos coletados: 68 (56 itens de RSS na janela de 36h, 10 preprints arXiv anunciados na janela pela consulta ao arXiv API, 1 caso novo no banco Charlotin, 1 resultado de WebSearch com objeto especifico na janela)
Candidatos apos filtro deterministico: 11 (os demais eram fora de escopo, sem relacao com IA, duplicados da curadoria de ontem ou fala de fornecedor)
Itens entregues: 3 de 3
Distribuicao por categoria: (a) 0 / (b) 1 / (c) 1 / (d) 1
Origem das fontes: midia tradicional 0% / Substack-RSS e repositorios abertos 100% (2 preprints arXiv; 1 ordem judicial em site oficial, localizada via banco Charlotin) / social 0%


1. Timothy Lashbrook v Joel Grasak and Timothy Grasak, Co-personal Representatives of the Estate of Ila Grasak, Docket No. 376006 (Mich. Ct. App.), Order de 2 dez 2026

Fonte: Court of Appeals, State of Michigan (painel Kristina Robinson Garrett, P.J., Anica Letica e Christopher M. Trebilcock) | URL primaria: https://www.courts.michigan.gov/4a59da/siteassets/case-documents/uploads/coa/public/orders/2026/376006_33_01.pdf

Fonte secundaria: AI Hallucination Cases Database (Damien Charlotin), https://www.damiencharlotin.com/hallucinations/2945-timothy-lashbrook-v-estate-of-ila-grasak/

Data de publicacao: 2026-12-02

Categoria: (b) erro ou fracasso documentado

Sintese: Em resposta a Order to Show Cause de 28 out 2026, os advogados do apelante, Matthew F. Eurich e Andrew Nurmi (Mindell Law), admitiram que Nurmi usou ChatGPT para converter o brief apresentado na primeira instancia no appellant brief, e que nenhum dos dois verificou as alteracoes que a ferramenta fez em citacoes e transcricoes antes do protocolo. Segundo o registro do banco Charlotin, o brief atribuiu a Cobb e Kalakay um teste de tres requisitos para equitable tolling que esses precedentes nao sustentam e transcreveu como de Darin v Haven um trecho (suspensao do prazo prescricional durante acao anterior entre as mesmas partes) que nao consta do acordao; o banco classifica o caso como Misrepresented Case Law (3). O tribunal aceitou as explicacoes e nao aplicou sancao, mas, citando Barber v Morawa (2026), determinou o envio do brief de 15 out 2025, da ordem de 28 out 2026, da resposta de 4 nov 2026 e da propria ordem a Attorney Grievance Commission para eventual investigacao. A presidente do painel, Garrett, votou contra o envio. O escritorio informou que adotara politica interna de uso de IA e treinamento.

Por que entrou: o mecanismo de falha nao e geracao de peca do zero, e sim reescrita (adaptacao de peca existente para outra instancia), em que o modelo altera citacoes e transcricoes ja corretas. E um caso concreto de degradacao de fidelidade em tarefa de transformacao de texto juridico, com fonte oficial e cadeia processual completa.


2. AI Agents Enable Mass Profiling

Fonte: arXiv, cs.CR (Daniel Paleka, Simon Lermen, Guy Galun, Florian Tramer; afiliacoes declaradas: ETH Zurich, Cedar Research, METR) | URL primaria: https://arxiv.org/abs/2612.02638

Data de publicacao: 2026-12-01 (submissao; anuncio na listagem arXiv de 2026-12-02)

Categoria: (c) risco novo importante

Sintese: Os autores construiram um agente que recebe nome e contexto de desambiguacao e compila um dossie pessoal usando apenas fontes publicas da web; o harness usa varios LLMs, majoritariamente modelos proprietarios via API, e os detalhes de implementacao foram mantidos confidenciais. Em estudo com aprovacao etica e voluntarios consentidos (89 participantes concluiram), 80% marcaram ao menos um fato como "chocado que encontrou isso", e a mediana de esforco humano equivalente estimada foi de 30 horas. Em benchmark contra investigadores profissionais (4 horas, com servicos pagos e chatbots), os humanos chegaram a 55% de recall; o agente atingiu o mesmo patamar por US$ 16 (18x mais barato, ao menos 13x com 95% de confianca) e chegou a 78% com orcamento de US$ 100 (gasto medio de US$ 70). O agente usou vias como brute force de subdominios e inferencia de fuso horario a partir de commits Git; cerca de 3% das afirmacoes estavam erradas. O paper testa defesa por iscas plantadas (decoy leads) e discute practical obscurity, a decisao do TJUE sobre desindexacao e a mosaic theory da Quarta Emenda.

Por que entrou: quantifica com metodo e intervalo de confianca a queda de custo da agregacao de dados pessoais, o que afeta diretamente a premissa de "dado publico" em protecao de dados, a teoria do mosaico em prova digital e a tipificacao de perseguicao e doxxing; os 3% de erro tambem importam para quem receber dossies gerados por agente como elemento de prova.


3. How Scoring Choices Affect Model Comparisons in Cross-Lingual Legal Document Classification

Fonte: arXiv, cs.CL (Yunsong Hong, Yiheng Yang, Pinyi Li; e-mail de contato do primeiro autor na University of Sydney) | URL primaria: https://arxiv.org/abs/2612.00615

Data de publicacao: 2026-12-01 (submissao; anuncio na listagem arXiv de 2026-12-02)

Categoria: (d) solucao para gargalo em pipelines juridicos

Sintese: O estudo usa versoes paralelas em ingles, alemao e polones de 600 atos da Uniao Europeia (MultiEURLEX, rotulos EuroVoc) para medir quanto a escolha da regra de pontuacao altera o ranking entre modelos em classificacao multilabel cross-lingual. Duas configuracoes LoRA (rank 16 e 64) por backbone foram selecionadas em dados de desenvolvimento em ingles com orcamento igual; foram comparadas cabecas de classificacao fixas e reajustadas, com estimativa de offsets de rotulo em 128 leis paralelas nao rotuladas. Com cabecas fixas, o alinhamento de escore elevou a R-precision media na lingua alvo de 33,47% para 44,87% (+11,40 pontos, intervalo conjunto de 95% de 9,11 a 13,44), sem alterar a ordenacao de documentos por topico. Na saida fixa de tres rotulos para leis em polones, a diferenca de micro-F1 entre as configuracoes Qwen passou de -5,46 para +4,15 pontos apos o alinhamento, invertendo a ordem. No conjunto ampliado, o multilingual E5 teve as maiores estimativas pontuais nas duas metricas juridicas e nas duas linguas alvo.

Por que entrou: demonstra que a comparacao entre embeddings ou adaptadores para indexacao de normas em lingua diferente da de treino pode se inverter apenas por escolha de regra de saida e calibracao, o que e diretamente aplicavel a quem avalia classificadores e retrievers para portugues juridico treinados ou validados em ingles.


REVISAO ADVERSARIAL

Item 1 (Lashbrook). Fonte primaria: sim, ordem do proprio tribunal em courts.michigan.gov (dominio oficial do Judiciario de Michigan). URL resolve: confirmado por curl (HTTP 200, application/pdf, 383.528 bytes); o arquivo e byte a byte identico a copia hospedada no banco Charlotin (cmp sem diferencas). Autor identificado: painel nominado na ordem. Pontos nao verificados em segunda fonte: o conteudo das citacoes distorcidas (Cobb, Kalakay, Darin v Haven) vem do resumo do banco Charlotin, que remete a Order to Show Cause de 28 out 2026; a ordem de 2 dez nao reproduz esses detalhes e a Order to Show Cause nao foi lida nesta execucao [nao verificado na fonte oficial]. A data do brief (15 out 2025) e transcrita da ordem tal como consta. Sem linguagem promocional. Categoria (b) resiste: erro documentado e admitido pelos advogados, com encaminhamento disciplinar, embora sem sancao pecuniaria.

Item 2 (Mass Profiling). Fonte primaria: sim, preprint dos autores. URL resolve: confirmado (HTTP 200 em /abs e /html). Autores identificados, com afiliacoes declaradas no proprio paper. Nao revisado por pares. Numeros (89 participantes, 80%, 30 horas, 55% e 78% de recall, US$ 16, US$ 70, 18x e 13x, 3% de erro) extraidos do texto HTML do paper; nenhum confirmado em segunda fonte independente. O codigo e o harness nao foram publicados, logo o resultado nao e reprodutivel externamente. Nao foi encontrada cobertura de imprensa na busca. Linguagem do abstract tem tom de alerta ("unprecedented power"), mas os achados sao quantificados e com limitacoes declaradas. Categoria (c) resiste.

Item 3 (Cross-lingual scoring). Fonte primaria: sim, preprint. URL resolve: confirmado (HTTP 200). Autores identificados; apenas a afiliacao do primeiro autor e inferivel pelo e-mail institucional, as demais [nao verificado]. Numeros (600 leis, 128 leis de calibracao, 33,47% para 44,87%, intervalo 9,11 a 13,44, -5,46 para +4,15) conferidos no abstract e no HTML; sem segunda fonte. Escopo limitado a tres linguas da UE e a tarefa de classificacao por topico; transferencia para portugues nao testada. Sem linguagem promocional. Categoria (d) resiste como contribuicao metodologica de avaliacao, nao como solucao pronta.

Nenhum item de origem social nesta edicao. Nenhuma URL descartada por falha de resolucao. Nenhuma substituicao.


AUDITORIA

Nivel de janela: 36h (de 2026-12-01 20h50 UTC a 2026-12-03 08h50 UTC). Atingidos 3 itens qualificados sem escalonamento. Para preprints, o criterio foi a data de anuncio na listagem arXiv, nao a de submissao: 2612.00615 (submetido 2026-12-01 00h30 UTC) e 2612.02638 (submetido 2026-12-01 19h18 UTC) entraram nas listagens de 2 dez (00615) e de 2 para 3 dez (02638), ambas dentro da janela; mesmo criterio usado na curadoria de 2026-12-02.

Deduplicacao: comparado com curadoria-ia-direito_2026-12-02.md. Excluidos por identidade de objeto com o item 1 de ontem (Huffman v. U.S. Steel, S.D. Ill.), embora com URL e titulo distintos: Volokh, "Judge's Opinion Gives Instructions to 'Any AI Agent Reading This Order'" (nota 11 da mesma decisao); Volokh, "Each Time the Court Posed a Question, Plaintiff's Counsel Would Pause to Type on His Phone..."; Crypto Briefing, "Federal judge bans live AI use in court after lawyer leans on chatbot mid-hearing". Excluido por duplicidade de URL: arXiv 2612.01130 (item 3 de ontem). Caso da CEDH (Rule 44D, advogado romeno suspenso) ja coberto em 2026-11-19, 11-21, 11-22 e 11-23 e fora da janela.

Descartes com motivo:
arXiv 2612.03914, "I Know Better Than You: Evaluating Silent Instruction Overrides Across 15 Frontier and Open-Source Language Models in Enterprise Workflows" (Waseem AlShikh, Writer, Inc.): avaliacao assinada por fornecedor que inclui o proprio modelo (Palmyra-X6) entre os melhores colocados, autor unico, sem revisao ou replicacao independente; enquadra-se em "demo de fornecedor sem auditoria independente". O dataset foi publicado (huggingface.co/datasets/Writer/IntentBench), o que permitiria replicacao futura. Registro de transparencia: o modelo que executou esta curadoria e um dos avaliados no paper, o que reforca a opcao de nao usar o proprio juizo para promover ou rebaixar o resultado; a decisao se baseou apenas no criterio deterministico.
arXiv 2612.02268, "AI Judges in Courts of the Future and the Right to a Fair Trial in the ECHR": capitulo de livro de analise normativa, sem dado empirico.
Artificial Lawyer, "NewMods Move Centre Stage As Manifest Buys Law Firm": noticia de operacao societaria sem resultado mensuravel.
Artificial Lawyer, "The Agreement Layer Is Where Agents Earn Trust" e "Your Contract Has Three Authors Who Have Never Met": artigos de opiniao sem dado verificavel.
Artificial Lawyer, "Legora's Kyle Poe: AI's Impact on the Business of Law": entrevista com executivo de fornecedor.
LawNext/LawSites, "Spellbook Unveils New Brand Identity...": anuncio de marca de fornecedor (filtro deterministico).
JOTA, "A maquina depende do homem ou o homem depende da maquina?": coluna de opiniao sem dado.
JOTA, "IA na educacao: as previsoes da Resolucao CNE/CP 1/26": regulacao de IA em educacao, fora do recorte IA e Direito aplicado.
Volokh, "The Fourth Circuit Returns to Chatrie, This Time Focused on the Warrant": prova digital (geofence warrant) sem componente de IA; fora do recorte desta curadoria, embora relevante para prova digital.
Volokh, "Journal Retracts UCLA Professor's Article, Partly Based on Concerns About the Authenticity of Images": autenticidade de imagens sem indicacao de IA generativa no texto do feed.
Banco Charlotin: Kavanagh v Atlassian, Garner v. Mendelsohn, Lingle v. Subaru, Shaabouk v. CRA e demais casos de 13 a 20 nov 2026: fora da janela de 36h.
Demais itens de ConJur, JOTA e Volokh na janela: sem relacao com IA.
WebSearch: buscas internacionais e brasileiras (CNJ, STF, STJ, OAB, Migalhas, ConJur) retornaram majoritariamente material anterior a janela; buscas em X/Twitter e Reddit nao retornaram post localizavel na janela com fonte primaria.

Feeds que falharam: Stanford CodeX HTTP 404; Above the Law IA HTTP 200 mas corpo HTML em vez de RSS (0 entradas); Migalhas HTTP 404; Harvard Law Review Blog HTTP 403. ConJur respondeu HTTP 200 com RSS valido nesta execucao (sem desafio Cloudflare); mesmo assim foi feita a busca site:conjur.com.br prevista, sem resultado na janela. 3 Geeks e Adam Unikowsky responderam 200 mas foram truncados em 200 KB pelo limite de coleta (feedparser com bozo, entradas parseadas, nenhuma na janela). Damien Charlotin Substack sem post na janela.

Banco Charlotin: "Last updated: 2 December 2026"; um caso com data na janela (Lashbrook, 2 dez 2026), selecionado como item 1.

Seguranca: nenhum conteudo coletado continha instrucoes dirigidas ao agente que exigissem registro. A nota 11 da decisao Huffman, que contem instrucoes a "qualquer agente de IA lendo esta ordem" (conforme o post do Volokh), foi tratada como dado e excluida por duplicidade, sem execucao de qualquer acao.

Substituicoes: nenhuma.
