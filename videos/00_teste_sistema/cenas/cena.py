import sys; from pathlib import Path; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "projeto/sistema"))
import base; from base import *; from anatomia import peca, liso
ambiente_base(); montar_camera()
mat("fundo_fora", "#2FB7A8"); mat("fundo_dentro", "#1B1630", .9)
fora = [grupo("fora", (0, 0, 0), lambda: (caixa("parede", (-6, 6), (2.5, 2.7), (-3, 8), "fundo_fora", 0), caixa("chao", (-6, 6), (-6, 2.7), (-.2, 0), "moletom2", 0)))]
p = Pessoa((0, 0, 0), radians(-8)); fora.append(p.raiz)
dentro = grupo("dentro", (0, 0, 0), lambda: caixa("fundo_d", (14, 26), (2.5, 2.7), (-5, 9), "fundo_dentro", 0))
cor = peca("FMA7088", "tecido", 1.15, (20, 0, 1.2)); cor.parent = dentro


def troca(d):
    for o in fora: ver(o, not d)
    ver(dentro, d)
    if not d: p.mao(1, "aberta"); p.mao(-1, "solta")


def c1(t, w):
    troca(False); p.expressao("feliz", t)
    k = mola(t, w("@teste") - .2); p.braco(1, V((.36, -.16, .62)).lerp(V((.40 + .05 * sin(t * 9), -.25, 1.2)), k), mao=(.1, 0, 1) if k > .5 else None)
    trajeto(t, [(0, (0, 0, 1.25), 2.7, -10, 4), (w("fim"), (0, 0, 1.3), 2.45, -6, 4)])


def c2(t, w):
    troca(True); f = (t - w("@coração")) % .85
    cor.scale = (1 + .07 * math.exp(-f * 9) * sin(min(f * 14, pi)),) * 3; cor.rotation_euler.z = radians(-18 + 30 * suave(t, 0, w("fim")))
    trajeto(t, [(0, (20, 0, 1.2), 4.2, -6, 3), (w("@coração"), (20, 0, 1.2), 2.9, 0, 3), (w("fim"), (20, 0, 1.2), 2.7, 6, 3)])


Episodio(Path(__file__).parents[1], {"C1": c1, "C2": c2}).rodar()
