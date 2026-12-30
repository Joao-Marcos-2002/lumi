"""Corpo por dentro: superficies lisas e pecas do BodyParts3D. Roda no Blender, depois de 'from base import *'.
BodyParts3D, (c) The Database Center for Life Science licensed under CC Attribution 4.0 International."""
import base, csv
from base import *
from conf import RAIZ
ANAT = RAIZ / "assets_compartilhados/anatomia/bodyparts3d"
for _n, _h, _r in (("tecido", "#D9705F", .5), ("mucosa", "#F0958A", .32), ("osso", "#F0E3C8", .6), ("fluido", "#C9202F", .18)):
    if _n not in base.M:
        base.mat(_n, _h, _r); _p = next(n for n in base.M[_n].node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        if _n != "osso": _p.inputs["Subsurface Weight"].default_value = .15; _p.inputs["Subsurface Radius"].default_value = (.02, .008, .005)


def liso(o, sub=0):
    """Tira o facetado de uma malha organica."""
    o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons)); o.data.update()
    if sub: m = o.modifiers.new("sub", "SUBSURF"); m.levels = m.render_levels = sub
    return o


def peca(fma, m="tecido", altura=None, pos=None, malha=1.):
    """Carrega um conceito FMA (ex.: 'FMA7088') como um objeto. Sem 'altura', fica em metros na posicao do corpo;
    com 'altura', e centrada em 'pos' e escalada. Frente do corpo = -Y (camera); lado direito do corpo = esquerda da tela."""
    arq = ANAT / "pecas" / f"{fma}.npz"
    if not arq.exists(): raise SystemExit(f"{fma} nao convertida: rode ferramentas/anatomia_importar.py {fma}")
    d = np.load(arq); me = bpy.data.meshes.new(fma); v = d["v"].astype("f") / 1000
    if altura: v = (v - (v.min(0) + v.max(0)) / 2) * altura / np.ptp(v[:, 2])
    me.from_pydata(v.tolist(), [], d["f"].tolist()); me.validate(); o = bpy.data.objects.new(fma, me); base.colecao.objects.link(o); me.materials.append(base.M[m])
    if malha < 1: k = o.modifiers.new("dec", "DECIMATE"); k.ratio = malha
    if pos: o.location = pos
    return liso(o)
