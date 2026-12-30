"""Objetos e esquemas do lote 22-26. from objetos import * depois de ambiente_base(); chame cores_obj().
  fundo_liso(grupo)      esconde estante, quadro, vaso e sofa: fundo limpo para a capa (chamar a cada quadro, depois de limpo)
  celular(), folha_lida(), despertador(), pausa_i(), segue_i(), queda_i(), oculos(m), sol_i()   objetos e simbolos soltos
  Fones(P)               fone grande preso na cabeca; .bate(k)      Ondas(m)  arcos de som dos dois lados: .poe(t, k, z)
  Relogio(x, z, e)       mostrador com 30 fatias de minuto: .poe(minutos, material)
  Olho(x)                olho enorme de frente: .poe(abre 1..0, seco 0..1, filme 0..1, olha=(x, z))
  Celulas(x)             fileira de celulas do ouvido com pelos: .poe(t, amp, cansa, some)
  senta(P, PF, k)        1 = sentada no pufe"""
from cotidiano import *


def cores_obj():
    cores_dia(); cores_corpo()
    for n, h, r, b in (("aparelho", "#1B2145", .35, .03), ("tela_a", "#BFE9FF", .3, 1.1), ("tela_l", "#4FA3E8", .5, .5), ("fone_c", "#FF5C4A", .4, .12), ("fone_b", "#FBF7EE", .4, .08), ("despe", "#FF5C4A", .35, .12), ("ond", "#FFC21A", .35, 1.2), ("esc_f", "#FFFFFF", .35, .18), ("iris_f", "#3C8F6A", .35, .15), ("pup_f", "#0D0F1C", .25, 0), ("palp", "#E8A98A", .6, .03), ("pele_f", "#D9987A", .8, .03), ("cilio", "#2A1712", .6, 0), ("seca", "#FF7A5C", .5, .35), ("veia_f", "#E2453F", .5, .4),
                       ("cel_n", "#1F6E78", .5, .05), ("pelo_c", "#FFE08A", .4, .5), ("membr", "#8C6FE0", .6, .10), ("buraco", "#17355F", .9, 0), ("som_a", "#6FD3FF", .3, 1.3), ("som_f", "#FF4A3D", .3, 1.4), ("cinza_p", "#C9CCE0", .9, .1), ("teia", "#FFFFFF", .5, .9), ("ara", "#2A2140", .6, .02), ("trein", "#3CE298", .4, .6), ("nucl", "#FFC21A", .35, .9), ("fibr", "#D9635B", .55, .10)): mat(n, h, r, brilho=b)
    mat("lagr", "#7FD4FF", .1, brilho=.25, alfa=.38); mat("lente_a", "#4F8CFF", .1, brilho=.35, alfa=.55); mat("lente_c", "#FFFFFF", .1, brilho=.10, alfa=.22)
    for i in range(5): mat(f"cel{i}", "#3FC1B0", .5, brilho=.12)
def fundo_liso(g):
    for o in g.children: tipo(o) in ("es", "hl", "q", "vz", "fl", "sf", "ja", "lu", "cm") and ver(o, False)
def fita(m, pts, y=(-.03, .03)): return um(poligono, "ft", pts, y, m)


def celular(e=1.):
    """aparelho de pe, 0,62 x 1,2, tela virada para a camera."""
    with Novos() as n:
        caixa("ce", (-.31, .31), (-.03, .05), (-.60, .60), "aparelho", .05); caixa("ce", (-.27, .27), (-.045, -.02), (-.54, .54), "tela_a", .02); caixa("ce", (-.20, .20), (-.055, -.04), (.14, .44), "tela_l", .02); [caixa("ce", (-.20, x), (-.055, -.04), (z - .025, z + .025), "tela_l", .01) for z, x in ((.04, .20), (-.06, .10), (-.16, .20), (-.26, .14), (-.36, .20))]
    g = agrupar("CEL", n.lista); g.scale = (e,) * 3; return g
def folha_lida(e=1.):
    """livro aberto de frente."""
    with Novos() as n:
        for l in (-1, 1): poligono("lv", [(0, -.36), (.50 * l, -.30), (.50 * l, .38), (0, .32)], (-.03, .03), "papel"); [poligono("lv", [(.07 * l, z), (x * l, z + .05), (x * l, z + .085), (.07 * l, z + .035)], (-.05, -.02), "risco") for z, x in ((.17, .43), (.06, .43), (-.05, .36), (-.16, .43))]
        caixa("lv", (-.02, .02), (-.02, .05), (-.40, .34), "fone_c", .01)
    g = agrupar("LIV", n.lista); g.scale = (e,) * 3; return g
