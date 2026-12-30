"""Pecas do dia a dia e do corpo em esquema. from cotidiano import * depois de ambiente_base(); chame cores_dia().
  quarto_noite()        quarto azul com janela, lua e cama      cama_lado(), xicara(), papel(), letra_z()   objetos soltos
  Vapor()               .poe(t, pos, forca)                      Caneca(x)   caneca-medidor: .poe(nivel)
  Sinapse(x)            superficie do neuronio com 3 encaixes: .vaga(i) devolve o ponto; bola() e cafeina() cabem nele
  Palco(W, nome, P, K)  .limpo(t) zera a pose e esconde os adereços; leva_xicara(X, P, lado)"""
from treino import *


def cores_dia():
    cores_treino()
    for n, h, r, b in (("noite", "#4A5CB8", .92, .10), ("noite_ch", "#2F3B86", .9, .05), ("jan_n", "#141B4D", .6, .10), ("lua", "#FFE9A8", .5, 1.4), ("xic", "#FBF7EE", .3, .10), ("xic2", "#FF5C4A", .35, .10), ("cafe", "#5A3220", .3, .05), ("vapor", "#FFFFFF", .9, .7), ("madeira", "#B9774A", .7, .03), ("lencol", "#DDE6FF", .85, .08), ("fronha", "#FFFFFF", .85, .1), ("cobre", "#E8654A", .9, .05),
                       ("papel", "#FFFFFF", .6, .35), ("risco", "#8C98D0", .7, .05), ("ads", "#58B7FF", .35, .7), ("caf", "#FFC21A", .35, .8), ("memb", "#8C6FE0", .6, .12), ("memb2", "#B49BFF", .5, .25), ("hora_b", "#8FA0FF", .5, .5), ("perda", "#FF5C4A", .45, .8), ("apag", "#4B55A0", .7, .05)): mat(n, h, r, brilho=b)
def um(f, *a, **k):
    """cria uma peca unica e devolve o objeto."""
    with Novos() as n: f(*a, **k)
    return n.lista[0]


def quarto_noite():
    def f():
        caixa("pa", (-9, 9), (3.2, 3.4), (-1, 9), "noite", 0); caixa("ch", (-9, 9), (-7, 3.4), (-.2, 0), "noite_ch", 0); caixa("ro", (-9, 9), (3.12, 3.2), (0, .14), "hora_b", .01)
        caixa("ja", (-1.40, -.60), (3.08, 3.2), (1.45, 2.75), "xic", .03); caixa("ja", (-1.32, -.68), (3.04, 3.08), (1.53, 2.67), "jan_n", .01); liso(pedra("lu", (-1.02, 3.0, 2.25), .17, "lua", 3, (1, .2, 1), giro=0))
        caixa("cm", (.35, 3.2), (1.9, 3.0), (.12, .42), "madeira", .05); caixa("cm", (.40, 3.1), (1.85, 2.95), (.40, .62), "lencol", .08); caixa("cm", (.45, 1.0), (1.9, 2.8), (.60, .82), "fronha", .08); caixa("cm", (.28, .40), (1.85, 3.0), (.1, 1.15), "madeira", .04)
    luz("rosto_n", "AREA", (.6, -5, 1.6), 75, "#FFEBD6", (0, 0, 1.4), size=3); return grupo("QUARTO", (0, 0, 0), f)
def cama_lado():
    """cama vista de lado com alguem dormindo; 1,3 de largura, base em z=0."""
    with Novos() as n:
        caixa("cl", (-.60, .62), (-.2, .2), (.06, .17), "madeira", .02); caixa("cl", (-.66, -.58), (-.2, .2), (0, .56), "madeira", .02); caixa("cl", (.58, .66), (-.2, .2), (0, .34), "madeira", .02); caixa("cl", (-.57, .57), (-.19, .19), (.16, .29), "lencol", .04); caixa("cl", (-.54, -.26), (-.17, .17), (.27, .37), "fronha", .04)
        liso(pedra("cl", (-.35, -.08, .43), .105, "pele", 3)); liso(pedra("cl", (-.41, -.04, .47), .095, "cabelo", 3)); caixa("cl", (-.24, .57), (-.21, .20), (.25, .43), "cobre", .07)
    return agrupar("CAMAL", n.lista)
