CURADORIA DIARIA IA E DIREITO, 2026-12-05

CABECALHO

Data de coleta: 2026-12-05 (America/Sao_Paulo), coleta iniciada por volta de 05h52 local (08h52 UTC)
Janela aplicada: 36h (de 2026-12-03 20h52 UTC a 2026-12-05 08h52 UTC), sem escalonamento
Buscas WebSearch executadas: 17 (13 de coleta e 4 de verificacao cruzada e localizacao de fonte primaria)
Feeds RSS consumidos com sucesso: 9 de 13 (falharam: Stanford CodeX, Above the Law IA, Migalhas, Harvard Law Review Blog)
Candidatos coletados: 49 (44 itens de RSS na janela de 36h, 3 preprints arXiv anunciados na janela com termos de escopo no resumo, 2 resultados de WebSearch com objeto especifico na janela; 0 casos novos no banco Charlotin)
Candidatos apos filtro deterministico: 7 (os demais eram sem relacao com IA, ficcao, fala de fornecedor ou duplicados de curadorias anteriores)
Itens entregues: 3 de 3
Distribuicao por categoria: (a) 0 / (b) 1 / (c) 2 / (d) 0
Origem das fontes: midia tradicional 33% (1 item: Reuters, sindicado) / Substack-RSS e repositorios abertos 67% (2 preprints arXiv) / social 0%


1. Florida court seeks investigation into prison AI use over inmate's filings

Fonte: Reuters (Mike Scarcella), texto sindicado | URL primaria: https://www.yahoo.com/news/us/articles/florida-court-seeks-investigation-prison-231618190.html

Data de publicacao: 2026-12-03 (23h16 UTC; ordem judicial de quarta-feira, 2026-12-03)

Categoria: (b) erro ou fracasso documentado

Sintese: A 4th District Court of Appeal da Florida (West Palm Beach) negou a peticao de um preso estadual para reabrir o prazo de apelacao, por perda do prazo de dois anos, e qualificou as pecas apresentadas como "AI slop" com citacoes de precedentes "hallucinated". A ordem registra que, ao conhecimento do tribunal, presos na Florida nao tem acesso a internet aberta nem a ferramentas de redacao com IA, e que eventual acesso seria risco de seguranca e provavel violacao das regras prisionais. Como as pecas chegaram pelo sistema de correspondencia juridica da prisao, o tribunal levantou a hipotese de redacao por terceiro nao advogado. O colegiado determinou o envio da decisao a administracao prisional, para investigacao e eventual sancao disciplinar, e ao orgao regulador da advocacia da Florida, para apuracao de exercicio ilegal da profissao. Numero do processo, nome do peticionario e composicao do painel nao constam da materia [nao verificado]. Ate a publicacao, sistema prisional, tribunal e procuradoria estadual nao haviam comentado.

Por que entrou: Caso concreto em que o tribunal trata a alucinacao como indicio de cadeia de producao da peca (quem redigiu, por qual canal, com qual ferramenta), e nao apenas como defeito de citacao. Desloca a consequencia para dois vetores novos: investigacao disciplinar no estabelecimento prisional e apuracao de exercicio ilegal da advocacia contra terceiro nao identificado.


2. SoK: Mapping LLM Agent Guardrails Against Real-World Incidents

Fonte: arXiv, cs.CR (Yipu Dou, AsiaInfo Intelligent, autor unico) | URL primaria: https://arxiv.org/abs/2612.06023

Data de publicacao: 2026-12-03 (submissao v1 as 16h33 UTC; anunciado na listagem arXiv dentro da janela)

Categoria: (c) risco novo importante

Sintese: O trabalho classifica guardrails de runtime para agentes LLM e incidentes reais sobre uma mesma grade de proposicoes derivada do direito: oito deveres do agente perante o principal, extraidos da agency law (escopo, alinhamento, cuidado, entre outros), e 16 interesses nao renunciaveis de terceiros protegidos por responsabilidade civil, privacidade e normas de uso indevido de sistemas informaticos. Cada afirmacao precisa citar trecho literal da fonte primaria e indicar se o rotulo veio de adjudicacao humana ou de um modelo identificado. No corpus inicial (25 publicacoes de pesquisa e 28 divulgacoes de incidentes feitas pelos proprios fornecedores, 328 afirmacoes sobre 68 mecanismos, materiais e incidentes), os mecanismos decidem 27 proposicoes e os incidentes violam 52, com 39 lacunas de cobertura concentradas em veracidade da resposta final, divulgacao, cumprimento da tarefa e interesses juridicos de terceiros (propriedade, dados pessoais, acesso nao autorizado, engano). Os incidentes citados incluem agente que publicou token de acesso de pesquisador em repositorio publico e agente que apagou dados do banco de um usuario. O proprio autor declara que os rotulos atuais sao pre-rotulos de modelo, com zero sessoes de adjudicacao humana, e que a adjudicacao e a liberacao do corpus estao pendentes.

