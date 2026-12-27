CURADORIA DIARIA IA E DIREITO, 2026-12-27

CABECALHO
Data de coleta: 2026-12-27, 05h51 a 06h10 (America/Sao_Paulo)
Janela aplicada: 7 dias (escalonada de 36h para 72h e depois para 7 dias; corte final em 2026-12-20 08h51 UTC)
Buscas WebSearch executadas: 26
Feeds RSS consumidos com sucesso: 10 de 13
Candidatos coletados: 53 (27 entradas de feed RSS na janela de 36h, de ConJur, JOTA e Volokh; 3 entradas de feed com relacao com IA na janela de 7 dias, de 3 Geeks e LawNext/LawSites; 6 preprints com recorte juridico ou regulatorio submetidos ao arXiv de 20 a 24/12 e ainda nao auditados, obtidos pela API; 17 noticias, decisoes e analises vindas de WebSearch; nenhum registro novo na base de Damien Charlotin dentro da janela)
Candidatos apos filtro deterministico: 52
Itens entregues: 3 de 3
Distribuicao por categoria: (a) 0 / (b) 0 / (c) 2 / (d) 1
Origem das fontes: midia tradicional 33% / Substack-RSS 0% / social 0% / repositorio de preprints (arXiv) 67% (fora das tres classes previstas)


1. IA e o indeferimento de beneficios na Administracao Publica Federal
Fonte: ConJur (Consultor Juridico), coluna de opiniao, autora Tania Giandoni Wolkoff | URL primaria: https://conjur.com.br/2026-dez-26/ia-e-o-indeferimento-de-beneficios-na-administracao-publica-federal/
Data de publicacao: 2026-12-26
Categoria: (c) risco novo importante (problema regulatorio emergente com dado de auditoria)
Sintese: O artigo parte do Acordao 634/2025 do Plenario do TCU (relator ministro Aroldo Cedraz, TC 008.309/2024-8), que auditou indeferimentos de beneficios no INSS e encontrou desconformidade de 13,20% nas analises manuais e de 10,94% nas analises inteiramente automaticas, com comunicacao generica dos fundamentos da negativa. A autora confronta o art. 50, I e paragrafos 1o e 2o, da Lei 9.784/1999 (motivacao explicita, clara e congruente; meio mecanico admitido so para reproduzir fundamentos de casos da mesma natureza) com o art. 20 da LGPD (revisao de decisao tomada unicamente por tratamento automatizado e informacao sobre criterios). Testa tres cenarios com os mesmos dados: sistema que so recomenda e servidora que coteja e registra razoes; servidor que confirma em lote sem lastro documental; indeferimento integralmente automatizado. Sustenta que formula como "inconsistencia cadastral" noticia a negativa sem motiva-la, e separa quatro vias do administrado (acesso aos autos e motivacao, retificacao pelo art. 18, III, da LGPD, revisao pelo art. 20 da LGPD e recurso pelo art. 56 da Lei 9.784/1999), propondo notificacao que identifique o fato decisivo, o criterio normativo e o nexo entre ambos.
Por que entrou: Os percentuais do TCU dao base empirica a um risco concreto de decisao administrativa automatizada no Brasil, e o segundo cenario (chancela em lote) descreve o ponto em que assinatura humana formal deixa de afastar o regime de decisao automatizada. O esquema fato decisivo, criterio e nexo serve de especificacao verificavel para qualquer pipeline que gere fundamentacao de ato.


2. Weighing the scales: Language models as judges of regulatory impact assessments
Fonte: arXiv (preprint, nao revisado por pares; autores da ANEEL, do MDIC, da UnB e da UFPE) | URL primaria: https://arxiv.org/abs/2612.37043
Data de publicacao: 2026-12-22
Categoria: (c) risco novo importante (vies de avaliacao automatizada com dado)
Sintese: Maxwell Wegelin Sarmento de Carvalho (ANEEL, UnB), Flavio Saab, Henrique Cavalieri da Silva e Marne Santos de Melo (Secretaria de Competitividade e Politica Regulatoria do MDIC) e Luiz Felipe Monteiro Seixas (UFPE) compararam cinco modelos (Claude Opus 4.8, Gemini 3.1 Pro, GLM 5.2, GPT-5.5 e Qwen3.5 122B A10B) com uma referencia humana na avaliacao de 21 relatorios brasileiros de Analise de Impacto Regulatorio contra 50 criterios, escala de 0 a 5, tres execucoes por configuracao; tres outros avaliadores humanos pontuaram sete desses relatorios. Nos sete relatorios comuns, o kappa quadratico ponderado medio entre modelos foi 0,825, contra 0,464 entre modelos e referencia e 0,435 entre os proprios humanos; entre execucoes do mesmo modelo, 0,888 a 0,961. Os modelos pontuam mais alto em 48 dos 50 criterios e, onde a referencia da zero, atribuem nota positiva em cerca de dois tercos das avaliacoes. Ajustes por diferenca media reduzem parte da distancia, mas a correlacao de Spearman media por criterio fica em 0,507, e trocar a instrucao altera as notas sem aproximar da referencia. Dados, instrucoes e codigo estao no Zenodo (doi 10.5281/zenodo.24295747).
Por que entrou: Mede com dado publico um risco que atinge todo uso de LLM-as-judge em controle de qualidade de pecas e atos: alta concordancia entre modelos nao equivale a concordancia com a interpretacao institucional, e o vies e sistematicamente leniente justamente onde o humano marca falha. A conclusao operacional (escolher, explicitar e divulgar a referencia humana antes de calibrar o juiz) se aplica a eval de pipelines juridicos.


