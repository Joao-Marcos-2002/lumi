"""Sons de comedia sintetizados do zero. Melodias: Grieg, Chopin e Bach (dominio publico). Uso: sons_meme.py <pasta_saida>"""
import sys, subprocess, numpy as np, soundfile as sf
from pathlib import Path
O = Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True); TX = 48000; R = np.random.default_rng(7); PI2 = 2 * np.pi
import sys; from pathlib import Path as _P; sys.path.insert(0, str(_P(__file__).resolve().parents[3] / "projeto/sistema")); from conf import FF
tt = lambda d: np.arange(int(d * TX)) / TX
fase = lambda f: PI2 * np.cumsum(f) / TX
norm = lambda x: x / (np.abs(x).max() + 1e-9)
def banda(x, lo, hi):
    f = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / TX); return np.fft.irfft(f / (1 + (lo / np.maximum(q, 1)) ** 4) / (1 + (q / hi) ** 4), len(x))
def pontas(x, a=.004, b=.04):
    n, m = int(a * TX), int(b * TX); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x
def poe(o, t, x, g=1.):
    i = int(t * TX); k = min(len(x), len(o) - i)
    if k > 0: o[i:i + k] += g * x[:k]
N = {"C": 0, "C#": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "Ab": 8, "G#": 8, "A": 9, "Bb": 10, "B": 11}
hz = lambda n: 440 * 2 ** ((N[n[:-1]] + 12 * int(n[-1]) - 57) / 12)
serra = lambda f, k=14: sum(np.sin(h * fase(f)) / h for h in range(1, k))
def pizz(f, d=.32): t = tt(d); return pontas(sum(np.sin(PI2 * f * h * t) * np.exp(-t * (7 + 5 * h)) / h for h in range(1, 7)))
def metal(f, d, vib=0., f1=None):
    t = tt(d); ff = np.linspace(f, f1 or f, len(t)) * (1 + vib * np.sin(PI2 * 5.5 * t) * np.minimum(t * 3, 1)); return pontas(banda(serra(ff), 120, 1700) * np.minimum(t / .03, 1), .01, min(.08, d / 3))
def reverb(x, d=1.0, g=.3): r = R.standard_normal(int(d * TX)) * np.exp(-tt(d) * 5 / d); n = len(x) + len(r); y = np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(r, n), n); return norm(np.pad(norm(x), (0, len(r))) + g * norm(y))
def bum(d=1.3): t = tt(d); return norm(np.tanh(3 * np.sin(fase(95 * np.exp(-t * 9) + 38)) * np.exp(-t * 3.2)) + .5 * banda(R.standard_normal(len(t)), 60, 1200) * np.exp(-t * 16))

def voz(f0, d, forms=((820, 90, 1), (1250, 110, .7), (2700, 170, .35), (3500, 220, .2)), rouco=.12):
    """Garganta falsa: pulso de serra passado por formantes de vogal. Propositalmente pouco humana."""
    n = int(d * TX); f = np.broadcast_to(np.asarray(f0, float), n) if np.ndim(f0) == 0 else np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(f0)), f0)
    ph = np.cumsum(f) / TX; s = 2 * (ph % 1) - 1 + rouco * R.standard_normal(n); F = np.fft.rfft(s); q = np.fft.rfftfreq(n, 1 / TX)
    return norm(np.fft.irfft(F * sum(a / np.sqrt(1 + ((q - c) / b) ** 2) for c, b, a in forms), n))
def g_reto(): return pontas(voz(392, 1.15, rouco=.05), .002, .002)
def g_turma():
    o = np.zeros(int(1.5 * TX))
    for i, f in enumerate((233, 294, 349, 415, 523)): poe(o, i * .06, voz(f, 1.5 - i * .06, rouco=.05))
    return pontas(norm(o), .002, .002)
def g_folego():
    a = voz([360, 420, 415, 400], 1.5); ar = banda(R.standard_normal(int(.38 * TX)), 900, 5000) * np.sin(np.pi * np.linspace(0, 1, int(.38 * TX))) * .22; b = voz([360, 425, 420, 415, 410], 2.0)
    return np.concatenate([pontas(a, .01, .01), np.zeros(4000), norm(ar) * .25, np.zeros(3000), pontas(b, .01, .003)])
def g_mini(): return pontas(voz([900, 980, 860], .26, ((1100, 120, 1), (1900, 160, .7), (3800, 260, .4)), .03), .004, .02)
def g_estourado(): x = voz([420, 560, 545, 560, 530], 1.3, rouco=.3); x = np.repeat(x[::9], 9)[:len(x)]; return pontas(np.clip(9 * banda(x, 300, 3400), -1, 1) * .8, .001, .001)
def g_queda_longe():
    d = 4.2; t = tt(d); x = voz(520 * np.exp(-np.linspace(0, 1, 60) * .95), d) * np.exp(-t * .95); o = np.zeros(int(5.4 * TX)); poe(o, 0, pontas(x, .004, .3)); q = tt(.16); poe(o, 4.9, norm(np.sin(fase(240 * np.exp(-q * 9) + 60)) * np.exp(-q * 26)), .35); return o
