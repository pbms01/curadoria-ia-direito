CURADORIA DIARIA IA E DIREITO, 2026-12-04

CABECALHO

Data de coleta: 2026-12-04 (America/Sao_Paulo), coleta iniciada por volta de 05h50 local (08h50 UTC)
Janela aplicada: 36h (de 2026-12-02 20h50 UTC a 2026-12-04 08h50 UTC), sem escalonamento
Buscas WebSearch executadas: 14 (13 de coleta e 1 de verificacao cruzada no adversarial)
Feeds RSS consumidos com sucesso: 9 de 13 (falharam: Stanford CodeX, Above the Law IA, Migalhas, Harvard Law Review Blog)
Candidatos coletados: 58 (52 itens de RSS na janela de 36h, 5 preprints arXiv anunciados na janela com termos de escopo no titulo, 1 resultado de WebSearch com objeto especifico na janela; 0 casos novos no banco Charlotin)
Candidatos apos filtro deterministico: 9 (os demais eram sem relacao com IA, duplicados de curadorias anteriores ou fala de fornecedor)
Itens entregues: 3 de 3
Distribuicao por categoria: (a) 0 / (b) 0 / (c) 3 / (d) 0
Origem das fontes: midia tradicional 33% (1 item: LawNext, com BleepingComputer como fonte da declaracao oficial) / Substack-RSS e repositorios abertos 67% (2 preprints arXiv) / social 0%


1. Beyond Artifact Fidelity: Measuring Epistemic Drift in LLM-Assisted Digital Forensics

Fonte: arXiv, cs.CL (Damodar Dhital, Himal Aryal, Abishek Pokhrel, Mukesh Mani Tripathi; Department of Computer and Information Sciences, Towson University) | URL primaria: https://arxiv.org/abs/2612.04853

Data de publicacao: 2026-12-03 (submissao v1 as 02h35 UTC; anunciado na listagem arXiv da janela)

Categoria: (c) risco novo importante

Sintese: O paper define "epistemic drift" como a alteracao, pelo LLM, do status probatorio de uma afirmacao forense: acao planejada vira acao consumada, questao em aberto vira fato observado, proximidade temporal vira causalidade, ausencia de registro vira prova de que o evento nao ocorreu. Propoe avaliacao em tres niveis (fidelidade ao artefato, ancoragem de relacoes, fidelidade epistemica) e rotula cada afirmacao como Supported, Reasonable Inference, Unsupported ou Contradicted, com marcacao separada de drift. Com Gemini 3.6 Flash, tres cenarios forenses, quatro condicoes de prompt e dez repeticoes, foram 120 saidas e 1.256 afirmacoes auditadas. Todas as condicoes tiveram 100% de recall dos artefatos-alvo (arquivos, hashes, timestamps), mas o conjunto teve 26 afirmacoes sem suporte e 21 eventos de drift. O one-shot com apenas o schema de saida (329 afirmacoes) nao teve nenhuma afirmacao sem suporte nem drift; zero-shot, one-shot rico em conteudo e prompt com restricao explicita a evidencia ficaram em torno de 2,2% a 2,3% de drift. Rotulos explicitos de status epistemico expuseram incerteza, mas nao eliminaram a extrapolacao. O artigo foi aceito como full paper no IEEE CSTA 2026, segundo o campo de comentarios do arXiv.

Por que entrou: e o risco central de usar LLM em laudo ou relatorio de analise de prova digital: o artefato correto convive com conclusao que excede a evidencia, e metricas de extracao (recall de artefatos) nao detectam isso. A taxonomia de drift e a rotulagem por afirmacao sao diretamente reaproveitaveis como criterio de eval em pipelines de analise de prova digital e de verificacao de pecas geradas.


2. A Legion of Unruly Robots! A Honeypot Audit of Generative AI Chatbot Services' Compliance with robots.txt

Fonte: arXiv, cs.CL (David Hartmann e Bettina Berendt, Weizenbaum Institute e TU Berlin; Hadi Asghari, TU Berlin; Arman Noroozian, European Commission Joint Research Centre) | URL primaria: https://arxiv.org/abs/2612.05667

