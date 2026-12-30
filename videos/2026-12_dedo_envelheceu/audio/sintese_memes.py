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

def ronco():
    d = 1.5; o = np.zeros(int(d * TX)); p = 0.
    while p < d - .2:
        L = R.uniform(.05, .13); t = tt(L); f = (70 + 85 * np.sin(np.pi * p / d) + R.uniform(-15, 20)) * (1 + .6 * t / L); poe(o, p, sum(np.sin(h * fase(f)) / h ** .8 for h in range(1, 8)) * np.sin(np.pi * t / L) ** .6, R.uniform(.6, 1)); p += L * R.uniform(.5, .85)
    o = np.tanh(2.2 * norm(o)); poe(o, 0, bum(1.2), .7); return pontas(norm(o), .002, .25)
def riscado():
    v = np.concatenate([np.linspace(1, 5, 9000), np.linspace(5, -6, 9000), np.linspace(-6, .4, 6000)]); f = np.abs(v) * 190 + 60; return pontas(norm(banda(serra(f, 9) + .9 * R.standard_normal(len(f)) * (np.abs(v) / 6), 350, 5500) * (np.abs(v) / 6) ** .5), .002, .05)
def boing(): t = tt(.9); return pontas(norm(np.sin(fase(170 * (1 + .55 * np.sin(PI2 * 13 * t * (1 + .5 * t)) * np.exp(-t * 2.2)) + 120 * t)) * np.exp(-t * 3.4) + .3 * np.sin(2 * fase(170 + 120 * t)) * np.exp(-t * 6)))
def trombone():
    o = np.zeros(int(2.9 * TX))
    for n, a, d, v in (("Bb3", 0, .38, 0), ("A3", .42, .38, 0), ("Ab3", .84, .38, 0), ("G3", 1.26, 1.5, .03)): poe(o, a, metal(hz(n), d, v, hz(n) * (.94 if v else 1)))
    return reverb(o, .6, .15)
def dundun():
    o = np.zeros(int(2.8 * TX))
    for ns, a, d in ((("Eb3", "Eb4", "G4"), 0, .3), (("C3", "C4", "Eb4"), .42, .3), (("F#2", "F#3", "C4", "Eb4"), .84, 1.7)):
        for n in ns: poe(o, a, metal(hz(n), d, .012 if d > 1 else 0), .5)
        poe(o, a, bum(1.), .5)
    return reverb(o, 1.2, .3)
def montanha():      # Grieg, 1875: acelera e corta seco
    A = "B2 C#3 D3 E3 F#3 D3 F#3 - F3 C#3 F3 - E3 C3 E3 - B2 C#3 D3 E3 F#3 D3 F#3 B3 A3 F#3 D3 F#3 A3 - - -".split(); o = np.zeros(int(14 * TX)); t = .02; k = 0; total = 32 * 2
    for volta in range(2):
        for i, n in enumerate(A):
            p = .235 - .115 * (k / total) ** 1.1
            if n != "-":
                poe(o, t, pizz(hz(n) * (1 + volta)), .55 + .45 * k / total)
                if volta: poe(o, t, pizz(hz(n)), .5)
            if i % 4 == 0: poe(o, t, pizz(hz("B1"), .4), .55)
            elif i % 4 == 2: poe(o, t, pizz(hz("F#2"), .25), .35)
            t += p; k += 1
    return pontas(norm(o[:int(t * TX)]), .002, .01)
def funebre():       # Chopin, 1839: corneta que desafina no fim
    o = np.zeros(int(7.4 * TX)); t = 0; b = .62
    for n, d in (("Bb3", 1), ("Bb3", .75), ("Bb3", .25), ("Bb3", 1), ("C#4", .75), ("C4", .25), ("C4", .75), ("Bb3", .25), ("Bb3", .75), ("A3", .25), ("Bb3", 2.2)):
        fim = d > 2; poe(o, t, metal(hz(n), d * b * .94, .035 if fim else .008, hz(n) * (.80 if fim else 1))); t += d * b
    return reverb(o[:int((t + .1) * TX)], .9, .22)
def grilos():
    o = np.zeros(int(2.4 * TX))
    for i in range(4):
        for j in range(3): t = tt(.045); poe(o, .15 + i * .58 + j * .062, np.sin(PI2 * (4300 + 60 * j) * t) * np.sin(np.pi * t / .045))
    return norm(o) * .5
def bip(): return pontas(np.sin(PI2 * 1000 * tt(.55)), .004, .01) * .6
def freada(): t = tt(.95); f = 1050 + 130 * np.sin(PI2 * 7 * t) - 260 * t; return pontas(norm(banda(np.tanh(2 * np.sin(fase(f)) + 1.2 * np.sin(fase(f * 1.51))) + .5 * R.standard_normal(len(t)), 600, 5200) * (1 - .45 * t)), .01, .08)
def aparece(): t = tt(.34); return pontas(norm(np.sin(fase(260 + 900 * (t / .34) ** 2)) + .35 * np.sin(2 * fase(260 + 900 * (t / .34) ** 2))), .004, .05)
def some(): t = tt(.42); f = 1150 * np.exp(-t * 5.5) + 110; o = np.zeros(int(.6 * TX)); poe(o, 0, pontas(np.sin(fase(f)) * np.exp(-t * 2), .004, .03)); q = tt(.09); poe(o, .42, pontas(np.sin(fase(500 + 5200 * q)) * np.exp(-q * 22)), .9); return norm(o)
def coro():
    d = 2.2; t = tt(d); o = np.zeros(len(t))
    for n in ("D4", "F#4", "A4", "D5", "F#5"):
        for k in range(3): o += banda(serra(hz(n) * (1 + .006 * (k - 1) + .007 * np.sin(PI2 * (4.7 + .4 * k) * t + k)), 9), 500, 1300)
    return reverb(pontas(norm(o), .18, .5), 1.4, .35)
def corneta(): return pontas(np.tanh(1.8 * norm(banda(sum(serra(np.full(int(.95 * TX), f) * (1 + .01 * np.sin(PI2 * 31 * tt(.95)))) for f in (233, 294, 349)), 200, 3600))), .01, .08) * .8
def tocata():        # Bach: orgao
    o = np.zeros(int(3.6 * TX)); t = 0
    for n, d in (("A4", .11), ("G4", .11), ("A4", .95), ("G4", .12), ("F4", .12), ("E4", .12), ("D4", .12), ("C#4", .42), ("D4", 1.0)):
        q = tt(d); poe(o, t, pontas(sum(np.sin(PI2 * hz(n) * h * q) * a for h, a in ((.5, .8), (1, 1), (2, .7), (3, .3), (4, .4), (6, .2))), .008, .03)); t += d
    return reverb(o, 1.3, .3)