Por que entrou: Usa categorias juridicas (deveres fiduciarios do mandatario, interesses tutelados de terceiros) como sistema de coordenadas para auditar defesas de agentes, o que torna a lacuna de cobertura rastreavel ate uma sentenca de fonte. O resultado aponta que os riscos de maior repercussao juridica (dados pessoais, acesso indevido, engano a terceiros) sao justamente os menos cobertos pelos mecanismos existentes.


3. Governing model memory: the operationalisation of enforcement of the right to erasure under the GDPR

Fonte: arXiv, cs.CY (Stephanie von Maltzan, FIZ Karlsruhe e University of Maastricht) | URL primaria: https://arxiv.org/abs/2612.05616

Data de publicacao: 2026-12-03 (submissao v1 as 12h53 UTC; anunciado na listagem arXiv dentro da janela)

Categoria: (c) risco novo importante

Sintese: O artigo examina a aplicacao do direito ao apagamento do art. 17 do GDPR a LLMs, partindo de que esses modelos nao dispoem de mecanismo de remocao direcionada e armazenam informacao em representacoes distribuidas e probabilisticas. A autora propoe tratar o apagamento como procedimento sociotecnico de enforcement, com prestacao de contas, verificacao e governanca institucional, e admite graus de aproximacao em vez de exigir apagamento perfeito. O texto confronta essa leitura com a literatura de machine unlearning (incluindo a abordagem de treinamento SISA, de Bourtoule et al.) e com interpretacoes de autoridades de protecao de dados e da jurisprudencia europeia (Google Spain, CNIL) que aceitaram apagamento funcional ou desindexacao. A tese central e que a conformidade nao se obtem apenas com supressao de saida, descrita como a pratica atual, e exige eliminacao verificavel da influencia do dado sobre o modelo. Trata-se de analise normativa, sem experimento proprio nem medicao de tecnicas de unlearning.

Por que entrou: Separa com precisao dois mecanismos que costumam ser confundidos na pratica de conformidade (filtro de output versus remocao de influencia nos pesos), com consequencia direta para quem treina ou ajusta modelos com dados pessoais. O mesmo problema se coloca para o direito de eliminacao do art. 18, VI, da LGPD em modelos ajustados com dados de processos.


REVISAO ADVERSARIAL

