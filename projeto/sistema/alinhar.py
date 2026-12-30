"""Localiza cada palavra num audio sem tempos. A Kokoro le o mesmo texto (tempos conhecidos) e serve so de regua: nunca vai para o video."""
import re
import numpy as np
from pathlib import Path
from conf import C
TX, HOP = 24000, 240
_k = {}


def _motor():
    if not _k:
        from kokoro_onnx import Kokoro
        from misaki.espeak import EspeakG2P
        m = Path(C["kokoro_modelos"]); _k["k"] = Kokoro(str(m / "kokoro-v1.0.onnx"), str(m / "voices-v1.0.bin")); _k["g"] = EspeakG2P(language="pt-br")
    return _k["k"], _k["g"]


def guia(fala, voz="pm_santa"):
    """(audio, [[ini, fim] por palavra de fala.split()]). '~' une palavras ditas que valem uma so na tela."""
    k, g = _motor(); fs = fala.split(); fon = " ".join(g(fala.replace("~", " "))[0].split())
    a, _, m = k.create_timed(fon, voz, speed=1.0, is_phonemes=True)
    m = [(x.phoneme, x.start, x.end) if hasattr(x, "phoneme") else tuple(x) for x in m]; gs, i = [], 0
    for p in fon.split(" "): gs.append([m[i][1], m[i + len(p) - 1][2]]); i += len(p) + 1
    if len(gs) == sum(f.count("~") + 1 for f in fs) != len(fs):
        it = iter(gs); gs = [(lambda q: [q[0][0], q[-1][1]])([next(it) for _ in range(f.count("~") + 1)]) for f in fs]
    if len(gs) != len(fs):                       # espeak juntou ou separou palavras: reparte por tamanho
        print("AVISO regua:", len(gs), "grupos para", len(fs), "palavras em:", fala)
        p = np.cumsum([0] + [len(f) + 1 for f in fs]); p = gs[0][0] + (gs[-1][1] - gs[0][0]) * p / p[-1]; gs = [[p[j], p[j + 1]] for j in range(len(fs))]
    return np.asarray(a, "float32"), np.array(gs, float)


