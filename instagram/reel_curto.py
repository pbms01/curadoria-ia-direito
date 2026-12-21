#!/usr/bin/env python3
"""Gera o reel curto do dia (cerca de 20 a 25 s) a partir de posts/AAAA-MM-DD/post.json.

Uso (na raiz do repositorio, depois do render.py):
    python3 instagram/reel_curto.py instagram/posts/AAAA-MM-DD [--conferir]

Por que existe: em 2026-12-06 os reels de slides narrados (reel.py, ~47 s)
tinham taxa de pulo de 67 a 71% e tempo medio de 6 s, com cerca de 300
visualizacoes. Quem passava dos 3 s saia, em media, antes da decisao, da
ressalva e do convite. Este formato ataca os dois pontos: a abertura (gancho
de ate 8 palavras, com movimento desde o primeiro quadro) e a estrutura (a
noticia e a ressalva cabem em ~15 s). Prototipo aprovado pelo usuario em
2026-12-06.

Decisao de arquitetura: a mesma do render.py e do reel.py. O agente escreve so
texto (campo "roteiro" do post.json); voz, ritmo, telas, movimento e
codificacao moram aqui, fixos. O que se le na tela e o que se ouve: a fala e
derivada do texto das telas, entao nao ha como os dois divergirem.

Estrutura fixa, em 4 tempos e 6 telas:
  1. gancho    manchete grande, rosto e nome de quem diz
  2. fato      rotulo + frase (com lista opcional de ate 3 itens) e, em fundo
               invertido, o achado (o ponto central)
  3. ressalva  a ressalva central, com a linha de fonte do slide 4, e a
               relevancia para quem advoga
  4. convite   literal, escolhido pelo numero de itens que a curadoria entregou
               ("itens_entregues" do post.json: 3, 2 ou 1), com o aviso de que
               a legenda traz mais detalhes (dito e mostrado, como segundo
               passo) e o funil do dia (do slide 6)

A letra do gancho tem 150 px e encolhe ate 108 px para a linha mais larga
caber (cerca de 12 a 16 caracteres por linha).

Movimento: cada palavra acende quando e dita (tempo por palavra medido com
Whisper sobre o audio gerado), zoom lento, barra de progresso em 4 segmentos.
Os quadros sao gerados um a um a partir de um relogio virtual (window.setTime),
para o resultado ser deterministico.

Saida na pasta do post, com os mesmos nomes do reel.py (o resto do fluxo nao
muda): reel.mp4, legenda-reel.txt e reel.json (tempos, capa_ms para o
thumb_offset da publicacao, conferencia da fala, sha256).
Codigo de saida 2 = roteiro fora das regras ou tela estourada: o agente corrige
o texto e roda de novo. Codigo 3 = falha de ambiente (voz, Whisper, ffmpeg,
navegador): o fluxo segue para o carrossel de reserva.
"""
import argparse
import difflib
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reel as R  # noqa: E402  (voz, sintese, ffmpeg, legenda e conferencia do mp4)
import render  # noqa: E402  (template, limite de legenda e teste de invasao da figura)

RAIZ = Path(__file__).resolve().parent
L, A, FPS = 1080, 1920, 30
ENTRADA_1 = 0.05       # o gancho comeca de imediato
ENTRADA = 0.20         # respiro antes de cada tempo seguinte
SAIDA_TEMPO = 0.05
CAUDA = 0.8            # o convite fica na tela depois da ultima palavra
ADIANTO = 0.10         # a palavra acende um pouco antes de ser dita
ANTECIPA_TELA = 0.18   # a tela nova entra antes da sua primeira palavra
DURACAO = (15.0, 27.0)  # 77 palavras com "IA" expandida deram 27,8 s no teste: acima disso, encurtar.
#                         Com o aviso da legenda no convite (2026-12-18), 64 palavras com tres "IA" deram 26,8 s
PALAVRAS_TOTAL = (55, 80)
# limites em palavras do que o agente escreve (o prototipo aprovado tem 7, 11, 12, 14 e 10)
LIMITES = {"gancho": 8, "fato": 14, "achado": 14, "ressalva": 16, "importa": 12}
ROTULO_ACHADO = "O ponto central"
ROTULO_IMPORTA = "Para quem advoga"
# Convite conforme o numero de itens que a curadoria do dia entregou (campo "itens_entregues" do
# post.json). Desde 2026-12-21 (instagram v9, pedido do usuario) o post sai com o que a curadoria
# entregar, mesmo menos de 3 itens. A frase do convite continua literal e fixa aqui, mas nao pode
# ser uma so: com 2 itens ha apenas uma outra noticia no grupo e com 1 nao ha outra, entao
# "As outras duas" afirmaria o que nao existe. Um post.json sem o campo (todos os anteriores a
# 2026-12-21) vale 3, e o reel sai identico ao de antes.
FALAS_CONVITE = {
    3: "As outras duas notícias de hoje estão no *grupo Premium.*",
    2: "A outra notícia de hoje está no *grupo Premium.*",
    1: "A curadoria completa de hoje está no *grupo Premium.*",
}
PASSO_CONVITE = "Link nos *comentários*"
# Aviso de que a legenda traz mais detalhes da noticia, para quem acompanha o reel decidir se a abre
# (pedido do usuario em 2026-12-18). E o segundo passo do convite, mostrado e dito por ultimo: o usuario
# pediu a fala sabendo do custo (4 palavras, cerca de 1,5 s). O limite de 27 s nao mudou, entao o
# convite passou de 13 para 17 palavras e o roteiro que o agente escreve ficou com menos folga.
PASSO_LEGENDA = "Mais detalhes na *legenda*"


