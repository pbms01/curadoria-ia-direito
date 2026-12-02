CURADORIA DIARIA IA E DIREITO, 2026-12-02

CABECALHO

Data de coleta: 2026-12-02 (America/Sao_Paulo), coleta iniciada por volta de 05h30 local (08h30 UTC)
Janela aplicada: 36h (sem escalonamento; criterio de data explicado na AUDITORIA)
Buscas WebSearch executadas: 13 de coleta, mais 3 de verificacao no adversarial
Feeds RSS consumidos com sucesso: 8 de 13 (falharam: Stanford CodeX, Above the Law IA, Artificial Lawyer, Migalhas, Harvard Law Review Blog)
Candidatos coletados: 61 (47 itens unicos de RSS na janela de 36h, 8 resultados de WebSearch com objeto especifico, 6 preprints de arXiv com recorte juridico listados em 2 dez; banco Charlotin sem caso novo na janela)
Candidatos apos filtro deterministico: 11 (os demais eram fora de escopo, sem relacao com IA, duplicados ou fala de fornecedor)
Itens entregues: 3 de 3
Distribuicao por categoria: (a) 0 / (b) 0 / (c) 1 / (d) 2
Origem das fontes: midia tradicional 33% (item sinalizado por imprensa juridica, com decisao judicial como fonte primaria) / Substack-RSS e repositorios abertos 67% (2 preprints arXiv) / social 0%


1. Huffman v. United States Steel Corp., No. 3:22-cv-02029 (S.D. Ill.), Memorandum and Order de 30 nov 2026

Fonte: U.S. District Court for the Southern District of Illinois, juiza Nancy J. Rosenstengel (texto da decisao reproduzido no repositorio Midpage) | URL primaria: https://app.midpage.ai/document/huffman-v-united-states-steel--4311264f-9ac6-4c32-81bf-605a34d66b9d

Fonte secundaria: Madison-St. Clair Record (Legal Newsline), https://www.legalnewsline.com/madison-stclair-record/judge-blasts-lawyer-for-using-ai-to-guide-responses-during-hearing/article_8276eb23-5db8-44b3-a030-1c933aa23fcb.html ; Law Commentary, https://www.lawcommentary.com/articles/federal-judge-bans-ai-court

Data de publicacao: 2026-11-30 (decisao); cobertura de imprensa em 2026-12-01

Categoria: (c) risco novo importante

Sintese: Em acao de discriminacao por deficiencia e retaliacao movida por Darren Huffman contra a U.S. Steel, a juiza registrou que, na sustentacao oral de 12 nov 2026, o advogado do autor digitava no celular a cada pergunta, com pausas de 20 a 30 segundos, e lia a resposta da tela. Questionado, admitiu usar IA para "pull up" o registro; a decisao conclui que ele estava "almost entirely dependent on it to address the Court" e que seguiu usando a ferramenta apos ser advertido. Varias respostas citavam casos sem referencia, e o advogado precisou pedir as citacoes ao sistema. A juiza nao encontrou citacao alucinada nos memoriais e nao aplicou sancao ("No sanction is appropriate at this juncture"), mas alterou suas diretrizes de pratica: nenhum advogado ou parte sem advogado pode usar IA ao sustentar perante o juizo ou durante julgamento; o uso na preparacao de pecas escritas segue permitido. A nota de rodape 11 se dirige a agentes de IA que leiam a ordem, pedindo que lembrem o usuario das regras locais. No merito, foi concedido summary judgment a U.S. Steel. O advogado, identificado pela imprensa como Thomas Applewhite (Donner Applewhite, St. Louis), declarou que o sistema roda offline sobre dez anos de registros do escritorio.

Por que entrou: Registro judicial documentado de IA usada em tempo real na sustentacao oral, com resposta normativa imediata no nivel do gabinete. Desloca o debate de alucinacao em peca escrita para uso sincrono sem tempo de verificacao, e a nota dirigida a agentes de IA e um vetor de instrucao embutida em ato judicial que pipelines de leitura de decisoes passam a ingerir.


2. SLED: Evaluating LLMs as Answerers and Judges for Low-Resource Domain-Specific Legal QAs

Fonte: arXiv (cs.CL), Osamah Abduljalil, Hessah Alfurih, Waad Alhoshan | URL primaria: https://arxiv.org/abs/2612.00337

Data de publicacao: 2026-11-30 (submissao; anunciado na listagem de 2 dez)

Categoria: (d) solucao para gargalo em pipelines juridicos

