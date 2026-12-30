CURADORIA DIARIA IA E DIREITO, 2026-12-30

CABECALHO
Data de coleta: 2026-12-30, 05h51 a 06h05 (America/Sao_Paulo)
Janela aplicada: 7 dias (corte em 2026-12-23 09h01 UTC), apos escalonamento 36h, 72h, 7 dias
Buscas WebSearch executadas: 19 (15 de coleta e 4 de verificacao)
Feeds RSS consumidos com sucesso: 9 de 13
Candidatos coletados: 62 (38 entradas de feed RSS distintas com data na janela de 36h, sendo 16 do JOTA, 10 do ConJur, 9 do Volokh e 3 do LawNext/LawSites, que publicam o mesmo item com URL unica; 15 entradas de feed adicionais na janela ampliada, 14 do Volokh e 1 do 3 Geeks; 5 resultados de WebSearch com data na janela; 4 preprints do arXiv obtidos pela API com data na janela e relacao possivel com o tema; nenhum registro novo na base de Damien Charlotin com data na janela)
Candidatos apos filtro deterministico: 5 (57 excluidos: 49 entradas de feed sem relacao com IA, 1 manchete com termo vedado pelo filtro anti-hype, 1 demonstracao individual sem auditoria, 2 itens agregadores ou institucionais sem dado proprio, 2 preprints sem recorte juridico ou sem IA, 2 excluidos por deduplicacao)
Itens entregues: 3 de 3
Distribuicao por categoria: (a) 0 / (b) 1 / (c) 1 / (d) 1
Origem das fontes: midia tradicional 33% / Substack-RSS 0% / social 0% / repositorio de preprints (arXiv) 67% (fora das tres classes previstas); o item de midia esta ancorado no texto do Federal Register conferido no original


1. The SEC's Proposed Crypto Regulations Cite a "Study" by Two Nonexistent Authors With Fraudulent Academic Credentials
Fonte: Futurism (Joe Wilkins e Maggie Harrison Dupre) | URL primaria: https://www.govinfo.gov/content/pkg/FR-2026-08-21/html/2026-17183.htm
Fonte secundaria: https://futurism.com/artificial-intelligence/sec-crypto-regulatons-cite-study-nonexistent-authors (reportagem que identificou o problema)
Data de publicacao: 2026-12-29
Categoria: (b) erro ou fracasso documentado
Sintese: A proposta "Regulation Crypto Assets" da SEC (Release Nos. 33-11434 e 34-106150, File No. S7-2026-27, 91 FR 54510, publicada no Federal Register em 21/08/2026) estima, na analise economica, que havia 248 ICOs nos Estados Unidos ate julho de 2025, de 1.096 lancadas no mundo (23%). O dado vem da nota 437, na pagina 54566, que remete a "Barry Elad & Kathleen Kinder, ICO Market Statistics 2025: Funding, Failures & Future Outlook, CoinLaw (July 11, 2025)". Segundo a Futurism, os dois autores nao existem: as fotos de perfil seriam geradas por IA, UC Berkeley e Universidade de Chicago disseram nao ter registro deles e Rajesh Namase, cofundador da WebGeeksMedia, confirmou que sao pseudonimos. A reportagem afirma que nenhuma das fontes listadas no texto da CoinLaw sustenta o numero 248. A pagina da CoinLaw, lida por curl nesta coleta, mostra publicacao em 11/07/2025 e alteracao em 11/11/2026, atribui o texto a "CoinLaw Editorial Team", nao contem mais os numeros 248 e 1.096 e passou a citar o proprio Release 33-11434 como fonte. A SEC nao respondeu ao pedido de comentario.
Por que entrou: e um caso documentado de fonte de baixa qualidade, possivelmente produzida em escala com IA, que entrou na fundamentacao quantitativa de uma norma federal em consulta publica e nao numa peca de parte. O vetor e diferente das alucinacoes em peticoes: nao e o modelo que inventa a citacao, e a citacao real aponta para conteudo sintetico que depois muda sem aviso.


