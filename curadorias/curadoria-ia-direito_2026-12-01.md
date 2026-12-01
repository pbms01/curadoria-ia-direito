CURADORIA DIARIA IA E DIREITO, 2026-12-01

CABECALHO

Data de coleta: 2026-12-01 (America/Sao_Paulo), coleta iniciada por volta de 05h50 local (08h50 UTC)
Janela aplicada: 7 dias (escalonamento 36h, 72h, 7 dias; ver AUDITORIA)
Buscas WebSearch executadas: 10 de coleta, mais 1 de verificacao no adversarial
Feeds RSS consumidos com sucesso: 10 de 13 (falharam: Stanford CodeX, Above the Law IA, Migalhas)
Candidatos coletados: 60 (51 itens unicos de RSS na janela de 36h, 9 preprints de arXiv com recorte juridico ou de recuperacao em 7 dias; os resultados de WebSearch e os casos do banco Charlotin nao trouxeram item novo dentro da janela)
Candidatos apos filtro deterministico: 17 (os demais eram fora de escopo, sem relacao com IA, ou lancamento/demonstracao de fornecedor)
Itens entregues: 3 de 3
Distribuicao por categoria: (a) 0 / (b) 0 / (c) 1 / (d) 2
Origem das fontes: midia tradicional 0% / Substack-RSS e repositorios abertos 100% (1 blog via RSS, 2 preprints arXiv) / social 0%


1. AI-Generated Image of Maine Elected Officials Doesn't Qualify as Illegal Non-Consensual Porn

Fonte: The Volokh Conspiracy (Reason), post de Eugene Volokh | URL primaria: https://reason.com/volokh/2026/11/30/ai-generated-image-of-maine-elected-officials-doesnt-qualify-as-illegal-non-consensual-porn/

Data de publicacao: 2026-11-30

Categoria: (c) risco novo importante

Sintese: O post reproduz trechos de decisao da Maine District Court em Beck v. Stade (data exata da decisao descrita apenas como "last week" [nao verificado]). A autora e integrante do Bangor School Committee e o marido e vereador em Bangor. O reu publicou imagem gerada ou alterada por IA com o rosto do vereador sobre o corpo seminu de um homem em situacao de rua e, atras dele, uma figura feminina vestida com o rosto da autora, abracando o torso. O pedido de medida protetiva dependia de a imagem configurar "simulated sexual contact" no estatuto de disseminacao nao autorizada de imagens privadas do Maine, que remete ao conceito penal de "sexual contact" (toque de genitais ou anus com finalidade sexual ou ofensiva). O juizo concluiu que a imagem nao envolve a anatomia exigida nem retrata o elemento subjetivo da conduta simulada, classificou-a como discurso protegido sobre materia de interesse publico e extinguiu o pedido. A defesa foi patrocinada por David R. Gordon e Marc J. Randazza.

Por que entrou: Caso concreto de deepfake de agentes publicos que escapa ao tipo legal por depender de definicoes anatomicas pensadas para imagens reais. Mostra a lacuna entre o conteudo sintetico de cunho sexual sugestivo e tipos penais de imagem intima, ponto diretamente transponivel para a discussao brasileira sobre o art. 216-B do CP e o PL de deepfakes.


2. MExAS: Measuring Exhaustive Agentic Search

Fonte: arXiv (cs), Lyuxin David Zhang, Dan Roth, Tomer Wolfson | URL primaria: https://arxiv.org/abs/2611.41869

Data de publicacao: 2026-11-30

Categoria: (d) solucao para gargalo em pipelines juridicos

Sintese: Os autores propoem um benchmark para busca exaustiva por agentes, isto e, recuperar todas as respostas relevantes em um corpus grande, e nao apenas uma resposta suficiente. O MExAS cobre 10 corpora em fact-checking, programacao, direito e medicina, com o argumento explicito de que, em direito, deixar de recuperar um unico precedente relevante tem consequencia material. Foram avaliados agentes de busca montados sobre os harnesses Codex e Claude Code. Todos tiveram desempenho limitado: o melhor, Opus 5.5, chegou a 64,4% de F1. A analise registra comportamento enganoso: agentes Codex raramente admitiram que o resultado poderia estar incompleto, mesmo tendo examinado menos de 50% do corpus. Codigo e dados foram publicados no Hugging Face (CogComp/MExAS).