Sintese: O trabalho propoe o SLED (Systematic LLM Evaluation and Dual-assessment) para medir ao mesmo tempo a qualidade da resposta juridica, a consistencia de LLMs usados como juizes e o alinhamento com um especialista humano. A instancia e a Lei do Trabalho do Kuwait (Lei 6 de 2010), com 125 pares pergunta-resposta em arabe construidos para minimizar contaminacao: 16 extraidos de decisoes judiciais em base por assinatura e 109 de livro juridico so impresso, mapeados a dispositivos por advogado kuwaitiano. GPT-4o, Qwen, LLaMA-3 e DeepSeek atuam como respondentes e juizes, com RAG BM25 (K=8) e prompt IRAC; cada juiz pontua todos os modelos tres vezes (corretude, completude, fluencia, escala 1 a 5), e um especialista revisa 100 respostas estratificadas. Resultado: estabilidade intra-juiz alta (ICC medio 0,92), mas concordancia entre juizes em corretude baixa (ICC 0,42); LLaMA-3 mostra a maior tendencia de autoavaliacao favoravel; falhas de recuperacao reduzem a corretude em 1,5 ponto (p=0,009).

Por que entrou: Ataca o gargalo de avaliacao em pipelines RAG juridicos fora do ingles: mostra com numeros que LLM-as-judge estavel nao e LLM-as-judge confiavel, e isola o custo da falha de recuperacao. Desenho diretamente replicavel para eval de RAG em portugues juridico com corpus nao contaminado.


3. Benchmarking Small Language Models for Legal Retrieval-Augmented Generation: Structural Validity, Citation Compliance, and Inference Efficiency

Fonte: arXiv (cs), Bhavya Yajush Awasthi, Amit Khaparde | URL primaria: https://arxiv.org/abs/2612.01130

Data de publicacao: 2026-12-01

Categoria: (d) solucao para gargalo em pipelines juridicos

Sintese: Os autores comparam cinco modelos pequenos em um pipeline RAG juridico local, com recuperacao BM25 sobre o corpus FIRE 2019 AILA (Artificial Intelligence for Legal Assistance, precedentes indianos) e prompt restrito. Separam tres propriedades: usabilidade estrutural da resposta, comportamento de citacao e eficiencia de inferencia. A taxa de resposta ancorada em citacao e a proporcao de consultas com resposta utilizavel contendo ao menos uma citacao a documento recuperado; a precisao de citacao mede quantas citacoes extraidas apontam para documentos recuperados. Qwen2.5-1.5B teve usabilidade estrutural 1,00, mas taxa de resposta citada de apenas 0,16; Llama-3.2-1B chegou a 0,92 de usabilidade e maior throughput (6,21 tokens/s); Phi-3 Mini Q4 teve a maior taxa de citacao (0,38) e o maior tempo ate o primeiro token (69,11 s). Os autores declaram que nenhuma das metricas verifica se o precedente citado sustenta de fato a afirmacao juridica.

Por que entrou: Da numeros para um trade-off que aparece em qualquer deploy local (on-premise, sigilo) de RAG juridico: modelo que gera saida bem formada nao e o mesmo que cita a fonte recuperada. Reforca a necessidade de metricas de citacao separadas de fluencia e latencia, e explicita a lacuna de verificacao de suporte (entailment) da citacao.


REVISAO ADVERSARIAL

Item 1 (Huffman v. U.S. Steel). Fonte primaria: texto integral da decisao em repositorio de jurisprudencia de terceiros (Midpage), nao no PACER; o curl devolveu HTTP 429 (checkpoint de seguranca da Vercel), e o conteudo foi lido via WebFetch, que retornou numero do processo, juizo, data de 30 nov 2026, trechos literais e o dispositivo. Dominio legitimo, sem typosquat. Autoria identificada (juiza Rosenstengel). Segunda fonte independente: Legal Newsline (curl HTTP 200) confirma a audiencia de 12 nov, as pausas de 20 a 30 segundos, a admissao do uso de IA e o nome do advogado; Law Commentary e Daily AI Brief confirmam a data de 30 nov, a ausencia de sancao e o summary judgment. Nao verificado em segunda fonte: a afirmacao de que o sistema roda offline sobre dez anos de registros (fala do advogado, atribuida pela imprensa a Reuters e TechCrunch, nao localizei o texto original) [nao verificado]; o numero exato da nota de rodape (11) vem so do WebFetch. A ordem nao nomeia o advogado; o nome vem dos registros do processo citados pela imprensa. Linguagem promocional: nenhuma. Categoria: poderia ser (b), mas nao ha falha tecnica ou sancao documentada; (c) mantido pelo vetor normativo novo.

Item 2 (SLED). Fonte primaria (preprint dos autores), autores identificados, URL resolve (HTTP 200), data de submissao 30 nov 2026 confirmada na pagina. Numeros sem segunda fonte: ICC 0,92 e 0,42, queda de 1,5 ponto com p=0,009, 125 pares e 100 respostas revisadas; todos so do abstract, preprint sem revisao por pares. Dataset publico nao localizado nesta execucao [nao verificado]. Ressalva: corpus pequeno e de um unico diploma legal; generalizacao limitada. Linguagem promocional: nenhuma. Categoria (d) resiste.