def norm(p: str) -> str:
    return re.sub(r"[^\w]", "", p.lower())


def sem_marca(txt: str) -> str:
    return re.sub(r"\s+", " ", str(txt).replace("*", "")).strip()


def marcadas(txt: str) -> list[tuple[str, bool]]:
    """'a *b c* d' -> [('a', False), ('b', True), ('c', True), ('d', False)]"""
    out = []
    for i, parte in enumerate(str(txt).split("*")):
        out += [(w, i % 2 == 1) for w in parte.split()]
    return out


def fala_convite(post: dict) -> str:
    """Frase do convite para o numero de itens entregues pela curadoria (3 quando o campo falta)."""
    return FALAS_CONVITE[post.get("itens_entregues", 3)]


def validar(post: dict) -> list[str]:
    """Confere o campo "roteiro" antes de gastar tempo com voz e video."""
    r, erros = post.get("roteiro"), []
    # conferido antes de tudo: montar_falas() depende dele para escolher o convite
    n = post.get("itens_entregues", 3)
    if isinstance(n, bool) or n not in FALAS_CONVITE:
        return ['"itens_entregues" precisa ser 1, 2 ou 3: quantos itens a curadoria do dia entregou']
    if not isinstance(r, dict):
        return ['falta o campo "roteiro" (objeto com gancho, fato, achado, ressalva e importa)']
    for chave in ("gancho", "fato", "achado", "ressalva", "importa"):
        if not isinstance(r.get(chave), dict):
            erros.append(f'roteiro: falta "{chave}"')
    if erros:
        return erros
    linhas = r["gancho"].get("linhas")
    if not isinstance(linhas, list) or not 2 <= len(linhas) <= 4 or not all(isinstance(x, str) and x.strip() for x in linhas):
        erros.append('gancho: "linhas" precisa de 2 a 4 linhas de texto')
        linhas = []
    textos = {"gancho": " ".join(linhas), **{k: r[k].get("texto", "") for k in ("fato", "achado", "ressalva", "importa")}}
    for chave, txt in textos.items():
        n = len(sem_marca(txt).split())
        if n == 0:
            erros.append(f"{chave}: texto vazio")
        elif n > LIMITES[chave]:
            erros.append(f"{chave}: {n} palavras (maximo {LIMITES[chave]})")
        if str(txt).count("*") not in (0, 2):
            erros.append(f"{chave}: no maximo um trecho entre asteriscos")
    rot = sem_marca(r["fato"].get("rotulo", ""))
    if not 1 <= len(rot.split()) <= 3:
        erros.append('fato: "rotulo" precisa de 1 a 3 palavras (por exemplo "A decisão", "A acusação", "A regra")')
    if len(str(r["achado"].get("nota", ""))) > 45:
        erros.append('achado: "nota" com mais de 45 caracteres')
    if len(str(r["importa"].get("nota", ""))) > 120:
        erros.append('importa: "nota" com mais de 120 caracteres')
    itens = r["fato"].get("itens") or []
    if not isinstance(itens, list) or len(itens) > 3:
        erros.append('fato: "itens" aceita ate 3 itens')
        itens = []
    if itens and r["fato"].get("efeito") not in ("risca", "acende"):
        erros.append('fato: com "itens", "efeito" precisa ser "risca" ou "acende"')
    ditas = {norm(w) for w in sem_marca(r["fato"].get("texto", "")).split()}
    for it in itens:
        if not isinstance(it, dict) or not str(it.get("t", "")).strip() or len(str(it.get("t", ""))) > 20:
            erros.append('fato: cada item precisa de "t" com ate 20 caracteres')
        elif it.get("em") and norm(it["em"]) not in ditas:
            erros.append(f'fato: o item "{it["t"]}" aponta para "{it["em"]}", que nao esta no texto do fato')
    if not erros:
        falas = montar_falas(post)
        for i, fala in enumerate(falas, 1):
            for padrao, motivo in R.PROIBIDO_NA_FALA:
                if re.search(padrao, fala):
                    erros.append(f"tempo {i}: {motivo}")
        total = sum(len(f.split()) for f in falas)
        if not PALAVRAS_TOTAL[0] <= total <= PALAVRAS_TOTAL[1]:
            erros.append(f"roteiro com {total} palavras faladas (faixa {PALAVRAS_TOTAL[0]} a {PALAVRAS_TOTAL[1]}, convite incluido)")
    return erros


def montar_falas(post: dict) -> list[str]:
    """A fala de cada tempo e o proprio texto das telas, na ordem em que aparece."""
    r = post["roteiro"]
    t = lambda k: sem_marca(r[k]["texto"])  # noqa: E731
    return [sem_marca(" ".join(r["gancho"]["linhas"])),
            f'{sem_marca(r["fato"]["rotulo"])}: {t("fato")} {t("achado")}',
            f'Ressalva: {t("ressalva")} {ROTULO_IMPORTA}, {t("importa")}',
            f"{sem_marca(fala_convite(post))} {sem_marca(PASSO_CONVITE)}. {sem_marca(PASSO_LEGENDA)}."]


