"""Atalho para produzir em lote: um dicionario curto vira todos os textos do video. from lote import *; ver 2026-12_cafe/logs/textos.py
  sb(funcao, compreensao, imagem, animacao, cores, titulos, som, afirmacoes, pronto)   demais campos tem padrao
  faz(__file__, titulo=, categoria=, formato=, tema=, pergunta=, motivo=, CE=, AF=, SB=, conceito=, ganchos=, notas=, pub=)"""
from pathlib import Path
from textos import *; from publica import publica
def sb(fu, co, im, an, cor, ti, so, af, pr, comp="Assunto na largura, abaixo do título", cam="Aproxima de leve", tec="Peças de sistema/"): return "|".join([fu, co, im, comp, cam, an, cor, ti, so, "Corte", tec, af, pr])
def faz(arq, titulo, categoria, formato, tema, pergunta, motivo, CE, AF, SB, conceito, ganchos, notas, pub, objetivo="comentario"):
    P = Path(arq).resolve().parents[1]; L = "# Cinco ganchos\n\nEstimativas editoriais (interrupção, clareza sem som, curiosidade, fidelidade, visual, final).\n\n| # | Tipo | Primeira frase | Título | Notas | Média |\n|---|---|---|---|---|---|\n"
    for i, (t, f, x, n) in enumerate(ganchos, 1): m = f"{sum(n) / 6:.1f}".replace(".", ","); L += f"| {i} | {t} | {f} | {x} | {', '.join(map(str, n))} | {'**' + m + '**' if i == 1 else m} |\n"
    cria(P, dict(titulo=titulo, categoria=categoria, formato=formato, metodo=2, trava=1, ritmo=1.08, pausa_max=.45, objetivo=objetivo, motivo_duracao=motivo, gancho=dict(tema=tema, pergunta=pergunta)), CE, AF, SB, {
        "storyboard/referencias.md": "# Referências visuais\n\n- Interior do corpo em esquemas próprios, fora de escala e com o tempo encurtado.\n", "roteiro/conceito.md": f"# Conceito: {titulo}\n\n{conceito}\n", "roteiro/ganchos.md": L + "\n**Escolhido:** 1.\n", "pesquisa/notas.md": "# Pesquisa\n\n" + "".join(f"- {n}: {u}\n" for n, u in notas)})
    if pub: publica(P, titulo[0].lower() + titulo[1:], *pub)          # pub=None: sem textos de publicacao (pedido do dono, 28/12/2026)
def capa(t, fs=132): return [[t, 0, "fim", A, 0, fs]]
