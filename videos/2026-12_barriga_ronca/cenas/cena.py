import sys; from pathlib import Path; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "projeto/sistema"))
import base; from base import *; from anatomia import peca, liso
ambiente_base(); montar_camera(.35)
_s = next(o for o in bpy.data.objects if o.name.startswith("sol")); _s.rotation_euler = (V((0, 1, 1)) - V((-5, -12, 10.5))).to_track_quat("-Z", "Y").to_euler()   # sol alto: sombra cai no chao, nao nos rostos
VERDE, XA, XT = "#4FE39B", 40, 80
for n, h, r, b in (("sala", "#F2C79A", .9, 0), ("piso_s", "#8B5E4A", .9, 0), ("quadro", "#FBF7EE", .6, .05), ("moldura", "#5A6B7C", .6, 0), ("mesa", "#B9774A", .7, 0), ("som", "#FFC21A", .5, 1.6),
                   ("fundo_d", "#1B1630", .95, 0), ("torso", "#3A2F63", .95, .10), ("colon", "#7C4A63", .55, 0), ("corte", "#F2A08E", .45, .04), ("parede_t", "#C4605E", .42, 0), ("anel", "#4FE39B", .4, .9),
                   ("pao", "#E8B060", .8, 0), ("alface", "#6CBF4B", .7, 0), ("tomate", "#E24B3A", .6, 0), ("queijo", "#FFCE4A", .6, 0), ("nuvem_p", "#FFFFFF", .9, .35),
                   ("suco", "#E2AE48", .15, .08), ("bolha", "#E9FAFF", .1, .55), ("onda_som", "#FFD23A", .4, 2.2)): mat(n, h, r, brilho=b)


# ================================================== mundo de fora
def sala():
    caixa("parede", (-7, 7), (3.2, 3.4), (-1, 8), "sala", 0); caixa("chao", (-7, 7), (-7, 3.4), (-.2, 0), "piso_s", 0)
    caixa("mold", (-1.15, 1.15), (3.08, 3.2), (1.75, 3.5), "moldura", .03); caixa("quad", (-1.07, 1.07), (3.04, 3.1), (1.83, 3.42), "quadro", .01)
    for i, a in enumerate((.35, .6, .5, .95)): caixa("barra_g", (-.75 + i * .4, -.5 + i * .4), (3.0, 3.05), (1.95, 1.95 + a), ("moletom", "amarelo", "moletom", "coral")[i], .01)
    caixa("tampo", (-1.7, 1.7), (.75, 1.35), (.80, .88), "mesa", .02)
    for x in (-1.4, 1.4): caixa("pe_m", (x - .06, x + .06), (1.0, 1.1), (0, .8), "mesa", .01)
    for x in (-1.15, 1.15): caixa("note_t", (x - .2, x + .2), (.86, .89), (.89, 1.12), "aco", .01); caixa("note_b", (x - .2, x + .2), (.89, 1.12), (.88, .895), "aco", .005)
SALA = grupo("SALA", (0, 0, 0), sala)


def colega(pos, giro, cores, some, escala):
    q = Pessoa(pos, radians(giro), escala)
    for k, h in cores.items(): mat(f"{k}_{pos[0]}", h, .8)
    for o in list(q.obj):
        if tipo(o) in some: q.obj.remove(o); bpy.data.objects.remove(o)
    for o in q.raiz.children_recursive:
        if getattr(o.data, "materials", None):
            for i, m in enumerate(o.data.materials):
                k = next((k for k in cores if m == M[k]), None)
                if k:
                    if o.data.users > 1: o.data = o.data.copy()
                    o.data.materials[i] = M[f"{k}_{pos[0]}"]
    return q
P = Pessoa((0, -.15, 0), radians(-6))
E = colega((-.74, 1.75, 0), 12, dict(moletom="#E59A2F", moletom2="#B8741B", cabelo="#1D1718", pele="#8A5638"), ("mochila", "alca", "coque", "elastico", "oculos", "haste", "ponte"), 1.2)
D = colega((.74, 1.75, 0), -12, dict(moletom="#7A5BC7", moletom2="#57409A", cabelo="#A6552A", pele="#E5B18C"), ("mochila", "alca", "oculos", "haste", "ponte"), 1.13)
GENTE = [P, E, D]
luz('rosto', 'AREA', (.6, -5, 1.6), 70, '#FFEBD6', (0, 0, 1.4), size=3)