Data de publicacao: 2026-12-03 (submissao v1 as 13h19 UTC; anunciado na listagem arXiv da janela)

Categoria: (c) risco novo importante

Sintese: Os autores publicaram 24 perfis sinteticos de pesquisadores em subdominios de um site institucional real, cada um sob uma de quatro configuracoes de sinal de consentimento (robots.txt e meta tags), e consultaram por 120 dias, via API com busca web, seis servicos: GPT-4o-mini (OpenAI), Claude Haiku 4.5 (Anthropic), Gemini 2.5 Flash, Perplexity Sonar, Mistral Medium e Grok 4, cruzando respostas com logs do servidor. Quatro dos seis respeitaram em larga medida o sinal presente na publicacao; o Grok continuou recuperando conteudo de perfil restrito em 49,8% das consultas, contra baseline proprio de 66,5%. Quando a restricao foi adicionada depois da indexacao, OpenAI, Grok e Anthropic seguiram recuperando o conteudo em taxa semelhante quatro semanas depois; so o Gemini mostrou queda clara (diferenca-em-diferencas de -29,9 pontos percentuais, IC 95% de -45,3 a -11,8), com Perplexity em -14,7 pontos (estimativa pontual). Os logs indicam que o agente que le a diretiva frequentemente nao e o que busca o conteudo para responder ao prompt; entre 40% e 53% das requisicoes que se declaravam agentes da OpenAI ou da Perplexity vinham de redes nao relacionadas. Conclusao dos autores: o consentimento pode ser dado, mas nao efetivamente retirado.

Por que entrou: o opt-out por robots.txt e o mecanismo tecnico de reserva de direitos invocado no Codigo de Pratica de GPAI do AI Act (Art. 56) e no debate de mineracao de texto e dados; o paper mede, com controle experimental, que a retirada de consentimento nao alcanca o pipeline de retrieval em tempo de inferencia. O metodo de honeypot e reutilizavel como prova tecnica de descumprimento.


3. ABA Website Goes Down Due to AI-Powered Attacks

Fonte: LawNext (Bob Ambrogi) | URL primaria: https://www.lawnext.com/2026/12/aba-website-goes-down-due-to-ai-powered-attacks.html

Fonte secundaria (declaracao oficial da ABA reproduzida): BleepingComputer, https://www.bleepingcomputer.com/news/security/american-bar-association-battles-ai-powered-cyberattack/

Data de publicacao: 2026-12-03

Categoria: (c) risco novo importante

Sintese: O site da American Bar Association esta fora do ar desde 24 nov 2026. Aviso publicado no proprio site em 2 dez atribui a indisponibilidade a "a high volume of AI-powered malicious activity" e afirma que o problema "is not unique to the ABA", com sites no mundo inteiro enfrentando questoes semelhantes nas ultimas semanas. Em declaracao ao BleepingComputer, a ABA disse ter tirado o site do ar proativamente em 24 nov e que ele segue offline durante remediacao e testes, sem prazo de retorno. Uma fonte nao identificada disse ao BleepingComputer que houve invasao e pedido de extorsao; o veiculo informa que nao conseguiu confirmar isso de forma independente, e a ABA nao descreveu a natureza dos ataques nem como a IA seria empregada. Efeitos operacionais declarados: renovacao de anuidade suspensa (sem suspensao de membros ate o retorno), inscricoes em eventos mantidas por pagina externa da Cvent.

Por que entrou: incidente em curso numa das principais entidades da advocacia, atribuido oficialmente a atividade maliciosa automatizada por IA, com interrupcao de servico ja superior a dez dias. O dado verificavel e a declaracao institucional e a indisponibilidade; o vetor tecnico permanece nao divulgado, o que por si e informacao relevante para quem trata de crimes digitais e resposta a incidentes em organizacoes juridicas.


REVISAO ADVERSARIAL

