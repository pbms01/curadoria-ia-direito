CURADORIA DIARIA IA E DIREITO, 2026-11-30

CABECALHO

Data de coleta: 2026-11-30 (execucao em nuvem, inicio aproximado 08:50 UTC, 05:50 America/Sao_Paulo)
Janela aplicada: 7 dias (2026-11-23 a 2026-11-30), apos escalonamento 36h, 72h, 7 dias
Buscas WebSearch executadas: 11
Feeds RSS consumidos com sucesso: 10 de 13
Candidatos coletados: 84 (69 entradas RSS dentro da janela de 7 dias, 6 preprints arXiv via API Atom, 9 resultados WebSearch com data aferivel)
Candidatos apos filtro deterministico: 79
Itens entregues: 3 de 3
Distribuicao por categoria: (a) 0 / (b) 0 / (c) 1 / (d) 2
Origem das fontes: midia tradicional 33% / Substack-RSS (inclui feed Atom do arXiv) 67% / social 0%


CORPO


1. AI is throwing the court system into disarray

Fonte: The Bureau of Investigative Journalism (TBIJ), reportagem de Mark Wilding | URL primaria: https://www.thebureauinvestigates.com/stories/2026-11-26/ai-is-throwing-the-court-system-into-disarray

Data de publicacao: 2026-11-26

Categoria: (c) risco novo importante

Sintese: O TBIJ analisou sentencas publicadas de tribunais do Reino Unido e reporta dezenas de casos em que juizes tiveram de decidir se prova central havia sido criada ou manipulada com IA, alem de mais de 20 casos em que a citacao de precedentes inexistentes foi atribuida a ferramentas de IA. O caso de abertura e uma disputa de familia na High Court em que um video de abuso sexual, apontado pela mae como extraido do telefone do pai, apresentava saltos de timestamp e aceleracao de reproducao; o perito nao encontrou evidencia de conteudo gerado artificialmente mas nao excluiu a hipotese, e o juiz declarou nao conseguir concluir nem pela falsificacao nem pela autenticidade. A reportagem registra tambem depoimentos de testemunhas redigidos com "digital assistant" tratados com cautela pela High Court, um policial que teria usado Microsoft Copilot para escrever victim impact statement analisado pela Court of Appeal, o pedido de desculpas do Crown Prosecution Service por citar jurisprudencia inventada e o uso do argumento "pode ter sido ChatGPT" para explicar inconsistencias, rejeitado pelos juizes. O texto conecta os casos ao conceito de liar's dividend (Chesney e Citron, 2018), cita pesquisa de Yvonne McDermott Rees (Queen's University Belfast) com juris simulados em que 9 de 11 juris absolveram por unanimidade apesar de video verificado por perito, e menciona a nota de orientacao do Courts and Tribunals Judiciary sobre deepfakes e a atualizacao do AI Action Plan for Justice do governo britanico. O barrister Matthew Lee (Doughty Street Chambers) observa que a maior parte das sentencas de county courts e magistrates' courts nao e publicada, o que torna a contagem um piso.

Por que entrou: desloca o problema de IA no processo da citacao falsa (verificavel por existencia) para a autenticidade da prova e para a contestacao estrategica de prova genuina como sintetica, terreno direto de prova digital e cadeia de custodia. Traz casos concretos com decisoes identificaveis e um dado empirico sobre o efeito de duvida em julgadores leigos.


2. Can an LLM Reason Like a Lawyer? Benchmarking the ability of LLMs to map the facts of a case to the elements of the applicable legal rule

Fonte: arXiv (cs.CL, cs.AI), preprint de Shounak Paul, Seungeon Lee, Christoph Engel e Krishna P. Gummadi (Max Planck Institute for Software Systems e Max Planck Society), aceito no NeurIPS 2026 Evaluation and Datasets Track segundo o comentario do arXiv | URL primaria: https://arxiv.org/abs/2611.37706

Data de publicacao: 2026-11-27

Categoria: (d) solucao para gargalo em pipelines juridicos (eval dataset)

