"""Pecas comuns: from kit import * depois de ambiente_base(). Exemplos: videos 2026-12_dedos_enrugados, _dor_de_sorvete, _ressonancia.
  tinge/acaso/bate/pinta/junta   cor por quadro, sorteio fixo, pulso arterial, troca de material, une malhas
  Mundos(sol, luzes)             um lugar por vez: m.add(nome, x, objs, forca) e m.usa(nome)
  boneco(m)                      figura de contagem; grade(n, col, x, passo) posiciona
  dedo_ruga(nome, tom)           dedo inteiro, polpa para a camera; enruga(o, 0..1)
  Corte(x0)                      dedo em corte com osso; c.forma(murcha, dobra)
  seta(m)                        ima do hidrogenio, aponta para cima; girar em rotation_euler.y"""
import bmesh
from base import *; from anatomia import peca, liso


def no(n): return next(k for k in M[n].node_tree.nodes if k.type == "BSDF_PRINCIPLED")
def tinge(n, a, b, x): no(n).inputs["Base Color"].default_value = (*[mix(p, q, x) for p, q in zip(linear(a), linear(b))], 1)
def acaso(a, b=0): x = sin(a * 12.9898 + b * 78.233) * 43758.5453; return x - math.floor(x)
def bate(t, f=.02, T=1.):
    x = (t - f) % T; return sin(pi * x / .32) ** 2 if x < .16 else math.exp(-(x - .16) * 4.5)
def pinta(o, m):
    if o.data.materials[0] != M[m]: o.data.materials[0] = M[m]
def junta(nome, objs, m):
    b = bmesh.new(); bpy.context.view_layer.update()
    for o in objs:
        q = o.data.copy(); q.transform(o.matrix_world); b.from_mesh(q); bpy.data.meshes.remove(q); bpy.data.objects.remove(o)
    me = bpy.data.meshes.new(nome); b.to_mesh(me); b.free(); me.materials.clear(); me.materials.append(M[m]); o = bpy.data.objects.new(nome, me); colecao.objects.link(o); return liso(o)
def copia(o, m=None): c = o.copy(); c.data = o.data.copy(); colecao.objects.link(c); m and pinta(c, m); return c


class Mundos:
    """Cada lugar fica num x proprio, com fundo e luz; so um aparece por vez."""
    def __init__(s): s.q = {}; s.sol = next(o for o in bpy.data.objects if o.name.startswith("sol"))
    def add(s, nome, x, objs=(), fundo=None, forca=850):
        L = list(objs)
        if fundo:
            with Novos() as n: caixa("fun_" + nome, (x - 9, x + 9), (3, 3.1), (-9, 9), fundo, 0); luz("lz_" + nome, "AREA", (x - 2.5, -6, 4), forca, "#FFF1E6", (x, 0, 0), size=3); luz("ct_" + nome, "AREA", (x + 3, -2, 3), forca * .2, "#9C8BFF", (x, 0, 0), size=2)
            L += n.lista
        s.q[nome] = (L, not fundo)
    def usa(s, nome):
        for k, (L, _) in s.q.items():
            for o in L: ver(o, k == nome)
        s.sol.data.energy = 4.4 if s.q[nome][1] else 0


def boneco(m):
    with Novos() as n: pedra("b", (0, 0, .30), .115, m, 3); torneado("b", [(.05, -.36), (.17, -.33), (.18, -.10), (.15, .08), (.06, .16)], m, 24)
    return junta("boneco", n.lista, m)