def arcos(pos, r=.3):
    """Tres arcos de som de cada lado da barriga."""
    e = vazio("arcos", pos); L = []
    for l in (-1, 1):
        for k in range(3):
            R = r + k * .1; a = [radians(x) for x in range(-32, 33, 4)]
            o = tubo("arco", [(l * R * cos(x), 0, R * sin(x)) for x in a], .018, "som", e); L.append((o, k))
    e["n"] = 1; return e, L
AP, AD = arcos((0, -.62, .80)), arcos((.71, 1.30, .98), .27)
def ronca(A, t, a, d=1.0):
    v = a <= t < a + d
    for o, k in A[1]: ver(o, v and t >= a + k * .07); o.scale = (1 + .07 * sin(t * 46 + k * 1.7),) * 3


def sanduiche(e=1.):
    with Novos() as n:
        for z, m, h, x in ((0, "pao", .055, .15), (.055, "alface", .02, .165), (.075, "tomate", .025, .145), (.10, "queijo", .018, .16), (.118, "pao", .065, .15)): caixa("sand", (-x, x), (-x * .8, x * .8), (z, z + h), m, .02)
    s = agrupar("SAND", n.lista, (0, 0, .09)); s.scale = (e,) * 3; return s
def pensamento():
    for x, z, r in ((0, 0, .34), (-.27, -.04, .24), (.27, -.03, .25), (-.12, .17, .24), (.14, .18, .23), (0, -.16, .25)): pedra("nuv", (x, 0, z), r, "nuvem_p", 2, (1, .25, .8))
BAL = grupo("BAL", (0, 0, 0), pensamento); S1 = sanduiche(1.5); S1.parent = BAL; S1.location = (0, -.16, -.02); S1.rotation_euler = (radians(12), 0, radians(12))
PING = [pedra("ping", (0, 0, 0), r, "nuvem_p", 2) for r in (.055, .035)]
S2 = sanduiche(1.15)
FORA = [SALA, P.raiz, E.raiz, D.raiz, AP[0], AD[0], BAL, S2, *PING]

# ================================================== anatomia (BodyParts3D), ampliada 6x
def torso():
    m = [(0, 1.62), (.055, 1.60), (.06, 1.50), (.10, 1.455), (.19, 1.425), (.225, 1.36), (.215, 1.22), (.175, 1.10), (.16, 1.02), (.175, .92), (.20, .82), (.20, .70)]
    m = [(0, 1.75), (.055, 1.75), *m[2:], (.215, .55), (.215, .3)]; z_ = [a[1] for a in m[1:]]; x_ = [a[0] for a in m[1:]]
    zs = np.linspace(1.75, .3, 90); xs = np.interp(-zs, [-a for a in z_], x_); xs = np.convolve(np.pad(xs, 4, "edge"), np.ones(9) / 9, "valid"); m = [(0, 1.75)] + list(zip(xs, zs))
    poligono("torso", [(x, z) for x, z in m] + [(-x, z) for x, z in reversed(m[1:])], (.10, .13), "torso"); caixa("fun", (-3, 3), (.5, .52), (-2, 4), "fundo_d", 0)
with Novos() as n: torso()
AN = agrupar("AN", n.lista, (0, 0, 0)); ORDEM = ["FMA7148", "FMA7206", "FMA16981", "FMA16982", "FMA16983", "FMA14964", "FMA14965", "FMA14966"]
for i, f in enumerate(ORDEM):
    mat(f"p{i}", "#E27A68", .42); brilho(f"p{i}", 0, VERDE); o = peca(f, f"p{i}"); o.parent = AN; m = o.modifiers.new("s", "SUBSURF"); m.levels = m.render_levels = 1