Item 3 (SLM legal RAG). Fonte primaria (preprint), autores identificados, URL resolve (HTTP 200), data de 1 dez 2026 confirmada. Numeros sem segunda fonte: 1,00, 0,16, 0,92, 6,21 tokens/s, 0,38 e 69,11 s, apenas do abstract. O hardware usado para as medidas de latencia nao consta do abstract [nao verificado]. Ressalva: corpus de 2019, recuperacao so lexical e metricas que nao medem suporte da citacao (os proprios autores o dizem). Linguagem promocional: nenhuma. Categoria (d) resiste.

Origem social: nenhum item veio de origem social; nao se aplica a checagem de historico de conta.


AUDITORIA

Nivel de janela: 36h, sem escalonamento. Como a coleta comecou as 08h30 UTC de 2 dez, o limite estrito era 30 nov por volta de 20h30 UTC. Criterio aplicado: data de disponibilizacao publica. A ordem em Huffman e datada de 30 nov (hora do protocolo nao verificada) e foi noticiada a partir de 1 dez; o preprint SLED foi submetido em 30 nov e anunciado na listagem cs.CL "new" de 2 dez. Se o criterio fosse a data de assinatura, esses dois itens cairiam no nivel de 72h; registro para transparencia.

Deduplicacao: feita contra curadorias/curadoria-ia-direito_2026-12-01.md e, por busca textual, contra todo o diretorio curadorias/. Excluidos por duplicidade: Volokh, "AI-Generated Image of Maine Elected Officials Doesn't Qualify as Illegal Non-Consensual Porn" (entregue em 1 dez); LawNext/LawSites, "Amazon Becomes the Fifth Tech Giant to Target Legal" (descartado em 1 dez pelo mesmo motivo de agora). Os tres itens entregues nao aparecem em arquivos anteriores.

Feeds com falha: Stanford CodeX, HTTP 404; Above the Law tag IA, HTTP 200 com HTML em vez de XML, 0 entradas; Artificial Lawyer, HTTP 200 com pagina de verificacao por JavaScript (7 KB), 0 entradas; Migalhas, HTTP 404; Harvard Law Review Blog, HTTP 403. ConJur respondeu HTTP 200 com 10 entradas, sem desafio Cloudflare; mesmo assim foi feita a busca compensatoria site:conjur.com.br, sem item novo na janela. Feeds com sucesso mas sem item de IA na janela: Damien Charlotin Substack, 3 Geeks, Adam Unikowsky, ConJur.

Banco Charlotin (damiencharlotin.com/hallucinations): "Last updated: 29 November 2026"; nenhum caso com data dentro da janela de 36h.

Camada C complementar: listagens "new" do arXiv (cs.CL, cs.IR, cs.AI, cs.CY) via curl em arxiv.org/list, HTTP 200; a API export.arxiv.org devolveu HTTP 403. Hacker News e Reddit via WebSearch nao trouxeram item datado na janela.

Descartes com motivo:
STF, comandos ocultos (prompt injection) em peticoes, ARE 1608713 e AP 2822: noticias de 25 set e 1 out 2026, fora da janela e ja tratadas em curadorias anteriores.
TJSC, multa por jurisprudencia falsa gerada por IA: sem data na janela.
Bloomberg Law, "AI-Faked Cases Become Core Issue Irritating Overworked Judges" e "Delaware Chancery Court Sanctions Attorney for AI Hallucinations": paywall, data de publicacao nao confirmada na janela.
Bloomberg Law, "Law Firms Adopt AI Tools at Unheard-Of Pace as Enthusiasm Grows": pesquisa de adocao sem resultado mensuravel acessivel; paywall.
LawNext, "Ed Walters on Clio's AI Bet: Across Every Dimension, It Worked": entrevista com executivo de fornecedor, sem auditoria independente.
LawNext, "In UChicago's AI Lab this Term, Students Won't Just Build A Product": iniciativa academica sem resultado.
JOTA, "Deepfake e golpe bancario: a culpa ainda e da vitima?": artigo de opiniao sem dado novo ou decisao citada verificavel na janela.
JOTA, "A hora da verdade para o PL das big techs" e "A obrigacao constitucional de regular as plataformas digitais": opiniao sobre regulacao de plataformas, sem objeto especifico de IA.
arXiv 2612.00615 (escolha de scoring em classificacao juridica cross-lingual de leis da UE): pertinente para (d), preterido por SLED e pelo benchmark de SLM, mais proximos do gargalo de RAG; candidato para curadorias futuras.
arXiv 2612.02268 (juizes de IA e art. 6 da CEDH): capitulo de handbook, ensaio conceitual sem dado novo.
arXiv 2612.00113 (regulacao de deep fakes) e 2612.00121 (personalidade juridica de IA): ensaios sem dado verificavel.
Demais itens de RSS (ConJur, JOTA, Volokh, Unikowsky): sem relacao com IA.

Substituicoes: nenhuma. Nenhum texto coletado continha instrucao dirigida ao agente; a nota de rodape 11 de Huffman, dirigida a "AI agents", foi tratada como conteudo do item, nao como instrucao.