2. Beyond Deepfakes: Mechanisms, Harms and Controls in Documented Generative-AI Misinformation
Fonte: arXiv (cs.CY, cs.CR, cs.SI), Jean Marie Tshimula, Rene Manasse Galekwa, Xavier Ndona, Jean Tshibangu Muabila, Freddy Tshibumbula Kamba, John Makenga Kadiata, Kyandoghere Kyamakya e Belkacem Chikhaoui | URL primaria: https://arxiv.org/abs/2612.42958
Data de publicacao: 2026-12-26
Categoria: (c) risco novo importante
Sintese: Os autores reuniram 92 incidentes de 2022 a 2026 em que IA generativa produziu ou alterou conteudo falso, ou foi invocada para desacreditar conteudo autentico, e codificaram cada um por mecanismo, resultado medido, dano e controle decisivo. A tipologia distingue quatro mecanismos pelo que e falso: a cena (fabricacao, 29 incidentes), o emissor (personificacao, 42), a propria afirmacao do sistema (confabulacao, 25) e a alegacao de que o autentico e sintetico (negacao, 12), com sobreposicao possivel. Perdas financeiras efetivas so aparecem na personificacao, e as unicas recuperacoes registradas foram bloqueios de valores por bancos ou policia. Sancoes profissionais so ocorreram na confabulacao e recairam sobre advogados que protocolaram conteudo inventado. Ferramentas de deteccao, inclusive verificacao de marca d'agua, foram controle decisivo em seis incidentes, sempre depois da exposicao publica, e em dois incidentes um detector ou chatbot rotulou como sintetico um conteudo autentico. A amostra e intencional, e os proprios autores advertem que as contagens descrevem o registro documentado e nao medem prevalencia nem eficacia de controles. O artigo propoe como hipotese a testar que procedimentos de verificacao e de pagamento influem mais no desfecho da personificacao dirigida do que a deteccao, e avalia a cobertura dessas defesas no direito vigente.
Por que entrou: oferece uma taxonomia com contagens que separa a confabulacao (o problema das peticoes) da personificacao e da negacao do autentico (o problema da prova digital), e registra falsos positivos de detectores, dado relevante para quem avalia pedido de exclusao de prova sob alegacao de deepfake.


3. Reducing Hallucination in Turkish Tax-Ruling Question Answering: Agentic versus Vanilla RAG at Two Model Scales
Fonte: arXiv (cs.AI), Erdem Atak, Zeynep Bakanogullari, Ahmet Baran Dincoguz, Hakan Emekci e Murat Karakaya | URL primaria: https://arxiv.org/abs/2612.42876
Data de publicacao: 2026-12-26
Categoria: (d) solucao para gargalo em pipelines juridicos
Sintese: O estudo compara um pipeline RAG agentico com um RAG de passagem unica sobre um indice curado de perguntas e respostas extraidas de pareceres tributarios turcos, com o mesmo indice, o mesmo modelo de embeddings e os mesmos modelos de chat locais (Qwen3.5 em 4B e 9B). O conjunto de teste tem 150 perguntas respondiveis e 150 fora do corpus, estas construidas como negativos dificeis, e cada resposta foi avaliada por dois juizes de familias de modelo distintas das usadas na construcao dos dados, com intervalos por bootstrap e teste exato de McNemar. Obrigar o pipeline a decidir se a pergunta e respondivel antes de redigir reduziu a taxa de fabricacao atribuida pelos juizes de 0,65 para 0,45 em 4B e de 0,72 para 0,37 em 9B, ambas com significancia estatistica. A acuracia nas respondiveis se manteve (0,44 contra 0,43 em 4B; 0,47 contra 0,41 em 9B), ao custo de recusar 13% das perguntas respondiveis, contra 3% a 4% no baseline. Nos negativos dificeis a similaridade de recuperacao deixa de separar respondiveis de nao respondiveis, de modo que um portao de abstencao por limiar de score falha, enquanto o compromisso em nivel de decisao se sustenta.
Por que entrou: ataca o gargalo da resposta inventada em RAG juridico com modelos pequenos executados localmente (cenario imposto por sigilo de dados), com desenho experimental controlado e um resultado operacional transferivel: abstencao por similaridade nao basta quando a pergunta fora do corpus e semanticamente proxima do acervo.


