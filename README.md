# Curadoria diária IA e Direito

Acervo e definição versionada da curadoria anti-hype diária sobre IA aplicada ao Direito.

`curadorias/` guarda um arquivo por dia. `prompt/` guarda os prompts das tarefas agendadas. `tarefa.json` guarda a configuração delas. Para restaurar qualquer parte, ver [RECUPERACAO.md](RECUPERACAO.md).

`instagram/` guarda o post diário derivado da curadoria: `render.py` e o template fixo (fontes e foto em `fonts/` e `assets/`), `reel_curto.py`, que gera o reel vertical de cerca de 24 segundos a partir do campo `roteiro` (quatro tempos, cada palavra acende quando é dita, voz sintética), e uma pasta por dia em `posts/` com o texto (`post.json`, que inclui o roteiro), os slides, o `reel.mp4` e as legendas. `reel.py` é o gerador anterior (os seis slides narrados em cerca de 47 segundos): fica como histórico e como origem da voz e da codificação que o `reel_curto.py` reaproveita. A tarefa `Post Instagram curadoria` prepara o reel às 06h07 e só publica depois de um "publicar" na sessão da execução. Desde 22/11/2026 o post do dia é o reel; desde 07/12/2026, o reel curto. Os slides 4:5 continuam sendo gerados: fornecem ao reel o selo, a linha de fonte e o funil, e só vão ao Instagram como carrossel de reserva, quando o reel não é gerado ou não sai e a resposta na sessão é "publicar carrossel".

O reel curto nasceu da medição de 06/12/2026: com os slides narrados, a taxa de pulo ficava entre 67 e 71%, com cerca de 300 visualizações e 6 segundos de tempo médio. A comparação entre os dois formatos usa `instagram/metricas.csv` (colunas `reel_formato`, `reel_duracao_s`, `taxa_pulo` e `tempo_medio_s`; as duas últimas são informadas pelo usuário, porque a API nega os insights).

O reel usa a voz Kokoro v1.0 `pf_dora`, baixada do Hugging Face numa revisão fixa e conferida por sha256, e sai marcado com o rótulo de IA do Instagram (`is_ai_generated`). Cada reel curto ocupa cerca de 5 MB; no ritmo diário, o repositório cresce perto de 1,9 GB por ano só com vídeo, e passado 1 GB convém mover os vídeos para anexos de release.
