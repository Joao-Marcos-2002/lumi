"""Mede no arquivo pronto o que nao da para ver em quadros soltos. So texto: nao gasta imagem. Uso: qualidade.py <pasta> [final]
Avisos nao bloqueiam; GRAVE devolve erro. Cada aviso traz o instante para conferir com 'lume.py olha V INI FIM'."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from conf import FF, FP
from tempo import Tempos
W, H = 90, 160


def quadros(f):
    n, d = map(int, subprocess.run([FP, "-v", "error", "-select_streams", "v", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.strip().strip(",").split("/"))
    b = subprocess.run([FF, "-v", "error", "-i", str(f), "-vf", f"scale={W}:{H}", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(b, "u1").reshape(-1, H, W).astype("f4"), n / d


def difs(q, k=1): return np.abs(q[k:] - q[:-k]).mean((1, 2))
def clarao(q):
    """Quadro solto diferente dos dois vizinhos, que sao parecidos entre si."""
    a, b = difs(q), difs(q, 2); m = np.minimum(a[:-1], a[1:]); return [i + 1 for i in np.flatnonzero((m > 6) & (b < .4 * m))]


def exame(P, final=False):
    P = Path(P); ep = json.loads((P / "roteiro/episodio.json").read_text(encoding="utf-8")); T = Tempos(P); A, I = [], []; x = 0.; ini = {}
    for c in ep["cenas"]: ini[c["id"]] = x; x += T.dur(c["id"])
    q, fps = quadros(next((P / "final").glob("*_master.mp4")) if final else P / "renders/previa.mp4"); d = difs(q)
    g = []
    for i in map(int, clarao(q)):                # junta os vizinhos num trecho so
        if g and i - g[-1][1] <= 3: g[-1][1] = i
        else: g.append([i, i])
    for a, b in g: A.append(f"{a / fps:.2f}s: quadro solto diferente dos vizinhos (clarao)" if b == a else f"{a / fps:.2f} a {b / fps:.2f}s: GRAVE, imagem tremendo: quadros pares e impares diferentes")
    cortes = np.flatnonzero(d > 18); I.append(f"cortes: {len(cortes)}; plano mais longo {np.diff(np.r_[0, cortes, len(q)]).max() / fps:.1f}s")
    s = max(1, round(fps)); v = difs(q, s); par, j = 0, 0                 # quase nada muda de um segundo para o outro
    for i, y in enumerate(v):
        if y < 2.0: j += 1; par = max(par, j); fimp = i if par == j else fimp
        else: j = 0
    if par / fps > 1.5: A.append(f"{(fimp - par + 1) / fps:.1f} a {fimp / fps + 1:.1f}s: imagem quase igual por muito tempo")
    I.append(f"emenda fim-inicio: diferenca {np.abs(q[-1] - q[0]).mean():.0f} (corte comum: {np.median(d[cortes]) if len(cortes) else 0:.0f})")
    for c in ep["cenas"]:
        a, b = ini[c["id"]], ini[c["id"]] + T.dur(c["id"]); esc = float((q[int(a * fps):int(b * fps)] < 34).mean())
        if esc > .5: A.append(f"{c['id']} ({a:.1f} a {b:.1f}s): {esc:.0%} da tela escura e vazia; aumente o assunto ou ocupe o fundo")
        for t in c.get("titulos", []):
            du = T.em(c["id"], t[2]) - T.em(c["id"], t[1]); pre = .5 + len(t[0]) / 15
            if du < pre: A.append(f"{c['id']}: titulo '{t[0]}' fica {du:.1f}s; leitura pede {pre:.1f}s")
        for so in c.get("sons", []):
            t = T.em(c["id"], so[1]); p = next((p for p in T.d[c["id"]]["palavras"] if p["ini"] - .02 <= t < p["fim"] - .08), None)
            if p and so[2] >= .6: A.append(f"{a + t:.1f}s: som '{so[0]}' alto em cima de '{p['p']}'; ponha logo depois da palavra")
        ps = T.d[c["id"]]["palavras"]; r = len(c["texto"]) / (ps[-1]["fim"] - ps[0]["ini"])
        if r > 19: A.append(f"{c['id']}: fala densa ({r:.0f} letras por segundo); corte palavras")
    if ep.get("metodo") == 2:
        from conf import C
        m, g, c1 = C["metodo2"], ep["gancho"], ep["cenas"][0]["id"]
        for k, lim in (("tema", m["tema_ate"]), ("pergunta", m["pergunta_ate"])):
            t = T.em(c1, g[k]); (A if t > lim + .1 else I).append(f"gancho: {k} aos {t:.1f}s (limite {lim}s)")
        (A if x > m["duracao"][1] + 1 and not ep.get("motivo_duracao") else I).append(f"duracao {x:.1f}s (alvo {m['duracao'][0]} a {m['duracao'][1]}s)")
    return A, I


if __name__ == "__main__":
    A, I = exame(sys.argv[1], "final" in sys.argv[2:])
    for t in A: print("AVISO", t)
    for t in I: print("  ", t)
    print(f"qualidade: {len(A)} pontos para conferir"); sys.exit(any("GRAVE" in t for t in A))