def xicara(m="xic", e=1.):
    with Novos() as n: torneado("xi", [(.001, 0), (.060, 0), (.078, .02), (.080, .15), (.071, .15), (.066, .03), (.001, .03)], m, 24); torneado("xi", [(.001, .128), (.072, .130)], "cafe", 24); tubo("xi", [(.076 + .048 * sin(a), 0, .078 + .045 * cos(a)) for a in np.linspace(0, pi, 14)], .013, m)
    h = agrupar("XIC", n.lista); h.scale = (e,) * 3; return h
def leva_xicara(X, P, l, dz=-.02): X.location = punho(P, l) + V((0, -.05, dz)); X.rotation_euler = (0, 0, 0 if l > 0 else pi)
def papel():
    with Novos() as n: caixa("pp", (-.115, .115), (0, .03), (-.15, .15), "papel", .012); [caixa("pp", (-.075, x), (-.012, .002), (z - .012, z + .012), "risco", 0) for z, x in ((.08, .075), (.03, .05), (-.02, .075), (-.07, .02))]
    return agrupar("PAPEL", n.lista)
def letra_z(m="ads", e=1.): o = um(poligono, "lz", [(.16, .18), (-.16, .18), (-.16, .09), (.03, .09), (-.16, -.08), (-.16, -.18), (.16, -.18), (.16, -.09), (-.03, -.09), (.16, .08)], (-.03, .03), m); o.scale = (e,) * 3; return o


class Vapor:
    def __init__(s, n=2): s.L = [tubo("va", [(0, 0, i * .01) for i in range(14)], .013, "vapor") for _ in range(n)]
    def poe(s, t, pos, f=1., e=1.):
        for k, o in enumerate(s.L): ver(o, f > .02); curva(o, [tuple(V(pos) + e * V(((k - (len(s.L) - 1) / 2) * .07 + .022 * sin(u * 7 - t * 4 + k * 2), 0, .03 + .20 * u * f))) for u in (i / 13 for i in range(14))])
class Caneca:
    """caneca grande de frente; .poe(1) cheia, .poe(.5) metade."""
    def __init__(s, x, z0=-.32, h=1.22, y=-.1):
        with Novos() as n:
            caixa("cn", (x - .60, x + .52), (y + .04, y + .30), (z0, z0 + h), "vidro", .09); tubo("cn", [(x + .50 + .30 * sin(a), y + .17, z0 + h * .52 + .34 * cos(a)) for a in np.linspace(0, pi, 24)], .075, "vidro")
            [caixa("cn", (x - .52 + i * .14, x - .44 + i * .14), (y - .11, y - .07), (z0 + h * .5 - .012, z0 + h * .5 + .012), "papel", 0) for i in range(7)]
        s.c = caixa_solta("cf", .49, .06, "caf"); s.c.location = (x - .04, y, z0 + .07); s.h = h - .14; s.obj = [*n.lista, s.c]; s.topo = lambda k: V((x - .04, y - .1, z0 + .07 + k * s.h))
    def poe(s, k): s.c.scale.z = max(k, .01) * s.h
class Sinapse:
    X = (-.72, 0., .72)
    def __init__(s, x, z=-.72):
        s.x, s.z = x, z
        with Novos() as n:
            caixa("mb", (x - 3, x + 3), (-.25, 1), (z - 3, z), "memb", .12)
            for q in s.X: [liso(capsula("en", (x + q + l * .20, -.28, z - .05), (x + q + l * .27, -.28, z + .36), .075, .062, "memb2", 20) or bpy.data.objects[-1]) for l in (-1, 1)]; liso(pedra("en", (x + q, -.28, z - .01), .24, "memb2", 3, (1, .5, .42), giro=0))
        s.obj = n.lista
    def vaga(s, i): return V((s.x + s.X[i], -.30, s.z + .29))