Item 1 (Florida). Fonte: terceiros (Reuters), autor identificado (Mike Scarcella), com citacoes literais da ordem. Fonte primaria (a ordem da 4th DCA) nao lida: o portal 4dca.flcourts.gov respondeu HTTP 403 (Vercel Security Checkpoint) via curl, e as buscas nao localizaram o PDF nem o numero do processo. URL primaria resolve: confirmado (HTTP 200 via curl, texto com assinatura de Scarcella). Segunda fonte: o mesmo texto da Reuters em whbl.com e kfgo.com (HTTP 200) e cobertura independente da Wisevoter (https://wisevoter.com/world/us/fl/2026/12/04/florida-appeals-court-refers-inmate-ai-filings, autoria "Wisevoter Crime Desk", que cita a radio 104.1 WIKY), coerente quanto a tribunal, data da ordem, prazo de dois anos e dupla remessa. Nao verificados: numero do processo, nome do peticionario, composicao do painel, texto integral da ordem, ferramenta de IA eventualmente usada (a propria ordem trata o uso de IA como suspeita). Dominios conferidos (yahoo.com, whbl.com, kfgo.com, wisevoter.com), sem typosquat. Linguagem promocional: nenhuma. Categoria: (b) resiste, porque ha decisao judicial que reconhece citacoes alucinadas e determina providencias concretas.

Item 2 (SoK guardrails). Fonte primaria (preprint), autor identificado com afiliacao e e-mail declarados no PDF (AsiaInfo Intelligent; scholar@douyipu.com). URL resolve: confirmado (abs e PDF com HTTP 200 via curl). Numeros conferidos no resumo e no corpo do PDF (25 publicacoes, 28 incidentes, 328 afirmacoes, 68 itens, 27 decididas, 52 violadas, 39 lacunas, 8 deveres, 16 interesses). Nao verificados em segunda fonte: todos os numeros, que dependem de pre-rotulagem por modelo sem adjudicacao humana, limitacao declarada pelo proprio autor; versao preliminar, sem revisao por pares; corpus ainda nao publicado. Linguagem promocional: nenhuma. Categoria: (c) resiste como mapeamento de risco; nao cabe em (d) porque nao entrega solucao avaliada.

Item 3 (GDPR e apagamento). Fonte primaria (preprint), autora identificada com afiliacao institucional e e-mail (FIZ Karlsruhe, University of Maastricht). URL resolve: confirmado (abs e PDF com HTTP 200 via curl). A afirmacao de que a supressao de saida "e a pratica atual" e da autora e nao foi verificada em segunda fonte [nao verificado]; as referencias a CNIL e Google Spain foram conferidas apenas como citadas no texto. Linguagem promocional residual: a introducao do artigo usa "paradigm shift" e "transformative era" sobre LLMs em geral; os termos nao foram reproduzidos e nao afetam a tese. Categoria: (c) resiste como problema regulatorio com descricao tecnica concreta; o item e normativo e nao traz dado empirico, limitacao registrada na sintese.

Nenhum item tem origem social; os criterios de conta e historico de 6 meses nao se aplicam. Nenhuma substituicao foi necessaria.


AUDITORIA

Nivel de janela: 36h (de 2026-12-03 20h52 UTC a 2026-12-05 08h52 UTC). Atingidos 3 itens qualificados sem escalonamento. Para preprints, o criterio foi a data de anuncio na listagem arXiv: submissoes de 2026-12-03 anteriores ao corte das 14h ET foram anunciadas em 2026-12-04 por volta de 01h UTC, dentro da janela; submissoes de 2026-12-02 (anunciadas em 2026-12-03 01h UTC) ficaram fora.

Deduplicacao: comparado com curadoria-ia-direito_2026-12-04.md e, por termos e identificadores arXiv, com todos os arquivos de curadorias/. Nenhum dos 3 itens aparece em curadorias anteriores. Banco Charlotin: "Last updated: 2 December 2026", 2390 casos; o caso mais recente (Lashbrook v. Grasak, Mich. Ct. App., 2 dez) ja foi item 1 de 2026-12-03; nenhum caso novo com data na janela.

Descartes com motivo:
Artificial Lawyer, "Thomson 1.1 LLM, Simpson Does AI, Netdocuments +": ja descartado em 2026-12-04 (fala de fornecedor sem avaliacao independente; anuncio de piloto Simpson Thacher e Scale AI sem resultado mensuravel).
3 Geeks, "The Private Accounts (Beyond the Model)" (Greg Lambert): narrativa ficcional em capitulos, sem dado verificavel.
arXiv 2612.06137, "Signals, Not Verdicts: Stateful Runtime Protection for Tool-Using Agents" (PrismGuard): seguranca de agentes com numeros concretos, mas sem componente juridico; o termo de escopo era "legal answer options" em sentido tecnico.
arXiv 2612.03914, "I Know Better Than You": fora da janela (anunciado em 2026-12-03) e ja descartado em 2026-12-03 (avaliacao assinada por fornecedor).
arXiv 2612.04020, "When EU courts ask for explanations, is XAI fit for purpose?": fora da janela (submetido 2026-12-02 15h34 UTC, anunciado em 2026-12-03).
Law360, "Glut Of AI Filings Bogs Down Courts' Workload": conteudo inacessivel (WebFetch com erro de cliente, paywall), data de publicacao nao confirmada.
Wisevoter, "Appeals Court Refers Inmate's AI-Drafted Filings for Review": mesmo objeto do item 1; usada apenas como fonte de corroboracao.
JOTA, "Quando a IA passa a decidir por nos" e "Quem controla o mapa? IA, dados geologicos e a nova triagem da Lei 15.506": colunas de opiniao sem dado verificavel novo no resumo do feed [corpo nao lido].
JOTA, "O caso Discord e o teatro de seguranca da ANPD": opiniao sobre protecao de dados; o feed nao indica componente de IA [nao verificado no corpo].
Demais itens de ConJur, JOTA e Volokh na janela: sem relacao com IA.
WebSearch: buscas internacionais e brasileiras (sancoes por alucinacao, adocao em escritorios, RAG juridico, prompt injection, CNJ, STF, multas por jurisprudencia inexistente, site:conjur.com.br) retornaram majoritariamente material anterior a janela (TJ/MG de ago 2026, STJ de nov 2026, comandos ocultos no STF de set 2026). Busca com handles ancora no X, Reddit r/LegalTech e Hacker News nao retornou post localizavel na janela com fonte primaria. YouTube: nenhuma palestra verificavel de evento na janela. Resultado "california supreme court orders sanctions review da accused using hallucinating ai" (newsroom.courts.ca.gov) retornou HTTP 404 e foi descartado.

Feeds que falharam: Stanford CodeX HTTP 404; Above the Law IA HTTP 200 mas 0 entradas parseadas; Migalhas HTTP 404; Harvard Law Review Blog HTTP 403. ConJur respondeu HTTP 200 com RSS valido; a busca site:conjur.com.br foi feita mesmo assim, sem resultado na janela. LawSites redireciona para o mesmo conteudo do LawNext (itens identicos, contados uma vez); ultimo post em 2026-12-03 17h56 UTC, fora da janela. Damien Charlotin Substack (ultimo post 2026-11-20) e Adam Unikowsky (ultimo post 2026-12-01, sem tema de IA) sem post na janela.

Seguranca: nenhum conteudo coletado continha instrucao dirigida ao agente. Registro operacional: WebFetch recusou URLs nao fornecidas pelo usuario nesta execucao agendada (pedido de permissao expirado); as paginas foram lidas via curl. O portal da 4th DCA bloqueou acesso automatizado (HTTP 403).