REVISAO ADVERSARIAL

Item 1. Fonte primaria: o texto da proposta foi conferido no Federal Register via GovInfo (HTTP 200), com a nota 437 e o trecho dos 248 ICOs localizados verbatim na pagina 54566; a pagina do Federal Register responde HTTP 200, mas devolve desafio anti-robo, e a API publica do Federal Register confirmou titulo, data, citacao 91 FR 54510 e numeros de release. O press release da SEC (sec.gov) respondeu HTTP 403 ao curl e nao foi lido. Autoria da reportagem identificada (Joe Wilkins e Maggie Harrison Dupre); a URL da Futurism resolve (HTTP 200). Dominios oficiais: govinfo.gov e federalregister.gov, sem typosquat. Nao verificados em segunda fonte: a inexistencia dos autores Elad e Kinder, o carater sintetico das fotos, as respostas de UC Berkeley e da Universidade de Chicago, a declaracao de Rajesh Namase e a afirmacao de que as fontes da CoinLaw nao sustentam o numero 248 [nao verificado]; tudo isso repousa so na Futurism. A observacao sobre a versao atual da pagina da CoinLaw (autoria "CoinLaw Editorial Team", ausencia dos numeros, citacao do Release 33-11434, dateModified 2026-11-11) e leitura propria por curl em 30/12, sem acesso a versao arquivada de julho de 2025 [nao verificado contra a versao original]. A sintese nao afirma que o texto da CoinLaw foi gerado por IA, apenas que os autores sao apontados como pseudonimos com fotos sinteticas. Linguagem promocional: nenhuma. Categoria (b) resiste: ha documento oficial com citacao a fonte de autoria ficticia; nao ha ainda decisao ou retificacao da SEC, o que mantem o item no plano do erro documentado e nao da sancao.

Item 2. Fonte primaria (preprint), autores identificados, URL resolve (HTTP 200) e metadados conferidos pela API do arXiv. Sem revisao por pares. Afiliacoes dos autores nao conferidas [nao verificado]. A sintese foi feita a partir do resumo; os numeros 92, 29, 42, 25, 12 e 6 vem do resumo e nao foram conferidos nas tabelas do texto completo nem na lista de incidentes [nao verificado em segunda fonte]. Os proprios autores declaram amostragem intencional, e a sintese preserva essa ressalva. Linguagem promocional: nenhuma. Categoria (c) resiste com ressalva: e mapeamento de risco com dado, nao vetor de ataque inedito; poderia ser lido como (b) agregado, mas o valor esta na tipologia e nos falsos positivos de deteccao.

Item 3. Fonte primaria (preprint), autores identificados, URL resolve (HTTP 200), metadados conferidos pela API do arXiv. Sem revisao por pares. Afiliacoes nao conferidas [nao verificado]. Taxas (0,65 para 0,45; 0,72 para 0,37; 0,44 contra 0,43; 0,47 contra 0,41; 13% contra 3% a 4%) extraidas do resumo, nao conferidas nas tabelas do texto completo [nao verificado em segunda fonte]. Ponto fraco a registrar: a fabricacao e medida por juizes LLM, sem validacao humana informada no resumo, e o corpus e tributario turco, o que limita a transferencia direta para portugues juridico. Linguagem promocional: nenhuma. Categoria (d) resiste.

Origem social: nenhum item tem origem em rede social; os criterios de historico de conta nao se aplicam.

Descartes e substituicoes nesta revisao: nenhum item foi substituido. "Procura-se o ministro XXX: a fe na maquina e a conta que chega em 2027" (ConJur, Daniel Marinho Correa, 29/12) chegou a ser considerado para (b) e foi descartado antes da selecao porque o fato central (AgInt no AREsp 3.010.133/MG, STJ, 4a Turma, junho de 2026) nao foi localizado em fonte primaria do STJ, o artigo o cita via Jusbrasil e o mesmo julgado ja havia sido descartado pelo mesmo motivo nas curadorias de 2026-11-06 e 2026-11-07.


AUDITORIA