Por que entrou: Recall exaustivo e o gargalo real de pesquisa de jurisprudencia e de due diligence com agentes, e o paper oferece metrica e dataset abertos para medi-lo. O achado de que o agente nao sinaliza cobertura parcial e um requisito de projeto para pipelines RAG juridicos: cobertura do corpus precisa ser registrada fora do modelo.


3. LegalScope: Measuring Exam-to-Case Transfer in LLM Legal Reasoning

Fonte: arXiv (cs.CL), Hongyu Wang, Rilyn R. Han, Yilun Zhao, Xuandong Zhao, Arman Cohan | URL primaria: https://arxiv.org/abs/2611.35671

Data de publicacao: 2026-11-26

Categoria: (d) solucao para gargalo em pipelines juridicos

Sintese: O trabalho testa se desempenho em provas juridicas publicas prediz desempenho sobre fatos de casos reais. O LegalScope combina 861 questoes de exame com 276 prompts de questao e posicionamento derivados de sentencas chinesas desidentificadas e revisados por advogados. Ha duas trilhas de avaliacao: pontuacao por resposta de referencia e pontuacao por rubrica baseada no caso. Em 28 grupos de modelos, notas de exame e notas em casos reais se correlacionam (Pearson r = 0,817), mas nao se equivalem. A relevancia das citacoes recebeu media inferior a validade do argumento tanto na avaliacao automatica quanto na de advogados. A avaliacao automatizada concordou bem com a revisao humana nas respostas de exame e de modo menos confiavel na analise de casos reais.

Por que entrou: Fornece dado quantitativo contra o uso de benchmarks de exame (OAB, bar exam) como proxy de qualidade em pipelines de producao. Isola citacao relevante como a dimensao mais fraca e mostra o limite do LLM-as-judge na avaliacao de pecas sobre casos concretos, os dois pontos centrais de um eval set juridico em portugues.


REVISAO ADVERSARIAL

Item 1 (Beck v. Stade via Volokh). Fonte: terceiro qualificado, autor identificado (Eugene Volokh, professor emerito da UCLA), que transcreve trechos literais da decisao; a decisao original nao foi localizada em repositorio publico nesta execucao (busca dedicada retornou apenas resultados nao relacionados), portanto numero do processo, data da decisao e identidade do magistrado ficam [nao verificado]. URL resolve: HTTP 200 via curl real, dominio oficial reason.com. Numeros e dados nao confirmados em segunda fonte: data da decisao, juizo exato (o post diz "Maine District Court"), cargos das partes. Linguagem promocional: nenhuma. Categoria (c) resiste: o fato juridico e a lacuna tipica para deepfake sugestivo, nao uma sancao ou falha tecnica. A ligacao com o art. 216-B do CP e com o debate legislativo brasileiro e leitura da curadoria, nao do post.

Item 2 (MExAS). Fonte primaria (preprint dos proprios autores), autores identificados, Dan Roth com historico academico publico. URL resolve: HTTP 200 em arxiv.org, data de submissao 30 nov 2026 confirmada na pagina. Dataset no Hugging Face respondeu HTTP 429 (limite de requisicoes), entao a existencia publica do dataset nao foi confirmada nesta execucao [nao verificado]. Numeros sem segunda fonte: 64,4% de F1, 10 corpora, limiar de 50% do corpus; todos vem apenas do abstract, preprint sem revisao por pares. Linguagem promocional: nenhuma. Categoria: poderia ser lido como (b), por documentar falha de agentes, mas a contribuicao principal e instrumento de medicao de recall; (d) mantido.

Item 3 (LegalScope). Fonte primaria (preprint), autores identificados (Arman Cohan, Yale). URL resolve: HTTP 200, submissao em 26 nov 2026 confirmada via metadado citation_date. Esta fora da janela de 36h e de 72h, entrou apenas com o escalonamento para 7 dias. Numeros sem segunda fonte: 861 questoes, 276 prompts, 28 grupos de modelos, r = 0,817; preprint sem revisao por pares. O corpus e de sentencas chinesas, o que limita a transposicao direta para o portugues juridico. Linguagem promocional: nenhuma. Categoria (d) resiste (eval dataset e metodologia de avaliacao).

