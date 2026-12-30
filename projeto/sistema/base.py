"""Base comum dos videos 3D (roda dentro do Blender).
Reaproveita as funcoes e materiais de origem/imagem_modelo.py; acrescenta personagem articulado, camera e render retomavel.
Unidades em metros; camera olha para +Y."""
import ast, math, os, random, shutil, subprocess, sys, time
from math import cos, sin, pi, radians
from pathlib import Path
import bmesh, bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector as V
Vector = V
SIS = Path(__file__).resolve().parent
sys.path.insert(0, str(SIS))
from conf import FF, RAIZ
from tempo import Tempos
FPS = 30
ESCALA, AMOSTRAS, SAIDA = 100, 32, ""
cena = bpy.context.scene
colecao = cena.collection
random.seed(7)
_arv = ast.parse((SIS / "origem/imagem_modelo.py").read_text(encoding="utf8"))
_v2 = ast.parse((SIS / "origem/imagem_modelo_v2.py").read_text(encoding="utf8"))
NOVO = len(bpy.data.materials) < 20
if NOVO:
    for bl in (bpy.data.objects, bpy.data.meshes, bpy.data.lights, bpy.data.cameras):
        for it in list(bl): bl.remove(it)
_def = [n for n in _arv.body if isinstance(n, ast.FunctionDef)]
_mat = [n for n in _arv.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "M"] if NOVO else []
exec(compile(ast.Module(_def + _mat, []), "imagem_modelo", "exec"))
exec(compile(ast.Module([n for n in _v2.body if isinstance(n, ast.FunctionDef) and n.name in ("tipo", "centro", "objetos", "apagar", "mover")], []), "v2", "exec"))
if not NOVO:      # .blend existente: recupera os materiais pelos nomes do dicionario original
    _m = next(n for n in _arv.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "M")
    M = {k.value: bpy.data.materials.get(v.args[0].value) for k, v in zip(_m.value.keys, _m.value.values)}
    if bpy.data.materials.get("seguranca"): M["seguranca"] = bpy.data.materials["seguranca"]


def mat(nome, hexa, rug=.8, metal=0., brilho=0., alfa=1., var=0.):
    M[nome] = material(nome, hexa, rug, metal, brilho, alfa, var)
    return nome


