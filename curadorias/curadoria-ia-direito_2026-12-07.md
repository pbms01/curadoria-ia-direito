CURADORIA DIARIA IA E DIREITO, 2026-12-07

CABECALHO
Data de coleta: 2026-12-07, 05h58 (America/Sao_Paulo)
Janela aplicada: 72h (escalonada; base de 36h rendeu 1 item qualificado)
Buscas WebSearch executadas: 10
Feeds RSS consumidos com sucesso: 9 de 13
Candidatos coletados: 43 (32 itens de feed na janela de 72h, 2 preprints arXiv na janela via API, 6 historias Hacker News, 3 resultados WebSearch com data confirmavel na janela)
Candidatos apos filtro deterministico: 41
Itens entregues: 3 de 3
Distribuicao por categoria: (a) 0 / (b) 0 / (c) 2 / (d) 1
Origem das fontes: midia tradicional 33% (item 1, decisao localizada via Reuters no Hacker News, fonte primaria oficial do tribunal) / Substack-RSS 33% (item 2, feed ConJur) / social 0% / repositorio academico arXiv 33% (item 3, fora das tres classes previstas)


1. In re Patrick Hughey, No. 25-0463 (Supreme Court of Texas), On Petition for Writ of Mandamus
Fonte: Supreme Court of Texas (opiniao); sinalizado por Reuters, "Texas Supreme Court says state law allows AI-generated deposition transcripts" | URL primaria: https://www.txcourts.gov/media/1463765/250463.pdf
Data de publicacao: 2026-12-04
Categoria: (c) risco novo importante
Sintese: Em acao trabalhista de Patrick Hughey contra Reddico Construction, o autor notificou o depoimento de um representante da empresa a ser registrado de forma nao estenografica pela Skribe.ai, servico que grava via Zoom e gera transcricao por speech-to-text com revisao de transcritor humano nao certificado. O juizo de origem anulou o depoimento, proibiu o uso da transcricao e vedou depoimentos futuros nesse formato, com base no Chapter 154 do Texas Government Code (certified shorthand reporters). A Suprema Corte do Texas, em opiniao do Chief Justice Blacklock, argumentada em 06/10/2026, concedeu mandamus condicional: para depoimentos nao estenograficos, nenhuma tecnica de transcricao e exigida ou proibida pelas leis e regras (Rules 199.1(c) e 203.6(a)), e as partes podem usar "any reliable means of their choosing". O fato de a transcricao ter sido gerada por servico tecnologico escolhido pelo advogado nao e, por si, good cause para retranscricao; cabe a parte que impugna demonstrar a falta de confiabilidade do metodo ou do texto. A Corte declarou expressamente que nao decide se a transcricao da Skribe e confiavel e devolveu essa questao ao juizo de origem.
Por que entrou: Desloca o onus probatorio sobre a fidelidade de prova oral transcrita por modelo de speech-to-text para quem a impugna. Cria demanda concreta por metodos de auditoria de transcricao automatica (word error rate, comparacao com o audiovisual, cadeia de custodia do arquivo), tema de prova digital com paralelo direto no uso de transcricao automatica de audiencias no Brasil.


2. Do estilo a pessoa: o desvio de valor criativo nos casos do dublador e do medico
Fonte: Consultor Juridico (ConJur), coluna de Felipe Heringer | URL primaria: https://www.conjur.com.br/2026-dez-06/do-estilo-a-pessoa-o-desvio-de-valor-criativo-nos-casos-do-dublador-e-do-medico/
Data de publicacao: 2026-12-06
Categoria: (c) risco novo importante
Sintese: O artigo analisa dois casos brasileiros de replica sintetica de pessoa real para fins comerciais. No primeiro, o dublador Philippe Maia relatou em outubro que sua voz foi clonada e oferecida em plataforma de geracao de audio, em pagina publica com seu nome, e usada por empresas, politicos e vendedores de cursos; o caso consta da justificacao do PL 5.864/2026 (dep. Rubens Pereira Junior, apresentado em 16/11/2026, aguardando despacho), que veda a criacao e o uso comercial de replicas de voz ou imagem geradas por IA sem autorizacao expressa e fixa deveres para provedores que disponibilizam modelos de geracao de voz ou imagem. No segundo, a 6a Camara de Direito Privado do TJSP (Apelacao 1078499-98.2025.8.26.0100) elevou de R$ 10 mil para R$ 70 mil a indenizacao devida a Drauzio Varella pelos responsaveis por curso online que ensinava a produzir anuncios com deepfake do medico endossando suplemento, estendeu a condenacao solidaria aos socios e a empresa coligada que recebia os pagamentos e negou restituicao de lucros por falta de prova de alcance ou vendas. O autor propoe distinguir desvio por substituicao (voz como instrumento de trabalho) e por endosso (confianca acumulada).
Por que entrou: Reune em um so texto o primeiro acordao de segundo grau localizado sobre deepfake comercial com responsabilizacao da cadeia societaria e o projeto de lei que impoe deveres aos provedores de modelos de voz. A negativa de lucros por falta de prova de difusao e um gargalo probatorio concreto: sem coleta forense de alcance e conversao, o dano patrimonial nao se demonstra.