for f, m in (("FMA7201", "colon"), ("FMA7131", "colon")): peca(f, m).parent = AN
_dg = bpy.context.evaluated_depsgraph_get()
for o in AN.children:                             # grava a suavizacao na malha: nao recalcula a cada quadro
    if o.type == "MESH" and o.modifiers: m_ = bpy.data.meshes.new_from_object(o.evaluated_get(_dg)); o.modifiers.clear(); o.data = m_
# o fim do ileo entra no ceco e as duas superficies coincidem: apara do ileo o que esta a menos de 0,3 mm do colon ou dentro dele
import bmesh; from mathutils.bvhtree import BVHTree
_c = next(o for o in AN.children if o.name.startswith("FMA7201")); _b = BVHTree.FromPolygons([v.co for v in _c.data.vertices], [p.vertices[:] for p in _c.data.polygons])
for o in AN.children:
    if o.type != "MESH" or not {M[k].name for k in ("p5", "p6", "p7")} & {m.name for m in o.data.materials}: continue
    q = bmesh.new(); q.from_mesh(o.data); fora_ = []
    for v in q.verts:
        n = _b.find_nearest(v.co, .012)
        if n[0] is not None and (n[3] < .0003 or (v.co - n[0]).dot(n[1]) < 0): fora_.append(v)
    print("APARA", o.name, len(fora_), "de", len(q.verts)); bmesh.ops.delete(q, geom=fora_, context="VERTS"); q.to_mesh(o.data); q.free()
AN.scale = (6,) * 3; AN.location = (XA, .6, -6)
luz("luz_an", "AREA", (XA - 3, -6, 3), 420, "#FFE9DC", (XA, 0, 0), size=3); luz("contra_an", "AREA", (XA + 3, 1.5, 2), 160, "#9C8BFF", (XA, 0, 0), size=2)
def onda(u, forca=1.1, cheio=0.):
    """u = posicao da onda, de 0 (estomago) a 7 (fim do ileo). cheio = tom do conteudo."""
    for i in range(8):
        x = math.exp(-((u - i) / .62) ** 2); brilho(f"p{i}", forca * x)
        n = next(n for n in M[f"p{i}"].node_tree.nodes if n.type == "BSDF_PRINCIPLED"); a, b, c = (linear(h) for h in ("#EDA493", "#B9552F", VERDE))
        n.inputs["Base Color"].default_value = (*[mix(mix(a[k], b[k], cheio), c[k], .75 * x) for k in range(3)], 1)


# ================================================== intestino em corte
class Tubo:
    NX, NA = 150, 28
    def __init__(s, nome, z, R=.62, x=(-2.6, 2.6)):
        s.z, s.R, s.x = z, R, np.linspace(*x, s.NX); s.e = vazio(nome, (XT, 0, z)); s.me = bpy.data.meshes.new(nome); s.o = bpy.data.objects.new(nome, s.me); colecao.objects.link(s.o); s.o.parent = s.e
        for m in ("parede_t", "corte", "anel"): s.me.materials.append(M[m])
        a = np.linspace(0, pi, s.NA); s.ca, s.sa = np.cos(a), np.sin(a); f = []; g = lambda i, j, b: b + i * s.NA + j
        for i in range(s.NX - 1):
            for j in range(s.NA - 1): f.append((g(i, j, 0), g(i, j + 1, 0), g(i + 1, j + 1, 0), g(i + 1, j, 0)))
        b = s.NX * s.NA; s.nf = len(f)
        for l in (0, 1):                          # faixas do corte: borda interna -> externa
            for i in range(s.NX - 1): q = b + l * 2 * s.NX; f.append((q + i, q + i + 1, q + s.NX + i + 1, q + s.NX + i))
        s.f = f; s.v = np.zeros((b + 4 * s.NX, 3)); s.forma(9, 0); s.me.from_pydata(s.v.tolist(), [], f); liso(s.o)
    def raio(s, x): return s.R * (1 - s.ap * np.exp(-((x - s.xw) / .36) ** 2)) + .022 * np.sin(x * 17)
    def forma(s, xw, ap): 
        s.xw, s.ap = xw, ap; r = s.raio(s.x); n = s.NX * s.NA; v = s.v
        v[:n, 0] = np.repeat(s.x, s.NA); v[:n, 1] = (r[:, None] * s.sa).ravel(); v[:n, 2] = (r[:, None] * s.ca).ravel(); esp = .13 + .07 * ap * np.exp(-((s.x - xw) / .36) ** 2)
        for l, k in ((0, 1), (1, -1)):
            for m, rr in ((0, r), (1, r + esp)): q = slice(n + (l * 2 + m) * s.NX, n + (l * 2 + m + 1) * s.NX); v[q, 0] = s.x; v[q, 1] = -.004; v[q, 2] = k * rr
    def poe(s, xw=9, ap=0., verde=1.):
        s.forma(xw, ap); s.me.vertices.foreach_set("co", s.v.astype("f").ravel()); xs = (s.x[:-1] + s.x[1:]) / 2; perto_ = (np.abs(xs - xw) < .42) & (verde > .5) & (ap > .05)
        mi = np.zeros(len(s.f), "i"); mi[s.nf:] = np.tile(np.where(perto_, 2, 1), 2); s.me.polygons.foreach_set("material_index", mi); s.me.update()


