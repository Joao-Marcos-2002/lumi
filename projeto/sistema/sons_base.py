"""Sons e trilha comuns aos videos de historia, sintetizados do zero. Em audio/faz_sons.py:
  from sons_base import *; V = Som(__file__); V.E(nome=onda, ...); V.praia(a, b); V.clima(a, b, notas, ganho, pulso); V.fim()
Tempos: V.t("C2", "@palavra."), V.i["C2"], V.F (fim)."""
import sys, tempfile, json
from pathlib import Path
_S = Path(__file__).resolve().parent / "sintese"; _v = sys.argv; sys.argv = ["x", tempfile.mkdtemp()]
exec((_S / "sintese_memes.py").read_text(encoding="utf-8")); exec((_S / "sintese_ironia.py").read_text(encoding="utf-8")); sys.argv = _v
from tempo import Tempos
def corta(x, d, f=.004): return pontas(x[:int(d * TX)], .001, f)
def soma(d, *xs):
    o = np.zeros(int(d * TX))
    for t, x, g in xs: poe(o, t, x[:max(0, len(o) - int(t * TX))], g)
    return o
def assobio(a, b, d): return pontas(np.sin(fase(np.geomspace(a, b, int(d * TX)))), .02, .05)
def toque(f, d, k): q = tt(d); return np.sin(PI2 * f * q) * np.exp(-q * k)
def chi(d, lo, hi, k): return norm(banda(R.standard_normal(int(d * TX)), lo, hi)) * np.exp(-tt(d) * k)
def sopro(d, lo, hi): return pontas(norm(banda(R.standard_normal(int(d * TX)), lo, hi)) * np.sin(np.pi * tt(d) / d) ** 1.4, .01, .03)
def sino(f, d=2.4): q = tt(d); return pontas(sum(a * np.sin(PI2 * f * h * q) * np.exp(-q * k) for h, a, k in ((.5, .5, 1.1), (1, 1, 1.5), (1.19, .5, 2), (2, .45, 2.8), (2.74, .3, 4))), .002, .4)
def grasnido(f=430): x = voz([f * 1.15, f * 1.3, f * .8], .24, ((900, 90, 1), (1500, 130, .9), (2600, 200, .5)), .05); return pontas(np.tanh(2.2 * x), .006, .05)
def baque(): return norm(soma(.7, (0, bum(.6), 1), (0, chi(.12, 300, 3000, 40), .7), (.05, chi(.2, 150, 900, 18), .5)))
def ferro(n=2): return norm(soma(.9, *[(i * .11, sum(toque(f, .6, 7 + j * 3) for j, f in enumerate((612, 1433, 2310, 3720))) + 2 * chi(.6, 2000, 9000, 60), 1 - .3 * i) for i in range(n)]))
COMUNS = dict(abre=lambda: norm(soma(.6, (0, bum(.4), .8), (0, sopro(.4, 700, 7000), .7))), trovao=lambda: norm(soma(1.5, (0, bum(1.3), 1), (0, chi(1.2, 50, 500, 3.2), .55))), pato=lambda: norm(soma(.7, (0, grasnido(), 1), (.27, grasnido(380), .8))), porta=baque, coro=lambda: norm(coro()),
 zip=lambda: norm(soma(.5, (0, chi(.4, 1200, 6000, 9) * (np.sin(fase(np.linspace(40, 12, int(.4 * TX)))) > 0), 1), (0, assobio(1200, 240, .4), .6))), algema=lambda: norm(soma(.6, *[(i * .035, chi(.04, 2500, 9000, 90), .5) for i in range(5)], (.2, ferro(1)[:int(.4 * TX)], 1))),
 grade=lambda: norm(soma(1.3, (0, sopro(.3, 300, 2500), .4), (.12, ferro(2), 1), (.12, bum(.7), .8))), palma=lambda: norm(soma(1.2, *[(a, chi(.09, 700, 2600, 48), g_) for a, g_ in ((0, 1), (.42, .8), (.95, .65))])), caneta=lambda: pontas(norm(banda(R.standard_normal(int(.8 * TX)), 2500, 7000) * (.35 + .65 * np.abs(np.sin(PI2 * 5.5 * tt(.8))))), .02, .05),
 murcha=lambda: norm(soma(.9, (0, pontas(np.sin(fase(np.geomspace(620, 130, int(.8 * TX)) * (1 + .05 * np.sin(PI2 * 9 * tt(.8))))), .02, .15), 1), (0, sopro(.8, 800, 4000), .35))), choque=lambda: norm(soma(.7, *[(i * .15, np.tanh(2 * toque(90, .1, 24) + chi(.1, 2000, 9000, 40)), 1 - i * .15) for i in range(4)])),
 grito_alegre=lambda: corta(voz([430, 520, 560, 545, 500], .8, rouco=.05), .78, .06), mergulho=lambda: norm(soma(1.1, (0, bum(.5), .8), (0, chi(1.0, 400, 6500, 5), 1), *[(.3 + i * .075, assobio(300 + 70 * i, 620 + 90 * i, .07), .28) for i in range(7)])))
