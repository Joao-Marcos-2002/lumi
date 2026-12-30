"""Imagem-modelo v2: abre o .blend aprovado e aplica somente as alteracoes pedidas.

Uso: blender --background imagem_modelo_elevador.blend --python-exit-code 1 \
     --python imagem_modelo_v2.py -- <saida.png> [escala%] [amostras] [novo.blend]
Reaproveita as funcoes de modelagem de imagem_modelo.py sem executa-lo.
"""
import ast
import math
import os
import random
import sys
import time

import bmesh
import bpy
from mathutils import Matrix, Vector

args = sys.argv[sys.argv.index("--") + 1:]
SAIDA = args[0]
ESCALA = int(args[1]) if len(args) > 1 else 100
AMOSTRAS = int(args[2]) if len(args) > 2 else 256
BLEND = args[3] if len(args) > 3 else None

base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "imagem_modelo.py")
with open(base, encoding="utf8") as arq:
    arvore_py = ast.parse(arq.read())
arvore_py.body = [n for n in arvore_py.body if isinstance(n, ast.FunctionDef)]
exec(compile(arvore_py, base, "exec"))

cena = bpy.context.scene
colecao = cena.collection
M = {n: bpy.data.materials[v] for n, v in {
    "corte": "corte_concreto", "poco": "poco", "poco_junta": "poco_junta", "grafite": "grafite", "aco": "aco",
    "aco_claro": "aco_claro", "amarelo": "amarelo", "cabo": "cabo_destaque", "coral": "coral", "terra": "terra",
    "branco": "branco"}.items()}
M["seguranca"] = material("seguranca", "#FF4A36", 0.55, brilho=0.30)

FUNDO, XE, TETO, Y_CABO = 2.6, -2.75, 6.4, 1.2
XD = 2.05                      # poco alargado 0,70 m para o cabo do limitador
SOBE = 0.80                    # a cabine sobe; o contrapeso desce o mesmo tanto
Z_CAB, H_CAB = 1.35 + SOBE, 2.55
X_CP, Z_CP = -2.14, 3.15 - SOBE
X_LIM, Z_LIM, R_LIM = 1.755, 7.12, 0.26


def tipo(o):
    return o.name.split(".")[0]


def centro(o):
    cantos = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return sum(cantos, Vector()) / 8


def objetos(*nomes):
    return [o for o in bpy.data.objects if tipo(o) in nomes]


def apagar(lista):
    for o in lista:
        bpy.data.objects.remove(o, do_unlink=True)


def mover(nomes, dx=0.0, dz=0.0):
    for o in objetos(*nomes):
        o.location.x += dx
        o.location.z += dz


def trocar_material(nomes, mat):
    for o in objetos(*nomes):
        o.data.materials[0] = M[mat]