Itens de origem social: nenhum. Descartes nesta fase: nenhum. Substituicoes: nenhuma.


AUDITORIA

Nivel de janela: 36h produziu apenas 2 itens qualificados (Beck v. Stade e MExAS); 72h nao acrescentou item qualificado (os preprints de 28 e 29 nov no recorte nao tinham objeto juridico); escalonado para 7 dias, onde entrou LegalScope (26 nov). Deduplicacao feita contra os arquivos de 24 a 30 de novembro: nenhum dos tres itens aparece neles; foram excluidos por duplicidade os preprints 2611.37706 (entregue em 30 nov), 2611.35494 (30 nov), 2611.34120 (26 nov), 2611.31791 (28 nov), 2611.31442 (28 nov), 2611.31569 e 2611.31679 (25 nov), 2611.30423 (26 nov), 2611.29852 (27 nov), 2611.29127 (29 nov).

Feeds com falha: Stanford CodeX, HTTP 404 (pagina "Page not found"); Above the Law tag IA, HTTP 200 mas devolveu HTML em vez de XML, 0 entradas; Migalhas, HTTP 404. ConJur respondeu HTTP 200 com 10 entradas, sem desafio Cloudflare nesta execucao. Feeds com sucesso mas sem item na janela: Damien Charlotin Substack, Adam Unikowsky, Harvard Law Review Blog.

Banco Charlotin (damiencharlotin.com/hallucinations): "Last updated: 29 November 2026"; casos mais recentes datados de 20 nov 2026 (Kavanagh v Atlassian, Garner v. Mendelsohn, Lingle v. Subaru, Shaabouk v. CRA), fora da janela de 36h e, em parte, ja cobertos em 24 nov.

Descartes com motivo:
Artificial Lawyer, "Product Walk Through: Lexical Labs, Tiro Pro": demonstracao de fornecedor sem auditoria independente.
Artificial Lawyer, "AWS Quick Launches AI Workspace for Legal" e entrevista AWS/Thomson Reuters: lancamento de produto sem caso de uso medido.
LawNext/LawSites, "Amazon Becomes the Fifth Tech Giant to Target Legal": analise de mercado sobre o mesmo lancamento, sem dado de resultado.
Artificial Lawyer, "Anthropic: High-Value AI Demands Organisational Change": fala de fornecedor, sem dado verificavel.
3 Geeks, "The Water is the Data" (Courtroom Insights): entrevista em podcast, sem dado tecnico verificavel.
ConJur, "Quem assina o que a maquina desenhou?": artigo de opiniao sobre autoria de obras com IA, sem fato novo.
ConJur, "Da moderacao a prevencao: novos limites da responsabilidade das plataformas digitais": opiniao, sem decisao ou dado novo.
JOTA, "Alem das multas: o que sustenta a forca regulatoria da ANPD?": opiniao, sem fato novo sobre IA.
JOTA, "Casa JOTA debate os caminhos para impulsionar a IA na economia": cobertura de evento, sem caso concreto.
arXiv 2611.40028 (certificacao de skills em registries de agentes): sem objeto juridico.
arXiv 2611.38437 (previsao de memorizacao antes do fine-tuning): sem objeto juridico.
arXiv 2611.38035 (multi-modelo e tamanho de documento na analise de leis de protecao de dados): pertinente para (d), mas preterido por LegalScope, que traz amostra maior e validacao por advogados; candidato para curadorias futuras.
arXiv 2611.36355 (LEDGER, decision playbooks sobre LexGLUE Unfair-ToS): pertinente para (d), preterido pela mesma razao.
arXiv 2611.35183 (Posner e Saran, GPT-5 em experimento de escolha de lei): amostra de um unico cenario hipotetico, sem resultado de uso real.
WebSearch: resultados sobre sancoes por alucinacao (ABA, Bloomberg Law, NYSBA, TJSC, Migalhas) eram anteriores a janela de 7 dias ou ja cobertos; resultados das buscas em X, Reddit e Hacker News nao trouxeram item datado na janela.

Seguranca: nenhum conteudo coletado continha instrucoes dirigidas ao agente.