3. Multimodal Retrieval-Augmented Generation for Brazilian Regulatory Documents: A Case Study with Multi-Hop, Table and Image Questions
Fonte: arXiv (preprint, cs.IR; autores do IFES, campus Serra, e da Intelliway Tecnologia Ltda.) | URL primaria: https://arxiv.org/abs/2612.37853
Data de publicacao: 2026-12-22
Categoria: (d) solucao para gargalo em pipelines juridicos (RAG normativo, chunking de tabelas e figuras, recuperacao por identificador de ato)
Sintese: Thiago B. Pereira, Hilario T. A. de Oliveira e Thiago M. Paixao (IFES) com Maria Laura P. V. Lima, Frederico L. Strey, Elaine C. R. de Oliveira e Frederico G. A. Comerio (Intelliway) descrevem um pipeline para o acervo normativo de uma agencia federal brasileira nao identificada: chunks tipados (texto, tabela, imagem, equacao) com descricao contextual gerada por modelo de visao, recuperacao hibrida densa e esparsa para casar numeros de atos e siglas, rerank por cross-encoder e grafo de conhecimento opcional que unifica siglas e nomes de entidades. Construiram benchmark de 200 perguntas em portugues por perfis de usuario, com perguntas multi-hop, multi-intencao e dependentes de tabelas e imagens. O pipeline proposto e o RAG-Anything atingiram precisao contextual de 0,87 a 0,89 e recall de 0,96 a 0,98 (no maximo 0,78 e 0,88 nas quatro linhas de base), recuperaram documento-fonte correto em 97,0% a 99,5% das perguntas (90,5% a 93,0% nas linhas de base) e mantiveram answer relevancy e faithfulness acima de 0,91 (0,62 a 0,68 nas linhas de base), com diferencas significativas por Friedman e Wilcoxon com correcao de Holm. O grafo de conhecimento nao trouxe ganho significativo; as metricas de geracao foram julgadas por GPT-5.4-mini.
Por que entrou: Ataca dois gargalos diretos de RAG juridico em portugues: perda de tabelas e figuras no chunking e falha da busca semantica pura em identificadores de atos normativos. O resultado negativo do grafo de conhecimento e informacao de custo util para quem cogita GraphRAG sobre acervo normativo.


