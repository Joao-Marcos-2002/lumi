"""Pecas prontas, tiradas do video da barriga. Use em vez de reescrever: from pecas import *; materiais() depois de ambiente_base().
  sala()                       reuniao: parede, quadro, mesa, notebooks. SALA = grupo("SALA", (0, 0, 0), sala)
  colega(pos, giro, cores, some, escala)   variante do personagem, com cores proprias e sem os acessorios de `some`
  arcos(pos, r) / ronca(A, t, inicio, dur) arcos de som dos dois lados
  sanduiche(e) / pensamento()  comida e balao de pensamento
  digestivo(x0)                esofago ao colon (BodyParts3D, 6x), silhueta e luzes, centrado em x0; onda(u, forca, cheio) acende de 0 (estomago) a 7 (fim do ileo)
  Tubo(nome, z, R, x0=80) / Suco(T)        intestino em corte: T.poe(xw, aperto), S.poe(x0, x1, nivel, t); use luz propria
Exemplo completo de uso: videos/2026-12_barriga_ronca/cenas/cena.py"""
import bmesh
from mathutils.bvhtree import BVHTree
from base import *; from anatomia import peca, liso
VERDE = "#4FE39B"


def materiais():
    for n, h, r, b in (("sala", "#F2C79A", .9, 0), ("piso_s", "#8B5E4A", .9, 0), ("quadro", "#FBF7EE", .6, .05), ("moldura", "#5A6B7C", .6, 0), ("mesa", "#B9774A", .7, 0), ("som", "#FFC21A", .5, 1.6),
                       ("fundo_d", "#1B1630", .95, 0), ("torso", "#3A2F63", .95, .10), ("colon", "#7C4A63", .55, 0), ("corte", "#F2A08E", .45, .04), ("parede_t", "#C4605E", .42, 0), ("anel", "#4FE39B", .4, .9),
                       ("pao", "#E8B060", .8, 0), ("alface", "#6CBF4B", .7, 0), ("tomate", "#E24B3A", .6, 0), ("queijo", "#FFCE4A", .6, 0), ("nuvem_p", "#FFFFFF", .9, .35),
                       ("suco", "#E2AE48", .15, .08), ("bolha", "#E9FAFF", .1, .55), ("onda_som", "#FFD23A", .4, 2.2)): mat(n, h, r, brilho=b)


def sala():
    caixa("parede", (-7, 7), (3.2, 3.4), (-1, 8), "sala", 0); caixa("chao", (-7, 7), (-7, 3.4), (-.2, 0), "piso_s", 0)
    caixa("mold", (-1.15, 1.15), (3.08, 3.2), (1.75, 3.5), "moldura", .03); caixa("quad", (-1.07, 1.07), (3.04, 3.1), (1.83, 3.42), "quadro", .01)
    for i, a in enumerate((.35, .6, .5, .95)): caixa("barra_g", (-.75 + i * .4, -.5 + i * .4), (3.0, 3.05), (1.95, 1.95 + a), ("moletom", "amarelo", "moletom", "coral")[i], .01)
    caixa("tampo", (-1.7, 1.7), (.75, 1.35), (.80, .88), "mesa", .02)
    for x in (-1.4, 1.4): caixa("pe_m", (x - .06, x + .06), (1.0, 1.1), (0, .8), "mesa", .01)
    for x in (-1.15, 1.15): caixa("note_t", (x - .2, x + .2), (.86, .89), (.89, 1.12), "aco", .01); caixa("note_b", (x - .2, x + .2), (.89, 1.12), (.88, .895), "aco", .005)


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


def arcos(pos, r=.3):
    """Tres arcos de som de cada lado da barriga."""
    e = vazio("arcos", pos); L = []
    for l in (-1, 1):
        for k in range(3):
            R = r + k * .1; a = [radians(x) for x in range(-32, 33, 4)]
            o = tubo("arco", [(l * R * cos(x), 0, R * sin(x)) for x in a], .018, "som", e); L.append((o, k))
    e["n"] = 1; return e, L


def ronca(A, t, a, d=1.0):
    v = a <= t < a + d
    for o, k in A[1]: ver(o, v and t >= a + k * .07); o.scale = (1 + .07 * sin(t * 46 + k * 1.7),) * 3


def sanduiche(e=1.):
    with Novos() as n:
        for z, m, h, x in ((0, "pao", .055, .15), (.055, "alface", .02, .165), (.075, "tomate", .025, .145), (.10, "queijo", .018, .16), (.118, "pao", .065, .15)): caixa("sand", (-x, x), (-x * .8, x * .8), (z, z + h), m, .02)
    s = agrupar("SAND", n.lista, (0, 0, .09)); s.scale = (e,) * 3; return s


