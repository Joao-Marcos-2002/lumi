"""Imagem-modelo do piloto: elevador em corte lateral (quadro unico, 1080x1920).

Uso: blender --background --factory-startup --python-exit-code 1 \
     --python imagem_modelo.py -- <saida.png> [escala%] [amostras] [arquivo.blend]

Unidades em metros. Camera olha para +Y; o plano do corte fica em y = 0.
"""
import math
import random
import sys
import time

import bmesh
import bpy
from mathutils import Matrix, Vector

args = sys.argv[sys.argv.index("--") + 1:]
SAIDA = args[0]
ESCALA = int(args[1]) if len(args) > 1 else 100
AMOSTRAS = int(args[2]) if len(args) > 2 else 128
BLEND = args[3] if len(args) > 3 else None
random.seed(7)

for bloco in (bpy.data.objects, bpy.data.meshes, bpy.data.lights, bpy.data.cameras):
    for item in list(bloco):
        bloco.remove(item)
cena = bpy.context.scene
colecao = cena.collection


# ------------------------------------------------------------------ materiais
def linear(hexa):
    canais = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in canais)


def material(nome, hexa, rug=0.82, metal=0.0, brilho=0.0, alfa=1.0, variacao=0.0):
    """Material fosco unico, com variacao tonal opcional em larga escala."""
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nos, liga = m.node_tree.nodes, m.node_tree.links
    p = next(n for n in nos if n.type == "BSDF_PRINCIPLED")
    cor = (*linear(hexa), 1)
    p.inputs["Base Color"].default_value = cor
    p.inputs["Roughness"].default_value = rug
    p.inputs["Metallic"].default_value = metal
    p.inputs["Specular IOR Level"].default_value = 0.3
    p.inputs["Emission Color"].default_value = cor
    p.inputs["Emission Strength"].default_value = brilho
    p.inputs["Alpha"].default_value = alfa
    if alfa < 1:
        m.surface_render_method = "BLENDED"
    if variacao:
        coord = nos.new("ShaderNodeNewGeometry")
        ruido = nos.new("ShaderNodeTexNoise")
        ruido.inputs["Scale"].default_value = 1.3
        rampa = nos.new("ShaderNodeValToRGB")
        rampa.color_ramp.elements[0].position = 0.35
        rampa.color_ramp.elements[1].position = 0.65
        rampa.color_ramp.elements[0].color = tuple(c * (1 - variacao) for c in cor[:3]) + (1,)
        rampa.color_ramp.elements[1].color = tuple(min(1, c * (1 + variacao)) for c in cor[:3]) + (1,)
        liga.new(coord.outputs["Position"], ruido.inputs["Vector"])
        liga.new(ruido.outputs[0], rampa.inputs[0])
        liga.new(rampa.outputs[0], p.inputs["Base Color"])
    return m


M = {
    "corte": material("corte_concreto", "#EAD9BC", 0.9),
    "poco": material("poco", "#2B4F6B", 0.9, variacao=0.12),
    "poco_junta": material("poco_junta", "#1E3A52", 0.9),
    "maquinas": material("casa_maquinas", "#386A80", 0.9, variacao=0.08),
    "parede": material("parede", "#E3A27A", 0.9, variacao=0.05),
    "rodape": material("rodape", "#B9543F", 0.85),
    "piso": material("piso", "#C9B08C", 0.8),
    "piso2": material("piso_claro", "#DAC5A2", 0.8),
    "grafite": material("grafite", "#3B4352", 0.55, 0.3),
    "aco": material("aco", "#8796A5", 0.45, 0.45),
    "aco_claro": material("aco_claro", "#C6CED4", 0.5, 0.3),
    "amarelo": material("amarelo", "#FFB800", 0.55, brilho=0.10),
    "ambar": material("ambar", "#D98A00", 0.6),
    "cabo": material("cabo_destaque", "#FFBE0A", 0.5, brilho=0.28),
    "coral": material("coral", "#E4493A", 0.65),
    "verde_motor": material("motor", "#1E8C86", 0.6),
    "madeira": material("madeira", "#C98A50", 0.75, variacao=0.08),
    "madeira2": material("madeira_escura", "#9A5E35", 0.8),
    "cabine_piso": material("cabine_piso", "#54433F", 0.85),
    "luz": material("luz_quente", "#FFE2AE", brilho=7),
    "luz_verde": material("led_verde", "#48F0A0", brilho=4),
    "luz_coral": material("led_coral", "#FF5A48", brilho=4),
    "tela": material("tela", "#5CD6F2", brilho=2.2),
    "vidro": material("vidro", "#A8DCE8", 0.15, alfa=0.22),
    "porta": material("porta", "#8C4E3A", 0.75),
    "porta2": material("porta_detalhe", "#74351F", 0.8),
    "pele": material("pele", "#C98457", 0.75),
    "blush": material("blush", "#C9604A", 0.8),
    "cabelo": material("cabelo", "#3A2430", 0.7),
    "moletom": material("moletom", "#16A79C", 0.85),
    "moletom2": material("moletom_escuro", "#0E7F7A", 0.85),
    "calca": material("calca", "#34385E", 0.85),
    "branco": material("branco", "#F6F1E6", 0.7),
    "preto": material("preto", "#100E14", 0.25),
    "terra": material("terra", "#8A5A44", 0.95, variacao=0.10),
    "terra2": material("terra_funda", "#5B3B38", 0.95, variacao=0.10),
    "pedra": material("pedra", "#B08A72", 0.95),
    "grama": material("grama", "#6E9E4C", 0.95, variacao=0.10),
    "folha": material("folha", "#3E8E55", 0.9),
    "folha2": material("folha_clara", "#62A853", 0.9),
    "tronco": material("tronco", "#6B4030", 0.9),
    "vaso": material("vaso", "#F0E3CC", 0.8),
    "cidade": material("cidade", "#7FA6BA", 1.0),
    "cidade2": material("cidade_longe", "#9DBFCB", 1.0),
    "nuvem": material("nuvem", "#FFE9D8", 1.0, brilho=0.25),
}