class Montagem:
    """Monta o HTML e registra, na ordem da fala, cada palavra que acende."""

    def __init__(self, post: dict):
        self.post, self.r = post, post["roteiro"]
        self.tok, self.telas, self.html = [], [], []
        capa = next((s for s in post["slides"] if s.get("tipo") == "capa"), {})
        decisao = next((s for s in post["slides"] if s.get("tipo") == "decisao"), {})
        cta = next((s for s in post["slides"] if s.get("tipo") == "cta"), {})
        e = lambda s: html.escape(str(s), quote=False)  # noqa: E731
        forte = lambda s: re.sub(r"\*(.+?)\*", r"<b>\1</b>", e(s))  # noqa: E731
        fig, perfil = f"{RAIZ.as_uri()}/assets/figura.png", f"{RAIZ.as_uri()}/assets/perfil.jpg"
        r = self.r

        linhas = "".join(f'<div class="ln">{self.w(ln, 0)}</div>' for ln in r["gancho"]["linhas"])
        self.tela(0, "gancho",
                  f'<div class="selo">{e(capa.get("selo", ""))}</div><h1>{linhas}</h1>'
                  f'<div class="caso ex" data-d="0.9">{e(capa.get("rodape", ""))}</div><div class="respiro"></div>'
                  f'<div class="assin"><div class="por">{render.AUTOR_PREFIXO}</div><div class="nome">{render.AUTOR_NOME}</div>'
                  f'<div class="qual">{render.AUTOR_QUALIF}</div></div><img class="figura" src="{fig}" alt="">')

        itens = r["fato"].get("itens") or []
        lista = ""
        if itens:
            lista = (f'<div class="itens {r["fato"]["efeito"]}">' + "".join(
                f'<div class="lin" data-m="i{k}"><span class="et">{e(it["t"])}</span><i class="b b{k + 1}"></i><u></u></div>'
                for k, it in enumerate(itens)) + "</div>")
        ini = len(self.tok)
        corpo = f'<div class="rotulo"><span>{self.w(r["fato"]["rotulo"], 1)}</span></div><h2>{self.w(r["fato"]["texto"], 1)}</h2>{lista}'
        self.tela(1, "fato", corpo, ini)
        ini = len(self.tok)
        nota = f'<div class="nota ex" data-d="0.6">{e(r["achado"]["nota"])}</div>' if r["achado"].get("nota") else ""
        self.tela(1, "achado", f'<div class="rotulo"><span>{ROTULO_ACHADO}</span></div><h1>{self.w(r["achado"]["texto"], 1)}</h1>{nota}', ini)

        ini = len(self.tok)
        fonte = ""
        if decisao.get("fonte"):
            prefixo = "Fonte primária conferida" if decisao.get("fonte_primaria") else "Fonte"
            fonte = f'<div class="fonte ex" data-d="1.2">{prefixo}: {e(decisao["fonte"])}</div>'
        self.tela(2, "ressalva", f'{self.w("Ressalva", 2, cls="tag")}<h2>{self.w(r["ressalva"]["texto"], 2)}</h2>{fonte}', ini)
        ini = len(self.tok)
        nota = f'<p class="nota ex" data-d="1.0">{e(r["importa"]["nota"])}</p>' if r["importa"].get("nota") else ""
        self.tela(2, "importa", f'<div class="rotulo"><span>{self.w(ROTULO_IMPORTA, 2)}</span></div><h1>{self.w(r["importa"]["texto"], 2)}</h1>{nota}', ini)

        ini = len(self.tok)
        funil = f'<div class="funil ex" data-d="0.5">{forte(cta["funil"])}</div>' if cta.get("funil") else ""
        self.tela(3, "cta",
                  f'<h2>{self.w(fala_convite(post), 3)}</h2>'
                  f'<div class="passo" data-m="passo"><span class="n">01</span><span>{self.w(PASSO_CONVITE, 3)}</span></div>'
                  f'<div class="passo p2" data-m="passo2"><span class="n">02</span><span>{self.w(PASSO_LEGENDA, 3)}</span></div>{funil}'
                  f'<div class="autor ex" data-d="0.0"><img src="{perfil}" alt=""><div><div class="h">{render.HANDLE}</div>'
                  f'<div class="r">{e(cta.get("rodape", ""))}</div></div></div>', ini)

    def w(self, txt: str, tempo: int, cls: str = "") -> str:
        partes = []
        for palavra, hl in marcadas(txt):
            k = len(self.tok)
            self.tok.append({"k": k, "tempo": tempo, "tela": len(self.telas), "n": norm(palavra)})
            c = "w" + (" hl" if hl else "") + (f" {cls}" if cls else "")
            partes.append(f'<span class="{c}" id="w{k}">{html.escape(palavra, quote=False)}</span>')
        return " ".join(partes)

    def tela(self, tempo: int, tipo: str, corpo: str, primeiro: int = 0) -> None:
        n = len(self.telas)
        self.telas.append({"id": f"t{n}", "tempo": tempo, "tipo": tipo, "primeiro": primeiro})
        self.html.append(f'<section class="tela {tipo}" id="t{n}"><div class="zoom">{corpo}</div></section>')


