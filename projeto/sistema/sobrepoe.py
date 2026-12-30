"""Avisa, antes da previa, quando a faixa ou a legenda cobre uma peca pequena e quando a cena comeca vazia. Uso: sobrepoe.py <pasta>   (depois de 'lume.py checa V')
Mede por caixas, nao por imagem: serve para achar suspeitos. Nao substitui olhar a previa."""
import json, sys
from pathlib import Path
from faixas import caixas
from tempo import Tempos
COBRE = {"titulo": .20, "legenda": .60}; DURA = .45; PASSO = 5 / 30


def exame(P):
    P = Path(P); ep = json.loads((P / "roteiro/episodio.json").read_text(encoding="utf-8")); T = Tempos(P); A = []
    for c in ep["cenas"]:
        cid = c["id"]; Q = json.loads((P / f"renders/previas/caixas_{cid}.json").read_text()); X = caixas(ep, T, cid); soma = {}; lug = {}
        for q in Q:
            for n, _, x0, y0, x1, y1 in q["pecas"]: lug.setdefault(n, []).append(((x0 + x1) / 2, (y0 + y1) / 2))
        voa = {n for n, v in lug.items() if max(max(k) - min(k) for k in zip(*v)) > 260}        # bolinhas e gotas que atravessam a tela
        for q in Q:
            area = 0
            for n, tipo, x0, y0, x1, y1 in q["pecas"]:
                a, b, d, e = max(x0, 0), max(y0, 0), min(x1, 1080), min(y1, 1920); w, h = d - a, e - b
                if w <= 0 or h <= 0: continue
                if n.startswith("personagem") or w < 1075 or h < 1400: area = max(area, w * h)
                if n.startswith("personagem") or w > 520 or h > 520 or w * h < 5000 or n in voa: continue        # personagem, cenario, pontinhos e o que so passa
                for k, tx, i, f, l, t, r, m in X:
                    if i <= q["t"] < f:
                        s = max(0, min(d, r) - max(a, l)) * max(0, min(e, m) - max(b, t)) / (w * h)
                        if s >= COBRE[k]: z = soma.setdefault((k, tx if k == "titulo" else "", n), [q["t"], 0, 0]); z[1] += PASSO; z[2] = max(z[2], s)
            if q["t"] < .2 and area < 1080 * 1920 * .01: A.append(f"{cid}: comeca vazia; faca a primeira peca surgir antes de t=0")
        g = {}
        for (k, tx, n), (t, du, s) in soma.items():
            if du >= DURA: z = g.setdefault((k, tx), [t, 0, []]); z[0] = min(z[0], t); z[1] = max(z[1], s); z[2].append(n)
        for (k, tx), (t, s, ns) in g.items(): A.append(f"{cid} {t:.1f}s: {'faixa ' + repr(tx) if k == 'titulo' else 'legenda'} cobre ate {s:.0%} de {len(ns)} peca(s): {', '.join(sorted(ns)[:5])}")
    return A


if __name__ == "__main__":
    A = exame(sys.argv[1])
    for a in A: print("AVISO", a)
    print(f"sobreposicao: {len(A)} pontos para olhar")
