"""Pecas de academia. from treino import * depois de ambiente_base(); chame cores_treino().
  academia(par)          sala azul simples, com estante de halteres ao fundo
  halter(e, m)           halter deitado no eixo x; leva(h, P, lado) prende no punho a cada quadro
  Esteira(x)             .poe(t, incl, vel) inclinacao em graus (+ = descida, para quem corre para a direita)
  corre(P, fase, incl)   corrida de lado, com os pes acompanhando a inclinacao
  Cara(P)                .faz(nome, t): as expressoes da base + 'careta' (dentes cerrados e olhos apertados)
  gota(), raio_dor()     simbolos; Coluna(x, icone, m) medidor que enche; relogio(); rato()"""
from lugares import *


def cores_treino():
    cores()
    for n, h, r, b in (("ferro", "#2B3150", .45, .02), ("ferro2", "#FF5C4A", .5, .10), ("cromo", "#D9DEE8", .25, .05), ("chao_t", "#4C5CB0", .9, 0), ("rod_t", "#F4F1E6", .7, 0), ("estante", "#4660B8", .7, 0), ("lona", "#1E2340", .7, 0), ("faixa_e", "#6B78B8", .7, .05), ("corpo_e", "#EDEFF7", .5, .03), ("painel", "#3CE298", .4, .9),
                       ("acido", "#FFC21A", .35, .75), ("dor", "#FF4A3D", .4, .9), ("vidro", "#26305E", .5, .05), ("dente", "#FFFFFF", .5, .25), ("aperta", "#2A1712", .6, 0), ("musc", "#E2453F", .45, .25), ("tendao", "#F3E3CC", .5, .05), ("osso_t", "#F3E8D2", .6, .05), ("mostr", "#FFF8E8", .5, .30), ("rato", "#A9A4B8", .8, .03), ("rosa", "#F2A5A5", .7, .05), ("fone", "#F4EDE0", .4, .05), ("aliv", "#3CE298", .35, 1.0)): mat(n, h, r, brilho=b)
def academia(par="#7D97EC"):
    mat("par_t", par, .92)
    def f():
        caixa("pa", (-9, 9), (3.2, 3.4), (-1, 9), "par_t", 0); caixa("ch", (-9, 9), (-7, 3.4), (-.2, 0), "chao_t", 0); caixa("ro", (-9, 9), (3.12, 3.2), (0, .14), "rod_t", .01)
        for z in (.30, .72): caixa("es", (-2.6, 2.6), (2.5, 3.0), (z, z + .06), "estante", .02); [(caixa("hl", (x - .20, x - .08), (2.55, 2.85), (z + .07, z + .29), "ferro", .03), caixa("hl", (x + .08, x + .20), (2.55, 2.85), (z + .07, z + .29), "ferro", .03)) for x in np.arange(-2.3, 2.4, .56)]
    luz("rosto_t", "AREA", (.6, -5, 1.6), 65, "#FFEBD6", (0, 0, 1.4), size=3); return grupo("ACAD", (0, 0, 0), f)


def halter(e=1., faixa="ferro2"):
    with Novos() as n:
        cilindro("hb", (-.20, 0, 0), (.20, 0, 0), .034, "cromo", 14)
        for l in (-1, 1): torneado("hp", [(.001, .13), (.150, .13), (.175, .155), (.175, .265), (.150, .29), (.001, .29)], "ferro", 6, eixo=(l, 0, 0)); torneado("hp", [(.001, .285), (.085, .285), (.085, .305), (.001, .305)], faixa, 6, eixo=(l, 0, 0))
    h = agrupar("HALTER", n.lista); h.scale = (e,) * 3; return h
def punho(P, l, z=.075): bpy.context.view_layer.update(); return P.bracos[l]["m"].matrix_world @ V((0, -.01, z))
def leva(h, P, l, giro=0.): h.location = punho(P, l); h.rotation_euler = (0, giro, 0)