class Suco:
    """Liquido no fundo do tubo, entre x0 e x1."""
    def __init__(s, T): s.T = T; s.me = bpy.data.meshes.new("suco"); s.o = bpy.data.objects.new("suco", s.me); colecao.objects.link(s.o); s.o.parent = T.e; s.me.materials.append(M["suco"])
    def poe(s, x0, x1, nivel, t):
        s.me.clear_geometry()
        if x1 - x0 < .05: return
        x = np.linspace(x0, x1, 70); b = -s.T.raio(x); k = np.clip(np.minimum((x - x0) / .25, 1), 0, 1); c = np.maximum(b + .002, b + (nivel - b) * k + .018 * np.sin(x * 7 - t * 7) * k); n = len(x)
        v = [(a, y, z) for y, q in ((-.012, b), (-.012, c), (.34, c)) for a, z in zip(x, q)]; f = [(m * n + i, m * n + i + 1, (m + 1) * n + i + 1, (m + 1) * n + i) for m in (0, 1) for i in range(n - 1)]
        s.me.from_pydata(v, [], f); s.me.update()
T1, T2, T3 = Tubo("T1", 0), Tubo("T2", .95, .38), Tubo("T3", -.30, .38); SU = Suco(T1); SU3 = Suco(T3)
rr = random.Random(4); CORES = ("queijo", "alface", "tomate", "pao")
MIG = [pedra("mig", (0, 0, 0), rr.uniform(.045, .085), CORES[i % 4], 1, (1, .8, .9), .12) for i in range(13)]; MB = [(rr.uniform(-1.5, 1.6), rr.uniform(.05, .3), rr.uniform(.0, .10), rr.uniform(0, 6)) for _ in MIG]
BOL = [liso(pedra("bol", (0, 0, 0), rr.uniform(.04, .10), "bolha", 3)) for _ in range(12)]; BB = [(rr.uniform(.3, 1.5), rr.uniform(-.02, .12), rr.uniform(-.05, .32), rr.uniform(0, 6)) for _ in BOL]
CHEIO = [pedra("cheio", (rr.uniform(-1.6, 1.6), rr.uniform(.0, .16), rr.uniform(-.21, .21)), rr.uniform(.10, .17), CORES[i % 4], 1, (1.1, .8, .9), .12, T2.e) for i in range(46)]
CHEIO = [centrar(o) for o in CHEIO]; CB = [o.location.copy() for o in CHEIO]
OS = {T: tubo("os", [(0, 0, 0), (1, 0, 0)], .022, "onda_som", T.e) for T in (T1, T2, T3)}
for o in MIG + BOL: o.parent = T1.e
FUN = caixa("fundo_t", (XT - 14, XT + 14), (9, 9.2), (-14, 14), "fundo_d", 0) or bpy.data.objects[[o.name for o in bpy.data.objects if o.name.startswith("fundo_t")][-1]]
luz("luz_t", "AREA", (XT - 2.5, -5, 3.5), 330, "#FFE9DC", (XT, 0, 0), size=3)
DENTRO_T = [T1.e, T2.e, T3.e, FUN]