def despertador(e=1.):
    """r['e'] controla tudo; r['s'] sao os sinos."""
    r = relogio(); r["e"].scale = (1,) * 3
    with Novos() as n:
        cilindro("dp_", (0, .01, 0), (0, .10, 0), .48, "despe", 48); [capsula("dp_", (l * .26, .05, -.38), (l * .36, .05, -.55), .05, .04, "aparelho", 12) for l in (-1, 1)]; capsula("dp_", (0, .05, .50), (0, .05, .62), .022, .022, "aparelho", 10); liso(pedra("dp_", (0, .05, .63), .055, "aparelho", 3))
    for o in n.lista: o.parent = r["e"]
    with Novos() as n: SI = [liso(pedra("si", (0, 0, 0), .17, "ond", 4, (1, .8, .72), giro=0)) for l in (-1, 1)]
    for l, o in zip((-1, 1), SI): o.parent = r["e"]; o.location = (l * .28, .05, .46); o.rotation_euler.y = l * .55
    r["e"].scale = (e,) * 3; return r
def pausa_i(e=1., m="perda"):
    with Novos() as n: [caixa("pi", (l * .10 - .055, l * .10 + .055), (-.04, .04), (-.17, .17), m, .02) for l in (-1, 1)]
    g = agrupar("PAU", n.lista); g.scale = (e,) * 3; return g
def segue_i(e=1., m="ads"): o = fita(m, [(-.13, .18), (.19, 0), (-.13, -.18)]); o.scale = (e,) * 3; return o
def queda_i(e=1., m="perda"): o = fita(m, [(.07, .26), (-.07, .26), (-.07, -.02), (-.18, -.02), (0, -.26), (.18, -.02), (.07, -.02)]); o.scale = (e,) * 3; return o
def oculos(m, e=1.):
    with Novos() as n:
        for l in (-1, 1): tubo("oc", [(l * .30 + .23 * cos(a), 0, .20 * sin(a)) for a in np.linspace(0, 2 * pi, 40)], .028, "aparelho"); cilindro("oc", (l * .30, .015, 0), (l * .30, -.015, 0), .215, m, 40); tubo("oc", [(l * .53, 0, .06), (l * .62, .05, .08)], .026, "aparelho")
        tubo("oc", [(-.075, 0, .05), (0, -.01, .085), (.075, 0, .05)], .026, "aparelho")
    g = agrupar("OCU", n.lista); g.scale = (e,) * 3; return g
def sol_i(e=1.):
    with Novos() as n: cilindro("sl", (0, .04, 0), (0, -.04, 0), .15, "ond", 32); [capsula("sl", (.21 * cos(a), 0, .21 * sin(a)), (.30 * cos(a), 0, .30 * sin(a)), .024, .024, "ond", 8) for a in np.linspace(0, 2 * pi, 9)[:-1]]
    g = agrupar("SOLI", n.lista); g.scale = (e,) * 3; return g


class Fones:
    def __init__(s, P):
        with Novos() as n: tubo("fn", [(.37 * cos(a), .02, .22 + .43 * sin(a)) for a in np.linspace(0, pi, 30)], .045, "fone_b")
        s.a = n.lista; s.c = [liso(pedra("fnc", (l * .37, -.02, .17), .17, "fone_c", 4, (.62, 1, 1.12), giro=0)) for l in (-1, 1)]
        for o in (*s.a, *s.c): o.parent = P.cab
        s.obj = [*s.a, *s.c]
    def poe(s, k=0.): [ver(o, True) for o in s.obj]; [setattr(o, "scale", (1 + .16 * k,) * 3) for o in s.c]
class Ondas:
    def __init__(s, m="ond", n=3): s.o = [(l, i, um(tubo, "oa", [(cos(a), 0, sin(a)) for a in np.linspace(-.85, .85, 24)], .075, m)) for l in (-1, 1) for i in range(n)]; s.obj = [o for _, _, o in s.o]; s.n = n
    def poe(s, t, k, x=.42, z=1.70, y=-.30, r=.13, dr=.085, f=2.2):
        for l, i, o in s.o: u = (t * f + .55 - i / s.n) % 1; q = .82 + .18 * sin(2 * pi * u); ver(o, k > .03); o.rotation_euler = (0, 0 if l > 0 else pi, 0); o.location = (l * x, y, z); o.scale = ((r + dr * i) * q * max(k, .01),) * 3