def _feat(a):
    n = 1024; a = np.pad(a, n // 2); F = np.lib.stride_tricks.sliding_window_view(a, n)[::HOP] * np.hanning(n)
    P = np.abs(np.fft.rfft(F)) ** 2; q = np.fft.rfftfreq(n, 1 / TX); mel = lambda x: 2595 * np.log10(1 + x / 700)
    e = np.linspace(mel(80), mel(8000), 42)
    B = np.stack([np.clip(np.minimum((mel(q) - e[i]) / (e[i + 1] - e[i]), (e[i + 2] - mel(q)) / (e[i + 2] - e[i + 1])), 0, None) for i in range(40)])
    L = np.log(P @ B.T + 1e-6); X = L @ np.cos(np.pi / 40 * (np.arange(40)[:, None] + .5) * np.arange(1, 14))
    X = (X - X.mean(0)) / (X.std(0) + 1e-6); D = np.gradient(X, axis=0); D /= D.std(0) + 1e-6
    return np.c_[X, D * .7, (L.mean(1) - L.mean())[:, None] / L.std() * 2]


def _dtw(X, Y):
    D = np.sqrt(np.maximum((X ** 2).sum(1)[:, None] + (Y ** 2).sum(1) - 2 * X @ Y.T, 0)); n, m = D.shape; A = np.full((n + 1, m + 1), np.inf); A[0, 0] = 0
    for s in range(n + m - 1):
        i = np.arange(max(0, s - m + 1), min(n, s + 1)); j = s - i; A[i + 1, j + 1] = D[i, j] + np.minimum(A[i, j], np.minimum(A[i, j + 1], A[i + 1, j]))
    i, j, P = n, m, []
    while i > 0 and j > 0:
        P.append((i - 1, j - 1)); b = int(np.argmin([A[i - 1, j - 1], A[i - 1, j], A[i, j - 1]])); i -= b != 2; j -= b != 1
    return np.array(P[::-1])


def energia(a, jan=240):
    """dB por quadro de 10 ms."""
    n = len(a) // jan; return 10 * np.log10(np.mean(a[:n * jan].reshape(n, jan) ** 2, 1) + 1e-10)


def pausas(a, minimo=.12):
    """[(ini, fim)] dos silencios reais do audio, incluindo as pontas."""
    e = energia(a); q = e < np.percentile(e, 95) - 32; out, i = [], 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if (j - i) * .01 >= minimo or i == 0 or j == len(q): out.append((i * .01, j * .01))
            i = j
        else: i += 1
    return out


def _uma(audio, falas, voz):
    """falas = texto falado por cena. Devolve, por cena, matriz [ini, fim] de cada palavra em segundos do audio."""
    G, W, t = [], [], 0.
    for f in falas:
        a, w = guia(f, voz); sil = np.zeros(int(.25 * TX), "float32"); W.append(w + t); G += [a, sil]; t += (len(a) + len(sil)) / TX
    P = _dtw(_feat(np.concatenate(G)), _feat(np.asarray(audio, "float32"))); x, y = P[:, 0] * HOP / TX, P[:, 1] * HOP / TX
    ux = np.unique(x); ini = fim = np.array([y[x == u].min() for u in ux])   # num som esticado ("s" longo), vale onde ele comeca
    ps = pausas(audio); R = []
    for w in W:
        r = np.c_[np.interp(w[:, 0], ux, ini), np.interp(w[:, 1], ux, fim)]
        for v in r:                              # encosta nos silencios reais, que sao medidos e nao estimados
            for a, b in ps:
                if a - .06 <= v[0] < b: v[0] = b
                if a < v[1] <= b + .06: v[1] = a
            v[1] = max(v[1], v[0] + .03)
        R.append(r)
    return R


def _chiado(a):
    """True por quadro de 10 ms em que domina o som agudo de s, z, x, ch."""
    n = 480; F = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(a, n // 2), n)[::HOP] * np.hanning(n))) ** 2
    q = np.fft.rfftfreq(n, 1 / TX); t = F.sum(1); return (F[:, q > 3500].sum(1) > .5 * t) & (t > np.percentile(t, 95) * 10 ** -3.2)


def recua_chiado(a, falas, R):
    """Os tempos da Kokoro marcam a vogal quando a palavra abre com s/z/x: volta ate o inicio do chiado."""
    h = _chiado(np.asarray(a, "float32")); ant = ("", -1.)
    for f, r in zip(falas, R):
        for p, v in zip(f.split(), r):
            p = p.lower().strip('"(')
            if re.match(r"s|z|x|ch|c[eiéêíî]", p) and not re.search(r"[szx][.,!?:;]*$", ant[0]):
                i = int(round(v[0] * 100))
                while i < len(h) - 1 and not h[i] and i > v[0] * 100 - 3: i -= 1
                j = i
                while j > 0 and h[j - 1] and v[0] - j / 100 < .3: j -= 1
                if h[i]: v[0] = max(j / 100, ant[1] + .02)
            ant = (p, v[0])
    return R


def ancora_pausas(audio, falas, R):
    """Pausa longa cai na pontuacao. Se caiu a ate 2 palavras dela, recoloca essas palavras do lado certo."""
    fs = [p for f in falas for p in f.split()]; w = np.concatenate(R); pt = [bool(re.search(r"[.,?!:;]$", p)) for p in fs]
    ps = pausas(audio, .25)
    for a, b in ps:
        i = int(np.searchsorted(w[:, 0], b - .02)) - 1                   # ultima palavra antes do fim da pausa
        if i < 0 or i >= len(fs) - 1 or pt[i]: continue
        c = [k for k in (i + 1, i - 1, i + 2, i - 2) if 0 <= k < len(fs) - 1 and pt[k]]
        if not c: print(f"AVISO pausa em {a:.2f}s longe de pontuacao, depois de '{fs[i]}'"); continue
        c = [k for k in c if not any(p != (a, b) and p[0] < w[k + 1, 0] + .10 and p[1] > w[k, 1] - .10 for p in ps)]     # pontuacao que ja tem a sua pausa nao recebe outra
        if not c: print(f"pausa em {a:.2f}s no meio da frase, depois de '{fs[i]}': pontuacao vizinha ja tem a sua"); continue
        k = c[0]; l = lambda q: np.array([len(x) + 1 for x in fs[q]], float)
        if k > i: q, t0, t1 = slice(i, k + 1), w[i, 0], a                 # palavras i..k cabem antes da pausa
        else: q, t0, t1 = slice(k + 1, i + 2), b, w[i + 1, 1]             # palavras k+1..i+1 vem depois dela
        m = np.r_[0, np.cumsum(l(q))]; m = t0 + (t1 - t0) * m / m[-1]; w[q, 0], w[q, 1] = m[:-1], m[1:]
        if k > i: w[k + 1, 0] = b; w[k + 1, 1] = max(w[k + 1, 1], b + .08)
        else: w[k, 1] = a
        print(f"pausa em {a:.2f}s ancorada depois de '{fs[k]}'")
    n = np.cumsum([len(f.split()) for f in falas])[:-1]; return np.split(w, n)


REGUAS = ("pm_santa", "pf_dora", "pm_alex")


def alinhar(audio, falas, voz=None):
    """Mediana de tres reguas: uma regua errar numa palavra nao desloca a animacao. Avisa onde elas discordam."""
    if voz: return recua_chiado(audio, falas, _uma(audio, falas, voz))
    T = [_uma(audio, falas, v) for v in REGUAS]; R = []
    for f, *ws in zip(falas, *T):
        m = np.median(ws, 0); d = np.ptp([w[:, 0] for w in ws], 0)
        m[:, 1] = np.maximum(m[:, 1], m[:, 0] + .03); m[1:, 0] = np.maximum(m[1:, 0], m[:-1, 0] + .02); R.append(m)
        for p, x, t in zip(f.split(), d, m[:, 0]):
            if x > .12: print(f"AVISO reguas discordam {x * 1000:.0f} ms em '{p}' ({t:.2f}s)")
    return recua_chiado(audio, falas, ancora_pausas(audio, falas, R))