class Esteira:
    def __init__(s, x=0., z=.30):
        with Novos() as n:
            caixa("et", (-.88, .88), (-.36, .36), (-.17, -.03), "corpo_e", .04); caixa("et", (-.84, .84), (-.28, .28), (-.05, 0), "lona", .01)
            for y in (-.33, .33): capsula("et", (.80, y, -.05), (.92, y, 1.02), .035, .035, "corpo_e", 12); capsula("et", (.90, y, .92), (.50, y, .90), .028, .028, "lona", 12)
            caixa("et", (.86, .98), (-.34, .34), (.98, 1.24), "corpo_e", .04); caixa("et", (.84, .88), (-.24, .24), (1.05, 1.18), "painel", .01)
        s.e = agrupar("ESTEIRA", n.lista); s.f = [caixa("ef", (-.02, .02), (-.27, .27), (0, .006), "faixa_e", 0, s.e) for _ in range(6)]; s.f = [o if o else None for o in s.f]
        s.f = [o for o in s.e.children if o.name.startswith("ef")]; s.x, s.z = x, z
        with Novos() as n: caixa("eb", (x - .95, x + .95), (-.34, .34), (0, .10), "ferro", .03); cilindro("eb", (x - .55, 0, .06), (x - .55, 0, z - .1), .06, "ferro", 12); cilindro("eb", (x + .55, 0, .06), (x + .55, 0, z - .06), .06, "ferro", 12)
        s.b = n.lista; s.obj = [s.e, *s.b]
    def poe(s, t, incl=0., vel=1.6):
        s.e.location = (s.x, 0, s.z); s.e.rotation_euler = (0, radians(incl), 0)
        for i, o in enumerate(s.f): o.location.x = .80 - ((t * vel + i * .27) % 1.6)
def corre(P, fase, incl=0., passo=.30, x=0., z=.30, pula=.05):
    """corre para +x. fase em passadas."""
    k = math.tan(radians(incl)); P.raiz.rotation_euler = (0, radians(3 - incl * .35), radians(90)); P.raiz.location = (x, 0, z + pula * abs(sin(fase * 2 * pi)))
    for l in (-1, 1):
        f = fase * 2 * pi + (pi if l > 0 else 0); a = passo * cos(f); P._ik(P.pernas[l], (.135 * l, 0, .56), (.11 * l, -a, .16 + .20 * max(0, sin(f)) - a * k), (0, -1, 0)); P.braco(l, (.30 * l, -.20 + .26 * cos(f), .84 + .10 * cos(f)), polo=(l * .5, .8, -.3))


class Cara:
    def __init__(s, P):
        s.P = P; c = P.cab; e = vazio("boca_careta", pai=c)
        with Novos() as n:
            caixa("ca", (-.098, .098), (-.300, -.262), (.118, .222), "aperta", .022); caixa("ca", (-.084, .084), (-.312, -.29), (.132, .208), "dente", .014); caixa("ca", (-.084, .084), (-.316, -.30), (.166, .174), "aperta", 0)
            for x in (-.048, -.016, .016, .048): caixa("ca", (x - .0032, x + .0032), (-.316, -.30), (.132, .208), "aperta", 0)
        for o in n.lista: o.parent = e
        P.bocas["careta"] = e; s.ap = []
        for o in P.olhos: b = P.base[o]; l = 1 if b.x > 0 else -1; s.ap.append(tubo("ap", [(b.x + l * .052, b.y - .045, b.z + .050), (b.x - l * .040, b.y - .060, b.z), (b.x + l * .052, b.y - .045, b.z - .050)], .0185, "aperta", c))
    def faz(s, nome, t, **k):
        d = nome == "careta"
        if d: s.P.vida(t); s.P.boca("careta"); s.P.testa(-.35, -.9)
        else: s.P.expressao(nome, t)
        for o in s.P.olhos + s.P.brilhos: ver(o, not d)
        for o in s.ap: ver(o, d)