Sintese: Os autores propoem o LegalReasoningBench, construido sobre 375 julgamentos da Corte Europeia de Direitos Humanos que tratam do art. 11 da Convencao (liberdade de reuniao). A construcao explora a estrutura das decisoes, que separam a exposicao dos fatos da fase de avaliacao em que a Corte usa parte desses fatos para fundamentar cada elemento doutrinario (scope, interference, prescribed by law, legitimate aim, necessity, positive obligation). Um pipeline com LLM extrai fatos atomicos e listas de fatos essenciais e decisivos por elemento; tres anotadores juridicos validaram o resultado e, mesmo rejeitando todos os mapeamentos limitrofes, endossaram 84,8% dos mapeamentos de fatos essenciais e 92,2% dos de fatos decisivos. Dez modelos foram avaliados (entre eles Claude Sonnet 4.6, GPT-5.4, Gemini 3 Flash, GPT OSS, Qwen 3.5 e Gemma) em tres tarefas: predicao de violacao, conclusao por elemento e atribuicao de fatos a elementos (F1 de recuperacao de conjunto). Os modelos acertam razoavelmente a violacao e os elementos criticos, mas tem desempenho substancialmente pior ao atribuir fatos especificos a cada elemento; few-shot com cinco exemplos melhora parte dos modelos, e nenhum supera o limiar de F1 em fatos essenciais nas configuracoes adicionais. Os autores afirmam que o pipeline e adaptavel a qualquer regra de tradicao civil law que exija subsuncao de fatos a norma abstrata.

Por que entrou: mede diretamente a etapa de subsuncao fato a elemento, que acuracia de resultado (legal judgment prediction) esconde, e entrega um desenho de eval replicavel para pecas brasileiras estruturadas em relatorio e fundamentacao. "Decisao certa pelo motivo errado" e exatamente o modo de falha que um RAG juridico com citacao verificavel precisa detectar.


3. When Accuracy Is Not Enough: Evaluating Trustworthiness in High-Stakes Lease Interpretation

Fonte: arXiv (cs.CL), preprint de Bin Liang, Yuxi Lu, Jin Wang e Zhidong Li (University of Technology Sydney; Yuxi Lu tambem University of New South Wales) | URL primaria: https://arxiv.org/abs/2611.35494

Data de publicacao: 2026-11-26

Categoria: (d) solucao para gargalo em pipelines juridicos (citacao verificavel e reducao de alucinacao)

Sintese: O trabalho propoe avaliar respostas juridicas em tres dimensoes (correcao juridica, integridade da evidencia e seguranca da decisao de responder ou se abster) com criterios explicitos de falha grave, aplicados a um benchmark de 2.000 perguntas sobre locacao residencial em New South Wales, particionado em 1.400 de treino, 300 de validacao e 300 de teste protegido, com configuracao congelada antes de abrir o teste e anotacao por dois especialistas juridicos. Todas as configuracoes usam o mesmo Llama 3.1 8B Instruct e adicionam salvaguardas em etapas: recuperacao sensivel a aplicabilidade da norma, geracao evidence-first, checagem de evidencia e resposta seletiva. Da geracao direta ao sistema completo, a acuracia de resposta vai de 82,3% para 84,0%, enquanto a Trustworthy Response Rate sobe de 58,7% para 82,3%, a Hard Failure Rate cai de 20,7% para 5,7% e o suporte de evidencia das afirmacoes materiais sobe de 70,2% para 92,0%, com intervalos de Wilson reportados. Duas configuracoes com a mesma acuracia de 83,7% diferem em TRR (72,0% contra 78,0%) e HFR (11,7% contra 8,0%). O pior topico e encerramento de locacao e disputas (TRR 75,9%).

Por que entrou: mostra com numeros que acuracia agregada e metrica cega para os erros que importam em RAG juridico (norma inaplicavel, evidencia que nao sustenta a afirmacao, resposta quando deveria abster), e decompoe o ganho por salvaguarda. O desenho com teste protegido e falha grave definida a priori e transponivel para avaliacao de pipelines em portugues.