class Relogio:
    def __init__(s, x, z=.45, e=1.5, y=-.2):
        r = relogio(); s.e, s.g, s.p = r["e"], r["g"], r["p"]; s.f = []
        for i in range(30): a, b = radians(i * 6), radians(i * 6 + 6.4); o = um(poligono, "ftm", [(0, 0), (.30 * sin(a), .30 * cos(a)), (.30 * sin(b), .30 * cos(b))], (-.042, -.031), "aliv"); o.parent = s.e; s.f.append(o)
        s.e.location = (x, y, z); s.e.scale = (e,) * 3; s.k = e; s.obj = [s.e]
    def poe(s, mi, m="aliv", bate_=0.):
        s.g.rotation_euler.y = radians(6 * mi); s.p.rotation_euler.y = radians(60 + .5 * mi); s.e.scale = (s.k * (1 + .10 * bate_),) * 3
        for i, o in enumerate(s.f): ver(o, i < mi - .01); pinta(o, m)


def _esfera(nome, m, r, a0, a1, NA=64, NB=26):
    """faixa de esfera em volta de -y, do angulo a0 ao a1 (0 = na direcao da camera)."""
    v, f = [], []
    for j in range(NB + 1):
        b = mix(a0, a1, j / NB); v += [(r * sin(b) * cos(q), -r * cos(b), r * sin(b) * sin(q)) for q in np.linspace(0, 2 * pi, NA + 1)[:-1]]
    f = [(j * NA + i, j * NA + (i + 1) % NA, (j + 1) * NA + (i + 1) % NA, (j + 1) * NA + i) for j in range(NB) for i in range(NA)]; me = bpy.data.meshes.new(nome); me.from_pydata(v, [], f); me.materials.append(M[m]); o = bpy.data.objects.new(nome, me); colecao.objects.link(o); return liso(o)
class Olho:
    """abre: 1 aberto, .45 metade, 0 fechado."""
    def __init__(s, x, z=0., e=1., fundo=True):
        s.e = vazio("OLHO", (x, 0, z)); s.b = vazio("globo", pai=s.e); w = lambda o, p: (setattr(o, "parent", p), o)[1]; g = lambda a: radians(a)
        w(_esfera("ov", "esc_f", 1., 0, pi), s.b); w(_esfera("ov", "aparelho", 1.004, 0, g(29)), s.b); w(_esfera("ov", "iris_f", 1.007, 0, g(27)), s.b); w(_esfera("ov", "pup_f", 1.010, 0, g(12.5)), s.b)
        s.refl = w(um(caixa, "ovr", (.10, .26), (-1.03, -.98), (.12, .34), "tela_a", .02), s.e); s.vs = []
        for k, a in enumerate((8, 28, 150, 172, 196, -14)):
            L = [(1.012 * V((sin(radians(b)) * cos(radians(a + 5 * sin(b * .22 + k))), -cos(radians(b)), sin(radians(b)) * sin(radians(a + 5 * sin(b * .22 + k)))))) for b in np.linspace(34, 72, 18)]; s.vs.append(w(um(tubo, "vv", [tuple(p) for p in L], .011, "veia_f"), s.b))
        s.fi = w(_esfera("fil", "lagr", 1.022, 0, g(72)), s.e); s.se = []
        for k, (a, b, r) in enumerate(((150, 40, .17), (25, 42, .20), (205, 30, .15), (340, 36, .14), (95, 22, .12), (170, 60, .16))): p = 1.024 * V((sin(g(b)) * cos(g(a)), -cos(g(b)), sin(g(b)) * sin(g(a)))); o = liso(pedra("sq", (0, 0, 0), r, "seca", 4, (1, 1, .10), giro=0)); o.parent = s.e; o.location = p; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = V((0, 0, 1)).rotation_difference(p); s.se.append(o)
        s.up, s.lo = vazio("pa_c", pai=s.e), vazio("pa_b", pai=s.e)
        for p, sg in ((s.up, 1), (s.lo, -1)):
            N1, N2 = 48, 24; v = [(1.05 * cos(q) * sin(b), -1.05 * sin(q) * sin(b), sg * 1.05 * cos(b)) for b in np.linspace(.001, pi / 2, N2 + 1) for q in np.linspace(0, 2 * pi, N1 + 1)[:-1]]; me = bpy.data.meshes.new("pal"); me.from_pydata(v, [], [(j * N1 + i, j * N1 + (i + 1) % N1, (j + 1) * N1 + (i + 1) % N1, (j + 1) * N1 + i) for j in range(N2) for i in range(N1)]); me.materials.append(M["palp"]); o = bpy.data.objects.new("pal", me); colecao.objects.link(o); liso(o); o.parent = p
            um(tubo, "pab", [(1.055 * cos(q), -1.055 * sin(q), 0) for q in np.linspace(.02, pi - .02, 40)], .035, "palp", p)
            for q in np.linspace(.45, pi - .45, 9 if sg > 0 else 0): um(capsula, "cil", (1.06 * cos(q), -1.06 * sin(q), 0), (1.30 * cos(q), -1.26 * sin(q), .16), .026, .010, "cilio", 8, p)
        s.obj = [s.e]
        if fundo: s.obj.append(um(caixa, "pf_o", (x - 3, x + 3), (.35, .5), (z - 4, z + 4), "pele_f", 0))
    def poe(s, abre=1., seco=0., filme=0., olha=(0, 0)):
        s.up.rotation_euler.x = -radians(mix(-27, 40, abre)); s.lo.rotation_euler.x = radians(28); s.b.rotation_euler = (radians(-olha[1]), 0, radians(olha[0])); ver(s.fi, filme > .02); tinge("esc_f", "#FFFFFF", "#FFC4B8", seco)
        for i, o in enumerate(s.vs): ver(o, seco > .12 * i + .05)
        for i, o in enumerate(s.se): k = lim(filme * 1.6 - i * .10 - .5 if False else 0)
    def manchas(s, k):
        for i, o in enumerate(s.se): q = lim(k * 1.7 - i * .12); ver(o, q > .02); o.scale = (max(q, .01),) * 3