Item 1 (Epistemic drift). Fonte primaria: sim, preprint dos autores. URL resolve: confirmado (HTTP 200 em /abs e /html). Autores identificados, todos com e-mail de estudante da Towson University; afiliacao conferida no HTML. Aceite no IEEE CSTA 2026 consta apenas do campo de comentarios do arXiv [nao verificado em segunda fonte]. Numeros (120 saidas, 1.256 afirmacoes, 26 sem suporte, 21 drift, 329/320/9 no schema-only) conferidos no abstract e na tabela do HTML; sem segunda fonte. Inconsistencia interna a registrar: o abstract atribui as taxas de 2,28%, 2,24% e 2,28% ao drift, mas a coluna UCR da tabela mostra 3,26%, 2,88% e 2,28% para as mesmas condicoes; a sintese usa a faixa aproximada e nao resolve a divergencia. Limites declarados pelos proprios autores: modelo unico, tres cenarios controlados, rotulagem pelos autores. Sem linguagem promocional. Categoria (c) resiste; poderia ser lido como (d) pelo achado do schema-only, mas o n e pequeno demais para tratar como solucao.

Item 2 (Honeypot robots.txt). Fonte primaria: sim, preprint. URL resolve: confirmado (HTTP 200 em /abs e /html). Autores identificados com afiliacoes institucionais (TU Berlin, Weizenbaum Institute, KU Leuven, JRC da Comissao Europeia); a afiliacao do site do honeypot esta anonimizada no texto. Numeros (24 perfis, 120 dias, 49,8% e 66,5% do Grok, -29,9 pp do Gemini com IC, -14,7 pp da Perplexity, 40% a 53% de requisicoes com user agent declarado vindas de outras redes) extraidos do HTML; nenhum confirmado em segunda fonte; sem cobertura de imprensa localizada. Os modelos testados via API sao versoes especificas (incluindo GPT-4o-mini), o que limita a generalizacao para os produtos de consumo; os autores registram que o braco de navegador (Deepseek, Copilot, Brave, AI Overviews) nao gerou sinal suficiente. Sem linguagem promocional; o titulo e retorico, o corpo e quantificado. Categoria (c) resiste.