REVISAO ADVERSARIAL

Item 1 (TBIJ). Fonte jornalistica de terceiros, nao a sentenca primaria; autor identificado (Mark Wilding, assinatura na pagina). TBIJ e organizacao de jornalismo investigativo sem fins lucrativos com politica publica de fact-checking. URL resolveu via curl (HTTP 200), dominio oficial thebureauinvestigates.com, metadado datePublished 2026-11-26. Numeros e fatos nao verificados em segunda fonte nesta execucao: "dozens" de casos sobre prova possivelmente manipulada e "more than 20" casos de precedentes inexistentes atribuidos a IA [nao verificado contra as sentencas]; resultado 9 de 11 juris do estudo McDermott Rees [nao verificado no paper original]; episodio do Copilot no victim impact statement e reincidencia do CPS (este ultimo atribuido pela propria reportagem ao Guardian) [nao verificado]. Um agregador (resultsense.com, 27/11) fala em "at least 25 court cases in 2026"; o numero nao foi usado por nao constar do trecho lido da fonte primaria. As sentencas individuais nao foram citadas pela reportagem com numero de neutral citation no trecho extraido, entao a localizacao primaria fica pendente. Sem linguagem promocional; tom de manchete ("disarray") e editorial, mas a sintese se restringe aos fatos. Categoria (c) resiste: o risco (autenticidade de prova e liar's dividend) e o eixo, nao a sancao individual.

Item 2 (LegalReasoningBench). Fonte primaria (preprint), autores identificados com afiliacao institucional (MPI-SWS; afiliacao individual de cada coautor nao conferida alem do primeiro e do ultimo autor). URL do abstract e da versao HTML resolveram via curl (HTTP 200). Aceite no NeurIPS 2026 Evaluation and Datasets Track consta apenas do comentario do proprio arXiv [nao verificado na lista oficial do NeurIPS]. Os valores de F1 por modelo estao em notacao matematica nao extraida do HTML e por isso nao foram citados; os percentuais de validacao (84,8% e 92,2%) foram conferidos no texto. Ponto de atencao: o benchmark foi gerado por pipeline com LLM e validado por amostragem de especialistas, o que pode introduzir vies a favor de estilos de extracao semelhantes aos dos modelos avaliados. Corpus restrito a um unico artigo da Convencao; a generalizacao para civil law e afirmacao dos autores, nao resultado medido. Sem linguagem promocional. Categoria (d) resiste; leitura alternativa como (b), pela falha documentada de raciocinio.

Item 3 (locacao NSW). Fonte primaria (preprint), autores identificados (UTS e UNSW), autor correspondente com e-mail institucional. URL do abstract e da versao HTML resolveram via curl (HTTP 200). Numeros conferidos no abstract e nas tabelas do HTML (82,3%, 84,0%, 58,7%, 82,3%, 20,7%, 5,7%, 70,2%, 92,0%, 83,7%, 72,0%, 78,0%, 11,7%, 8,0%, 75,9%; particao 1.400/300/300). Limites: modelo unico e pequeno (Llama 3.1 8B), dominio unico, teste de 300 perguntas, dois anotadores sem concordancia inter-anotador reportada no trecho lido [nao verificado], nao revisado por pares. A definicao de falha grave e dos autores, o que torna TRR e HFR metricas proprias e nao padrao da area. Sem linguagem promocional. Categoria (d) resiste.

Nenhum item de origem social. Nenhuma substituicao por URL quebrada.


AUDITORIA

Nivel de janela: 36h (desde 2026-11-28 20:50 UTC) produziu 0 itens qualificados: o unico candidato de IA e Direito foi o post do Artificial Lawyer sobre estudo da Anthropic (descartado abaixo); ConJur e JOTA trouxeram so pautas sem IA ou opiniao generica. 72h produziu 1 item (arXiv 2611.37706). 7 dias atingiu 3 itens. Fim de semana explica a baixa densidade: o arXiv nao anuncia sabado e domingo e a base de Charlotin (Last updated: 29 November 2026) nao tem decisao datada depois de 20/11/2026.

Deduplicacao: arquivo de ontem (curadoria-ia-direito_2026-11-29.md) lido; com o escalonamento, conferidos os arquivos de 23/11 a 29/11 por URL, ID arXiv e titulo normalizado. Nenhum dos 3 itens aparece em arquivo anterior. Excluidos por duplicata: CEDH, exclusao de advogada romena por citacoes geradas por IA (ja tratada em 21/11 e 22/11); STJ, recurso que transcreve conversa com IA (entregue em 25/11); comandos ocultos em peticoes (tema entregue em 23/11); arXiv 2611.34120 (M&A due diligence, entregue em 26/11); arXiv 2611.32188 (jurados simulados, entregue em 29/11).

Feeds que falharam: Stanford CodeX (HTTP 404, 0 entradas); Migalhas (HTTP 404, 0 entradas); Above the Law tag IA (HTTP 200, mas 0 entradas parseaveis, tratado como vazio). ConJur respondeu HTTP 200 nesta execucao; mesmo assim foi feita busca complementar site:conjur.com.br. LawSites e LawNext retornaram o mesmo item (Startup Alley), contado uma vez.

Descartes relevantes:
Artificial Lawyer, "Anthropic: High-Value AI Demands Organisational Change" (30/11): estudo de fornecedor com 66 entrevistas em 58 empresas, valor autodeclarado, sem auditoria independente.
Artificial Lawyer, Walton "autonomous" transaction system, Simmons and Simmons Lex-Ray, captacao de US$ 11 mi de ex-Goodwin, contratacao na Document Drafter, Startup Alley ABA TECHSHOW: lancamento, captacao ou anuncio sem caso de uso medido (filtro deterministico).
Artificial Lawyer, "Conclusive Will Review Your Legal AI Claims 'Slop'" (25/11): anuncio de servico, sem dado.
Artificial Lawyer, "OpenAI Held Talks With AI Native Law Firm" (24/11): noticia de bastidor sem dado verificavel.
arXiv 2611.35671 (LegalScope, correlacao exame e caso r = 0,817 em 28 grupos de modelos, juizes chineses): reserva forte; preterido por corpus chines e por sobreposicao tematica com o item 2.
arXiv 2611.35187 e 2611.35183 (Posner e Saran, GPT-4o e GPT-5 replicando experimentos com juizes federais): reserva; amostras de 31 e 61 juizes historicos, cenarios hipoteticos, e a versao "Judge AI" circulava antes em outro repositorio [nao verificado], o que reduz novidade.
arXiv 2611.36355 (LEDGER, decision playbooks): legal so via LexGLUE Unfair-ToS; foco em moderacao de conteudo.
arXiv 2611.36952 (carteiras EUDI com TEE e ZKP): fora do recorte juridico aplicado.
Tribuna NF, comandos ocultos em peticoes (02/11): fora da janela e tema ja entregue.
BRA1, STJ e 16 referencias inexistentes em HC (maio de 2026): fato antigo, texto com opiniao de advogado e sem link para a decisao.
Bloomberg Government, Delaware Chancery sanciona advogado por alucinacoes; Law360 2502451, juiz adverte governo por citacao alucinada: data de publicacao nao aferivel no resultado de busca e conteudo atras de paywall.
JOTA, "Do envelhecimento com a IA" (29/11): ensaio opinativo sem dado.
JOTA, falhas de moderacao nas eleicoes (30/11): regulacao de plataformas, sem componente de IA juridica verificavel.
Volokh (31 entradas na janela): nenhuma sobre IA.
Busca X/Twitter pelos handles ancora, Reddit r/LegalTech e Hacker News: resultados sem post datado dentro da janela; nenhum candidato social qualificado.

Seguranca: nenhum conteudo coletado continha instrucao dirigida ao agente.