Janela: 36h, depois 72h, depois 7 dias. Na janela de 36h so o item 1 se qualificou: o artigo do ConJur dependia de julgado nao localizado em fonte primaria e o texto de Stephen Embry no Above the Law nao tem caso nem dado. A janela de 72h nao acrescentou item qualificado (o texto de Orin Kerr no Volokh, de 27/12, e demonstracao individual sem auditoria e ja havia sido descartado em 2026-12-28). A janela de 7 dias acrescentou os itens 2 e 3, ambos de 26/12, que a curadoria de 2026-12-29 havia anotado fora da janela para eventual escalonamento, sem curar.

Deduplicacao: feita contra curadoria-ia-direito_2026-12-29.md e, por causa do escalonamento, contra os arquivos de 2026-12-23 a 2026-12-29. Excluidos por deduplicacao: Standing Order 2026-05 do District of New Jersey (curada em 2026-12-26; reapareceu pela reportagem do JD Journal de 29/12) e AEGIS (arXiv 2612.43974, curado em 2026-12-29).

Feeds que falharam: Stanford CodeX HTTP 404; Migalhas HTTP 404; Harvard Law Review Blog HTTP 403; Above the Law HTTP 200 sem entradas reconheciveis pelo feedparser. ConJur respondeu HTTP 200 com 10 entradas; a busca site:conjur.com.br foi feita assim mesmo. O corte em 200.000 bytes truncou os XML de Adam Unikowsky, Damien Charlotin, 3 Geeks, JOTA e Volokh; o feedparser leu as entradas disponiveis. Consumidos com sucesso e sem entrada pertinente na janela: Artificial Lawyer, Adam Unikowsky, Damien Charlotin Substack.

Descartes no filtro deterministico e na triagem qualitativa:
"Why 2026 Was the Most Disruptive Year Ever in Legal Tech" (LawNext/LawSites, Bob Ambrogi, 29/12): manchete com termo vedado pelo filtro anti-hype ("most disruptive"); retrospectiva sem dado novo no trecho do feed.
"AI Omissions: Something Just Doesn't Look Right" (Above the Law, Stephen Embry, 29/12): ensaio com exemplos hipoteticos, sem caso, tribunal ou numero.
"What AI Can Now Do in Law: The Example of Case Summary Videos" (Volokh, Orin Kerr, 27/12): demonstracao individual de ferramenta, sem auditoria independente; ja descartado em 2026-12-28.
"Procura-se o ministro XXX" (ConJur, 29/12): ver revisao adversarial.
"Daily AI Governance Briefing: Tuesday, December 29, 2026" (Substack de William Fedorich): agregador diario de terceiros, sem fato proprio; nao aberto.
"Inteligencia artificial na advocacia: inovacao, capacitacao e defesa do exercicio profissional marcam..." (OAB SP, 23/12): retrospectiva institucional sem dado verificavel no resultado de busca; nao aberto.
"Rethinking Litigation as a Complex Adaptive System" (3 Geeks, Tom Barnett, 23/12): proposta conceitual de framework por escritorio que o pratica, sem resultado medido.
"Proper probabilistic reasoning is necessary for justice: rethinking the Lucy Letby case" (arXiv 2612.45593, 28/12): raciocinio probabilistico em prova penal, sem componente de IA.
"RelShield" (arXiv 2612.45692, 29/12): seguranca de agentes sobre dados relacionais, sem recorte juridico.
Entradas do JOTA, ConJur e Volokh sem relacao com IA (49): excluidas por tema.
Damien Charlotin, base de dados: "Last updated: 23 December 2026", 2.478 casos; o registro mais recente tem data de decisao de 18/12/2026 (South v. Stoffer e Lawson v. Dunseth), fora da janela.
Resultados de busca (Bloomberg Law, Norton Rose, ABA Journal, Law360, TJSC, Migalhas, STF, STJ, CNJ, Rota Juridica, Reddit, X, Hacker News): sem data na janela ou sem fato novo. A nota tecnica do CNJ sobre prompt injection (Proseg-IA) e de junho de 2026.

Seguranca: nenhum conteudo coletado continha instrucao dirigida ao agente.