def som(T, amp, t):
    x = np.linspace(-1.5, 1.5, 90); j = np.exp(-(x / 1.0) ** 4); curva(OS[T], [(a, -.12, amp * k * (sin(a * 13 - t * 26) + .5 * sin(a * 23 + t * 17))) for a, k in zip(x, j)]); ver(OS[T], amp > .004)


def lugar(q, tubos=()):
    """q: 'fora', 'corpo' ou 'tubo'."""
    for o in FORA: ver(o, q == "fora")
    ver(AN, q == "corpo"); ver(FUN, q == "tubo")
    for T in (T1, T2, T3): ver(T.e, q == "tubo" and T in tubos)
    if q == "fora":
        for p in GENTE:
            for l in (-1, 1): p.mao(l, "solta")
            p.maos_em((-.36, -.16, .62), (.36, -.16, .62)); p.cabeca()
        for A in (AP, AD): ronca(A, 0, 9)
        for o in (BAL, S2, *PING): ver(o, False)


def rosto(p, nome, t, dx=0., dz=0., fase=0.):
    v = 1 if (p.vida(t + 0, 0), fase)[1] else p.vida(t + 0, 0); p.expressao(nome, t); cfg = {"feliz": 1, "alegre": 1, "susto": 1.35, "medo": 1.25, "pensa": .9, "neutra": 1, "triste": .85}[nome]; p.olhar(dx, dz, cfg * v)


# ================================================== cenas
def c1(t, w):
    """Abre no meio do problema: a barriga ja esta roncando e todos ja olham."""
    lugar("fora"); g = w("@falar.") + .02; f = t >= g; tr = t < .95 or f
    k = 1 - suave(t, 1.0, 1.4) + suave(t, w("@barriga"), w("@barriga") + .3); m = suave(t, .5, .95)
    rosto(P, "medo" if t < 1.5 or t > w("@barriga") else "neutra", t, 0 if k > .3 else .6 * sin(t * 3), -.9 * min(k, 1)); P.cabeca(-9 + 14 * min(k, 1), 5, -6)
    for q, l in ((E, 1), (D, -1)): rosto(q, "susto" if tr or t < 1.5 else "neutra", t, l * .8, -.55); q.cabeca(-3, 4 * l, l * 18)
    P.braco(1, V((.36, -.16, .62)).lerp(V((.13, -.36, .70)), m)); P.braco(-1, V((-.36, -.16, .62)).lerp(V((-.13, -.36, .66)), m))
    P.raiz.location.x = .012 * sin(t * 50) if tr else 0; ronca(AP, t, g, 1.5) if f else ronca(AP, t + .2, 0, 1.2)
    trajeto(t, [(0, (0, .2, 1.27), 2.75, -4, 4), (w("@reunião."), (0, .3, 1.30), 2.9, -3, 4), (g - .3, (0, .2, 1.25), 2.7, 0, 3), (g + .25, (0, 0, 1.12), 2.2, 1, 3), (w("fim"), (0, 0, 1.10), 2.1, 2, 3)])


def c2(t, w):
    m = w("@Mas") + .25
    if t < m:
        lugar("fora"); f = mola(t, w("@fome") - .2, .45); rosto(P, "pensa", t, .8, .9); P.cabeca(-14, 4, 6); P.maos_em((-.13, -.36, .66), (.13, -.36, .70))
        for q, l in ((E, 1), (D, -1)): rosto(q, "neutra", t, l * .8, -.3); q.cabeca(-3, 3 * l, l * 18)
        for o in (BAL, S2, *PING): ver(o, o is not S2 and f > .02)
        BAL.location = (.60, -.3, 2.16); BAL.scale = (max(.62 * f, .01),) * 3; PING[0].location, PING[1].location = (.50, -.4, 1.86), (.45, -.4, 1.76)
        trajeto(t, [(0, (.24, 0, 1.45), 2.65, 2, 3), (m - .32, (.24, 0, 1.45), 2.55, 3, 3), (m, (0, -.3, .80), .62, 0, 0)]); return
    lugar("corpo"); f = w("@faxina"); onda(mix(-1.5, 8.5, rampa(t, f - .1, w("fim") + .25)), 1.0, 1)
    trajeto(t, [(m, (XA, 0, .10), 2.0, 0, 0), (m + .55, (XA, 0, .45), 4.7, 0, 2), (w("fim"), (XA, 0, .35), 4.4, 3, 2)])