def pensamento():
    for x, z, r in ((0, 0, .34), (-.27, -.04, .24), (.27, -.03, .25), (-.12, .17, .24), (.14, .18, .23), (0, -.16, .25)): pedra("nuv", (x, 0, z), r, "nuvem_p", 2, (1, .25, .8))


def torso():
    m = [(0, 1.62), (.055, 1.60), (.06, 1.50), (.10, 1.455), (.19, 1.425), (.225, 1.36), (.215, 1.22), (.175, 1.10), (.16, 1.02), (.175, .92), (.20, .82), (.20, .70)]
    m = [(0, 1.75), (.055, 1.75), *m[2:], (.215, .55), (.215, .3)]; z_ = [a[1] for a in m[1:]]; x_ = [a[0] for a in m[1:]]
    zs = np.linspace(1.75, .3, 90); xs = np.interp(-zs, [-a for a in z_], x_); xs = np.convolve(np.pad(xs, 4, "edge"), np.ones(9) / 9, "valid"); m = [(0, 1.75)] + list(zip(xs, zs))
    poligono("torso", [(x, z) for x, z in m] + [(-x, z) for x, z in reversed(m[1:])], (.10, .13), "torso"); caixa("fun", (-3, 3), (.5, .52), (-2, 4), "fundo_d", 0)


ORDEM = ["FMA7148", "FMA7206", "FMA16981", "FMA16982", "FMA16983", "FMA14964", "FMA14965", "FMA14966"]
def digestivo(x0=40):
    with Novos() as n: torso()
    AN = agrupar("AN", n.lista, (0, 0, 0))
    for i, f in enumerate(ORDEM):
        mat(f"p{i}", "#E27A68", .42); brilho(f"p{i}", 0, VERDE); o = peca(f, f"p{i}"); o.parent = AN; m = o.modifiers.new("s", "SUBSURF"); m.levels = m.render_levels = 1
    for f, m in (("FMA7201", "colon"), ("FMA7131", "colon")): peca(f, m).parent = AN
    _dg = bpy.context.evaluated_depsgraph_get()
    for o in AN.children:                             # grava a suavizacao na malha: nao recalcula a cada quadro
        if o.type == "MESH" and o.modifiers: m_ = bpy.data.meshes.new_from_object(o.evaluated_get(_dg)); o.modifiers.clear(); o.data = m_
    # o fim do ileo entra no ceco e as duas superficies coincidem: apara do ileo o que esta a menos de 0,3 mm do colon ou dentro dele
    _c = next(o for o in AN.children if o.name.startswith("FMA7201")); _b = BVHTree.FromPolygons([v.co for v in _c.data.vertices], [p.vertices[:] for p in _c.data.polygons])
    for o in AN.children:
        if o.type != "MESH" or not {M[k].name for k in ("p5", "p6", "p7")} & {m.name for m in o.data.materials}: continue
        q = bmesh.new(); q.from_mesh(o.data); fora_ = []
        for v in q.verts:
            n = _b.find_nearest(v.co, .012)
            if n[0] is not None and (n[3] < .0003 or (v.co - n[0]).dot(n[1]) < 0): fora_.append(v)
        print("APARA", o.name, len(fora_), "de", len(q.verts)); bmesh.ops.delete(q, geom=fora_, context="VERTS"); q.to_mesh(o.data); q.free()
    AN.scale = (6,) * 3; AN.location = (x0, .6, -6)
    luz("luz_an", "AREA", (x0 - 3, -6, 3), 420, "#FFE9DC", (x0, 0, 0), size=3); luz("contra_an", "AREA", (x0 + 3, 1.5, 2), 160, "#9C8BFF", (x0, 0, 0), size=2)
    return AN


def onda(u, forca=1.1, cheio=0.):
    """u = posicao da onda, de 0 (estomago) a 7 (fim do ileo). cheio = tom do conteudo."""
    for i in range(8):
        x = math.exp(-((u - i) / .62) ** 2); brilho(f"p{i}", forca * x)
        n = next(n for n in M[f"p{i}"].node_tree.nodes if n.type == "BSDF_PRINCIPLED"); a, b, c = (linear(h) for h in ("#EDA493", "#B9552F", VERDE))
        n.inputs["Base Color"].default_value = (*[mix(mix(a[k], b[k], cheio), c[k], .75 * x) for k in range(3)], 1)


class Tubo:
    NX, NA = 150, 28
    def __init__(s, nome, z, R=.62, x=(-2.6, 2.6), x0=80):
        s.z, s.R, s.x = z, R, np.linspace(*x, s.NX); s.e = vazio(nome, (x0, 0, z)); s.me = bpy.data.meshes.new(nome); s.o = bpy.data.objects.new(nome, s.me); colecao.objects.link(s.o); s.o.parent = s.e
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