class Som:
    def __init__(s, arq, comuns=()):
        s.P = Path(arq).resolve().parents[1]; s.D = s.P / "audio/sons"; s.D.mkdir(parents=True, exist_ok=True); s.T = Tempos(s.P); s.i = {}; x = 0.
        for c in s.T.d: s.i[c] = x; x += s.T.dur(c)
        s.F = x; s.M = np.zeros(int((x + 1) * TX)); s.n = 0; s.E(**{k: COMUNS[k]() for k in comuns})
    def t(s, c, r): return s.i[c] + s.T.em(c, r)
    def E(s, **k):
        for n, x in k.items(): assert np.isfinite(x).all(), n; sf.write(s.D / f"{n}.wav", x / np.abs(x).max() * .93, TX, subtype="PCM_16"); s.n += 1
    def clima(s, a, b, fs, g=.7, pulso=0):
        d = b - a; q = tt(d); y = norm(banda(sum(serra(np.full(len(q), f) * (1 + .003 * np.sin(PI2 * .3 * q + i)), 7) for i, f in enumerate(fs)), 40, 700)); o = pontas(y * .5, .15, .06)
        if pulso:
            for k in range(int(d / pulso)): poe(o, k * pulso, toque(fs[0] * 2, .22, 16), .5)
        poe(s.M, a, o, g)
    def toca(s, a, notas, passo, g=.6, inst=None):
        for k, n in enumerate(notas):
            if n and n != "-": poe(s.M, a + k * passo, (inst or (lambda f: pizz(f, .4)))(hz(n)), g)
    def praia(s, a, b, g=.8, bpm=132, tom=1.):
        q0 = 60 / bpm / 2; o = np.zeros(int((b - a) * TX)); ac = [("C4", "E4", "G4", "C5"), ("A3", "E4", "A4", "C5"), ("F4", "A4", "C5", "F5"), ("G3", "D4", "G4", "B4")]; k = 0; q = 0.
        while q < b - a:
            c = ac[(k // 8) % 4]
            if k % 8 in (0, 3, 6): poe(o, q, pizz(hz(c[0]) * tom / 2, .5), .9)
            if k % 8 in (1, 2, 4, 5, 7): [poe(o, q + i * .008, pizz(hz(n) * tom, .28), .34) for i, n in enumerate(c[1:])]
            if k % 2: poe(o, q, chi(.04, 5000, 12000, 90), .1)
            q += q0; k += 1
        poe(s.M, a, pontas(o, .002, .004), g)
    def espia(s, a, b, g=.8, passo=.24, raiz=("A2", "C3", "E3", "D#3")):       # baixo de detetive
        o = np.zeros(int((b - a) * TX)); k = 0; q = 0.
        while q < b - a:
            poe(o, q, pizz(hz(raiz[k % 4]), .4), 1.)
            if k % 4 == 3: poe(o, q + passo / 2, chi(.05, 4000, 11000, 60), .25)
            q += passo; k += 1
        poe(s.M, a, pontas(o, .002, .01), g)
    def valsa(s, a, b, g=.7, passo=.28):
        o = np.zeros(int((b - a) * TX)); k = 0; q = 0.; ac = [("D3", "F4", "A4"), ("G3", "D4", "Bb4"), ("A3", "E4", "G4"), ("D3", "F4", "D5")]
        while q < b - a:
            c = ac[(k // 3) % 4]; poe(o, q, pizz(hz(c[0]), .6), 1.) if k % 3 == 0 else [poe(o, q, pizz(hz(n), .3), .4) for n in c[1:]]; q += passo; k += 1
        poe(s.M, a, pontas(o, .002, .02), g)
    def fim(s): sf.write(s.D / "trilha.wav", s.M / np.abs(s.M).max() * .8, TX, subtype="PCM_16"); print(s.P.name, s.n, "efeitos; trilha", round(s.F, 1), "s")