def c3(t, w):
    v = w("@varre") - .08
    if t < v:
        lugar("corpo"); o = w("@onda"); est = pulso(t, w("@estômago"), .75); it = pulso(t, w("@intestino"), 1.1); onda(mix(-.8, 6.2, rampa(t, o - .05, v)) if t > o - .05 else -9, 1.15, 1 - suave(t, w("@esvaziam"), w("@esvaziam") + .7))
        if t < o - .05:
            for i in range(8): brilho(f"p{i}", .55 * (est if i == 0 else it), "#FFC24A")
        else:
            for i in range(8): M[f"p{i}"].node_tree.nodes[[n.type for n in M[f"p{i}"].node_tree.nodes].index("BSDF_PRINCIPLED")].inputs["Emission Color"].default_value = (*linear(VERDE), 1)
        trajeto(t, [(0, (XA, 0, .35), 4.4, 3, 2), (w("@esvaziam"), (XA + .05, 0, .12), 3.3, -4, 2), (o, (XA + .05, 0, .10), 3.2, -6, 2), (v, (XA, 0, -.2), 2.7, 2, 0)]); return
    lugar("tubo", [T1]); varre(t - v, mix(-2.2, -1.05, sai(t, v, w("fim"))), t)
    trajeto(t, [(v, (XT - .1, 0, -.12), 3.5, -14, 4), (w("fim"), (XT, 0, -.12), 3.35, -9, 4)])


def varre(dt, xw, t, ar=0., liq=0., ap=.80, corre=0., verde=1.):
    for o in MIG: o.scale = (1,) * 3
    """Anel que aperta em xw e empurra migalhas, liquido e bolhas para a direita."""
    T1.poe(xw, ap, verde); fr = xw + .34 if ap > .3 else -9
    for o, (x, y, h, f) in zip(MIG, MB):
        X = max(x, fr + .03 + .34 * ((f * 7) % 1)); r = float(T1.raio(np.array(X))); z = -r + .07 + h + .02 * abs(sin(t * 9 + f)) * (X > x); m = suave(liq, .3, 1) if X > fr else 0; o.location = (X, mix(y * .5, -.07, m), mix(z, max(z, -.30 + .03 * sin(t * 5 + f)), m)); o.rotation_euler = (0, X * 5, f)
    SU.poe(max(fr - .06, -2.6), 2.6, mix(-.68, -.30, liq), t) if liq > .02 else SU.poe(0, 0, 0, 0)
    for i, (o, (x, y, h, f)) in enumerate(zip(BOL, BB)):
        k = mola(t, ar + i * .035, .4) if ar else 0; X = max(xw + .38, xw + .3 + x * .95); Z = h * .9 + .03 * sin(t * 5 + f)
        if corre > 0 and i % 2 == 0:               # ar escapando pelo aperto, para tras e para frente
            u = (corre * 1.6 + i / 12) % 1; X = xw + mix(-.55, .75, u); Z = .10 * sin(u * 9 + f) * abs(X - xw)
        r = float(T1.raio(np.array(X))); q = o.dimensions.x; Z = max(min(Z, r - .11), -.2 if r > .3 else -r + .06); o.location = (X, y * .4 - .02, Z); e = min(1, r / .22) * max(k, .001); o.scale = (e * (1.3 if r < .25 else 1), e, e)
    som(T1, 0, t)