# ------------------------------------------------------------------ geometria
def objeto(nome, malha, mat, chanfro=0.0, pai=None):
    o = bpy.data.objects.new(nome, malha)
    colecao.objects.link(o)
    malha.materials.append(M[mat])
    if chanfro:
        b = o.modifiers.new("chanfro", "BEVEL")
        b.width, b.segments, b.limit_method = chanfro, 2, "ANGLE"
    if pai:
        o.parent = pai
    return o


def de_bmesh(nome, bm, mat, chanfro=0.0, pai=None):
    malha = bpy.data.meshes.new(nome)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(malha)
    bm.free()
    return objeto(nome, malha, mat, chanfro, pai)


def caixa(nome, x, y, z, mat, chanfro=0.015, pai=None):
    """Caixa por limites: x=(min,max), y=(min,max), z=(min,max)."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    dim = [b - a for a, b in (x, y, z)]
    for v in bm.verts:
        v.co = Vector((sum(x) / 2 + v.co.x * dim[0], sum(y) / 2 + v.co.y * dim[1],
                       sum(z) / 2 + v.co.z * dim[2]))
    return de_bmesh(nome, bm, mat, min(chanfro, min(dim) * 0.3), pai)


def torneado(nome, perfil, mat, lados=12, pos=(0, 0, 0), eixo=(0, 0, 1), chanfro=0.0, pai=None):
    """Solido de revolucao: perfil = [(raio, altura), ...] ao longo do eixo."""
    bm = bmesh.new()
    aneis = [[bm.verts.new((r * math.cos(2 * math.pi * i / lados),
                            r * math.sin(2 * math.pi * i / lados), h)) for i in range(lados)]
             for r, h in perfil]
    for a, b in zip(aneis, aneis[1:]):
        for i in range(lados):
            j = (i + 1) % lados
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(list(reversed(aneis[0])))
    bm.faces.new(aneis[-1])
    giro = Vector((0, 0, 1)).rotation_difference(Vector(eixo)).to_matrix().to_4x4()
    bm.transform(Matrix.Translation(pos) @ giro)
    return de_bmesh(nome, bm, mat, chanfro, pai)


def cilindro(nome, p0, p1, raio, mat, lados=12, chanfro=0.0, pai=None, raio2=None):
    p0, p1 = Vector(p0), Vector(p1)
    comp = (p1 - p0).length
    return torneado(nome, [(raio, 0), (raio2 or raio, comp)], mat, lados, p0, p1 - p0, chanfro, pai)


def capsula(nome, p0, p1, r0, r1, mat, lados=10, pai=None):
    p0, p1 = Vector(p0), Vector(p1)
    c = (p1 - p0).length
    perfil = [(r0 * .55, -r0 * .75), (r0 * .92, -r0 * .35), (r0, 0), (r1, c),
              (r1 * .92, c + r1 * .35), (r1 * .55, c + r1 * .75)]
    return torneado(nome, perfil, mat, lados, p0, p1 - p0, pai=pai)


def pedra(nome, pos, raio, mat, sub=2, escala=(1, 1, 1), ruido=0.0, pai=None, giro=0.0):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=raio)
    for v in bm.verts:
        v.co *= 1 + random.uniform(-ruido, ruido)
        v.co = Vector((v.co.x * escala[0], v.co.y * escala[1], v.co.z * escala[2]))
    bm.transform(Matrix.Translation(pos) @ Matrix.Rotation(giro, 4, "Z"))
    return de_bmesh(nome, bm, mat, pai=pai)


def tubo(nome, pontos, raio, mat, pai=None, lados=3):
    c = bpy.data.curves.new(nome, "CURVE")
    c.dimensions = "3D"
    c.bevel_depth, c.bevel_resolution, c.use_fill_caps = raio, lados, True
    s = c.splines.new("POLY")
    s.points.add(len(pontos) - 1)
    for ponto, co in zip(s.points, pontos):
        ponto.co = (*co, 1)
    c.materials.append(M[mat])
    o = bpy.data.objects.new(nome, c)
    colecao.objects.link(o)
    if pai:
        o.parent = pai
    return o


def poligono(nome, pontos, y, mat):
    """Face plana no plano xz, usada nas camadas do solo."""
    bm = bmesh.new()
    frente = [bm.verts.new((x, y[0], z)) for x, z in pontos]
    fundo = [bm.verts.new((x, y[1], z)) for x, z in pontos]
    bm.faces.new(frente)
    bm.faces.new(list(reversed(fundo)))
    n = len(pontos)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((frente[i], fundo[i], fundo[j], frente[j]))
    return de_bmesh(nome, bm, mat)


def texto(nome, frase, pos, tamanho, mat, rot=(math.pi / 2, 0, 0)):
    c = bpy.data.curves.new(nome, "FONT")
    c.body, c.size, c.extrude = frase, tamanho, 0.012
    c.align_x, c.align_y = "CENTER", "CENTER"
    try:
        c.font = bpy.data.fonts.load(r"C:\Windows\Fonts\seguibl.ttf", check_existing=True)
    except RuntimeError:
        pass
    c.materials.append(M[mat])
    o = bpy.data.objects.new(nome, c)
    o.location, o.rotation_euler = pos, rot
    colecao.objects.link(o)
    return o


# ------------------------------------------------------------------ medidas
PE = 3.2                       # altura entre pisos
FUNDO = 2.6                    # profundidade do predio
XE, XD = -2.75, 1.35           # faces internas do poco
TETO = 6.4                     # laje da casa de maquinas
TOPO = 9.25                    # laje de cobertura
X_CAB, Z_CAB = 0.0, 1.35       # eixo e piso da cabine
L_CAB, H_CAB = 1.13, 2.55      # meia largura e altura da cabine
X_CP, Z_CP = -2.2, 3.15        # contrapeso: eixo e base
Y_CABO = 1.2


def predio():
    # fundos dos ambientes
    caixa("fundo_poco", (XE, XD), (FUNDO, FUNDO + .2), (-1.6, TETO), "poco")
    for i in range(-2, 10):
        caixa("junta", (XE, XD), (FUNDO - .015, FUNDO), (i * .72, i * .72 + .035), "poco_junta", 0)
    for i in range(-2, 9):
        for x in ((-1.9, -.4, 1.05) if i % 2 else (-2.4, -1.1, .4)):
            caixa("junta_v", (x, x + .03), (FUNDO - .015, FUNDO), (i * .72, (i + 1) * .72), "poco_junta", 0)
    caixa("fundo_maquinas", (XE, 6), (FUNDO, FUNDO + .2), (TETO, TOPO), "maquinas")
    for z in (0, PE):
        caixa("fundo_andar", (XD, 6), (FUNDO, FUNDO + .2), (z, z + PE), "parede")
        caixa("rodape", (XD + .2, 6), (FUNDO - .05, FUNDO), (z + .02, z + .8), "rodape", .01)
        caixa("friso", (XD + .2, 6), (FUNDO - .08, FUNDO), (z + .8, z + .87), "corte", .01)
    # lajes e paredes cortadas
    caixa("parede_esq", (XE - .24, XE), (0, FUNDO + .2), (-1.85, TOPO), "corte", .025)
    for z, e in ((0, .22), (PE, .22)):
        caixa("laje", (XD, 6), (0, FUNDO), (z - e, z), "corte", .025)
        caixa("piso", (XD + .2, 6), (.04, FUNDO), (z, z + .03), "piso", .005)
        for i in range(8):
            for j in range(4):
                if (i + j) % 2:
                    x, y = XD + .2 + i * .62, .04 + j * .64
                    caixa("ladrilho", (x, x + .6), (y, y + .62), (z + .03, z + .042), "piso2", .004)
    caixa("laje_maquinas", (XE - .24, 6), (-.03, FUNDO), (TETO - .26, TETO), "corte", .025)
    caixa("cobertura", (XE - .45, 6), (-.12, FUNDO + .4), (TOPO, TOPO + .24), "corte", .03)
    caixa("platibanda", (XE - .45, 6), (FUNDO + .2, FUNDO + .4), (TOPO + .24, TOPO + .6), "corte", .03)
    # parede entre poco e andares: porta na parte baixa, parede acima
    for z in (0, PE):
        caixa("parede_poco", (XD, XD + .2), (0, FUNDO), (z + 2.35, z + PE - .22), "corte", .02)
        caixa("porta_pav", (XD + .03, XD + .09), (.02, 1.32), (z + .03, z + 2.28), "aco", .012)
        caixa("porta_pav2", (XD + .12, XD + .18), (1.26, FUNDO - .02), (z + .03, z + 2.28), "aco_claro", .012)
        caixa("trilho_porta", (XD, XD + .2), (0, FUNDO), (z + 2.27, z + 2.36), "coral", .015)
        caixa("soleira", (XD - .05, XD + .22), (0, FUNDO), (z - .03, z + .035), "grafite", .01)
    # fundo do poco
    caixa("parede_fosso", (XD, XD + .2), (0, FUNDO), (-1.85, -.22), "corte", .02)
    caixa("laje_fosso", (XE - .24, XD + .2), (0, FUNDO), (-1.87, -1.6), "corte", .025)


def andares():
    for z, num in ((0, "T"), (PE, "1")):
        # porta do apartamento
        x = 2.75
        caixa("moldura", (x - .08, x + 1.08), (FUNDO - .07, FUNDO), (z, z + 2.22), "corte", .015)
        caixa("folha", (x, x + 1), (FUNDO - .11, FUNDO - .03), (z + .04, z + 2.14), "porta", .015)
        for a, b in ((.25, .95), (1.12, 1.95)):
            caixa("almofada", (x + .16, x + .84), (FUNDO - .135, FUNDO - .1), (z + a, z + b), "porta2", .02)
        pedra("macaneta", (x + .12, FUNDO - .17, z + 1.02), .045, "amarelo", 1)
        # placa do andar
        caixa("placa", (4.0, 4.4), (FUNDO - .06, FUNDO), (z + 1.45, z + 1.85), "grafite", .05)
        texto("numero", num, (4.2, FUNDO - .07, z + 1.645), .32, "branco")
        # luminaria de teto
        cilindro("fio_lum", (2.45, 1.3, z + PE - .22), (2.45, 1.3, z + PE - .5), .015, "grafite", 6)
        torneado("cupula", [(.3, 0), (.27, .05), (.09, .2), (.05, .24)], "coral", 12,
                 (2.45, 1.3, z + PE - .72))
        torneado("lampada", [(.2, 0), (.2, .02)], "luz", 12, (2.45, 1.3, z + PE - .725))
    planta((2.12, 1.95, .04), 1.0)
    planta((3.1, .75, PE + .04), .8)
    # banco no terreo
    caixa("banco", (2.55, 3.9), (.75, 1.2), (.42, .52), "madeira", .02)
    for x in (2.68, 3.7):
        caixa("pe_banco", (x, x + .08), (.8, 1.15), (.03, .42), "grafite", .01)


def planta(pos, s):
    p = Vector(pos)
    torneado("vaso", [(.15 * s, 0), (.23 * s, .36 * s), (.25 * s, .36 * s), (.25 * s, .43 * s)],
             "vaso", 10, p)
    for i in range(11):
        ang, incl = i * 2.4, .18 + .55 * (i % 4) / 3
        d = Vector((math.cos(ang) * math.sin(incl), math.sin(ang) * math.sin(incl), math.cos(incl)))
        base = p + Vector((0, 0, .38 * s))
        c = (.95 - .35 * (i % 4) / 3) * s
        torneado("folha", [(.012, 0), (.085 * s, c * .45), (.06 * s, c * .75), (.004, c)],
                 "folha" if i % 2 else "folha2", 5, base, d)


def trilhos():
    for x, larg in ((X_CAB - 1.27, .05), (X_CAB + 1.27, .05), (X_CP - .42, .035), (X_CP + .42, .035)):
        caixa("trilho", (x - larg, x + larg), (Y_CABO - .03, Y_CABO + .03), (-1.6, TETO - .26), "aco", .008)
        caixa("trilho_aba", (x - larg * .3, x + larg * .3), (Y_CABO - .1, Y_CABO), (-1.6, TETO - .26), "aco_claro", .005)
        for z in (-.9, .9, 2.7, 4.5, 5.8):
            caixa("suporte", (x - .1, x + .1), (Y_CABO + .03, FUNDO), (z, z + .07), "grafite", .01)


def para_choques():
    for x, n in ((X_CAB - .5, 1), (X_CAB + .5, 1), (X_CP, .8)):
        r = .2 * n
        torneado("base_mola", [(r * 1.5, 0), (r * 1.5, .07), (r * 1.2, .12)], "grafite", 12, (x, Y_CABO, -1.6))
        pts = [(x + r * math.cos(t * .42), Y_CABO + r * math.sin(t * .42), -1.47 + t * .0098 * n)
               for t in range(84)]
        tubo("mola", pts, .036, "coral")
        torneado("prato_mola", [(r * 1.3, 0), (r * 1.3, .07)], "grafite", 12, (x, Y_CABO, -1.47 + .83 * n))


def cabine():
    x0, x1 = X_CAB - L_CAB, X_CAB + L_CAB
    z0, z1 = Z_CAB, Z_CAB + H_CAB
    y0, y1 = .28, 2.15
    caixa("cab_piso", (x0, x1), (y0, y1), (z0 - .12, z0), "aco", .025)
    caixa("cab_tapete", (x0 + .07, x1 - .07), (y0 + .06, y1), (z0, z0 + .02), "cabine_piso", .005)
    caixa("cab_teto", (x0, x1), (y0, y1), (z1, z1 + .11), "aco", .025)
    caixa("cab_fundo", (x0, x1), (y1, y1 + .06), (z0 - .12, z1 + .11), "aco", .01)
    n = 4
    passo = (2 * L_CAB - .14) / n
    for i in range(n):
        a = x0 + .07 + i * passo
        caixa("painel", (a + .012, a + passo - .012), (y1 - .045, y1), (z0 + .16, z1 - .04), "madeira", .015)
    caixa("cab_rodape", (x0 + .06, x1 - .06), (y1 - .06, y1), (z0 + .02, z0 + .15), "madeira2", .01)
    caixa("cab_esq", (x0, x0 + .06), (y0, y1), (z0, z1), "aco_claro", .012)
    caixa("cab_dir", (x1 - .06, x1), (y0, y1), (z0, z1), "aco_claro", .012)
    tubo("corrimao", [(x0 + .12, y1 - .16, z0 + .98), (x1 - .12, y1 - .16, z0 + .98)], .032, "aco_claro")
    for x in (x0 + .3, X_CAB, x1 - .3):
        cilindro("sup_corrimao", (x, y1 - .16, z0 + .98), (x, y1 - .03, z0 + .98), .018, "grafite", 6)
    # painel de comando
    caixa("comando", (.62, .9), (y1 - .08, y1 - .03), (z0 + 1.15, z0 + 1.95), "grafite", .03)
    caixa("visor", (.67, .85), (y1 - .095, y1 - .07), (z0 + 1.7, z0 + 1.88), "tela", .01)
    for i in range(3):
        for j in range(2):
            pedra("botao", (.71 + j * .1, y1 - .09, z0 + 1.28 + i * .13), .034,
                  "luz" if (i, j) != (2, 1) else "luz_coral", 1, (1, .5, 1))
    # luz do teto
    caixa("cab_lum", (x0 + .35, x1 - .35), (y0 + .35, y1 - .4), (z1 - .035, z1 - .002), "luz", .01)
    # armacao, travessa e corredicas
    for x in (x0 - .07, x1 + .01):
        caixa("montante", (x, x + .06), (Y_CABO - .12, Y_CABO + .12), (z0 - .22, z1 + .36), "grafite", .012)
    caixa("travessa_inf", (x0 - .07, x1 + .07), (Y_CABO - .14, Y_CABO + .14), (z0 - .27, z0 - .12), "grafite", .02)
    caixa("travessa_sup", (x0 - .07, x1 + .07), (Y_CABO - .13, Y_CABO + .13), (z1 + .26, z1 + .44), "grafite", .02)
    for x in (x0 - .1, x1 + .1):
        for z in (z0 - .2, z1 + .34):
            caixa("corredica", (x - .07, x + .07), (Y_CABO - .16, Y_CABO + .06), (z - .1, z + .1), "coral", .02)
    caixa("chapa_cabos", (X_CAB - .2, X_CAB + .2), (Y_CABO - .42, Y_CABO + .42), (z1 + .44, z1 + .5), "aco_claro", .012)


def contrapeso():
    x0, x1, z = X_CP - .33, X_CP + .33, Z_CP
    y0, y1 = Y_CABO - .32, Y_CABO + .32
    for x in (x0, x1 - .07):
        caixa("cp_montante", (x, x + .07), (y0, y1), (z, z + 1.8), "amarelo", .015)
    caixa("cp_base", (x0, x1), (y0, y1), (z - .02, z + .1), "amarelo", .02)
    caixa("cp_topo", (x0, x1), (y0, y1), (z + 1.7, z + 1.84), "amarelo", .02)
    for i in range(7):
        a = z + .12 + i * .205
        caixa("cp_bloco", (x0 + .08, x1 - .08), (y0 + .03, y1 - .03), (a, a + .185),
              "aco" if i % 2 else "aco_claro", .025)
    caixa("cp_chapa", (X_CP - .12, X_CP + .12), (Y_CABO - .4, Y_CABO + .4), (z + 1.84, z + 1.9), "aco_claro", .01)


def maquina():
    R, r = .72, .30
    c1 = Vector((X_CAB - R, 0, 8.02))
    c2 = Vector((X_CP + r, 0, 7.16))
    d = c2 - c1
    ang_t = math.atan2(d.z, d.x) + 2 * math.pi - math.acos((R - r) / d.length)
    # tres cabos independentes, lado a lado na largura da polia
    for y in (Y_CABO - .28, Y_CABO, Y_CABO + .28):
        def p(c, raio, a):
            return (c.x + raio * math.cos(a), y, c.z + raio * math.sin(a))
        pts = [(X_CAB, y, Z_CAB + H_CAB + .5)]
        pts += [p(c1, R + .02, ang_t * i / 24) for i in range(25)]
        pts += [p(c2, r + .02, ang_t + (math.pi - ang_t) * i / 8) for i in range(9)]
        pts += [(X_CP - .02, y, Z_CP + 1.9)]
        tubo("cabo", pts, .025, "cabo", lados=4)
        for x, z in ((X_CAB, Z_CAB + H_CAB + .5), (X_CP - .02, Z_CP + 1.9)):
            torneado("terminal", [(.045, 0), (.045, .12), (.03, .2)], "grafite", 8, (x, y, z))

    def polia(c, raio, larg, raios):
        y0 = Y_CABO - larg / 2
        eixo = (0, 1, 0)
        for y, e in ((y0 - .05, .07), (y0 + larg - .02, .07)):
            anel(c, raio + .09, raio * .74, y, e, "amarelo")
        anel(c, raio, raio * .74, y0, larg, "grafite")
        anel(c, raio + .015, raio * .9, y0 - .062, .02, "ambar")
        for i in range(raios * 2):
            a = math.pi * i / raios + .2
            torneado("parafuso", [(raio * .035, 0), (raio * .03, .025)], "aco_claro", 6,
                     (c.x + raio * .82 * math.cos(a), y0 - .045, c.z + raio * .82 * math.sin(a)), (0, -1, 0))
        for i in range(raios):
            a = 2 * math.pi * i / raios + .2
            v = Vector((math.cos(a), 0, math.sin(a)))
            cilindro("raio", (c.x + v.x * raio * .15, y0 + .06, c.z + v.z * raio * .15),
                     (c.x + v.x * raio * .8, y0 + .06, c.z + v.z * raio * .8), raio * .085, "amarelo", 6)
        torneado("cubo", [(raio * .27, 0), (raio * .27, larg + .1), (raio * .2, larg + .16)], "grafite", 12,
                 (c.x, y0 + larg + .03, c.z), (0, -1, 0), .01)
        torneado("eixo", [(raio * .11, 0), (raio * .11, larg + .3)], "aco_claro", 8,
                 (c.x, y0 + larg + .08, c.z), (0, -1, 0))
        return eixo

    polia(c1, R, .72, 6)
    polia(c2, r, .72, 5)
    # base, mancais, redutor e motor
    for y in (Y_CABO - .62, Y_CABO + .5):
        caixa("viga", (-2.35, 1.15), (y, y + .16), (TETO, TETO + .2), "coral", .02)
        poligono("mancal", [(c1.x - .3, TETO + .2), (c1.x + .3, TETO + .2), (c1.x + .1, c1.z + .06),
                            (c1.x - .1, c1.z + .06)], (y + .03, y + .12), "aco")
        torneado("rolamento", [(.17, 0), (.17, .16), (.12, .2)], "aco_claro", 14, (c1.x, y + .16, c1.z), (0, -1, 0), .01)
        poligono("mancal2", [(c2.x - .2, TETO + .2), (c2.x + .2, TETO + .2), (c2.x + .08, c2.z + .06),
                             (c2.x - .08, c2.z + .06)], (y + .03, y + .12), "aco")
    caixa("redutor", (c1.x - .3, c1.x + .75), (1.86, 2.4), (TETO + .2, 8.25), "grafite", .06)
    zc, yc = 7.45, 1.62
    caixa("berco", (.2, 1.02), (yc - .3, yc + .3), (TETO, zc - .3), "grafite", .03)
    torneado("motor", [(.36, 0), (.42, .05), (.42, .95), (.34, 1.02)], "verde_motor", 16, (.08, yc, zc), (1, 0, 0))
    for i in range(7):
        torneado("aleta", [(.465, 0), (.465, .035)], "verde_motor", 16, (.2 + i * .115, yc, zc), (1, 0, 0))
    torneado("tampa", [(.3, 0), (.3, .1), (.2, .15)], "grafite", 16, (1.1, yc, zc), (1, 0, 0))
    caixa("caixa_eletrica", (.42, .78), (yc - .3, yc + .1), (zc + .4, zc + .62), "grafite", .03)
    # quadro de comando
    caixa("quadro", (2.0, 2.95), (1.75, 2.5), (TETO + .06, 8.45), "aco_claro", .04)
    caixa("quadro_porta", (2.07, 2.88), (1.71, 1.76), (TETO + .16, 8.37), "aco", .03)
    caixa("quadro_visor", (2.2, 2.75), (1.69, 1.72), (7.7, 8.15), "preto", .02)
    for i, h in enumerate((.12, .22, .16, .3, .24)):
        caixa("grafico", (2.27 + i * .09, 2.32 + i * .09), (1.675, 1.69), (7.77, 7.77 + h), "tela", 0)
    for i, m in enumerate(("luz_verde", "amarelo", "luz_coral")):
        pedra("led", (2.26 + i * .16, 1.69, 7.5), .045, m, 1, (1, .5, 1))
    for i in range(5):
        caixa("grelha", (2.2, 2.75), (1.695, 1.715), (6.75 + i * .1, 6.79 + i * .1), "grafite", 0)
    tubo("conduite", [(2.45, 2.3, 8.45), (2.45, 2.3, 8.9), (.6, 2.3, 8.9), (.6, 1.62, 8.9), (.6, 1.62, 8.05)],
         .04, "grafite")
    # lampada pendente
    cilindro("fio", (1.45, 1.1, TOPO), (1.45, 1.1, 8.85), .015, "grafite", 6)
    torneado("cupula_m", [(.32, 0), (.29, .05), (.09, .2), (.05, .25)], "coral", 12, (1.45, 1.1, 8.62))
    torneado("lamp_m", [(.22, 0), (.22, .02)], "luz", 12, (1.45, 1.1, 8.615))


def anel(c, re, ri, y, esp, mat, lados=36):
    bm = bmesh.new()
    voltas = []
    for raio, yy in ((re, y), (re, y + esp), (ri, y + esp), (ri, y)):
        voltas.append([bm.verts.new((c.x + raio * math.cos(2 * math.pi * i / lados), yy,
                                     c.z + raio * math.sin(2 * math.pi * i / lados))) for i in range(lados)])
    for k in range(4):
        a, b = voltas[k], voltas[(k + 1) % 4]
        for i in range(lados):
            j = (i + 1) % lados
            bm.faces.new((a[i], a[j], b[j], b[i]))
    de_bmesh("anel_polia", bm, mat, .012)


def personagem(pos, giro):
    """Protagonista original: moletom turquesa, cabelo escuro, oculos e mochila coral."""
    e = bpy.data.objects.new("personagem", None)
    colecao.objects.link(e)
    e.location, e.rotation_euler = pos, (0, 0, giro)
    e.scale = (1.13, 1.13, 1.13)
    cab = bpy.data.objects.new("cabeca_ctrl", None)
    colecao.objects.link(cab)
    cab.parent, cab.location = e, (0, 0, 1.17)
    cab.rotation_euler = (math.radians(-9), math.radians(7), math.radians(-6))
    # pernas e tenis
    for s in (-1, 1):
        x = .135 * s
        capsula("perna", (x * 1.15, 0, .2), (x, 0, .56), .098, .125, "calca", 10, e)
        torneado("barra", [(.112, 0), (.112, .06)], "moletom2", 10, (x * 1.15, 0, .15), pai=e)
        pedra("tenis", (x * 1.25, -.07, .085), .13, "branco", 2, (.82, 1.42, .62), pai=e)
        caixa("sola", (x * 1.25 - .105, x * 1.25 + .105), (-.25, .11), (0, .04), "coral", .02, e)
    # tronco
    torneado("tronco", [(.2, .5), (.27, .54), (.285, .64), (.27, .85), (.225, 1.04), (.13, 1.13)],
             "moletom", 12, pai=e)
    torneado("barra_moletom", [(.276, 0), (.29, .02), (.29, .08), (.276, .1)], "moletom2", 12, (0, 0, .5), pai=e)
    torneado("capuz", [(.15, 0), (.215, .03), (.2, .09), (.13, .11)], "moletom2", 12, (0, .03, 1.05), pai=e)
    caixa("bolso", (-.15, .15), (-.292, -.2), (.62, .78), "moletom2", .03, e)
    for s in (-1, 1):
        tubo("cordao", [(.055 * s, -.2, 1.07), (.065 * s, -.262, .98), (.062 * s, -.275, .9)], .011, "branco", e)
    # mochila
    caixa("mochila", (-.22, .22), (.2, .42), (.58, 1.08), "coral", .06, e)
    for s in (-1, 1):
        tubo("alca", [(.17 * s, .2, 1.1), (.175 * s, 0, 1.115), (.18 * s, -.17, 1.03), (.2 * s, -.255, .86),
                      (.235 * s, -.18, .7)], .028, "coral", e)
    # braco que aponta para os cabos
    capsula("br1", (-.245, 0, 1.0), (-.49, -.05, 1.12), .088, .075, "moletom", 10, e)
    capsula("br2", (-.49, -.05, 1.12), (-.52, -.09, 1.4), .075, .068, "moletom", 10, e)
    torneado("punho", [(.076, 0), (.076, .055)], "moletom2", 10, (-.521, -.092, 1.405), (-.1, -.14, 1), pai=e)
    pedra("mao", (-.53, -.105, 1.53), .083, "pele", 2, (.9, .75, 1), pai=e)
    capsula("dedo", (-.545, -.11, 1.58), (-.553, -.12, 1.72), .026, .022, "pele", 8, e)
    capsula("polegar", (-.47, -.12, 1.53), (-.435, -.13, 1.58), .025, .021, "pele", 8, e)
    # braco que segura a alca
    capsula("br3", (.245, 0, 1.0), (.42, -.06, .8), .088, .076, "moletom", 10, e)
    capsula("br4", (.42, -.06, .8), (.27, -.27, .87), .076, .066, "moletom", 10, e)
    pedra("mao2", (.205, -.315, .9), .08, "pele", 2, pai=e)
    # cabeca
    torneado("pescoco", [(.085, -.08), (.085, .1)], "pele", 10, pai=cab)
    pedra("cabeca", (0, 0, .33), .315, "pele", 3, (1, .95, 1.0), pai=cab)
    for s in (-1, 1):
        pedra("orelha", (.31 * s, .02, .3), .068, "pele", 2, (.6, .9, 1.1), pai=cab)
        pedra("olho", (.115 * s, -.281, .35), .046, "preto", 3, (.9, .5, 1.25), pai=cab)
        pedra("brilho", (.115 * s - .014, -.307, .378), .0135, "branco", 1, pai=cab)
        tubo("sobrancelha", [(.175 * s, -.262, .475), (.115 * s, -.285, .5), (.06 * s, -.297, .487)],
             .015, "cabelo", cab)
        pedra("bochecha", (.185 * s, -.243, .255), .042, "blush", 2, (1, .35, .7), pai=cab)
        aro = [(.115 * s + .088 * math.cos(a * math.pi / 10), -.318 + .012 * abs(math.cos(a * math.pi / 10)),
                .35 + .088 * math.sin(a * math.pi / 10)) for a in range(21)]
        tubo("oculos", aro, .011, "amarelo", cab)
        tubo("haste", [(.203 * s, -.306, .36), (.3 * s, -.12, .36), (.315 * s, 0, .345)], .01, "amarelo", cab)
    tubo("ponte", [(-.028, -.32, .36), (0, -.327, .366), (.028, -.32, .36)], .01, "amarelo", cab)
    pedra("nariz", (0, -.315, .285), .036, "pele", 2, pai=cab)
    tubo("boca", [(-.075, -.283, .2), (-.04, -.297, .178), (0, -.301, .17), (.04, -.297, .178), (.075, -.283, .2)],
         .012, "cabelo", cab)
    # cabelo em volumes facetados
    pedra("cabelo_base", (0, .065, .42), .325, "cabelo", 2, (1.03, .97, .9), pai=cab)
    for x, y, z, r in ((-.2, -.17, .56, .115), (-.07, -.22, .61, .13), (.08, -.21, .605, .12), (.21, -.14, .55, .11),
                       (-.26, .0, .5, .11), (.27, .02, .49, .11), (0, .02, .72, .16), (-.15, .06, .67, .14),
                       (.15, .07, .67, .14)):
        pedra("mecha", (x, y, z), r, "cabelo", 1, (1, 1, .85), .06, cab, random.uniform(0, 3))
    pedra("coque", (.05, .16, .87), .13, "cabelo", 2, ruido=.05, pai=cab)
    torneado("elastico", [(.08, 0), (.08, .05)], "coral", 10, (.04, .13, .74), (.1, .25, 1), pai=cab)


def arvore(x, y, z, s):
    cilindro("tronco_arv", (x, y, z), (x, y, z + 1.5 * s), .16 * s, "tronco", 7, raio2=.1 * s)
    for dx, dy, dz, r, m in ((0, 0, 2.2, 1.0, "folha"), (.55, -.2, 1.7, .7, "folha2"),
                             (-.55, .1, 1.75, .72, "folha"), (.1, -.3, 2.9, .65, "folha2")):
        pedra("copa", (x + dx * s, y + dy * s, z + dz * s), r * s, m, 2, (1, 1, .9), .06, giro=random.random() * 3)


def ambiente():
    # solo em corte com camadas
    esq = [(-9, -.12), (XE - .24, -.12), (XE - .24, -1.87), (XD + .2, -1.87), (XD + .2, -.22), (9, -.22)]
    onda = [(9 - i * .75, -2.55 + .13 * math.sin(i * 1.1) + .07 * math.sin(i * 2.7)) for i in range(25)]
    poligono("terra", esq + onda, (.03, 3), "terra")
    poligono("terra_funda", [(-9, -7), (9, -7)] + onda, (.05, 3), "terra2")
    for _ in range(34):
        x, z = random.uniform(-4.2, 4.6), random.uniform(-3.4, -.4)
        if XE - .45 < x < XD + .4 and z > -2.05:
            continue
        pedra("pedrinha", (x, .03, z), random.uniform(.05, .13), "pedra", 1, (1.2, .5, .8), .12,
              giro=random.random() * 3)
    caixa("calcada", (-9, XE - .24), (0, 3.4), (-.12, .02), "corte", .02)
    caixa("gramado", (-60, 60), (3, 90), (-.3, -.02), "grama", 0)
    # vegetacao, cidade em camadas e nuvens
    for x, y, s in ((-4.1, 5.5, 1.25), (-5.6, 9, 1.5), (-3.2, 14, 1.4), (5.5, 7, 1.3)):
        arvore(x, y, -.05, s)
    for i in range(26):
        x = -34 + i * 2.7 + random.uniform(-.6, .6)
        h = random.uniform(1, 6)
        caixa("predio_longe", (x, x + random.uniform(1.6, 2.6)), (62, 65), (-.1, h * .5), "cidade2", 0)
        if i % 2:
            caixa("predio_medio", (x + .8, x + 2.7), (44, 47), (-.1, h * .62 + 1), "cidade", 0)
    for x, y, z, s in ((1.2, 40, 9.9, .55), (8.6, 45, 7.4, 1.0)):
        for dx, dz, r in ((-1.5, 0, .8), (-.5, .35, 1.15), (.7, .2, 1.0), (1.7, -.05, .7)):
            pedra("nuvem", (x + dx * s, y, z + dz * s), r * s, "nuvem", 2, (1.15, .8, .72), .05)
    # cobertura
    caixa("condensador", (1.7, 2.75), (1.1, 1.9), (TOPO + .24, TOPO + .88), "aco_claro", .04)
    torneado("ventilador", [(.24, 0), (.24, .03)], "grafite", 14, (2.22, 1.1, TOPO + .56), (0, -1, 0))
    cilindro("antena", (-2.2, 1.8, TOPO + .24), (-2.2, 1.8, TOPO + 1.35), .025, "grafite", 6)
    for z in (.75, 1.0, 1.2):
        cilindro("antena_h", (-2.5, 1.8, TOPO + z), (-1.9, 1.8, TOPO + z), .018, "grafite", 6)


# ------------------------------------------------------------------ luz e camera
def luz(nome, tipo, pos, energia, hexa, alvo=None, **props):
    d = bpy.data.lights.new(nome, tipo)
    d.energy, d.color = energia, linear(hexa)
    for k, v in props.items():
        setattr(d, k, v)
    o = bpy.data.objects.new(nome, d)
    o.location = pos
    if alvo:
        o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    colecao.objects.link(o)


def iluminacao():
    luz("sol", "SUN", (-7, -15, 10.2), 4.4, "#FFDDB0", (0, 1.5, 3.2), angle=math.radians(1.2))
    luz("contraluz", "AREA", (7, -3, 11), 160, "#8FB8FF", (0, 1, 4), size=4)
    luz("cabine", "AREA", (X_CAB, 1.1, Z_CAB + H_CAB - .06), 80, "#FFD08A", (X_CAB, 1.1, 0), size=1.3)
    luz("cabine_frente", "AREA", (-1.0, -2.0, Z_CAB + 1.9), 72, "#FFE3BE", (0, 1.0, Z_CAB + 1.1), size=1.2)
    luz("maquinas", "POINT", (1.45, 1.1, 8.5), 100, "#FFC98A", shadow_soft_size=.12)
    for z in (0, PE):
        luz("andar", "POINT", (2.45, 1.3, z + PE - .82), 60, "#FFC88C", shadow_soft_size=.14)
    luz("fosso", "POINT", (.9, .5, -.2), 16, "#FF9A66", shadow_soft_size=.2)


def ceu():
    w = bpy.data.worlds.new("ceu")
    cena.world = w
    w.use_nodes = True
    nos, liga = w.node_tree.nodes, w.node_tree.links
    fundo = next(n for n in nos if n.type == "BACKGROUND")
    saida = next(n for n in nos if n.type == "OUTPUT_WORLD")
    fundo.inputs["Color"].default_value = (*linear("#8FA9D6"), 1)
    fundo.inputs["Strength"].default_value = .42
    coord, sep, rampa = (nos.new(t) for t in ("ShaderNodeTexCoord", "ShaderNodeSeparateXYZ", "ShaderNodeValToRGB"))
    visivel, mistura, raio = (nos.new(t) for t in ("ShaderNodeBackground", "ShaderNodeMixShader", "ShaderNodeLightPath"))
    r = rampa.color_ramp
    r.elements[0].position, r.elements[0].color = .30, (*linear("#FFC48A"), 1)
    r.elements[1].position, r.elements[1].color = 1.0, (*linear("#2C6DA8"), 1)
    r.elements.new(.62).color = (*linear("#7FB6D2"), 1)
    liga.new(coord.outputs["Window"], sep.inputs[0])
    liga.new(sep.outputs["Y"], rampa.inputs[0])
    liga.new(rampa.outputs[0], visivel.inputs["Color"])
    liga.new(raio.outputs["Is Camera Ray"], mistura.inputs[0])
    liga.new(fundo.outputs[0], mistura.inputs[1])
    liga.new(visivel.outputs[0], mistura.inputs[2])
    liga.new(mistura.outputs[0], saida.inputs[0])


def camera():
    c = bpy.data.cameras.new("camera")
    c.sensor_fit, c.sensor_height, c.lens = "VERTICAL", 36, 53.5
    o = bpy.data.objects.new("camera", c)
    alvo = Vector((.13, 1.0, 3.9))
    o.location = (-4.6, -19.0, 5.3)
    o.rotation_euler = (alvo - o.location).to_track_quat("-Z", "Y").to_euler()
    c.dof.use_dof = True
    c.dof.focus_distance = (Vector((0, 1, 3)) - o.location).length
    c.dof.aperture_fstop = .55
    colecao.objects.link(o)
    cena.camera = o


def ajustar(alvo, **props):
    for k, v in props.items():
        try:
            setattr(alvo, k, v)
        except (AttributeError, TypeError) as erro:
            print(f"AVISO {k}: {erro}")


def configurar_render():
    r = cena.render
    r.engine = "BLENDER_EEVEE"
    r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, ESCALA
    r.image_settings.file_format, r.image_settings.color_mode = "PNG", "RGB"
    r.filepath = SAIDA
    ajustar(cena.eevee, taa_render_samples=AMOSTRAS, use_raytracing=True, use_fast_gi=True,
            fast_gi_distance=3.0, shadow_ray_count=2, shadow_step_count=8, use_shadow_jitter_viewport=True)
    ajustar(cena.view_settings, view_transform="Khronos PBR Neutral", exposure=0.0)
    # brilho suave das luzes, feito no compositor do proprio Blender
    t = bpy.data.node_groups.new("acabamento", "CompositorNodeTree")
    t.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    camada, brilho, fim = (t.nodes.new(n) for n in
                           ("CompositorNodeRLayers", "CompositorNodeGlare", "NodeGroupOutput"))
    brilho.inputs["Type"].default_value = "Bloom"
    brilho.inputs["Threshold"].default_value = 1.6
    brilho.inputs["Strength"].default_value = .28
    brilho.inputs["Size"].default_value = .45
    t.links.new(camada.outputs["Image"], brilho.inputs["Image"])
    t.links.new(brilho.outputs["Image"], fim.inputs[0])
    cena.compositing_node_group = t


predio()
andares()
trilhos()
para_choques()
cabine()
contrapeso()
maquina()
personagem((-.12, .95, Z_CAB + .02), math.radians(-12))
ambiente()
iluminacao()
ceu()
camera()
configurar_render()

if BLEND:
    bpy.ops.wm.save_as_mainfile(filepath=BLEND, compress=True)
t0 = time.perf_counter()
bpy.ops.render.render(write_still=True)
print(f"RESULTADO objetos={len(bpy.data.objects)} render={time.perf_counter() - t0:.1f}s "
      f"cor={cena.view_settings.view_transform} saida={SAIDA}")