3. Which Facts Deserve a Second Look? Certificate-Guided Evidence Reinspection for Neuro-Symbolic LLM Reasoning
Fonte: arXiv, Nghia Quang Nguyen, Hoang-Loc Cao, Truong Thanh Hung Nguyen, Tai Le Quy, Duc-Lung Vu | URL primaria: https://arxiv.org/abs/2612.07766
Data de publicacao: 2026-12-04
Categoria: (d) solucao para gargalo em pipelines juridicos
Sintese: Os autores partem de uma falha especifica de pipelines neuro-simbolicos: o motor simbolico aplica a regra corretamente, mas o LLM que extrai os fatos le mal a evidencia, e a decisao sai errada. O framework AGER usa um motor de certificacao (AskCert) que avalia regras booleanas sobre todas as completacoes da evidencia parcial e devolve um certificado minimo de subconjunto para a decisao tomada, ou a lista de incognitas relevantes quando a decisao fica indeterminada. Apenas esses fatos sao reinspecionados contra o texto original, separando atribuicoes citadas literalmente de suposicoes, e a decisao e recertificada sob a mesma regra. Em cinco tarefas juridicas e regulatorias, com dois modelos open-weight de 8 a 9B parametros, o AGER teve a maior acuracia nas dez combinacoes e o maior macro-F1 em nove, com ganho de 1,1 a 12,8 pontos percentuais sobre o melhor baseline. A selecao guiada por certificado igualou ou superou a reinspecao exaustiva revisitando 24% a 31% menos atomos e com 6% a 8% menos tokens.
Por que entrou: Ataca o ponto em que pipelines de subsuncao (fato a elemento normativo) mais falham, a extracao de fatos, com mecanismo verificavel: cada decisao fica ancorada em um conjunto minimo de fatos com citacao literal ao documento de origem. Funciona com modelos pequenos e locais, relevante para cenarios com restricao de sigilo processual.


REVISAO ADVERSARIAL

Item 1. Fonte primaria oficial: PDF baixado via curl de txcourts.gov (HTTP 200, application/pdf) e lido em texto; confirmados docket 25-0463, autoria do Chief Justice Blacklock, argumentacao em 06/10/2026, "OPINION DELIVERED: December 4, 2026" e dispositivo de mandamus condicional. Dominio oficial do Judiciario texano. A materia da Reuters que sinalizou o caso nao foi lida (WebFetch nao autorizado nesta execucao); nenhuma afirmacao da sintese depende dela. Nao foi verificado se ha voto concorrente ou dissidente publicado em arquivo separado [nao verificado]; o PDF da opiniao nao menciona nenhum. A descricao tecnica da Skribe ("proven speech-to-text technology", revisao humana) e a da propria opiniao, que a qualifica como "as we understand it"; a Corte nao avaliou precisao. Categoria (c) resiste: e alteracao de regime probatorio, nao caso de sucesso nem de falha.