def c4(t, w):
    lugar("tubo", [T1]); i = w("@isso.") + .1; x = mix(-1.05, .05, suave(t, 0, w("@espremida"))) ; ap = mix(.80, .90, suave(t, w("@espremida"), w("@espremida") + .4)); r = i <= t < i + 1.12
    varre(t, x + (.02 * sin(t * 44) if r else 0), t, w("@ar.") - .1, suave(t, w("@líquido") - .1, w("@líquido") + .5), ap, max(0, t - w("@espremida")))
    som(T1, .20 * pulso(t, i, 1.15), t)
    trajeto(t, [(0, (XT, 0, -.12), 3.35, -9, 4), (w("@espremida"), (XT + .1, 0, -.1), 2.9, 4, 3), (i, (XT + .1, 0, -.1), 2.75, 5, 3), (w("fim"), (XT + .1, 0, -.1), 2.65, 7, 3)])


def c5(t, w):
    lugar("tubo", [T2, T3]); k = mola(t, w("@comida") - .25, .5); s = w("@som"); x = mix(-1.0, .9, rampa(t, .1, w("fim")))
    T3.poe(x, .72); T2.poe(x, .30, 0 if k < .5 else 1); T2.e.scale = (max(k, .001),) * 3
    for o, b0 in zip(CHEIO, CB): d_ = b0.x - x; o.location = b0 + V((.10 * math.exp(-(d_ / .35) ** 2), 0, 0)); o.scale.z = o.scale.x * (.75 - .2 * math.exp(-(d_ / .35) ** 2))
    ver(T2.e, k > .01); SU3.poe(0, 0, 0, 0)
    a = w("@alto"); som(T2, .035 * suave(t, s, s + .2), t); som(T3, mix(.10, .27, suave(t, w("@mais"), a + .1)) * suave(t, s, s + .2), t)
    trajeto(t, [(0, (XT, 0, 0), 4.8, 0, 0), (w("fim"), (XT, 0, 0), 4.8, 0, 0)])


def c6(t, w):
    q, p = w("@Quando") - .1, w("@faxina") - .1
    if t < p:
        lugar("fora"); f = mola(t, w("@fome") - .15, .45); c = w("@come,"); com = t >= q
        for g, l in ((E, 1), (D, -1)): ver(g.raiz, False)
        P.maos_em((-.13, -.36, .66), (.13, -.36, .70))
        if not com:
            rosto(P, "feliz", t, .8, .9); P.cabeca(-14, 4, 6)
            for o in (BAL, *PING): ver(o, f > .02)
            BAL.location = (.60, -.3, 2.16); BAL.scale = (max(.62 * f, .01),) * 3; PING[0].location, PING[1].location = (.50, -.4, 1.86), (.45, -.4, 1.76)
        else:
            m = suave(t, q, c + .05); h = V((0, -.62, 1.0)).lerp(V((.02, -.50, 1.24)), m); mor = pulso(t, c, .3); ver(S2, True); S2.location = (h.x * 1.13, h.y * 1.13 - .15, h.z * 1.13 + .06); S2.rotation_euler = (radians(20), 0, 0)
            P.braco(-1, (h.x - .19, h.y + .05, h.z)); P.braco(1, (h.x + .19, h.y + .05, h.z)); rosto(P, "alegre" if t < c + .12 else "feliz", t, 0, -.5); P.cabeca(-6 + 8 * m, 3, -3)
        trajeto(t, [(0, (.24, 0, 1.45), 2.6, 2, 3), (q, (.24, 0, 1.45), 2.5, 2, 3), (q + .05, (0, 0, 1.42), 2.0, 0, 3), (p, (0, 0, 1.42), 1.85, 0, 3)]); return
    lugar("tubo", [T1]); f = w("@para."); s = 1 - suave(t, f - .05, f + .4); T1.poe(mix(-1.0, -.35, sai(t, p, f + .3)), .80 * s, 1 if s > .35 else 0); SU.poe(-2.6, 2.6, -.30, t)
    for i, (o, (x, y, h, k)) in enumerate(zip(MIG, MB)): u = sai(t, p + i * .05, p + i * .05 + 1.3); X = mix(-3.2 - i * .1, x, u); o.location = (X, y * .5, -.40 + h * 1.4 + .25 * sin(pi * u) + .02 * sin(t * 4 + k)); o.rotation_euler = (0, X * 4, k); o.scale = (1.7,) * 3
    for o in BOL: o.location = (0, 0, -60)
    b = w("@barulho,"); som(T1, .09 * suave(t, b, b + .25) * (.75 + .25 * sin(t * 5)), t)
    trajeto(t, [(p, (XT, 0, -.1), 3.3, -8, 4), (w("fim"), (XT, 0, -.1), 2.95, 5, 3)])