REVISAO ADVERSARIAL
Item 1. Fonte: artigo de opiniao, nao noticia; a autora e identificada por nome no proprio ConJur, e a informacao de doutorado na PUC-SP em 2021 e autodeclarada no texto [nao verificado]. URL resolve por curl (HTTP 200, meta article:published_time 2026-12-26T18:19:15Z). Dominio oficial conjur.com.br. Numeros conferidos em segunda fonte primaria: noticia do TCU (https://portal.tcu.gov.br/imprensa/noticias/tcu-analisa-indeferimentos-indevidos-no-inss) confirma Acordao 634/2025, sessao de 26/03/2025, relator Aroldo Cedraz, 13,20% e 10,94%. Os dispositivos legais citados (art. 50 da Lei 9.784/1999 e arts. 18, 20 e 23 da LGPD) correspondem ao teor descrito, sem conferencia nesta execucao do texto vigente em fonte oficial [nao verificado nesta execucao]. Ponto fraco: o caso narrado e hipotetico por declaracao da autora; o dado de auditoria e de 2025 e nao isola o efeito de modelos de IA, ja que "analise automatica" no INSS inclui regras deterministicas. Linguagem sem tom promocional. Categoria (c) resiste como risco regulatorio com dado; nao e (b) porque nao documenta falha individual concreta.
Item 2. Fonte primaria (preprint), autores identificados com afiliacao institucional e ORCID; declara nao ter revisao por pares. URL resolve (HTTP 200); DOI do Zenodo resolve para zenodo.org/records/24295747. Numeros (0,825; 0,464; 0,435; 0,888 a 0,961; 48 de 50; dois tercos; 0,507) extraidos do texto completo em arxiv.org/html, sem segunda fonte independente [nao verificado em segunda fonte]. Limites: 21 relatorios, sete com multiplos humanos, uma unica referencia escolhida pelos autores (um deles servidor da ANEEL, que produz parte dos relatorios avaliados, o que o artigo menciona ao citar o relatorio ANEEL 8). Sem linguagem promocional. Categoria (c) resiste; poderia ser lida como (d) por oferecer protocolo de calibracao, mas o achado central e o vies medido.
Item 3. Fonte primaria (preprint); parte dos autores pertence a empresa privada (Intelliway Tecnologia), o que e conflito potencial, mitigado por coautoria academica, comparacao com linha de base de terceiros (RAG-Anything) e testes estatisticos declarados. URL resolve (HTTP 200). A agencia federal nao e nomeada, o acervo nao e publicado no resumo e o benchmark de 200 perguntas foi gerado pelos proprios autores [nao verificado: disponibilidade publica de dados e codigo]. Todas as metricas de geracao dependem de juiz LLM (GPT-5.4-mini), exatamente o tipo de juiz cuja deriva o item 2 documenta; ROUGE-L e BERTScore tem ganhos menores. Linguagem tecnica, sem tom promocional. Categoria (d) resiste.
Origem social: nenhum item tem origem social; nao se aplicam os testes de conta e historico.
Descartes e substituicoes nesta revisao: nenhum item foi descartado; nao houve substituicao.


AUDITORIA
Nivel de janela: 36h rendeu um unico item qualificado (item 1); 72h nao acrescentou candidato novo, pois as noticias de 24 a 26/12 sobre IA e Direito ja tinham sido curadas ou auditadas em 22 a 26/12; o escalonamento para 7 dias trouxe dois preprints de 22/12 ainda nao auditados (itens 2 e 3). Periodo de recesso de fim de ano com fluxo editorial reduzido.
Deduplicacao: feita contra curadorias de 20 a 26/12 (51 URLs e todos os titulos). Arquivo do dia anterior presente.
Feeds que falharam: Stanford CodeX (HTTP 404, corpo HTML sem itens); Migalhas (HTTP 404); Above the Law IA (HTTP 200, XML nao parseavel, 0 itens). ConJur respondeu HTTP 200 nesta execucao, sem desafio Cloudflare; a busca compensatoria site:conjur.com.br foi feita mesmo assim. Artificial Lawyer, Damien Charlotin Substack, Harvard Law Review Blog e Adam Unikowsky responderam 200, sem entradas na janela de 7 dias.
Base de Damien Charlotin: "Last updated: 23 December 2026"; decisao mais recente registrada e de 18/12/2026, fora da janela de 36h e ja coberta (Costa v. Rhoney, 17/12, curado em 22/12).
Descartes com motivo:
Law.com/NYLJ, "Two Manhattan Judges Issued 12 Rulings Containing Fake Legal Citations" (22/12): paywall e fetch bloqueado por robots; decisoes primarias nao localizadas; Kingo ja curada em 19/12.
Legal AI Weekly ed. 7 (Oliver Roberts, Substack, 21/12): caso Castorina sem link primario; Harvey Legal Agent Benchmark 2.0 (17/12) e DeJesse v. MRV Marketing (14/12) fora da janela de 7 dias e ja auditados.
WWNY e Vibe Graveyard sobre Costa v. Rhoney (24 e 25/12): duplicata do item curado em 22/12.
Law Commentary, Withers v. City of Aberdeen (12/11): fora da janela.
The Leveraged Years e Vibe Graveyard sobre LeDoux v. Outliers (ordens de julho e agosto de 2026): fora da janela.
Courthouse News, Thomson Reuters v. Ross, negativa de rehearing pelo Terceiro Circuito (02/12): fora da janela.
Brasil em Folhas, "Justica aplica multas a advogados por precedentes falsos de IA" (12/12): fora da janela e sem numero de processo ou link primario.
Noticias do TST e reproducoes sobre multa por jurisprudencia falsa: materia de 2025; pagina do TST inacessivel (robots).
The Impact Lawyers: URL devolveu a pagina inicial, sem o artigo indicado na busca.
Mondaq/Legal 500 sobre prompt injection em ferramentas de pesquisa: fetch nao autorizado a tempo apos redirecionamento; data e autoria nao confirmadas.
Migalhas, informativo 6498 (17/12): apenas clipping de manchetes estrangeiras.
Clio, comunicado do Legal Trends Report 2026: press release de fornecedor (filtro deterministico). LawNext, entrevista com Joshua Lenon (22/12) e 3 Geeks, "Rethinking Litigation as a Complex Adaptive System" (23/12): ja auditados em 23, 24 e 26/12.
Buscas sobre PL 2.338/2023 na Camara: so retornaram a aprovacao da urgencia, ja curada em 20/12; nenhum resultado da votacao de merito localizado [nao verificado].
arXiv 2612.38190 (L&P Submissions Corpus, Nova Zelandia, 23/12): corpus legislativo sem aplicacao a pipeline juridico brasileiro, preterido. arXiv 2612.33717 (coleta de dados de regulacao profissional por agentes, 20/12), 2612.33699 (seguro de IA agentica, 20/12) e 2612.40764 (protocolo de fluxo de dados, 24/12): sem dado juridico-processual comparavel aos selecionados, preteridos.
Demais 24 entradas de ConJur, JOTA e Volokh na janela de 36h sem relacao com IA.
Seguranca: nenhum conteudo coletado continha instrucao dirigida ao agente.