def brilho(nome, forca, cor=None):
    p = next(n for n in M[nome].node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    p.inputs["Emission Strength"].default_value = forca
    if cor:
        p.inputs["Emission Color"].default_value = (*linear(cor), 1)


# ------------------------------------------------------------ tempo
def lim(x, a=0., b=1.): return max(a, min(b, x))
def rampa(t, a, b): return lim((t - a) / (b - a)) if b > a else float(t >= a)
def suave(t, a, b): x = rampa(t, a, b); return x * x * (3 - 2 * x)
def sai(t, a, b): x = rampa(t, a, b); return 1 - (1 - x) ** 3          # desacelera
def entra(t, a, b): x = rampa(t, a, b); return x * x                    # acelera
def mola(t, a, d=.5): x = rampa(t, a, a + d); return 0 if x <= 0 else 1 - math.exp(-6 * x) * cos(9 * x) * (1 - x)   # surge com leve ultrapassagem
def mix(a, b, x): return a + (b - a) * x
def pulso(t, a, d=.6): x = rampa(t, a, a + d); return sin(pi * x)
def treme(t, a, d=.6, f=17): return sin((t - a) * 2 * pi * f / 3) * math.exp(-5 * (t - a) / d) if t >= a else 0.


# ------------------------------------------------------------ objetos
def vazio(nome, pos=(0, 0, 0), pai=None):
    e = bpy.data.objects.new(nome, None); colecao.objects.link(e); e.location = pos
    if pai: e.parent = pai
    return e


def agrupar(nome, objs, pos=(0, 0, 0)):
    """Prende objetos (ja posicionados no mundo) a um controle, sem desloca-los."""
    e = vazio(nome, pos)
    for o in objs:
        if o.parent is None:
            o.parent = e; o.matrix_parent_inverse = Matrix.Translation(-V(pos))
    return e


class Novos:
    """with Novos() as n: ...  -> n.lista tem os objetos criados no bloco."""
    def __enter__(s): s.a = set(bpy.data.objects); s.lista = []; return s
    def __exit__(s, *_): s.lista = [o for o in bpy.data.objects if o not in s.a]


def grupo(nome, pos, fn, *a, **k):
    """Cria objetos com fn (em coordenadas do mundo) e devolve o controle com origem em pos."""
    with Novos() as n: fn(*a, **k)
    return agrupar(nome, n.lista, pos)


def ver(o, sim):
    for x in [o, *o.children_recursive]:
        if x.hide_render == bool(sim): x.hide_render = x.hide_viewport = not sim      # so mexe se mudou: evita recalcular a cena


def centrar(o):
    """Origem no centro da geometria, para escalar/girar no lugar."""
    c = sum((V(k) for k in o.bound_box), V()) / 8
    o.data.transform(Matrix.Translation(-c)); o.location = o.location + c
    return o


def curva(o, pts):
    s = o.data.splines[0]
    if len(s.points) != len(pts):
        o.data.splines.remove(s); s = o.data.splines.new("POLY"); s.points.add(len(pts) - 1)
    s.points.foreach_set("co", np.array([(*p, 1) for p in pts], "f").ravel()); o.data.update_tag()


# ------------------------------------------------------------ personagem articulado
class Pessoa:
    """Protagonista das imagens-modelo com bracos e pernas por IK, rosto com expressoes."""
    def __init__(s, pos=(0, 0, 0), giro=0., escala=1.13, cores=None):
        with Novos() as n: personagem(pos, giro)
        s.obj = n.lista
        s.raiz = next(o for o in n.lista if o.name.startswith("personagem"))
        s.cab = next(o for o in n.lista if o.name.startswith("cabeca_ctrl"))
        s.raiz.scale = (escala,) * 3
        fora = ("br1", "br2", "br3", "br4", "punho", "mao", "mao2", "dedo", "polegar", "perna", "barra", "tenis", "sola")
        for o in [o for o in n.lista if tipo(o) in fora]: bpy.data.objects.remove(o)
        s.obj = [o for o in bpy.data.objects if o in set(n.lista) - set()] if False else [s.raiz, *s.raiz.children_recursive]
        f = lambda t: [o for o in s.cab.children if tipo(o) == t]
        s.olhos = [centrar(o) for o in f("olho")]; s.brilhos = [centrar(o) for o in f("brilho")]
        s.sobr = [centrar(o) for o in f("sobrancelha")]
        s.base = {o: o.location.copy() for o in s.olhos + s.brilhos + s.sobr}
        b = {"sorriso": f("boca")[0]}
        c = s.cab
        b["o"] = pedra("boca_o", (0, -.293, .165), .042, "preto", 3, (1, .4, 1.25), pai=c)
        b["reta"] = tubo("boca_r", [(-.05, -.294, .178), (0, -.302, .176), (.05, -.294, .178)], .012, "cabelo", c)
        b["triste"] = tubo("boca_t", [(-.065, -.286, .158), (-.035, -.297, .177), (0, -.301, .183), (.035, -.297, .177), (.065, -.286, .158)], .012, "cabelo", c)
        aro = [(x / 10 * .085, .2 - (1 - (x / 10) ** 2) * .075) for x in range(-10, 11)]
        ab = vazio("boca_ab", pai=c)
        if "boca_int" not in M: mat("boca_int", "#8F2233", .7)
        torneado("boca_a", [(.001, 0), (.062, .004), (.062, .03)], "boca_int", 24, (0, -.284, .172), (0, -1, 0), pai=ab)
        with Novos() as nb: poligono("dentes", [(-.05, .206), (.05, .206), (.06, .186), (-.06, .186)], (-.319, -.30), "branco"); pedra("lingua", (0, -.311, .133), .028, "coral", 2, (1.25, .3, .6))
        for q in nb.lista: q.parent = ab
        ab.scale = (.95, 1, .72); ab.location = (0, 0, .062); b["aberta"] = ab
        s.bocas = b
        s.bracos, s.pernas = {}, {}
        for l in (-1, 1):
            s.bracos[l] = s._membro("br", .29, .285, (.09, .077), (.077, .067), "moletom", "moletom", l)
            s.pernas[l] = s._membro("pe", .215, .205, (.128, .108), (.108, .094), "calca", "calca", l)
        s.pe()
        s.maos_em((-.36, -.16, .62), (.36, -.16, .62)); s.boca("sorriso"); s.mao(-1, "solta"); s.mao(1, "solta")

    def _membro(s, nome, l1, l2, r1, r2, m1, m2, lado):
        a = vazio(nome + "_a", pai=s.raiz); b = vazio(nome + "_b", pai=s.raiz); m = vazio(nome + "_m", pai=s.raiz)
        for e in (a, b, m): e.rotation_mode = "QUATERNION"
        capsula(nome + "1", (0, 0, 0), (0, 0, l1), *r1, m1, 10, a)
        capsula(nome + "2", (0, 0, 0), (0, 0, l2 - .03), *r2, m2, 10, b)
        d = {"a": a, "b": b, "m": m, "l1": l1, "l2": l2, "dedos": {}}
        if nome == "br":
            torneado("punho", [(.078, 0), (.078, .055)], "moletom2", 10, (0, 0, l2 - .05), pai=b)
            pedra("mao", (0, 0, .075), .083, "pele", 2, (.9, .75, 1), pai=m)
            i = vazio("ap", pai=m); capsula("dedo", (0, -.01, .12), (0, -.015, .26), .026, .022, "pele", 8, i); capsula("dedao", (-.04 * lado, -.02, .07), (-.085 * lado, -.03, .12), .025, .021, "pele", 8, i)
            j = vazio("ab", pai=m)
            for k in range(4): capsula("dd", (-.048 + k * .032, 0, .12), (-.066 + k * .044, -.005, .2 + .015 * (k in (1, 2))), .021, .018, "pele", 7, j)
            capsula("dd", (-.05 * lado, -.02, .06), (-.115 * lado, -.03, .11), .024, .02, "pele", 7, j)
            d["dedos"] = {"aponta": i, "aberta": j}
        else:
            torneado("barra", [(.108, 0), (.108, .06)], "moletom2", 10, (0, 0, l2 - .075), pai=b)
            pedra("tenis", (0, -.07, -.075), .13, "branco", 2, (.82, 1.42, .62), pai=m)
            caixa("sola", (-.105, .105), (-.25, .11), (-.16, -.12), "coral", .02, m)
        return d

    def _ik(s, d, o, alvo, polo, mao=None):
        o, alvo = V(o), V(alvo); v = alvo - o; L = max(min(v.length, (d["l1"] + d["l2"]) * .999), .05); u = v.normalized()
        a = (d["l1"] ** 2 - d["l2"] ** 2 + L * L) / (2 * L); h = math.sqrt(max(d["l1"] ** 2 - a * a, 0))
        p = V(polo); p = (p - u * p.dot(u)); p = p.normalized() if p.length > 1e-4 else V((0, 1, 0))
        cot = o + u * a + p * h; fim = o + u * L
        z = V((0, 0, 1))
        d["a"].location = o; d["a"].rotation_quaternion = z.rotation_difference(cot - o)
        d["b"].location = cot; d["b"].rotation_quaternion = z.rotation_difference(fim - cot)
        d["m"].location = fim
        if mao is not None: d["m"].rotation_quaternion = z.rotation_difference(V(mao))
        elif d["dedos"]: d["m"].rotation_quaternion = z.rotation_difference(fim - cot)

    def braco(s, lado, alvo, polo=None, mao=None):
        """lado -1 = esquerda da tela. alvo = punho, em coordenadas do personagem (altura total ~1,9)."""
        s._ik(s.bracos[lado], (.245 * lado, 0, 1.0), alvo, polo or (lado, .3, -.6), mao)

    def maos_em(s, e, d): s.braco(-1, e); s.braco(1, d)

    def pe(s, e=(-.155, 0, .16), d=(.155, 0, .16), quadril=.56, polo=(0, -1, 0)):
        for l, p in ((-1, e), (1, d)): s._ik(s.pernas[l], (.135 * l, 0, quadril), p, polo)

    def anda(s, fase, passo=.17):
        for l in (-1, 1):
            f = fase * 2 * pi + (pi if l > 0 else 0)
            s._ik(s.pernas[l], (.135 * l, 0, .56), (.145 * l, -passo * cos(f), .16 + .09 * max(0, sin(f))), (0, -1, 0))
        b = .13 * cos(fase * 2 * pi); s.maos_em((-.36, -.1 + b, .62), (.36, -.1 - b, .62))

    def mao(s, lado, modo):
        for k, e in s.bracos[lado]["dedos"].items(): ver(e, k == modo)

    def boca(s, nome):
        for k, o in s.bocas.items(): ver(o, k == nome)

    def olhar(s, dx=0., dz=0., abre=1.):
        for o in s.olhos + s.brilhos:
            o.location = s.base[o] + V((dx * .028, 0, dz * .028)); o.scale.z = max(abre, .06) if o in s.olhos else (1 if abre > .5 else .01)

    def testa(s, alt=0., incl=0.):
        """alt sobe as sobrancelhas; incl>0 = preocupada, <0 = decidida."""
        for o in s.sobr:
            l = 1 if s.base[o].x > 0 else -1
            o.location = s.base[o] + V((0, 0, alt * .05)); o.rotation_euler.y = l * incl * .4

    def cabeca(s, gx=-9., gy=7., gz=-6.): s.cab.rotation_euler = (radians(gx), radians(gy), radians(gz))

    def vida(s, t, seed=0.):
        """Respiracao e piscada. Nunca pisca antes de 1,2 s: o primeiro quadro da cena pode ser a capa."""
        s.raiz.scale.z = s.raiz.scale.x * (1 + .006 * sin(t * 2.6 + seed))
        f = (t - 1.2 + seed * 1.7) % 3.1
        return .08 if t >= 1.2 and f < .1 else 1.

    def expressao(s, nome, t=0.):
        p = s.vida(t)
        cfg = {"feliz": ("sorriso", 1, 0, 0), "alegre": ("aberta", 1, .5, 0), "susto": ("o", 1.35, 1, .3), "medo": ("triste", 1.25, .7, .9),
               "pensa": ("reta", .9, .4, -.25), "neutra": ("reta", 1, 0, 0), "triste": ("triste", .85, 0, .8)}[nome]
        s.boca(cfg[0]); s.olhar(abre=cfg[1] * p); s.testa(cfg[2], cfg[3])


# ------------------------------------------------------------ camera
def montar_camera(dof=.55):
    c = bpy.data.objects.get("camera")
    if not c:
        d = bpy.data.cameras.new("camera"); c = bpy.data.objects.new("camera", d); colecao.objects.link(c)
    d = c.data; d.sensor_fit, d.sensor_height, d.lens = "VERTICAL", 36, 53.5
    d.dof.use_dof = dof > 0; c["dof"] = dof; cena.camera = c; d.clip_start = .05; d.clip_end = 500
    return c


def enquadra(alvo, altura, az=-13.3, el=3.9, tremor=(0, 0)):
    """altura = metros visiveis na vertical, no plano do alvo. az<0 = camera a esquerda; el>0 = de cima."""
    c = cena.camera; d = altura / .673; a, e = radians(az), radians(el)
    p = V(alvo) + d * V((sin(a) * cos(e), -cos(a) * cos(e), sin(e)))
    c.location = p; c.rotation_euler = (V(alvo) - p).to_track_quat("-Z", "Y").to_euler()
    c.location += c.rotation_euler.to_matrix() @ V((tremor[0], tremor[1], 0))
    c.data.dof.focus_distance = d
    if c.get("dof"): c.data.dof.aperture_fstop = max(c["dof"] * 20.6 / d, .3)


def trajeto(t, chaves):
    """chaves: [(t, alvo, altura, az, el), ...] com aceleracao suave entre elas."""
    if t <= chaves[0][0]: k = chaves[0]; return enquadra(*k[1:])
    for a, b in zip(chaves, chaves[1:]):
        if t <= b[0]:
            x = rampa(t, a[0], b[0]); x = x * x * x * (x * (6 * x - 15) + 10)
            return enquadra(V(a[1]).lerp(V(b[1]), x), math.exp(mix(math.log(a[2]), math.log(b[2]), x)), mix(a[3], b[3], x), mix(a[4], b[4], x))
    enquadra(*chaves[-1][1:])


# ------------------------------------------------------------ cenario padrao
def ambiente_base(ceu_cores=None, sol=4.4):
    ceu()
    if ceu_cores:
        r = next(n for n in cena.world.node_tree.nodes if n.type == "VALTORGB").color_ramp
        for e, c in zip(r.elements, ceu_cores): e.color = (*linear(c), 1)
    luz("sol", "SUN", (-7, -15, 10.2), sol, "#FFDDB0", (0, 1.5, 3.2), angle=radians(1.2))
    luz("contraluz", "AREA", (7, -3, 11), 160, "#8FB8FF", (0, 1, 4), size=4)


def parede_lisa(nome, m, x=(-12, 12), z=(-6, 14), y=3.):
    caixa(nome, x, (y, y + .2), z, m, 0)


# ------------------------------------------------------------ render por cena
class Episodio:
    def __init__(s, pasta, cenas):
        s.p = Path(pasta); s.t = Tempos(s.p); s.cenas = cenas
        a = sys.argv[sys.argv.index("--") + 1:]
        s.modo, s.ids = a[0], [c for c in a[1:] if not c.startswith("-")] or list(cenas)
        s.extra = [c for c in a[1:] if c.startswith("-")]

    def rodar(s):
        global ESCALA
        montar_camera() if not cena.camera else montar_camera(cena.camera.get("dof", .55))
        if NOVO: configurar_render()
        e, r = cena.eevee, cena.render
        ajustar(e, taa_render_samples=16, shadow_ray_count=1, shadow_step_count=4, use_raytracing=True)
        r.use_persistent_data = True; r.resolution_percentage = 100
        r.image_settings.compression = 15
        for cid in s.ids: getattr(s, "_" + s.modo)(cid, e, r)

    def _quadro(s, cid, f):
        # todo quadro parte da mesma pose: nada que uma cena moveu sobra para a outra (dois processos dividem os quadros)
        if not hasattr(s, "zero"): s.zero = [(o, o.location.copy(), o.rotation_euler.copy(), o.rotation_quaternion.copy(), o.scale.copy()) for o in bpy.data.objects if o != cena.camera]
        for o, l, e, q, k in s.zero:
            if o.location != l: o.location = l
            if o.rotation_euler != e: o.rotation_euler = e
            if o.rotation_quaternion != q: o.rotation_quaternion = q
            if o.scale != k: o.scale = k
        t = f / FPS; w = lambda ref: s.t.em(cid, ref)
        s.cenas[cid](t, w); bpy.context.view_layer.update()

    def _folha(s, cid, e, r):
        """Folha de contato economica: 8 quadros da cena a 35%."""
        n = 8; d = s.p / "renders/previas" / cid; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
        r.resolution_percentage = 35; e.taa_render_samples = 8
        tot = round(s.t.dur(cid) * FPS)
        qs = [float(x[2:]) for x in s.extra if x.startswith("-t")]
        fs = [round(q * FPS) for q in qs] or [round((i + .5) * tot / n) for i in range(n)]
        for i, f in enumerate(fs):
            s._quadro(cid, f); r.filepath = str(d / f"{i:02d}.png"); bpy.ops.render.render(write_still=True)
        subprocess.run([FF, "-v", "error", "-y", "-i", str(d / "%02d.png"), "-vf", f"tile={len(fs)}x1:padding=6", "-frames:v", "1", str(s.p / "renders/previas" / f"{cid}.png")])
        print("FOLHA", cid, [round(f / FPS, 2) for f in fs], flush=True)

    def _previa(s, cid, e, r):
        """Cena inteira em 360x640, 15 quadros/s: serve para julgar movimento e sincronia antes do render caro."""
        r.resolution_x, r.resolution_y = 360, 640; e.taa_render_samples = 8
        s._sequencia(cid, r, "previa", 2)

    def _modelo(s, cid, e, r):
        """Quadros avulsos em qualidade final: modelo C4 -t5.2"""
        d = s.p / "renders/modelos"; d.mkdir(parents=True, exist_ok=True)
        for x in s.extra:
            if x.startswith("-t"): s._quadro(cid, round(float(x[2:]) * FPS)); r.filepath = str(d / f"{cid}_{x[2:]}.png"); bpy.ops.render.render(write_still=True)

    def _checa(s, cid, e, r):
        """Sem renderizar: mede onde cada peca aparece na tela, 6 vezes por segundo. sistema/sobrepoe.py compara com faixa e legenda."""
        import json; d = s.p / "renders/previas"; d.mkdir(parents=True, exist_ok=True); tot = round(s.t.dur(cid) * FPS); Q = []
        for f in range(3, tot, 5):
            s._quadro(cid, f); c = cena.camera; P = np.array(c.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(), x=1080, y=1920) @ c.matrix_world.inverted()); G = {}
            for o in cena.objects:
                if o.hide_render or o.type not in ("MESH", "CURVE") or o.name.startswith(("fun_", "vin")): continue
                g = o
                while g.parent and g.parent != c: g = g.parent
                q = np.c_[np.array(o.bound_box), np.ones(8)] @ np.array(o.matrix_world).T @ P.T
                if (q[:, 3] <= .05).any(): continue
                x, y = 540 * (1 + q[:, 0] / q[:, 3]), 960 * (1 - q[:, 1] / q[:, 3]); G.setdefault((g.name, g.type), []).append([x.min(), y.min(), x.max(), y.max()])
            Q.append(dict(t=f / FPS, pecas=[[n, k, *np.round([*np.min(v, 0)[:2], *np.max(v, 0)[2:]], 1).tolist()] for (n, k), v in G.items()]))
        (d / f"caixas_{cid}.json").write_text(json.dumps(Q)); print("CHECA", cid, len(Q), "instantes", flush=True)

    def _final(s, cid, e, r): s._sequencia(cid, r, "quadros", 1)

    def _sequencia(s, cid, r, pasta, passo):
        """'-p0/2' = este processo faz os quadros pares e outro, com '-p1/2', os impares. Quadro com a mesma impressao digital de um ja pronto e reaproveitado (ver impressao.py)."""
        import impressao as I
        k, m = next((map(int, x[2:].split("/")) for x in s.extra if x.startswith("-p")), (0, 1))
        d = s.p / "renders" / pasta / cid; d.mkdir(parents=True, exist_ok=True); tot = round(s.t.dur(cid) * FPS); t0 = time.time(); n = u = 0; tq = ti = 0.; ja, dn, erro = I.le(d), I.doadores(d), ""
        try: base = I.fixo()
        except Exception as x: base, erro = None, f"ajustes de render: {x}"
        for i, f in enumerate(range(0, tot, passo)):
            if i % m != k: continue
            q = d / f"{f:04d}.png"; a = time.time(); s._quadro(cid, f); b = time.time(); tq += b - a
            try: imp = I.quadro(base) if base else None
            except Exception as x: imp, erro = None, f"{type(x).__name__}: {x}"
            ti += time.time() - b
            if imp and ja.get(q.stem) == imp: u += 1; continue
            tmp = d / f"_tmp{os.getpid()}.png"
            if imp in dn and dn[imp].exists(): tmp.unlink(missing_ok=True); os.link(dn[imp], tmp); u += 1
            else: r.filepath = str(tmp); bpy.ops.render.render(write_still=True); n += 1
            os.replace(tmp, q)
            if imp: I.anota(d, k, f, imp)
        print(f"{pasta.upper()} {cid} {n} quadros novos e {u} reaproveitados em {time.time() - t0:.0f}s (preparo {tq:.1f}s, impressao {ti:.1f}s)", flush=True)
        if erro: print(f"AVISO {cid}: sem impressao digital, tudo foi renderizado ({erro})", flush=True)