def bola(m="ads"):
    with Novos() as n: liso(pedra("bl", (0, 0, 0), .185, m, 4)); liso(pedra("bl", (.13, -.02, .12), .085, m, 3))
    return agrupar("BOLA", n.lista)
def cafeina(m="caf"):
    with Novos() as n: cilindro("cx", (0, -.10, 0), (0, .10, 0), .205, m, 6); cilindro("cx", (.17, -.08, .12), (.17, .08, .12), .115, m, 5)
    return agrupar("CAFEINA", n.lista)


class Palco:
    """Personagem de frente numa sala: .limpo(t) zera pose, esconde aderecos e devolve a piscada."""
    def __init__(s, W, nome, P, K, some=()): s.W, s.nome, s.P, s.K, s.some = W, nome, P, K, list(some)
    def limpo(s, t, giro=4.):
        s.W.usa(s.nome); [ver(o, False) for o in s.some]; P = s.P; P.raiz.scale = (1.13,) * 3; P.raiz.location = (0, 0, 0); P.raiz.rotation_euler = (0, 0, radians(giro)); P.pe(); P.mao(-1, "solta"); P.mao(1, "solta"); P.braco(-1, (-.36, -.16, .62)); P.braco(1, (.36, -.16, .62)); P.cabeca(-4, 5, 0); return P.vida(t)
def surge(o, t, a, e=1., d=.45): k = mola(t, a, d) * e; ver(o, k > .02); o.scale = (max(k, .001),) * 3; return k


# ---------- corpo em esquema
def cores_corpo():
    for n, h, r, b in (("nervo_t", "#E8B93A", .4, .25), ("pul", "#FFF3B0", .3, 3.), ("incha", "#6FD3FF", .3, .7), ("coxa", "#FF5C4A", .4, .6), ("san", "#E8322E", .4, .5), ("corpo_v", "#A9B8F5", .6, .10), ("veia", "#8E3A5C", .6, .05), ("cora", "#E2453F", .45, .30), ("ret", "#FFC21A", .4, 1.), ("esc_o", "#FBF7EE", .4, .15), ("humor", "#BFE3F5", .4, .15), ("iris_o", "#3C8F6A", .4, .15), ("puf", "#FFC21A", .9, .05), ("espelho_v", "#BFE3F5", .3, .20)): mat(n, h, r, brilho=b)
    for i in range(7): mat(f"fbm{i}", "#D9635B", .55, brilho=.08)
class Feixe:
    """fibras em pe com um nervo que se abre em cima. .acende(i, k), .grossura(k), .pulsos(t, por_fibra, vel), .nervo(sim)"""
    def __init__(s, x, n=5, dx=.44):
        s.x, s.n = x, n; s.X = [(i - (n - 1) / 2) * dx for i in range(n)]; s.f = []; s.L = []; s.nv = []
        for i, q in enumerate(s.X):
            o = um(capsula, "fx", (0, 0, 0), (0, 0, 2.6), .165, .165, f"fbm{i}", 26); liso(o); o.location = (x + q, .1, -2.75); s.f.append(o); L = suav3([(x, -.05, 1.9), (x, -.05, 1.15), (x + q * .25, -.08, .75), (x + q * .9, -.10, .35), (x + q, -.12, -.12)], 50, 9); s.L.append(L); s.nv.append(tubo("nx", [tuple(p) for p in L], .045, "nervo_t"))
        s.nv.append(tubo("nx", [(x, -.05, 1.85), (x, -.05, 3.4)], .045, "nervo_t")); s.p = [liso(pedra("px", (0, 0, 0), .075, "pul", 3)) for _ in range(n * 4)]; s.obj = [*s.f, *s.nv, *s.p]
    def acende(s, i, k): brilho(f"fbm{i}", .08 + .95 * k); tinge(f"fbm{i}", "#D9635B", "#FF7A5C", k)
    def grossura(s, k): [setattr(o, "scale", (k, k, 1)) for o in s.f]
    def nervo(s, sim): [ver(o, sim) for o in s.nv]
    def pulsos(s, t, por=1, vel=.8, ini=0.):
        for j, o in enumerate(s.p): i, k = j % s.n, j // s.n; f = (t - ini) * vel - k / max(por, 1); vis = k < por and f > 0; ver(o, vis); o.location = nalinha(s.L[i], f % 1) + V((0, -.10, 0)) if vis else (0, 0, -60)