def grade(n, col, x, z, dx, dz): return [(x + (i % col - (col - 1) / 2) * dx, 0, z - (i // col) * dz) for i in range(n)]
def seta(m):
    with Novos() as n: cilindro("s", (0, 0, -.30), (0, 0, .12), .045, m, 14); torneado("s", [(.125, .10), (.001, .36)], m, 20); pedra("s", (0, 0, -.06), .12, m, 3)
    return junta("seta", n.lista, m)


def dedo_ruga(nome, tom, NA=220, NZ=170, base=-3):
    """Raio .27, ponta em z=.565, base em z=-3. Material proprio, para escurecer os sulcos."""
    mt = f"ru_{nome}"; mat(mt, tom, .5); T = M[mt].node_tree; P = no(mt); a, k, x = (T.nodes.new(t) for t in ("ShaderNodeAttribute", "ShaderNodeMath", "ShaderNodeMix"))
    a.attribute_name = "sulco"; k.operation = "MULTIPLY"; k.name = "forca"; k.inputs[1].default_value = 0; x.data_type = "RGBA"; x.inputs[6].default_value = (*linear(tom), 1); x.inputs[7].default_value = (*[c * .30 for c in linear(tom)], 1)
    T.links.new(a.outputs["Fac"], k.inputs[0]); T.links.new(k.outputs[0], x.inputs[0]); T.links.new(x.outputs[2], P.inputs["Base Color"])
    pr = np.array([(.27, min(base, -1.0)), (.27, -.98), (.272, -.9), (.285, -.75), (.265, -.55), (.27, -.1), (.262, .15), (.235, .33), (.18, .46), (.10, .54), (.03, .565), (.001, .566)])
    u = np.r_[0, np.cumsum(np.hypot(*np.diff(pr, axis=0).T))]; q = np.r_[np.linspace(0, u[1], 6)[:-1], np.linspace(u[1], u[-1], NZ - 5)]; r, z = np.interp(q, u, pr[:, 0]), np.interp(q, u, pr[:, 1])
    g = np.ones(9) / 9; r[12:-6] = np.convolve(r, g, "same")[12:-6]; th = np.linspace(-pi, pi, NA, endpoint=False); TH, R = np.meshgrid(th, r); Z = np.meshgrid(th, z)[1]; sm = lambda v, a, b: (lambda x: x * x * (3 - 2 * x))(np.clip((v - a) / (b - a), 0, 1))
    w = sm(Z, -.62, -.30) * sm(np.cos(TH), -.15, .45) * sm(R, .02, .16); p = 5.2 * TH + 1.0 * np.sin(Z * 5.2 + 1.7 * TH) + .55 * np.sin(Z * 11 + 2.6 * TH + 1); s = (1 - np.abs(np.sin(p))) ** 2.2 * w
    co = lambda R: np.stack([R * np.sin(TH), -R * np.cos(TH), Z], -1).reshape(-1, 3).astype("f"); f = [(i * NA + j, i * NA + (j + 1) % NA, (i + 1) * NA + (j + 1) % NA, (i + 1) * NA + j) for i in range(NZ - 1) for j in range(NA)]
    me = bpy.data.meshes.new(nome); me.from_pydata(co(R).tolist(), [], f); o = bpy.data.objects.new(nome, me); colecao.objects.link(o); me.materials.append(M[mt]); me.attributes.new("sulco", "FLOAT", "POINT").data.foreach_set("value", s.ravel().astype("f")); liso(o)
    o.shape_key_add(name="Basis"); o.shape_key_add(name="ruga").data.foreach_set("co", co(R - .055 * s - .012 * w).ravel()); o["mt"] = mt; return o
def enruga(o, k): o.data.shape_keys.key_blocks["ruga"].value = k; M[o["mt"]].node_tree.nodes["forca"].inputs[1].default_value = .85 * k


# ================================================== dedo em corte: ponta para cima, unha a esquerda, polpa a direita
def suaviza(Pt, n=140):
    q = np.array(Pt, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; u = np.linspace(0, s[-1], n); x, z = np.interp(u, s, q[:, 0]), np.interp(u, s, q[:, 1]); k = np.ones(13) / 13
    for _ in range(3): x, z = (np.convolve(np.r_[2 * a[0] - a[6:0:-1], a, 2 * a[-1] - a[-2:-8:-1]], k, "valid") for a in (x, z))
    return x, z
PERFIL = [(-.78, -4.2), (-.78, -2.2), (-.80, -1.0), (-.74, -.4), (-.76, .3), (-.72, .9), (-.60, 1.35), (-.25, 1.62), (.18, 1.58), (.58, 1.28), (.82, .75), (.88, .2), (.80, -.4), (.68, -.92), (.80, -1.5), (.86, -2.4), (.84, -4.2)]
class Corte:
    def __init__(s, x0, pele="pele_d", miolo="tecido_d", unha="unha_d"):
        s.x, s.z = suaviza(PERFIL, 420); dx, dz = np.gradient(s.x), np.gradient(s.z); L = np.hypot(dx, dz); s.nx, s.nz = -dz / L, dx / L; s.u = np.r_[0, np.cumsum(np.hypot(np.diff(s.x), np.diff(s.z)))]
        S = lambda v, a, b: (lambda x: x * x * (3 - 2 * x))(np.clip((v - a) / (b - a), 0, 1)); s.w = S(s.z, -.85, -.35) * S(s.x, .05, .5); s.raiz = vazio("CORTE", (x0, 0, 0)); s.m = []
        for m, y0, y1 in ((pele, 0, .5), (miolo, -.03, .1)):
            n = len(s.x); me = bpy.data.meshes.new(m); me.from_pydata([(0, y0, 0)] * n + [(0, y1, 0)] * n, [], [tuple(range(n))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]); o = bpy.data.objects.new(m, me); colecao.objects.link(o); me.materials.append(M[m]); o.parent = s.raiz; s.m.append((me, y0, y1))
        x, z, ii = s.x, s.z, [i for i in range(420) if 0 < s.z[i] < 1.32 and s.x[i] < -.3]; e = np.sin(np.linspace(.35, 2.5, len(ii))) * .10
        with Novos() as q: poligono("unha", [(x[i] + s.nx[i] * k, z[i] + s.nz[i] * k) for i, k in zip(ii, e)] + [(x[i] - s.nx[i] * .02, z[i] - s.nz[i] * .02) for i in reversed(ii)], (-.06, .45), unha)
        for o in q.lista: o.parent = s.raiz
        s.ossos(x0); s.forma()
    def forma(s, murcha=0., dobra=0.):
        r = np.sin(s.u * 2 * pi / .40)
        for (me, y0, y1), of, am in zip(s.m, (0, .10), (1, .75)):
            k = s.w * (-.20 * murcha + dobra * am * (.055 * r + .01)); X, Z = s.x + s.nx * (k - of), s.z + s.nz * (k - of); n = len(X); v = np.empty((2 * n, 3), "f"); v[:n, 0] = v[n:, 0] = X; v[:n, 2] = v[n:, 2] = Z; v[:n, 1] = y0; v[n:, 1] = y1; me.vertices.foreach_set("co", v.ravel()); me.update()
    def ossos(s, x0):
        """Falanges do BodyParts3D no plano do corte: eixo longo em z, dorso para a esquerda, achatadas em y."""
        A, B = peca("FMA24460", "osso"), peca("FMA24455", "osso"); va, vb = (np.array([v.co[:] for v in o.data.vertices]) for o in (A, B)); d = va.mean(0) - vb.mean(0)
        def eixo(v): w = np.linalg.svd(v - v.mean(0), full_matrices=False)[2]; return w[0] * np.sign(w[0] @ d)
        za, zb = eixo(va), eixo(vb); palma = za - (za @ zb) * zb
        for o, v, z, alto, zc in ((A, va, za, 1.95, .10), (B, vb, zb, 2.5, -2.22)):
            x = palma - (palma @ z) * z; x /= np.linalg.norm(x); y = np.cross(z, x); q = (v - v.mean(0)) @ np.array([x, y, z]).T; q = (q - (q.max(0) + q.min(0)) / 2) * alto / np.ptp(q[:, 2]); q[:, 1] *= .3
            o.data.vertices.foreach_set("co", q.astype("f").ravel()); o.data.update(); o.parent = s.raiz; o.location = (-.06, -.02, zc); liso(o, 2)
def linha(pts, y=-.10, n=70, x0=0.): x, z = suaviza(pts, n); return [(x0 + a, y, b) for a, b in zip(x, z)]
def nalinha(L, u): i = lim(u) * (len(L) - 1); a = int(i); b = min(a + 1, len(L) - 1); return V(L[a]).lerp(V(L[b]), i - a)


class Mao:
    """Mao grande de costas para a camera, dedos para cima, com juntas. lado=1: polegar para +x (mao esquerda vista pelo dono). Pulso em z=-1.1, ponta em ~1.1.
    dobra(i, a, b) curva o dedo i (0 = indicador) para a palma; estica(i, u) afasta a falange; ponto(i) = junta no mundo."""
    def __init__(s, nome, m="pele", unha="unha", lado=1, pai=None, base=-1.15, polegar=34):
        s.raiz = vazio(nome, pai=pai); s.f = []; s.l = lado; r = s.raiz
        with Novos() as n: torneado("palma", [(.20, -.70), (.27, -.55), (.36, -.30), (.395, -.02), (.39, .20), (.33, .34), (.18, .41), (.001, .42)], m, 32); capsula("pulso", (0, 0, base), (0, 0, -.50), .21, .22, m, 20)
        for o in n.lista: o.parent = r; liso(o); o.scale.y = .42 if o.name.startswith("palma") else .72
        for x, L, z in ((.275, .66, .26), (.095, .76, .32), (-.09, .70, .29), (-.27, .52, .20)):
            k = vazio("k", (x * lado, 0, z), r); k.rotation_euler.y = x * lado * .22; capsula("fa", (0, 0, 0), (0, 0, L * .52), .100, .088, m, 14, k); j = vazio("j", (0, 0, L * .52), k); capsula("fb", (0, 0, 0), (0, 0, L * .48), .090, .074, m, 14, j)
            pedra("un", (0, -.066, L * .50), .062, unha, 3, (.82, .35, 1.1), pai=j); s.f.append((k, j, k.location.copy(), L))
        p = vazio("pol", (.30 * lado, -.02, -.28), r); p.rotation_euler = (0, radians(polegar) * lado, 0); capsula("fa", (0, 0, 0), (0, 0, .36), .125, .10, m, 14, p); q = vazio("pj", (0, 0, .36), p); q.rotation_euler.y = -radians(14) * lado; capsula("fb", (0, 0, 0), (0, 0, .27), .10, .08, m, 14, q); pedra("un", (0, -.07, .27), .062, unha, 3, (.82, .35, 1.1), pai=q); s.p = (p, q); [liso(o) for o in r.children_recursive if o.type == "MESH"]
    def dobra(s, i, a, b=None): k, j, _, _ = s.f[i]; k.rotation_euler.x = -radians(a); j.rotation_euler.x = -radians(a if b is None else b)
    def estica(s, i, u): k, _, l, _ = s.f[i]; k.location = l + V((0, 0, u))
    def ponto(s, i, z=.0): return s.f[i][0].matrix_world @ V((0, 0, z))
    def grossa(s, e):
        for k, j, _, _ in s.f: k.scale = (e, e, 1)


class Raios:
    """Riscos em volta de um ponto, de frente para a camera; bate(t, a) acende por 0,35 s."""
    def __init__(s, nome, m, n=8, r=.2, L=.16, g=.022):
        s.e = vazio(nome); s.o = []
        for i in range(n): a = 2 * pi * (i + .5) / n; o = tubo("raio", [(r * cos(a), 0, r * sin(a)), ((r + L) * cos(a), 0, (r + L) * sin(a))], g, m, s.e); s.o.append(o)
    def bate(s, t, a, pos, esc=1., d=.35):
        x = (t - a) / d; ver(s.e, -.02 <= x < 1); s.e.location = pos; s.e.scale = (esc * (.8 + .5 * sai(x, 0, 1)),) * 3 if x < 1 else (.001,) * 3