CSS = r"""
@font-face{font-family:"Inter Tight";font-weight:700;src:url("__F__/inter-tight-latin-700-normal.woff2")}
@font-face{font-family:"Inter Tight";font-weight:800;src:url("__F__/inter-tight-latin-800-normal.woff2")}
@font-face{font-family:"Inter";font-weight:400;src:url("__F__/inter-latin-400-normal.woff2")}
@font-face{font-family:"Inter";font-weight:500;src:url("__F__/inter-latin-500-normal.woff2")}
@font-face{font-family:"JetBrains Mono";font-weight:500;src:url("__F__/jetbrains-mono-latin-500-normal.woff2")}
:root{--bg:#0A0A0B;--card:#131315;--linha:#26262A;--txt:#F4F4F2;--txt2:#B9B9B4;--txt3:#7C7C78;--lar:#FF6A1A}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--bg);font-family:"Inter",sans-serif;-webkit-font-smoothing:antialiased}
/* area util igual a do reel.py: livre da interface do Reels (topo; perfil, legenda e audio embaixo) */
.tela{position:absolute;inset:0;padding:300px 88px 470px;background:var(--bg);color:var(--txt);opacity:0;overflow:hidden}
.tela::before{content:"";position:absolute;top:0;right:0;width:620px;height:620px;
  background:repeating-linear-gradient(135deg,transparent 0 26px,rgba(255,255,255,.055) 26px 28px);
  -webkit-mask-image:radial-gradient(circle at 100% 0,#000 0,transparent 72%)}
.zoom{position:relative;height:100%;display:flex;flex-direction:column;justify-content:center;transform-origin:18% 42%}
.w{display:inline-block}
.hl{color:var(--lar)}
.ex{opacity:0}
.barra{position:absolute;z-index:9;left:88px;right:88px;top:252px;display:flex;gap:10px}
.seg{flex:1;height:6px;border-radius:3px;background:rgba(255,255,255,.22);overflow:hidden}
.seg i{display:block;height:100%;width:0;background:#fff;border-radius:3px}
.rotulo{font-family:"JetBrains Mono",monospace;font-weight:500;font-size:28px;letter-spacing:.1em;text-transform:uppercase;
  color:var(--lar);margin-bottom:36px;display:flex;align-items:center;gap:18px}
.rotulo::before{content:"";width:44px;height:3px;background:var(--lar)}
h1,h2{font-family:"Inter Tight",sans-serif;font-weight:800;text-wrap:balance}
h2{font-size:96px;line-height:1.04;letter-spacing:-.034em}
.nota{font-family:"JetBrains Mono",monospace;font-size:27px;line-height:1.45;letter-spacing:.02em;margin-top:48px;color:var(--txt2)}
/* gancho: so a manchete, grande; rosto e nome como sinal de quem diz */
.gancho .zoom{justify-content:flex-start}
.selo{align-self:flex-start;font-family:"JetBrains Mono",monospace;font-weight:500;font-size:28px;letter-spacing:.08em;
  text-transform:uppercase;border:1.5px solid var(--linha);border-radius:999px;padding:14px 26px;margin-bottom:46px}
.gancho h1{font-size:150px;line-height:.98;letter-spacing:-.04em;position:relative;z-index:2}
.gancho .ln{white-space:nowrap;width:max-content}
.caso{font-family:"JetBrains Mono",monospace;font-size:26px;color:var(--txt2);margin-top:40px;letter-spacing:.02em;position:relative;z-index:2}
.respiro{flex:1}
.assin{position:relative;z-index:2}
.assin .por{font-family:"JetBrains Mono",monospace;font-weight:500;font-size:24px;letter-spacing:.08em;text-transform:uppercase;color:var(--lar);margin-bottom:8px}
.assin .nome{font-family:"Inter Tight",sans-serif;font-weight:700;font-size:48px;letter-spacing:-.01em}
.assin .qual{font-size:29px;color:var(--txt2);margin-top:4px}
.figura{position:absolute;right:-148px;bottom:0;height:470px;z-index:1}
/* fato: lista opcional de ate 3 itens, riscados ou acesos na palavra dita */
.itens{margin-top:56px;background:var(--card);border:1.5px solid var(--linha);border-radius:28px;padding:34px 40px;
  display:flex;flex-direction:column;gap:18px}
.lin{position:relative;display:flex;align-items:center;gap:24px;height:56px}
.et{font-family:"JetBrains Mono",monospace;font-size:26px;letter-spacing:.08em;text-transform:uppercase;color:var(--txt);width:380px;flex:none}
.lin .b{display:block;height:22px;border-radius:11px;background:var(--txt);flex:none}
.b1{width:340px}.b2{width:220px}.b3{width:290px}
.lin u{display:none}
.risca .et{opacity:calc(1 - .5*var(--a,0))}
.risca .b{opacity:calc(1 - .8*var(--a,0))}
.risca u{display:block;position:absolute;left:-10px;top:50%;margin-top:-3px;height:6px;width:calc(var(--a,0)*(100% + 20px));
  background:var(--lar);border-radius:3px}
.acende .et{opacity:calc(.4 + .6*var(--a,0))}
.acende .b{opacity:calc(.25 + .75*var(--a,0));background:color-mix(in srgb,var(--lar) calc(var(--a,0)*100%),var(--txt))}
/* achado: fundo invertido, como o slide 2 do carrossel */
.achado{background:var(--lar);color:var(--bg)}
.achado::before{background:repeating-linear-gradient(135deg,transparent 0 26px,rgba(0,0,0,.07) 26px 28px)}
.achado .rotulo{color:var(--bg)} .achado .rotulo::before{background:var(--bg)}
.achado h1{font-size:126px;line-height:.99;letter-spacing:-.038em}
.achado .hl{color:inherit;text-decoration:underline;text-decoration-thickness:7px;text-underline-offset:12px}
.achado .nota{color:rgba(10,10,11,.82)}
/* ressalva: a marca da curadoria, dentro do tempo que o publico assiste */
.tag{align-self:flex-start;font-family:"JetBrains Mono",monospace;font-size:32px;letter-spacing:.12em;text-transform:uppercase;
  color:var(--bg);background:var(--lar);border-radius:10px;padding:12px 22px;margin-bottom:40px}
.ressalva h2{font-size:106px;line-height:1.01;letter-spacing:-.036em}
.fonte{margin-top:52px;font-family:"JetBrains Mono",monospace;font-size:28px;line-height:1.5;color:var(--txt2)}
.importa h1{font-size:126px;line-height:.99;letter-spacing:-.038em}
.importa .nota{font-family:"Inter",sans-serif;font-size:38px;line-height:1.42;letter-spacing:0}
/* convite */
.cta h2{font-size:98px}
.passo{margin-top:52px;display:flex;align-items:center;gap:26px;background:var(--card);border:2px solid var(--lar);border-radius:24px;
  padding:30px 36px;font-family:"Inter Tight",sans-serif;font-weight:700;font-size:50px;transform:scale(calc(1 + .035*var(--p,0)))}
.passo .n{font-family:"JetBrains Mono",monospace;font-size:26px;color:var(--lar)}
/* segundo passo (aviso da legenda): borda neutra, como no slide 6 do carrossel, que acende quando o passo e dito */
.passo.p2{margin-top:18px;border-color:color-mix(in srgb,var(--lar) calc(var(--a,0)*100%),var(--linha))}
.funil{margin-top:44px;font-family:"Inter Tight",sans-serif;font-weight:700;font-size:44px;letter-spacing:-.02em}
.funil b{color:var(--lar);font-weight:700}
.autor{display:flex;align-items:center;gap:28px;margin-top:52px}
.autor img{width:124px;height:124px;border-radius:50%;object-fit:cover;border:4px solid var(--txt)}
.autor .h{font-family:"Inter Tight",sans-serif;font-weight:700;font-size:38px;color:var(--lar)}
.autor .r{font-size:27px;color:var(--txt3);margin-top:6px}
"""