def c7(t, w):
    i, j = w("@é") - .06, w("@Então,") - .12
    if i <= t < j:                               # o corpo trabalhando, enquanto a frase diz isso
        lugar("corpo"); onda(mix(-1, 8, rampa(t, i, j + .2)), 1.1, 0); trajeto(t, [(i, (XA, 0, .30), 4.3, 5, 2), (j, (XA, 0, .10), 3.6, -3, 2)]); return
    lugar("fora"); a, l = w("@avisar:") - .15, w("@limpeza."); g = l + .5; k = suave(t, a, a + .3) * (1 - suave(t, g, g + .3)); d = t >= g; kd = suave(t, g + .1, g + .35)
    rosto(P, "susto" if t > g + .3 else ("alegre" if t > w("@avisar:") else "feliz"), t, .95 * kd, -.3 * kd, d); P.cabeca(-9 + 3 * k, 7 - 4 * kd, -6 + 34 * kd)
    if k > .4: P.mao(-1, "aberta"); P.mao(1, "aberta")
    P.braco(-1, V((-.36, -.16, .62)).lerp(V((-.47, -.30, .98)), k), mao=(-.5, -.3, 1) if k > .4 else None); P.braco(1, V((.36, -.16, .62)).lerp(V((.47, -.30, .98)), k), mao=(.5, -.3, 1) if k > .4 else None)
    rosto(E, "susto" if t > g + .3 else "feliz", t, .9, -.2, d); E.cabeca(-6, 3, mix(14, 30, kd))
    rosto(D, "medo" if d else "feliz", t, -.7 * (1 - kd), -kd, d); D.cabeca(-9 + 16 * kd, -3, mix(-14, -4, kd)); D.raiz.location.x = .74 + (.012 * sin(t * 50) if d else 0)
    ronca(AD, t, g, 1.1)
    trajeto(t, [(0, (0, 0, 1.25), 2.35, 3, 3), (a, (0, 0, 1.25), 2.3, 1, 3), (g, (.02, .2, 1.28), 2.45, -2, 4), (g + .4, (.36, .5, 1.28), 2.7, 2, 4), (w("fim"), (.38, .5, 1.28), 2.6, 3, 4)])


def c8(t, w):
    """Pedido de comentario: encara a camera e aponta para baixo, onde ficam os comentarios."""
    lugar("fora"); a = w("@Ronco") - .12; k = suave(t, a, a + .28); v = suave(t, 0, .22)
    rosto(P, "alegre", t, 0, -.15, t > w("@vídeo.")); P.cabeca(-9 + 5 * k, 6, mix(16, -4, v)); P.mao(1, "aponta" if k > .4 else "solta")
    P.braco(1, V((.36, -.16, .62)).lerp(V((.40, -.42, 1.02 - .05 * sin(max(t - a, 0) * 9) * k)), k), mao=(0, -.25, -1)); P.braco(-1, V((-.36, -.16, .62)))
    rosto(E, "feliz", t, .3, 0); E.cabeca(-6, 3, 6); rosto(D, "feliz", t, -.3, 0); D.cabeca(-6, -3, -6); ronca(AP, t, a, 1.0)
    trajeto(t, [(0, (0, 0, 1.25), 2.55, 0, 3), (w("fim"), (0, 0, 1.25), 2.4, 2, 3)])


Episodio(Path(__file__).parents[1], {"C1": c1, "C2": c2, "C3": c3, "C4": c4, "C5": c5, "C6": c6, "C7": c7, "C8": c8}).rodar()
