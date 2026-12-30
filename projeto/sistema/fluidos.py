"""Liquidos e fluxos em corte (plano XZ): malhas refeitas por quadro, sem simulacao."""
from base import *

def arco(c, r, a0, a1, n=16):
    return [(c[0] + r * cos(radians(a0 + (a1 - a0) * k / n)), c[1] + r * sin(radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]

class Rota:
    """Caminho denso. em(s) -> (x, z, angulo). lado(s, h) -> ponto deslocado (h>0 = direita do sentido)."""
    def __init__(s, P, passo=.03):
        q = [P[0]]
        for a, b in zip(P, P[1:]):
            n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / passo))
            q += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(1, n + 1)]
        q = [p for i, p in enumerate(q) if i == 0 or math.hypot(p[0] - q[i - 1][0], p[1] - q[i - 1][1]) > 1e-5]
        s.p = np.array(q); d = np.diff(s.p, axis=0); s.s = np.concatenate([[0], np.cumsum(np.hypot(*d.T))]); s.L = s.s[-1]
        t = np.gradient(s.p, axis=0); s.a = np.unwrap(np.arctan2(t[:, 1], t[:, 0]))
    def em(s, u): return tuple(float(np.interp(u, s.s, k)) for k in (s.p[:, 0], s.p[:, 1], s.a))
    def lado(s, u, h): x, z, a = s.em(u); return (x + h * sin(a), z - h * cos(a))
    def perto(s, x, z): return float(s.s[np.argmin((s.p[:, 0] - x) ** 2 + (s.p[:, 1] - z) ** 2)])
    def parede(s, h, u0=0, u1=None, n=80):
        return [s.lado(u, h) for u in np.linspace(u0, s.L if u1 is None else u1, n)]
    def faixa(s, u0, u1, h0, h1, n=70):
        """Quadrilateros entre u0 e u1, na largura h0..h1."""
        if u1 - u0 < .004: return []
        us = np.linspace(u0, u1, max(2, int(n * (u1 - u0) / s.L) + 2))
        return [[s.lado(a, h0), s.lado(b, h0), s.lado(b, h1), s.lado(a, h1)] for a, b in zip(us, us[1:])]

def fatias(F):
    """[(z, x_esq, x_dir), ...] -> quadrilateros."""
    return [[(a[1], a[0]), (a[2], a[0]), (b[2], b[0]), (b[1], b[0])] for a, b in zip(F, F[1:])]

def corta(Q, nivel, cima=False, incl=0., x0=0.):
    """Recorta poligonos convexos por z <= nivel (ou >=), com inclinacao."""
    out = []; f = lambda p: (p[1] - nivel - incl * (p[0] - x0)) * (-1 if cima else 1)
    for q in Q:
        r = []
        for a, b in zip(q, q[1:] + q[:1]):
            fa, fb = f(a), f(b)
            if fa <= 0: r.append(a)
            if fa * fb < 0: k = fa / (fa - fb); r.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k))
        if len(r) > 2: out.append(r)
    return out

class Liquido:
    def __init__(s, nome, m, y=(0, .5)):
        s.me = bpy.data.meshes.new(nome); s.o = bpy.data.objects.new(nome, s.me); colecao.objects.link(s.o); s.m = m; s.y = y; s.me.materials.append(M[m])
    def poe(s, Q):
        v, f = [], []
        for q in Q:
            A = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1]))
            if abs(A) < 1e-7: continue
            if A < 0: q = q[::-1]
            n, i = len(q), len(v); v += [(x, s.y[0], z) for x, z in q] + [(x, s.y[1], z) for x, z in q]
            f.append(tuple(range(i, i + n))); f += [(i + (k + 1) % n, i + k, i + n + k, i + n + (k + 1) % n) for k in range(n)]
        s.me.clear_geometry(); s.me.from_pydata(v, [], f); s.me.update()

class Graos:
    """Conjunto de pecas pequenas (gotas, riscos, setas de calor) posicionadas a cada quadro."""
    def __init__(s, n, cria):
        s.o = [cria(i) for i in range(n)]; s.b = [o.scale.copy() for o in s.o]; s.some()
    def some(s):
        for o in s.o: o.location = (0, 0, -60)
    def poe(s, i, pos, esc=1., ang=None):
        o = s.o[i]; o.location = pos; o.scale = s.b[i] * max(esc, .001)
        if ang is not None: o.rotation_euler = (0, -ang, 0)
    def corre(s, rota, fase, u0, u1, y=-.03, h=0., esc=1., desvio=.05):
        """Distribui as pecas ao longo de u0..u1, avancando com a fase (m); encolhe nas pontas."""
        D = u1 - u0
        if D < .05 or esc <= 0: return s.some()
        for i in range(len(s.o)):
            k = (i / len(s.o) + fase / D) % 1; u = u0 + k * D; j = h + desvio * sin(i * 2.4)
            x, z = rota.lado(u, j); s.poe(i, (x, y, z), esc * min(1, 8 * k, 8 * (1 - k)), rota.em(u)[2])
