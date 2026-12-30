"""Onde ficam, na tela de 1080x1920, a faixa do titulo e cada pedaco de legenda. Usado pela montagem e pela checagem de sobreposicao."""
import re
from conf import C as CONF
from letra import cabe, largura
from tempo import limpa
AX, AY, LY, FONTE = *CONF["area_segura"].values(), CONF["fonte"]; LARG = AX[1] - AX[0]
def altura_legenda(ep): return CONF["metodo2"]["legenda_y"] if ep.get("metodo") == 2 else LY


def grupos(c, ps):
    """uma palavra por vez; palavrinhas andam com a seguinte."""
    dest = {limpa(k): v for k, v in c.get("destaques", {}).items()}; gr, i = [], 0
    if c.get("frase"):                           # legenda comum: pedacos de ate 20 letras, quebrados na pontuacao
        for p in ps:
            if gr and not re.search(r"[.,?!:;]$", gr[-1][-1]["p"]) and len(" ".join(q["p"] for q in gr[-1] + [p])) <= 20: gr[-1].append(p)
            else: gr.append([p])
        for x, y in zip(gr, gr[1:]):             # palavrinha solta no fim do pedaco vai com a palavra seguinte
            while len(x) > 1 and len(limpa(x[-1]["p"])) <= 2 and not re.search(r"[.,?!:;]$", x[-1]["p"]) and len(" ".join(q["p"] for q in [x[-1]] + y)) <= 22: y.insert(0, x.pop())
        return dest, [[{**q, "_t": 104} for q in x] for x in gr]
    while i < len(ps):
        g = [ps[i]]
        while len(limpa(g[-1]["p"])) <= 3 and limpa(g[-1]["p"]) not in dest and i + 1 < len(ps) and not re.search(r"[.,?!:;]$", g[-1]["p"]) and len(g) < 3:
            i += 1; g.append(ps[i])
        gr.append(g); i += 1
    return dest, gr
def trecho(gr, j, dur):
    g = gr[j]; a = g[0]["ini"]; b = gr[j + 1][0]["ini"] if j + 1 < len(gr) else min(g[-1]["fim"] + .35, dur)
    b = min(b, g[-1]["fim"] + .4); cru = " ".join(re.sub(r"[.,;:]+$", "", p["p"]) for p in g); return a, b, cru, cabe(cru, g[0].get("_t", 140), LARG - 24)
def titulo(t, abre, m2, ly):
    """t = [texto, inicio, fim, cor, y?, tamanho?] -> linhas, tamanho, meia largura, meia altura, y do centro."""
    y = t[4] if len(t) > 4 else 380; linhas = t[0].split("|")
    tam = min(cabe(x, t[5] if len(t) > 5 else 132 if m2 and abre else 104, LARG - 72) for x in linhas); larg = max(largura(x, tam) for x in linhas) / 2 + 34; alt = len(linhas) * tam * .5 + 18
    return linhas, tam, larg, alt, min(max(y, AY[0] + alt), ly - 90 - alt)
def caixas(ep, T, cid):
    """[(tipo, texto, inicio, fim, x0, y0, x1, y1)] da cena, em segundos dela e pixels."""
    k = [c["id"] for c in ep["cenas"]].index(cid); c = ep["cenas"][k]; ly = altura_legenda(ep); ps = T.d[cid]["palavras"]; gr = grupos(c, ps)[1]; r = []
    for j in range(len(gr)):
        a, b, cru, tam = trecho(gr, j, T.dur(cid)); w = largura(cru, tam) / 2; y = c.get("leg_y", ly); r.append(("legenda", cru, 0. if k == 0 and j == 0 else a, b, 540 - w, y - .36 * tam, 540 + w, y + .36 * tam))
    for t in c.get("titulos", []):
        a, b = T.em(cid, t[1]), T.em(cid, t[2]); _, _, l, h, y = titulo(t, k == 0 and a < .05, ep.get("metodo") == 2, ly); r.append(("titulo", t[0].replace("|", " "), a, b, 540 - l, y - h, 540 + l, y + h))
    return r