Item 2. Fonte e artigo de opiniao assinado (autor identificado, advogado de propriedade intelectual), nao a decisao. URL resolve (HTTP 200). Dados do acordao (R$ 10 mil para R$ 70 mil, solidariedade dos socios e da coligada, 6a Camara) conferidos em segunda fonte: noticia ConJur de 05/11/2026 (https://www.conjur.com.br/2026-nov-05/curso-online-indenizara-drauzio-varella-por-uso-de-imagens-falsas-com-ia/, HTTP 200), mesmo veiculo. Numero da apelacao 1078499-98.2025.8.26.0100 extraido da nota de rodape do artigo, inteiro teor do acordao nao consultado no e-SAJ [nao verificado]. PL 5.864/2026 conferido na ficha da Camara (https://www.camara.leg.br/propostas-legislativas/2654170, HTTP 200): autor, data e ementa confirmados. Relato do dublador Philippe Maia baseado em noticia de terceiro citada pelo artigo (O Imparcial, 13/11/2026), nao conferida [nao verificado]. O acordao e de novembro; o que entra na janela e a analise publicada em 06/12. Linguagem do texto analitica, sem tom promocional.

Item 3. Fonte primaria (preprint, sem revisao por pares), autores identificados, URL resolve (HTTP 200), submissao em 04/12/2026 confirmada na pagina do arXiv. Numeros (cinco tarefas, dez combinacoes, ganhos de 1,1 a 12,8 p.p., 24% a 31% menos atomos, 6% a 8% menos tokens) extraidos do abstract via API do arXiv, sem segunda fonte e sem replicacao independente [nao verificado]. Quais sao as cinco tarefas juridicas e regulatorias e em que jurisdicao nao foi conferido no texto integral [nao verificado]. A aplicacao a sigilo processual e inferencia do curador. Categoria (d) resiste: descricao tecnica concreta de mecanismo para reduzir erro de extracao.

Nenhum item tem origem social; os criterios de conta e historico de 6 meses nao se aplicam.


AUDITORIA

Nivel de janela: 36h rendeu apenas o item 2 (ConJur, 06/12). Escalonado para 72h: o item 1 (opiniao publicada em 04/12, horario do Texas) e o item 3 (submissao ao arXiv em 04/12 16h32 UTC) estao a cerca de 64h a 66h da coleta. Nao foi preciso ir a 7 dias. Deduplicacao feita contra curadoria-ia-direito_2026-12-06.md e, por grep de URL, ID arXiv e nomes-chave (Hughey, Skribe, deposition, Drauzio, Philippe Maia, 2612.07766), contra todo o historico de curadorias/: nenhuma ocorrencia previa.

Feeds que falharam: Stanford CodeX (HTTP 404, pagina "Page not found"); Migalhas (HTTP 404); Harvard Law Review Blog (HTTP 403); Above the Law IA (HTTP 200, mas retornou HTML e nao XML, 0 entradas). ConJur respondeu 200 com 10 entradas; busca site:conjur.com.br executada mesmo assim, sem resultado datado na janela. LawSites e LawNext responderam 200, mas a entrada mais recente e de 03/12 (fora da janela de 72h). Damien Charlotin Substack sem post desde 20/11; Adam Unikowsky sem post desde 01/12. Base de alucinacoes de Damien Charlotin: "Last updated: 2 December 2026", fora da janela, nenhum caso novo aproveitavel.

Filtro deterministico (2 descartes): Artificial Lawyer "Bill Ackman's Pershing Square Switches to Legora Pre-IPO" (troca de fornecedor sem caso de uso ou dado de resultado); Artificial Lawyer "Thomson 1.1 LLM, Simpson Does AI, Netdocuments +" (lancamento de fornecedor sem auditoria independente, alem de ja coberto em 04 e 05/12).

Descartes na triagem qualitativa: arXiv 2612.07555 "Private in Isolation, Revealing in Sequence: Privacy Games for Multi-Turn LLM Prompts" (Mohammadi e Habernal, 04/12; candidato forte em (c), preterido pelo item 1 por ter o dominio juridico apenas como um dos dois testes); Hacker News "US appeals court declines to rehear Thomson Reuters AI training case" (Reuters, 02/12, fora da janela de 72h); Hacker News "AI notetakers are spreading at work. The legal risks are growing" (CNBC, 05/12, materia geral sem decisao ou dado verificavel); Hacker News "OpenAI slapped with a human rights complaint over its climate pollution" (ClientEarth, parte interessada, fora do escopo IA aplicada ao Direito); Hacker News "Who is accountable for the acts of AI systems?" (Harvard Magazine, 04/12, ensaio sem caso concreto); arXiv 2612.05041 MuddleBench (03/12, fora da janela, nao juridico); Bloomberg Law "AI-Faked Cases Become Core Issue Irritating Overworked Judges" e "Law Firms Adopt AI Tools at Unheard-Of Pace" (sem data na janela confirmavel; paywall).

Descartes por duplicacao: arXiv 2612.01130, 2612.00337, 2612.03914 e 2611.37706 (ja em curadorias de 30/11 a 06/12).

Off-topic na janela: 27 itens de ConJur, JOTA e Volokh sem relacao com IA (venda casada, progressao de regime, PEC da Seguranca, dosimetria do 8/1, tributario, Open Thread e similares).

Substituicoes: nenhuma; todas as URLs primarias resolveram via curl.

Seguranca: nenhum conteudo coletado continha instrucao dirigida ao agente.