def simplificar_direita():
    apagar(objetos("banco", "pe_banco", "ladrilho", "almofada", "grelha", "conduite"))
    apagar([o for o in objetos("vaso", "folha") if centro(o).z < 3 and o.data.materials[0].name != "porta"])
    mover(["fundo_andar", "rodape", "friso", "laje", "piso", "parede_poco", "porta_pav", "porta_pav2",
           "trilho_porta", "soleira", "parede_fosso"], .70)
    for o in objetos("vaso", "folha"):
        o.location.x += .33 if o.data.materials[0].name == "porta" else .45
    mover(["moldura", "macaneta"], .33)
    mover(["placa", "numero"], .27)
    mover(["fio_lum", "cupula", "lampada", "andar"], .6)
    mover(["quadro", "quadro_porta", "quadro_visor", "grafico", "led"], .65)
    mover(["fio", "cupula_m", "lamp_m", "maquinas"], .2)
    trocar_material(["trilho_porta"], "aco")
    for o in objetos("andar"):
        o.data.energy = 44
    # barrado menos saturado: a direita vira apoio, nao foco
    p = next(n for n in bpy.data.materials["rodape"].node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    p.inputs["Base Color"].default_value = (*linear("#A8654F"), 1)


def alargar_poco():
    caixa("fundo_poco", (1.35, XD), (FUNDO, FUNDO + .2), (-1.6, TETO), "poco", 0)
    for i in range(-2, 9):
        caixa("junta", (1.35, XD), (FUNDO - .015, FUNDO), (i * .72, i * .72 + .035), "poco_junta", 0)
    apagar(objetos("laje_fosso", "laje_maquinas", "terra"))
    caixa("laje_fosso", (XE - .24, XD + .2), (0, FUNDO), (-1.87, -1.6), "corte", .025)
    onda = [(9 - i * .75, -2.55 + .13 * math.sin(i * 1.1) + .07 * math.sin(i * 2.7)) for i in range(25)]
    poligono("terra", [(-9, -.12), (XE - .24, -.12), (XE - .24, -1.87), (XD + .2, -1.87), (XD + .2, -.22),
                       (9, -.22)] + onda, (.03, 3), "terra")
    apagar([o for o in objetos("pedrinha") if centro(o).x < XD + .4 and centro(o).z > -2.05 and centro(o).x > 0])
    # laje com aberturas: os cabos ficam visiveis de ponta a ponta
    vaos = [(X_CP - .24, X_CP + .24), (-.24, .24), (X_LIM - .36, X_LIM + .36)]
    x = XE - .24
    for a, b in vaos + [(6.7, None)]:
        caixa("laje_maquinas", (x, a), (-.03, 1.78), (TETO - .26, TETO), "corte", .025)
        if b:
            for q in (a - .005, b - .03):
                caixa("borda_vao", (q, q + .035), (-.045, 1.78), (TETO - .27, TETO + .02), "grafite", .008)
        x = b
    caixa("laje_maquinas", (XE - .24, 6.7), (1.78, FUNDO), (TETO - .26, TETO), "corte", .025)


def polia(c, raio, larg, raios):
    """Aba frontal menor que o canal: o cabo aparece contornando a roda."""
    y0 = Y_CABO - larg / 2
    anel(c, raio, raio * .72, y0, larg, "grafite")
    anel(c, raio - .025, raio * .76, y0 - .05, .06, "aco_claro")
    anel(c, raio + .10, raio * .76, y0 + larg, .05, "aco")
    for i in range(raios):
        a = 2 * math.pi * i / raios + .2
        cilindro("raio", (c.x + raio * .15 * math.cos(a), y0 + .06, c.z + raio * .15 * math.sin(a)),
                 (c.x + raio * .8 * math.cos(a), y0 + .06, c.z + raio * .8 * math.sin(a)), raio * .08, "aco", 6)
    torneado("cubo", [(raio * .27, 0), (raio * .27, larg + .1), (raio * .2, larg + .16)], "grafite", 12,
             (c.x, y0 + larg + .03, c.z), (0, -1, 0), .01)


def cabos_e_polias():
    apagar(objetos("cabo", "terminal", "anel_polia", "raio", "cubo", "eixo", "parafuso", "viga", "mancal",
                   "mancal2", "rolamento"))
    R, r, sobra = .72, .30, .036
    c1, c2 = Vector((-R - sobra, 0, 8.02)), Vector((X_CP + r + sobra, 0, 7.16))
    d = c2 - c1
    ang = math.atan2(d.z, d.x) + 2 * math.pi - math.acos((R - r) / d.length)
    z_cab, z_cp = Z_CAB + H_CAB + .5, Z_CP + 1.9
    for y in (Y_CABO - .36, Y_CABO, Y_CABO + .36):
        def p(c, raio, a):
            return (c.x + (raio + sobra) * math.cos(a), y, c.z + (raio + sobra) * math.sin(a))
        pts = [(0, y, z_cab)] + [p(c1, R, ang * i / 32) for i in range(33)]
        pts += [p(c2, r, ang + (math.pi - ang) * i / 10) for i in range(11)] + [(X_CP, y, z_cp)]
        tubo("cabo", pts, .031, "cabo", lados=4)
        for x, z in ((0, z_cab), (X_CP, z_cp)):
            torneado("terminal", [(.05, 0), (.05, .1), (.035, .17)], "aco_claro", 8, (x, y, z))
    polia(c1, R, .92, 6)
    polia(c2, r, .92, 5)
    for y in (Y_CABO - .74, Y_CABO + .5):
        caixa("viga", (X_CP + .3, -.3), (y, y + .16), (TETO, TETO + .18), "grafite", .02)
        for c, a, b, t in ((c1, .28, .1, .17), (c2, .17, .07, .1)):
            poligono("mancal", [(c.x - a, TETO + .18), (c.x + a, TETO + .18), (c.x + b, c.z + .05),
                                (c.x - b, c.z + .05)], (y + .04, y + .12), "aco")
            torneado("rolamento", [(t, 0), (t, .12), (t * .7, .16)], "amarelo", 14, (c.x, y + .14, c.z),
                     (0, -1, 0), .01)
    return c1, R


def contrapeso_novo():
    apagar(objetos("cp_montante", "cp_base", "cp_topo", "cp_bloco", "cp_chapa"))
    apagar([o for o in objetos("trilho", "trilho_aba", "suporte") if centro(o).x < -1.45])
    for x in (X_CP - .54, X_CP + .54):
        caixa("trilho", (x - .03, x + .03), (Y_CABO - .03, Y_CABO + .03), (-1.6, TETO - .26), "aco", .008)
        for z in (-.9, .9, 5.5):
            caixa("suporte", (x - .08, x + .08), (Y_CABO + .03, FUNDO), (z, z + .07), "grafite", .01)
    m, z, y0, y1 = .45, Z_CP, Y_CABO - .45, Y_CABO + .45
    for x in (X_CP - m, X_CP + m - .08):
        caixa("cp_montante", (x, x + .08), (y0, y1), (z, z + 1.8), "amarelo", .015)
    caixa("cp_base", (X_CP - m, X_CP + m), (y0, y1), (z - .03, z + .1), "amarelo", .02)
    caixa("cp_topo", (X_CP - m, X_CP + m), (y0, y1), (z + 1.7, z + 1.85), "amarelo", .02)
    for i in range(8):                       # placas de ferro empilhadas
        a = z + .115 + i * .197
        caixa("cp_bloco", (X_CP - m + .09, X_CP + m - .09), (y0 + .05, y1 - .05), (a, a + .178), "aco", .022)
    # simbolo universal de peso na frente
    zc = z + .52
    poligono("cp_simbolo", [(X_CP - .29, zc), (X_CP + .29, zc), (X_CP + .19, zc + .52), (X_CP - .19, zc + .52)],
             (y0 - .05, y0 + .06), "grafite")
    anel(Vector((X_CP, 0, zc + .61)), .125, .065, y0 - .05, .1, "grafite", 20)
    texto("cp_texto", "KG", (X_CP, y0 - .06, zc + .24), .27, "amarelo")
    caixa("cp_chapa", (X_CP - .14, X_CP + .14), (Y_CABO - .45, Y_CABO + .45), (z + 1.85, z + 1.91), "aco_claro", .01)


def seta(x, z, comp, sentido, y=.62):
    """Seta creme com contorno escuro; sentido = +1 sobe, -1 desce."""
    for folga, prof, mat in ((.035, .03, "grafite"), (0, 0, "branco")):
        a, b, c = .055 + folga, .15 + folga * 1.5, .2
        pts = [(-a, -folga), (a, -folga), (a, comp - c - folga * .4), (b, comp - c - folga * .4), (0, comp + folga * 1.6),
               (-b, comp - c - folga * .4), (-a, comp - c - folga * .4)]
        poligono("seta", [(x + px, z + sentido * pz) for px, pz in pts], (y + prof, y + prof + .03), mat)


def seguranca(c1):
    """Limitador na casa de maquinas -> cabo fino -> alavanca -> blocos nos trilhos."""
    c, zt = Vector((X_LIM, 0, Z_LIM)), -1.12
    y = .92
    # limitador: roda com dois contrapesos centrifugos
    caixa("lim_base", (X_LIM - .2, X_LIM + .2), (y + .12, y + .5), (TETO - .02, TETO + .3), "grafite", .03)
    caixa("lim_corpo", (X_LIM - .09, X_LIM + .09), (y + .14, y + .4), (TETO + .25, Z_LIM + .1), "grafite", .02)
    anel(c, R_LIM + .07, R_LIM * .72, y + .05, .05, "seguranca")
    anel(c, R_LIM - .012, R_LIM * .72, y - .07, .12, "seguranca")
    for a in (.5, .5 + math.pi):
        v = Vector((math.cos(a), 0, math.sin(a)))
        pedra("lim_massa", (c.x + v.x * .115, y - .06, c.z + v.z * .115), .075, "aco_claro", 2, (1, .6, 1))
    torneado("lim_eixo", [(.05, 0), (.05, .2)], "amarelo", 10, (c.x, y + .1, c.z), (0, -1, 0))
    # polia de tensao no fundo do poco e cabo fino em circuito fechado
    ct = Vector((X_LIM, 0, zt))
    anel(ct, R_LIM - .012, R_LIM * .66, y - .05, .1, "aco")
    torneado("ten_eixo", [(.06, 0), (.06, .14)], "grafite", 10, (ct.x, y + .07, ct.z), (0, -1, 0))
    caixa("ten_massa", (X_LIM - .13, X_LIM + .13), (y - .02, y + .1), (zt - .42, zt - .3), "grafite", .02)
    q = R_LIM + .008
    volta = [(c.x + q * math.cos(a * math.pi / 16), y, c.z + q * math.sin(a * math.pi / 16)) for a in range(17)]
    volta += [(ct.x - q * math.cos(a * math.pi / 16), y, ct.z - q * math.sin(a * math.pi / 16)) for a in range(17)]
    tubo("cabo_limitador", volta + [volta[0]], .019, "seguranca")
    # alavanca: o cabo fino e preso a cabine e aciona as hastes
    za, yb = Z_CAB + H_CAB + .35, .98
    caixa("grampo", (X_LIM - q - .06, X_LIM - q + .06), (y - .06, y + .06), (za - .1, za + .1), "seguranca", .015)
    caixa("alavanca", (-1.12, X_LIM - q), (yb - .035, yb + .03), (za - .035, za + .035), "seguranca", .012)
    for s in (-1, 1):
        torneado("pino", [(.07, 0), (.07, .1)], "aco_claro", 10, (s * 1.12, yb + .05, za), (0, -1, 0))
        # haste ao lado do montante, ate o freio
        caixa("haste", (s * 1.165 - .022, s * 1.165 + .022), (.99, 1.05), (Z_CAB - .3, za), "seguranca", .008)
        # freio: caixa atras e duas cunhas ladeando o trilho
        xr, z0, z1 = s * 1.27, Z_CAB - .78, Z_CAB - .24
        caixa("freio_caixa", (xr - .23, xr + .23), (Y_CABO + .05, Y_CABO + .2), (z0 - .05, z1 + .05), "grafite", .025)
        for t in (-1, 1):
            poligono("cunha", [(xr + t * .068, z0), (xr + t * .20, z0), (xr + t * .145, z1), (xr + t * .068, z1)],
                     (Y_CABO - .2, Y_CABO + .06), "seguranca")
            caixa("guia_cunha", tuple(sorted((xr + t * .205, xr + t * .245))), (Y_CABO - .18, Y_CABO + .06),
                  (z0 - .05, z1 + .05), "grafite", .01)


def molas_discretas():
    for o in objetos("mola", "base_mola", "prato_mola"):
        x = min((-.5, .5, -2.2), key=lambda v: abs(v - centro(o).x))
        b, s = Vector((x, Y_CABO, -1.6)), .62
        o.scale = (s, s, s)
        o.location = b * (1 - s)
        if x == -2.2:
            o.location.x += X_CP - x
    trocar_material(["mola"], "aco")


simplificar_direita()
alargar_poco()
mover(["cab_piso", "cab_tapete", "cab_teto", "cab_fundo", "cab_rodape", "cab_esq", "cab_dir", "cab_lum", "painel",
       "corrimao", "sup_corrimao", "comando", "visor", "botao", "montante", "travessa_inf", "travessa_sup",
       "corredica", "chapa_cabos", "personagem", "cabine", "cabine_frente"], dz=SOBE)
trocar_material(["corredica"], "grafite")
c1, R = cabos_e_polias()
contrapeso_novo()
seguranca(c1)
molas_discretas()
seta(-.62, 5.3, .62, 1)
seta(X_CP, Z_CP - .12, .62, -1)

cena.render.filepath = SAIDA
cena.render.resolution_percentage = ESCALA
cena.eevee.taa_render_samples = AMOSTRAS
if BLEND:
    bpy.ops.wm.save_as_mainfile(filepath=BLEND, compress=True)
t0 = time.perf_counter()
bpy.ops.render.render(write_still=True)
print(f"RESULTADO objetos={len(bpy.data.objects)} render={time.perf_counter() - t0:.1f}s")
