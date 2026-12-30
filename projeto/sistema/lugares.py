"""Pecas que se repetem de um video para outro. from lugares import * depois de kit.
  cores(XC=..)                 materiais padrao de sala, cabeca e sinais
  sala_clara(par, sofa)        sala com sofa, quadro e vaso; devolve o grupo
  Cabeca(xc)                   cabeca de lado (rosto a esquerda): .malha(fma, mat, corte=0.) no mesmo encaixe
  suav3(pontos, n)             linha suave em 3D; use com nalinha()
  interrogacao() / nota(m)     simbolos prontos; escale e mova pelo objeto devolvido
  descalco(P)                  tira o tenis e poe dedos
  aneis(L, t, a, c, r)         ondas que crescem a partir de c
  titulo: ocupa de 13% a 21% da altura; rosto, balao e simbolo ficam abaixo disso"""
from kit import *


def cores():
    for n, h, r, b in (("piso_e", "#9A6A4F", .9, 0), ("rodape", "#FBEBD3", .7, 0), ("mold", "#FBF7EE", .6, .05), ("quad", "#FFC21A", .7, .1), ("folha", "#4FA36B", .8, 0), ("vaso", "#F2A93B", .7, 0), ("cerebro", "#E79C9A", .5, .04), ("pele_c", "#C98457", .7, 0), ("osso_c", "#C9BDA6", .6, .02),
                       ("interr", "#FF5C4A", .4, .9), ("nota", "#FFC21A", .35, 1.0), ("raio", "#FFD21F", .5, 1.7), ("fundo_d", "#3B3178", .95, .22), ("fundo_a", "#1D4E86", .95, .20), ("vaga", "#8E86D6", .6, .15), ("gente", "#FFC21A", .5, .45), ("verde_v", "#3CE298", .35, 1.0), ("azul_v", "#6FD3FF", .3, 1.6)): mat(n, h, r, brilho=b)
def sala_clara(par="#7CC6B8", sofa="#E8654A", sofa2="#C9523A"):
    for n, h in (("par_s", par), ("sofa_s", sofa), ("sofa_t", sofa2)): mat(n, h, .92)
    def f():
        caixa("parede", (-7, 7), (3.2, 3.4), (-1, 8), "par_s", 0); caixa("chao", (-7, 7), (-7, 3.4), (-.2, 0), "piso_e", 0); caixa("rod", (-7, 7), (3.12, 3.2), (0, .16), "rodape", .01); caixa("sf", (-1.7, 1.7), (2.0, 2.9), (.1, .55), "sofa_s", .12); caixa("sf", (-1.7, 1.7), (2.6, 3.0), (.3, 1.15), "sofa_t", .14)
        caixa("q", (-1.75, -.85), (3.1, 3.2), (1.75, 2.75), "mold", .03); caixa("q", (-1.67, -.93), (3.06, 3.1), (1.83, 2.67), "quad", .01); torneado("vz", [(.16, 0), (.22, .35)], "vaso", 12, (1.75, 2.6, 1.1)); [pedra("fl", (1.75 + .2 * cos(i * 1.3), 2.6, 1.65 + .16 * (i % 3)), .2, "folha", 1, (.55, .4, 1.3)) for i in range(6)]
    luz("rosto", "AREA", (.6, -5, 1.6), 65, "#FFEBD6", (0, 0, 1.4), size=3); return grupo("SALA", (0, 0, 0), f)


class Cabeca:
    S, Y0, Z0 = 11.5, -86., 1522.
    def __init__(s, xc): s.x = xc
    def malha(s, f, m, corte=None, base_=None):
        o = peca(f, m); S = s.S; A = Matrix(((0, S, 0, s.x - s.Y0 / 1000 * S), (-S, 0, 0, 0), (0, 0, S, -s.Z0 / 1000 * S), (0, 0, 0, 1))); b = bmesh.new(); b.from_mesh(o.data); b.transform(A); g = lambda: [*b.verts, *b.edges, *b.faces]
        if corte is not None: bmesh.ops.bisect_plane(b, geom=g(), plane_co=(0, corte, 0), plane_no=(0, -1, 0), clear_outer=True)
        if base_ if base_ is not None else corte is not None: bmesh.ops.bisect_plane(b, geom=g(), plane_co=(0, 0, (1385 - s.Z0) / 1000 * S), plane_no=(0, 0, -1), clear_outer=True)
        b.to_mesh(o.data); b.free(); return liso(o)


def suav3(L, n=60, k=11):
    q = np.array([tuple(p) for p in L], float); q = np.stack([np.interp(np.linspace(0, len(L) - 1, n), range(len(L)), q[:, i]) for i in range(3)], 1); g = np.ones(k) / k; return [V(p) for p in np.stack([np.convolve(np.pad(q[:, i], k // 2, "edge"), g, "valid") for i in range(3)], 1)]
def interrogacao(m="interr"):
    with Novos() as n: tubo("ip", [(.17 * cos(a), 0, .17 * sin(a) + .16) for a in np.linspace(radians(170), radians(-60), 24)] + [(0, 0, -.06), (0, 0, -.14)], .042, m); liso(pedra("ip", (0, 0, -.28), .055, m, 3))
    return agrupar("QI", n.lista)
def nota(m="nota", dupla=False):
    """Nota musical com cerca de .5 de altura."""
    with Novos() as n:
        for x in ((-.15, .15) if dupla else (0,)): liso(pedra("nt", (x, 0, -.18), .10, m, 3, (1.2, .6, .85), giro=0)); tubo("nt", [(x + .10, 0, -.17), (x + .10, 0, .24)], .025, m)
        if dupla: tubo("nt", [(-.05, 0, .24), (.25, 0, .24)], .045, m)
        else: tubo("nt", [(.10, 0, .24), (.20, 0, .14), (.22, 0, .02)], .03, m)
    return agrupar("NOTA", n.lista)
def descalco(P):
    for l in (-1, 1):
        for o in list(P.pernas[l]["m"].children_recursive):
            if tipo(o) == "sola": bpy.data.objects.remove(o)
            else: o.data = o.data.copy(); o.data.materials[0] = M["pele"]
        for k in range(5): liso(pedra("dp", (l * (-.072 + k * .036), -.262 + .012 * k, -.075), (.036, .028, .026, .024, .022)[k], "pele", 3, pai=P.pernas[l]["m"]))
def anel(m, g=.05): return tubo("anl", [(cos(a), 0, sin(a)) for a in np.linspace(0, 2 * pi, 60)], g, m)
def aneis(L, t, a, c, r=.6, r0=.14, d=.6, g=.05):
    for i, o in enumerate(L): x = (t - a - i * .18) / d; ver(o, 0 <= x < 1); o.location = c; o.scale = (r0 + r * sai(lim(x), 0, 1),) * 3; o.data.bevel_depth = g * (1 - lim(x)) + .003