JS = r"""
const D = __DADOS__;
const cl = x => Math.max(0, Math.min(1, x));
const ease = x => 1 - Math.pow(1 - cl(x), 3);
const W = D.palavras.map(p => { const el = document.getElementById('w' + p.k);
  return {...p, el, dim: el.closest('.achado') ? 0.42 : 0.32}; });
const T = D.telas.map(s => { const el = document.getElementById(s.id);
  return {...s, el, zoom: el.querySelector('.zoom'), ex: [...el.querySelectorAll('.ex')], mk: [...el.querySelectorAll('[data-m]')]}; });
const SEG = [...document.querySelectorAll('.seg i')];
window.setTime = t => {
  T.forEach((s, i) => {
    // corte seco no fundo; so o conteudo desliza e aparece, para nao sobrepor dois textos
    const dentro = t >= s.t0 && t < s.t1;
    const p = i === 0 ? 1 : ease((t - s.t0) / 0.26);
    s.el.style.opacity = dentro ? 1 : 0;
    s.el.style.zIndex = dentro ? 3 : 1;
    s.zoom.style.opacity = p;
    const k = cl((t - s.t0) / (s.t1 - s.t0));
    const pop = i === 0 ? 0.045 * (1 - ease(t / 0.45)) : 0;
    s.zoom.style.transform = `translateY(${dentro ? (1 - p) * 56 : 0}px) scale(${1 + 0.04 * k + pop})`;
    s.ex.forEach(e => { const a = ease((t - s.t0 - parseFloat(e.dataset.d)) / 0.35);
      e.style.opacity = a; e.style.transform = `translateY(${(1 - a) * 14}px)`; });
    s.mk.forEach(e => { const tm = s.marcos[e.dataset.m]; if (tm === undefined) return;
      e.style.setProperty('--a', ease((t - tm) / 0.35));
      const x = (t - tm) / 0.55; e.style.setProperty('--p', x > 0 && x < 1 ? Math.sin(Math.PI * x) : 0); });
  });
  W.forEach(w => { const a = ease((t - (w.t - D.adianto)) / 0.16);
    w.el.style.opacity = w.dim + (1 - w.dim) * a; w.el.style.transform = `translateY(${(1 - a) * 7}px)`; });
  D.tempos.forEach((b, i) => { SEG[i].style.width = (cl((t - b.t0) / (b.t1 - b.t0)) * 100) + '%'; });
};
// letra do gancho: 150 px quando cabe; se a linha mais larga passa de 96% da largura, encolhe ate 108 px
window.ajustar = () => { const g = T[0], h1 = g.el.querySelector('h1'); g.zoom.style.transform = 'none';
  const cabe = g.zoom.clientWidth * 0.96, larg = Math.max(...[...h1.querySelectorAll('.ln')].map(l => l.getBoundingClientRect().width));
  const px = larg > cabe ? Math.max(108, Math.floor(150 * cabe / larg)) : 150;
  h1.style.fontSize = px + 'px'; return px; };
// medicao de layout: tudo visivel e sem transformacao (o que estoura aqui estoura no video)
window.medir = () => T.map(s => {
  s.el.style.opacity = 1; s.zoom.style.opacity = 1; s.zoom.style.transform = 'none';
  s.ex.forEach(e => { e.style.opacity = 1; e.style.transform = 'none'; });
  const z = s.zoom, filhos = [...z.children].filter(c => getComputedStyle(c).position !== 'absolute');
  const topo = Math.min(...filhos.map(c => c.getBoundingClientRect().top));
  const base = Math.max(...filhos.map(c => c.getBoundingClientRect().bottom));
  // texto comum quebra sozinho: so estoura com palavra maior que a linha. As linhas do gancho nao quebram
  // e ainda crescem com o zoom, por isso param em 96% da largura
  const dir = sel => Math.max(0, ...[...z.querySelectorAll(sel)].map(c => c.getBoundingClientRect().right)) - z.getBoundingClientRect().left;
  const sobra = Math.max(dir('.w') - z.clientWidth, dir('.ln') - z.clientWidth * 0.96);
  return {id: s.id, tipo: s.tipo, sobra_altura: Math.round(base - topo - z.clientHeight), sobra_largura: Math.round(sobra)};
});
window.setTime(0);
"""