def gota(m="acido", e=1.):
    with Novos() as n: liso(torneado("gt", [(.001, -.24), (.085, -.215), (.150, -.13), (.162, -.05), (.135, .05), (.075, .17), (.025, .27), (.001, .31)], m, 28) or bpy.data.objects[-1])
    h = agrupar("GOTA", n.lista); h.scale = (e, e * .8, e); return h
def raio_dor(m="dor", e=1.):
    with Novos() as n: poligono("rd", [(.06, .32), (-.17, -.04), (-.02, -.04), (-.08, -.32), (.17, .07), (.03, .07), (.14, .32)], (-.045, .045), m)
    h = agrupar("RDOR", n.lista); h.scale = (e,) * 3; return h
class Coluna:
    """medidor: tubo escuro que enche com m; icone em cima. sem escala numerica."""
    def __init__(s, x, icone, m, z0=.62, h=1.35, y=-.5):
        with Novos() as n: caixa("cv", (x - .15, x + .15), (y + .02, y + .16), (z0, z0 + h), "vidro", .05)
        s.v = n.lista; s.c = caixa_solta("cc", .115, .07, m); s.c.location = (x, y - .02, z0 + .035); s.h, s.i, s.x, s.z = h - .07, icone, x, z0 + h + .30; s.obj = [*s.v, s.c, icone]; s.y = y; s.e0 = icone.scale.x
    def poe(s, k, bate=0.): s.c.scale.z = max(k, .02) * s.h; s.i.location = (s.x, s.y, s.z); s.i.scale = (s.e0 * (1 + .22 * bate),) * 3
def caixa_solta(nome, rx, ry, m):
    with Novos() as n: caixa(nome, (-rx, rx), (-ry, ry), (0, 1), m, 0)
    return n.lista[0]
def relogio():
    """mostrador com raio .42; r['g'] gira pelo ponteiro grande, r['p'] pelo pequeno (rotation_euler.y)."""
    with Novos() as n: cilindro("rl", (0, .0, 0), (0, .08, 0), .44, "ferro", 40); cilindro("rl", (0, -.03, 0), (0, .02, 0), .38, "mostr", 40); [caixa("rl", (.31 * sin(a) - .014, .31 * sin(a) + .014), (-.045, -.03), (.31 * cos(a) - .014, .31 * cos(a) + .014), "ferro", 0) for a in np.linspace(0, 2 * pi, 13)[:-1]]
    e = agrupar("RELOGIO", n.lista); g = vazio("rg", pai=e); p = vazio("rp", pai=e); capsula("rm", (0, -.06, 0), (0, -.06, .27), .018, .014, "ferro", 10, g); capsula("rm", (0, -.05, 0), (0, -.05, .17), .024, .020, "ferro2", 10, p); return dict(e=e, g=g, p=p)
def rato():
    with Novos() as n:
        liso(pedra("rt", (0, 0, .30), .42, "rato", 4, (1.35, .8, .82), giro=0)); liso(pedra("rt", (-.60, -.02, .34), .25, "rato", 4, (1.25, .85, .85), giro=0)); liso(pedra("rt", (-.90, -.04, .31), .05, "rosa", 3)); tubo("rt", [(.50 + .8 * u, 0, .22 + .16 * sin(u * 5)) for u in np.linspace(0, 1, 20)], .032, "rosa")
        for y, x in ((-.14, -.50), (.12, -.44)): liso(pedra("rt", (x, y, .60), .15, "rato", 4, (.9, .3, 1), giro=0)); liso(pedra("rt", (x - .01, y - .05, .60), .10, "rosa", 4, (.9, .3, 1), giro=0))
        liso(pedra("rt", (-.70, -.20, .42), .045, "preto", 3)); [liso(pedra("rt", (x, -.12, .0), .07, "rosa", 3, (1.5, 1, .6))) for x in (-.35, .30)]; [tubo("rt", [(-.84, -.14, .30), (-1.02, -.22, .30 + d)], .007, "fone") for d in (-.07, 0, .07)]
    return agrupar("RATO", n.lista)