class Celulas:
    HP = ((-.105, .30), (0, .42), (.105, .54))
    def __init__(s, x, n=5, dx=.46):
        s.x, s.n = x, n; s.X = [(i - (n - 1) / 2) * dx for i in range(n)]; s.c, s.h, s.L, s.v = [], [], [], []
        with Novos() as q: caixa("mm", (x - 3, x + 3), (-.05, .5), (-1.02, -.86), "membr", .05)
        s.obj = q.lista
        for i, d in enumerate(s.X):
            s.v.append(liso(um(capsula, "vg", (x + d, .10, -.72), (x + d, .10, -.16), .175, .165, "buraco", 28)))
            with Novos() as q: liso(um(capsula, "cc_", (x + d, -.05, -.70), (x + d, -.05, -.14), .185, .175, f"cel{i}", 28)); liso(pedra("cc_", (x + d, -.20, -.56), .085, "cel_n", 3))
            e = agrupar("CEL_", q.lista, (x + d, -.05, -.42)); s.c.append(e); H = []
            for a, L in s.HP: p = vazio("hp", (a, 0, .42), e); um(capsula, "hh", (0, 0, 0), (0, 0, L), .040, .030, "pelo_c", 12, p); H.append(p)
            s.h.append(H); L = suav3([(x + d, -.05, -.88), (x + d, -.10, -1.25), (x + d * .55, -.10, -1.65), (x + d * .15, -.10, -2.0), (x + d * .05, -.10, -2.7)], 40, 9); s.L.append(L); s.obj.append(um(tubo, "nc", [tuple(p) for p in L], .045, "nervo_t"))
        s.o = [um(tubo, "on", [(x + a, -.1, 0) for a in np.linspace(-1.9, 1.9, 90)], .045, m) for m in ("som_a", "som_f")]; s.p = [liso(pedra("pn", (0, 0, 0), .075, "pul", 3)) for _ in range(n * 2)]; s.obj += [*s.v, *s.c, *s.o, *s.p]
    def poe(s, t, amp=.5, cansa=0., some=0., forte=False, pul=0., z=.80):
        for i, e in enumerate(s.c):
            k = 1 - some if i in (1, 3) else 1.; ver(e, k > .02); e.scale = (max(k, .01),) * 3; tinge(f"cel{i}", "#3FC1B0", "#77709E", cansa); f = sin(t * 9 - i * 1.1)
            for j, p in enumerate(s.h[i]): p.rotation_euler.y = radians(min(amp, 1.6) * 24 * f * (1 - .8 * cansa) + cansa * (52 + 8 * j))
        for o, sim in zip(s.o, (not forte, forte)): ver(o, sim and amp > .02); o.data.bevel_depth = .075 if forte else .045; sim and curva(o, [(s.x + a, -.1, z + amp * .13 * sin(a * 5.2 - t * 9)) for a in np.linspace(-1.9, 1.9, 90)])
        for j, o in enumerate(s.p): i, r = j % s.n, j // s.n; u = (t * 1.3 + i * .17 + r * .5) % 1; ver(o, pul > .5 and not (some > .5 and i in (1, 3))); o.location = nalinha(s.L[i], u) + V((0, -.10, 0))


def senta(P, PF, k):
    z = -.17 * k; P.raiz.location = (0, .16 * k, z); b = z / 1.13; [P._ik(P.pernas[l], (.135 * l, 0, .56), (.15 * l, -.30 * k, .16 - b), (0, -1, .35)) for l in (-1, 1)]; ver(PF, True)
def pufe():
    with Novos() as n: caixa("pf", (-.62, .62), (-.10, .62), (.02, .36), "puf", .10)
    return agrupar("PUF", n.lista)