class Espelho:
    """moldura com copia parada da personagem; chame com ela ja na pose."""
    def __init__(s, P):
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); L = []
        for o in P.raiz.children_recursive:
            if o.type in ("MESH", "CURVE") and not o.hide_render: m = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); c = bpy.data.objects.new("gh", m); colecao.objects.link(c); c.matrix_world = o.matrix_world.copy(); L.append(c)
        with Novos() as n: caixa("em", (-.66, .66), (.42, .50), (-.02, 2.36), "madeira", .05); caixa("em", (-.57, .57), (.36, .42), (.07, 2.27), "espelho_v", .02)
        s.e = agrupar("ESPELHO", [*L, *n.lista])
class Vinheta:
    """borda escura presa a camera; .poe(a) com a=1 encostando nas bordas do quadro, menor fecha; None esconde."""
    def __init__(s):
        s.L = []
        for j in range(3):
            mat(f"vin{j}", "#05060F", 1, alfa=(.45, .60, .85)[j]); me = bpy.data.meshes.new("vin"); n = 64; v = [(cos(a) * r, sin(a) * r, 0) for r in (1, 30) for a in np.linspace(0, 2 * pi, n + 1)[:-1]]; me.from_pydata(v, [], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]); me.materials.append(M[f"vin{j}"]); o = bpy.data.objects.new("vin", me); colecao.objects.link(o); o.parent = cena.camera; o.location = (0, 0, -1.2 - .01 * j); o.visible_shadow = False; s.L.append(o)
    def poe(s, a=None):
        for j, o in enumerate(s.L): ver(o, a is not None); q = max((a or 1) * (1 + .16 * j), .02); o.scale = (.25 * q, .42 * q, 1)
def coracao(m="cora", e=1.):
    hx = [(16 * sin(a) ** 3 / 17, (13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a)) / 17) for a in np.linspace(0, 2 * pi, 60)[:-1]]; o = centrar(um(poligono, "hrt", hx, (-.14, .14), m)); o.scale = (e,) * 3; return o
def fuso(m="musc", r=.30): return liso(pedra("fs", (0, 0, 0), r, m, 5, (1, .8, 1.75), giro=0))
def quadriceps(P, l, o, k=1.):
    f = P.pernas[l]; a, b = f["a"].location, f["b"].location; d = (b - a).normalized(); n = V((0, -1, 0)) - d * V((0, -1, 0)).dot(d); n = n.normalized() if n.length > .05 else V((0, 0, 1)); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = V((0, 0, 1)).rotation_difference(d); o.location = a.lerp(b, .55) + n * .060 + V((l * .04, 0, 0)); o.scale = (1, 1, k)
def rosca(P, H, k, l=1):
    """k 0 = braco esticado, 1 = halter perto do ombro."""
    a = radians(mix(4, 128, k)); P.braco(l, V((.30 * l, -.06, .72)) + V((.10 * l * sin(a), -.27 * sin(a), -.27 * cos(a))), polo=(l * .15, 1, -.25)); ver(H, True); leva(H, P, l)