def tempos_por_palavra(m: Montagem, falas: list[str], audios: list[np.ndarray], taxa: int) -> list[dict]:
    """Mede com Whisper quando cada palavra e dita, alinha com o texto exibido e
    devolve a conferencia da fala (o que se ouve contra o que se escreveu)."""
    from faster_whisper import WhisperModel
    try:
        from num2words import num2words
    except ImportError:
        num2words = None

    def normalizar(s: str) -> list[str]:  # a mesma normalizacao da conferencia do reel.py
        s = s.replace("*", "")
        for padrao, troca in R.TROCAS:
            s = re.sub(padrao, troca, s)
        s = s.lower()
        if num2words:
            s = re.sub(r"\d+", lambda x: num2words(int(x.group(0)), lang="pt_BR"), s)
        return re.sub(r"[^\w\s]", " ", s).split()

    def distancia(ref: list[str], hip: list[str]) -> float:
        d = list(range(len(hip) + 1))
        for i, r in enumerate(ref, 1):
            ant, d[0] = d[0], i
            for j, h in enumerate(hip, 1):
                ant, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, ant + (r != h))
        return d[len(hip)] / max(len(ref), 1)

    modelo = WhisperModel("small", device="cpu", compute_type="int8")
    conferencia = []
    for i, audio in enumerate(audios):
        x = np.interp(np.arange(0, len(audio), taxa / 16000), np.arange(len(audio)), audio).astype(np.float32)
        segs, _ = modelo.transcribe(x, language="pt", beam_size=5, word_timestamps=True)
        segs = list(segs)
        ouvidas = [(norm(p.word), float(p.start)) for s in segs for p in (s.words or []) if norm(p.word)]
        toks = [t for t in m.tok if t["tempo"] == i]
        casa = difflib.SequenceMatcher(None, [t["n"] for t in toks], [o[0] for o in ouvidas], autojunk=False)
        for bloco in casa.get_matching_blocks():
            for d in range(bloco.size):
                toks[bloco.a + d]["rel"] = ouvidas[bloco.b + d][1]
        # palavra nao reconhecida: tempo interpolado entre as vizinhas reconhecidas
        dur = len(audio) / taxa
        conhecidos = [(-1, 0.0)] + [(j, t["rel"]) for j, t in enumerate(toks) if "rel" in t] + [(len(toks), dur)]
        for j, t in enumerate(toks):
            if "rel" not in t:
                ja, ta = max(c for c in conhecidos if c[0] < j)
                jb, tb = min(c for c in conhecidos if c[0] > j)
                t["rel"] = ta + (tb - ta) * (j - ja) / (jb - ja)
        ouvido = " ".join(s.text for s in segs).strip()
        conferencia.append({"tempo": i + 1, "ouvido": ouvido,
                            "distancia": round(distancia(normalizar(falas[i]), normalizar(ouvido)), 3)})
    return conferencia


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("pasta")
    ap.add_argument("--conferir", action="store_true",
                    help="aceito por compatibilidade com o reel.py: a conferencia da fala roda sempre, porque o Whisper ja mede o tempo de cada palavra")
    args = ap.parse_args()
    pasta = Path(args.pasta).resolve()
    post = json.loads((pasta / "post.json").read_text(encoding="utf-8"))

    erros = validar(post)
    legenda = R.legenda_reel(post["legenda"])
    if len(legenda) > render.LIMITE_LEGENDA:
        erros.append(f"legenda do reel com {len(legenda)} caracteres, limite {render.LIMITE_LEGENDA}")
    if erros:
        for e in erros:
            print(f"ERRO: {e}")
        return 2

    falas = montar_falas(post)
    m = Montagem(post)
    for i, fala in enumerate(falas):  # garantia de que o que se le e o que se ouve
        if [norm(w) for w in fala.split() if norm(w)] != [t["n"] for t in m.tok if t["tempo"] == i]:
            return R.falhar(f"tempo {i + 1}: o texto das telas difere da fala derivada", 2)

    try:
        audios, taxa = R.sintetizar(falas)
        conferencia = tempos_por_palavra(m, falas, audios, taxa)
    except Exception as e:  # ambiente: rede, modelo de voz, Whisper
        return R.falhar(f"ambiente: {type(e).__name__}: {e}", 3)

    # linha do tempo: cada tempo = entrada + fala + saida
    pedacos, tempos, t = [], [], 0.0
    for i, audio in enumerate(audios):
        entrada = ENTRADA_1 if i == 0 else ENTRADA
        saida = CAUDA if i == len(audios) - 1 else SAIDA_TEMPO
        ne, ns = int(round(entrada * taxa)), int(round(saida * taxa))
        pedacos += [np.zeros(ne, np.float32), audio, np.zeros(ns, np.float32)]
        dur = (ne + len(audio) + ns) / taxa
        tempos.append({"tempo": i + 1, "t0": round(t, 3), "fala_inicio": round(t + entrada, 3),
                       "fala_fim": round(t + entrada + len(audio) / taxa, 3), "t1": round(t + dur, 3),
                       "palavras": len(falas[i].split())})
        for tok in m.tok:
            if tok["tempo"] == i:
                tok["t"] = round(t + entrada + tok["rel"], 3)
        t += dur
    total = t
    if not DURACAO[0] <= total <= DURACAO[1]:
        return R.falhar(f"reel com {total:.1f}s (faixa {DURACAO[0]:.0f} a {DURACAO[1]:.0f}s); ajuste o roteiro", 2)

    telas = []
    for n, tela in enumerate(m.telas):
        b = tempos[tela["tempo"]]
        primeira_do_tempo = n == 0 or m.telas[n - 1]["tempo"] != tela["tempo"]
        t0 = b["t0"] if primeira_do_tempo else max(b["t0"], m.tok[tela["primeiro"]]["t"] - ADIANTO - ANTECIPA_TELA)
        telas.append({"id": tela["id"], "tipo": tela["tipo"], "t0": round(t0, 3), "marcos": {}})
    for n, tela in enumerate(telas):
        tela["t1"] = telas[n + 1]["t0"] if n + 1 < len(telas) else round(total + 1, 3)
        dita = {tok["n"]: tok["t"] - ADIANTO for tok in m.tok if tok["tela"] == n}
        if tela["tipo"] == "fato":
            anterior = tela["t0"] + 0.3
            for k, it in enumerate(post["roteiro"]["fato"].get("itens") or []):
                anterior = dita[norm(it["em"])] if it.get("em") else anterior + 0.3
                tela["marcos"][f"i{k}"] = round(anterior, 3)
        if tela["tipo"] == "cta":
            tela["marcos"] = {"passo": round(dita[norm(sem_marca(PASSO_CONVITE).split()[0])], 3),
                              "passo2": round(dita[norm(sem_marca(PASSO_LEGENDA).split()[0])], 3)}
    # quadro de capa para a publicacao (thumb_offset): o gancho ja inteiro aceso
    fim_gancho = max(tok["t"] for tok in m.tok if tok["tempo"] == 0)
    capa_ms = int(round(min(fim_gancho + 0.35, telas[1]["t0"] - 0.08) * 1000))

    dados = {"adianto": ADIANTO, "tempos": tempos, "telas": telas,
             "palavras": [{"k": tok["k"], "t": tok["t"]} for tok in m.tok]}
    barra = '<div class="barra">' + '<div class="seg"><i></i></div>' * len(tempos) + "</div>"
    pagina = (f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><style>'
              f'{CSS.replace("__F__", (RAIZ / "fonts").as_uri())}</style><body>{barra}{"".join(m.html)}'
              f'<script>{JS.replace("__DADOS__", json.dumps(dados, ensure_ascii=False))}</script></body></html>')

    saida = pasta / "reel.mp4"
    folha = Path(tempfile.gettempdir()) / f"reel-quadros-{pasta.name}.jpg"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        arq_html = tmp / "reel.html"
        arq_html.write_text(pagina, encoding="utf-8")
        wav = tmp / "narracao.wav"
        pcm = np.clip(np.concatenate(pedacos) * 32767, -32768, 32767).astype(np.int16)
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(taxa)
            w.writeframes(pcm.tobytes())

        estouros, ff = [], None
        try:
            from playwright.sync_api import sync_playwright
            chrome = shutil.which("google-chrome") or shutil.which("chromium")
            with sync_playwright() as p:
                nav = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
                pag = nav.new_page(viewport={"width": L, "height": A}, device_scale_factor=1)
                pag.goto(arq_html.as_uri())
                pag.evaluate("document.fonts.ready")
                gancho_px = pag.evaluate("window.ajustar()")
                for med in pag.evaluate("window.medir()"):
                    if med["sobra_altura"] > 0:
                        estouros.append(f'tela "{med["tipo"]}" estourou a altura util em {med["sobra_altura"]}px; encurte o texto')
                    if med["sobra_largura"] > 0:
                        estouros.append(f'tela "{med["tipo"]}": linha {med["sobra_largura"]}px mais larga que a area util; '
                                        f'encurte a linha ou a palavra')
                invade = render.invasao_da_figura(pag.evaluate(render.JS_CAPA, "t0"))
                if invade:
                    estouros.append(f"gancho: o texto entra {invade}px na figura; encurte as linhas ou use uma linha a menos")
                if not estouros:
                    # mesmos parametros de codificacao do reel.py, sem "-tune stillimage" (aqui ha movimento)
                    ff = subprocess.Popen(
                        [R.ffmpeg_bin(), "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg",
                         "-i", "-", "-i", str(wav), "-filter_complex",
                         "[0:v]scale=in_range=full:out_range=tv,format=yuv420p,setsar=1[v];"
                         "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[a]",
                         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                         "-profile:v", "high", "-level", "4.1", "-pix_fmt", "yuv420p", "-r", str(FPS), "-g", str(2 * FPS),
                         "-maxrate", "8M", "-bufsize", "16M", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
                         "-t", f"{total:.3f}", "-movflags", "+faststart", "-use_editlist", "0", str(saida)],
                        stdin=subprocess.PIPE)
                    # quadros da folha de conferencia: a capa e o fim de cada tela (todas as palavras acesas)
                    marcas = sorted({int(capa_ms / 1000 * FPS)} |
                                    {int((min(tl["t1"], total) - 0.07) * FPS) for tl in telas[1:]})
                    for f in range(int(round(total * FPS))):
                        pag.evaluate("t => window.setTime(t)", f / FPS)
                        quadro = pag.screenshot(type="jpeg", quality=95)
                        ff.stdin.write(quadro)
                        if f in marcas:
                            (tmp / f"q{marcas.index(f):02d}.jpg").write_bytes(quadro)
                    ff.stdin.close()
                    if ff.wait() != 0:
                        raise RuntimeError("ffmpeg terminou com erro")
                nav.close()
        except Exception as e:  # ambiente: navegador, ffmpeg
            if ff and ff.poll() is None:
                ff.kill()
            return R.falhar(f"ambiente: {type(e).__name__}: {e}", 3)
        if estouros:
            for e in estouros:
                print(f"ERRO: {e}")
            return 2

        problemas = R.conferir_mp4(saida, total)
        if problemas:
            for pr in problemas:
                print(f"ERRO: {pr}")
            return 3
        # folha de quadros fora do repositorio, para o agente conferir o layout com uma unica leitura de imagem
        quadros = sorted(tmp.glob("q*.jpg"))
        entradas = sum((["-i", str(q)] for q in quadros), [])
        escala = ";".join(f"[{i}:v]scale=300:-1[e{i}]" for i in range(len(quadros)))
        subprocess.run([R.ffmpeg_bin(), "-y", "-v", "error", *entradas, "-filter_complex",
                        escala + ";" + "".join(f"[e{i}]" for i in range(len(quadros))) + f"hstack=inputs={len(quadros)}",
                        "-frames:v", "1", "-q:v", "3", str(folha)], check=False)

    (pasta / "legenda-reel.txt").write_text(legenda, encoding="utf-8")
    (pasta / "reel.json").write_text(json.dumps({
        "template": render.TEMPLATE, "formato": f"reel curto {L}x{A} {FPS}fps",
        "voz": f"{R.VOZ['nome']}@{R.VOZ['revisao'][:12]} ({R.VOZ['repositorio']})", "motor": R.VOZ["motor"],
        "velocidade": R.VOZ["velocidade"], "voz_sha256": R.VOZ["sha256"],
        "duracao_s": round(total, 2), "palavras": sum(len(f.split()) for f in falas), "capa_ms": capa_ms,
        "gancho_px": gancho_px,
        "tempos": tempos, "telas": [{k: tl[k] for k in ("id", "tipo", "t0", "t1")} | {"t1": round(min(tl["t1"], total), 3)}
                                    for tl in telas],
        "falas": falas, "bytes": saida.stat().st_size, "sha256": R.sha256(saida), "conferencia_fala": conferencia,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"OK: reel curto de {total:.1f}s ({saida.stat().st_size / 1e6:.1f} MB) em {saida}")
    print(f"capa_ms: {capa_ms}")
    if folha.exists():
        print(f"quadros: {folha}")
    for c in conferencia:
        marca = "  << reescreva este trecho" if c["distancia"] > R.LIMIAR_CONFERENCIA else ""
        print(f"conferencia tempo {c['tempo']}: distancia {c['distancia']:.2f}{marca} | ouvido: {c['ouvido']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