def tombo(o, t, g=1.):
    k = R.integers(0, 5)
    if k == 0: d = .16; q = tt(d); poe(o, t, np.sin(fase(R.uniform(90, 170) * np.exp(-q * 7) + 45)) * np.exp(-q * 18), g)
    elif k == 1: d = .2; q = tt(d); f = R.uniform(280, 620); poe(o, t, sum(np.sin(PI2 * f * m * q) * np.exp(-q * (14 + 8 * m)) for m in (1, 2.76, 5.4)), .5 * g)
    elif k == 2: d = .13; q = tt(d); poe(o, t, norm(banda(R.standard_normal(len(q)), 500, 3500)) * np.exp(-q * 34), .8 * g)
    elif k == 3: d = .22; q = tt(d); f = R.uniform(260, 420); poe(o, t, np.sin(fase(f * (1 + .5 * np.sin(PI2 * 17 * q)))) * np.exp(-q * 11), .7 * g)
    else: d = .12; q = tt(d); poe(o, t, np.sin(fase(np.linspace(700, 1700, len(q)))) * np.sin(np.pi * q / d), .5 * g)
def queda_sem_fim():
    o = np.zeros(int(11.6 * TX)); t = .05
    for i in range(15): q = tt(.05); poe(o, t, sum(np.sin(PI2 * f * q) for f in (330 + 14 * (i % 2), 720)) * np.exp(-q * 60), .6); t += .062      # corre parado
    q = tt(.5); poe(o, t, np.sin(fase(np.linspace(650, 2100, len(q)))) * np.sin(np.pi * q / .5) ** .5, .55); t += .56                             # escorrega
    while t < 7.3: tombo(o, t); t += R.uniform(.09, .2)                                                                                          # cai, e cai, e cai
    poe(o, 7.4, bum(1.), .9); poe(o, 7.4, pontas(norm(banda(R.standard_normal(int(1.1 * TX)), 2500, 9000)) * np.exp(-tt(1.1) * 4)), .5)
    t = 9.0                                                                                                                                      # acabou? nao
    for i in range(16): poe(o, t, norm(sum(np.sin(PI2 * f * tt(.07)) * np.exp(-tt(.07) * 45) for f in (1850, 2900, 4300))), .4 * (1 - i / 22)); t += .22 * .87 ** i + .02
    return o
def panela(): 
    o = np.zeros(int(2.3 * TX))
    for a, g in ((0, 1), (.31, .6), (.5, .42), (.62, .3), (.7, .2)): q = tt(1.4); poe(o, a, sum(np.sin(PI2 * f * q) * np.exp(-q * k) for f, k in ((412, 3), (1093, 4), (1787, 5), (2551, 7), (3904, 10))), g)
    return pontas(o, .001, .3)
def urgente():       # vinheta de plantao original: grave demais para o assunto
    o = np.zeros(int(3.4 * TX))
    for i, ns in enumerate((("D3", "A3", "D4"), ("D3", "A3", "D4"), ("F3", "C4", "F4"), ("E3", "B3", "G#4"))):
        a, d = (0, .16, .32, .62)[i], (.13, .13, .27, 1.6)[i]
        for n in ns: poe(o, a, metal(hz(n), d, .006), .5)
        poe(o, a, bum(.8), .6)
    for i in range(12): poe(o, .62 + i * .13, norm(np.sin(PI2 * 1480 * tt(.03)) * np.exp(-tt(.03) * 90)), .3)
    return reverb(o, .9, .2)
def tensao(): d = 7.; t = tt(d); x = banda(sum(serra(np.full(len(t), f) * (1 + .003 * np.sin(PI2 * .3 * t + i)), 7) for i, f in enumerate((55, 58.3, 82.4))), 40, 600); o = pontas(norm(x) * .6, .6, 1.); [poe(o, a, bum(1.4), .8) for a in (1.6, 3.7, 5.8 - .5)]; return o
def palma_unica():
    o = np.zeros(int(3.1 * TX))
    for a in (.1, .62, 1.2, 1.71, 2.4): poe(o, a, norm(banda(R.standard_normal(int(.09 * TX)), 700, 2600)) * np.exp(-tt(.09) * 48), R.uniform(.7, 1))
    return reverb(o, .5, .1)
def apito_baleia(): d = 2.2; return reverb(pontas(np.sin(fase(np.interp(tt(d), [0, .7, 1.2, 2.2], [190, 330, 250, 145]) * (1 + .02 * np.sin(PI2 * 6 * tt(d))))) + .3 * voz([190, 330, 250, 145], d, ((400, 90, 1), (800, 120, .4)), .02), .2, .5), 1.6, .4)