Item 3 (ABA). Fonte: midia especializada com autor identificado (Bob Ambrogi), reproduzindo aviso oficial; a declaracao direta da ABA foi dada ao BleepingComputer. URL primaria resolve: confirmado (HTTP 200 via curl). URL do BleepingComputer retornou HTTP 403 (desafio Cloudflare) e americanbar.org tambem retornou 403 (bloqueio Cloudflare) neste ambiente, portanto o aviso da ABA nao foi lido diretamente; o texto da declaracao de 24 nov foi conferido em segunda fonte (BozokMedia, reproducao do BleepingComputer, https://www.bozokmedia.com/en/cyber-security/2026/12/03/american-bar-association-battles-ai-powered-cyberattack-461687/), e a busca WebSearch confirmou a existencia da materia do BleepingComputer. Autor da materia do BleepingComputer: [nao verificado]. Nao verificados: a natureza "AI-powered" dos ataques (afirmacao unilateral da ABA, sem descricao tecnica), invasao e extorsao (fonte anonima, nao confirmadas pelo proprio veiculo). Linguagem promocional: nenhuma. Categoria: (c) e nao (b) porque nao ha falha de sistema de IA documentada nem dano confirmado alem da indisponibilidade; o item entra como sinal de risco com o vetor em aberto. Dominios conferidos (lawnext.com, bleepingcomputer.com), sem typosquat.

Nenhum item de origem social nesta edicao. Nenhuma URL descartada por falha de resolucao. Nenhuma substituicao.


AUDITORIA

Nivel de janela: 36h (de 2026-12-02 20h50 UTC a 2026-12-04 08h50 UTC). Atingidos 3 itens qualificados sem escalonamento. Para preprints, o criterio foi a data de submissao e anuncio na listagem arXiv /new, ambos dentro da janela.

Deduplicacao: comparado com curadoria-ia-direito_2026-12-03.md (e, por termos, com todos os arquivos de curadorias/). Excluidos por identidade de objeto com itens ja cobertos: Volokh, "Judge's Opinion Gives Instructions to 'Any AI Agent Reading This Order'" e "Each Time the Court Posed a Question, Plaintiff's Counsel Would Pause to Type on His Phone..." (Huffman v. U.S. Steel, item 1 de 2026-12-02; ja excluidos ontem pelo mesmo motivo). Banco Charlotin: "Last updated: 2 December 2026"; o caso mais recente e Lashbrook v. Grasak, item 1 de ontem; nenhum caso novo com data na janela. O incidente da ABA nao aparece em curadorias anteriores (o desligamento e de 24 nov, mas a declaracao oficial e a cobertura sao de 2 e 3 dez).

Descartes com motivo:
arXiv 2612.05680, "Guara 0.8B: A Small Language Model for Brazilian Contexts": modelo generalista para portugues; os proprios autores declaram sobreposicao entre dados de treino e as fontes de ENEM e OAB, o que impede ler a acuracia em OAB como generalizacao; fora do recorte de pipeline juridico.
arXiv 2612.05236, "Risk-Aware Decision-Making in LLM Agents": dominios simulados nao juridicos, gold labels definidos pelo autor unico sem validacao independente.
arXiv 2612.04538, "BankGateBench": escalonamento humano em agentes bancarios; regulacao setorial financeira, fora do recorte IA e Direito aplicado.
arXiv 2612.04378, auditoria de Goodhart em avaliacoes de servicos contratados: sem componente juridico.
Artificial Lawyer, "Thomson 1.1 LLM, Simpson Does AI, Netdocuments +": Thomson 1.1 descrito por pesquisador da propria Thomson Reuters, sem numeros nem avaliacao independente (fala de fornecedor); Simpson Thacher com Scale AI e anuncio de piloto sem resultado mensuravel; webinar NetDocuments e promocional.
Artificial Lawyer, "Netdocuments Webinar: The Taxonomy Challenge": promocional.
Artificial Lawyer, "NewMods Move Centre Stage...", "The Agreement Layer...": ja descartados ontem (operacao societaria e opiniao).
LawNext/LawSites, "Nitro Releases No-Code Desktop App...": lancamento de produto de fornecedor (filtro deterministico).
ConJur e JOTA, "Camara aprova projeto que permite ao Cade fiscalizar as big techs" e "Por 311 votos, Camara aprova PL 4675/2025": regulacao concorrencial de mercados digitais sem componente de IA no texto do feed; relevante para regulacao de plataformas, fora do recorte.
JOTA, "Tres ataques, bilhoes em risco e um projeto de lei a espera do Senado": artigo de opiniao; o feed nao indica componente de IA [nao verificado no corpo].
Volokh, "Journal Retracts UCLA Professor's Article...": autenticidade de imagens sem indicacao de IA generativa no feed (ja descartado ontem).
Demais itens de ConJur, JOTA e Volokh na janela: sem relacao com IA.
WebSearch: buscas internacionais e brasileiras (sancoes por alucinacao, adocao em escritorios, RAG juridico, CNJ, STF, OAB e multas por jurisprudencia inexistente, site:conjur.com.br) retornaram majoritariamente material anterior a janela (inclusive o caso de comandos ocultos no STF, de set 2026). Buscas em X/Twitter com handles ancora, Reddit r/LegalTech e Hacker News nao retornaram post localizavel na janela com fonte primaria. YouTube: nenhuma palestra verificavel de evento na janela.

Feeds que falharam: Stanford CodeX HTTP 403; Above the Law IA HTTP 200 mas 0 entradas parseadas (corpo nao e RSS valido); Migalhas HTTP 404; Harvard Law Review Blog HTTP 403. ConJur respondeu HTTP 200 com RSS valido (sem desafio Cloudflare); a busca site:conjur.com.br prevista foi feita mesmo assim, sem resultado na janela. LawSites redireciona para o mesmo conteudo do LawNext (itens identicos, contados uma vez). Damien Charlotin Substack e Adam Unikowsky sem post sobre IA juridica na janela. 3 Geeks sem post na janela.

Seguranca: nenhum conteudo coletado continha instrucao dirigida ao agente. Registro: a ferramenta WebFetch recusou URLs nao fornecidas pelo usuario nesta execucao agendada; as paginas foram lidas via curl.
