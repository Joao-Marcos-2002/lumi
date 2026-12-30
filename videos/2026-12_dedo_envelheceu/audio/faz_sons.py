"""Efeitos e musica deste video, todos sintetizados. Uso: faz_sons.py (grava em audio/sons)"""
import json, sys, tempfile
from pathlib import Path
AQ = Path(__file__).resolve().parent; P = AQ.parent; SONS = AQ / "sons"; SONS.mkdir(exist_ok=True); sys.argv = ["x", tempfile.mkdtemp()]
exec((AQ / "sintese_memes.py").read_text(encoding="utf-8")); coro_, funebre_, aparece_, some_ = coro, funebre, aparece, some
exec((AQ / "sintese_ironia.py").read_text(encoding="utf-8"))
def corta(x, d, f=.004): return pontas(x[:int(d * TX)], .001, f)
def soma(d, *xs):
    o = np.zeros(int(d * TX))
    for t, x, g in xs: poe(o, t, x[:max(0, len(o) - int(t * TX))], g)
    return o
def assobio(a, b, d): return pontas(np.sin(fase(np.geomspace(a, b, int(d * TX)))), .02, .05)
def toque(f, d, k): q = tt(d); return np.sin(PI2 * f * q) * np.exp(-q * k)
ruidinho = lambda d, lo, hi, k: norm(banda(R.standard_normal(int(d * TX)), lo, hi)) * np.exp(-tt(d) * k)
def sopro(d, lo, hi): return pontas(norm(banda(R.standard_normal(int(d * TX)), lo, hi)) * np.sin(np.pi * tt(d) / d) ** 1.4, .01, .03)
def chinelo(n, dt): return soma(n * dt + .2, *[(i * dt, ruidinho(.07, 500, 3200, 60), .9) for i in range(n)], *[(i * dt + .045, toque(210 + 40 * (i % 2), .06, 50), .7) for i in range(n)])
def sino(f, d=2.4): q = tt(d); return pontas(sum(a * np.sin(PI2 * f * h * q) * np.exp(-q * k) for h, a, k in ((.5, .5, 1.1), (1, 1, 1.5), (1.19, .5, 2), (2, .45, 2.8), (2.74, .3, 4))), .002, .4)
def grasnido(f=430): x = voz([f * 1.15, f * 1.3, f * .8], .24, ((900, 90, 1), (1500, 130, .9), (2600, 200, .5)), .05); return pontas(np.tanh(2.2 * x), .006, .05)
fol = g_folego()
E = dict(trovao=norm(soma(1.5, (0, bum(1.3), 1), (0, ruidinho(1.2, 50, 500, 3.2), .55))), papel=norm(soma(.5, (0, ruidinho(.16, 1800, 9000, 22), 1), (.17, ruidinho(.22, 1500, 8000, 16), .7))),
 corrida=norm(chinelo(6, .155)), grito_corre=corta(fol, .92, .004), escorrega=norm(soma(.5, (0, assobio(700, 2300, .4), .8), (0, ruidinho(.2, 900, 5000, 14), .4))),
 mergulho=norm(soma(1.1, (0, bum(.5), .8), (.0, ruidinho(1.0, 400, 6500, 5), 1), *[(.3 + i * .075, assobio(300 + 70 * i, 620 + 90 * i, .07), .28) for i in range(7)])),
 caneta=pontas(norm(banda(R.standard_normal(int(.8 * TX)), 2500, 7000) * (.35 + .65 * np.abs(np.sin(PI2 * 5.5 * tt(.8))))), .02, .05), brilho=norm(soma(1.1, *[(i * .07, toque(f, .9, 6), .7) for i, f in enumerate((1568, 1976, 2349, 3136))])),
 chicote=sopro(.32, 500, 5000), sino=norm(sino(196)), microfonia=pontas(np.sin(fase(np.linspace(2350, 2520, int(.34 * TX)))) * np.linspace(.3, 1, int(.34 * TX)), .06, .02), escorregador=sopro(.95, 300, 2600),
 grito_alegre=corta(voz([430, 520, 560, 545, 500], .8, rouco=.05), .78, .06), zip=norm(soma(.5, (0, ruidinho(.4, 1200, 6000, 9) * (np.sin(fase(np.linspace(40, 12, int(.4 * TX)))) > 0), 1), (.0, assobio(1200, 240, .4), .6))),
 choque=norm(soma(.7, *[(i * .15, np.tanh(2 * toque(90, .1, 24) + ruidinho(.1, 2000, 9000, 40)), 1 - i * .15) for i in range(4)])), aperto=pontas(norm(np.sin(fase(np.linspace(260, 70, int(.6 * TX)))) + .5 * norm(banda(R.standard_normal(int(.6 * TX)), 200, 900))), .02, .2),
 murcha=norm(soma(.9, (0, pontas(np.sin(fase(np.geomspace(620, 130, int(.8 * TX)) * (1 + .05 * np.sin(PI2 * 9 * tt(.8))))), .02, .15), 1), (0, sopro(.8, 800, 4000), .35))), dobra=norm(soma(.5, *[(i * .07, ruidinho(.07, 700, 3800, 45), 1 - i * .12) for i in range(5)])),
 coro=norm(coro_()), panela=norm(panela()), pato=norm(soma(.7, (0, grasnido(), 1), (.27, grasnido(380), .8))))
for n, x in E.items(): assert np.isfinite(x).all(); sf.write(SONS / f"{n}.wav", x * .95, TX, subtype="PCM_16")
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "projeto/sistema")); from tempo import Tempos
T = Tempos(P); ini = {}; x = 0.
for c in T.d: ini[c] = x; x += T.dur(c)
FIM = x; t = lambda c, r: ini[c] + T.em(c, r); M = np.zeros(int((x + 1) * TX))
def clima(a, b, fs, g, pulso=0):
    d = b - a; q = tt(d); y = norm(banda(sum(serra(np.full(len(q), f) * (1 + .003 * np.sin(PI2 * .3 * q + i)), 7) for i, f in enumerate(fs)), 40, 700)); o = pontas(y * .5, .15, .06)
    if pulso:
        for k in range(int(d / pulso)): poe(o, k * pulso, toque(fs[0] * 2, .22, 16), .5)
    poe(M, a, o, g)
def praia(a, b, g=.8, bpm=132, tom=1.):          # dedilhado leve de verao; corta seco em b
    s = 60 / bpm / 2; o = np.zeros(int((b - a) * TX)); ac = [("C4", "E4", "G4", "C5"), ("A3", "E4", "A4", "C5"), ("F4", "A4", "C5", "F5"), ("G3", "D4", "G4", "B4")]; k = 0; q = 0.
    while q < b - a:
        c = ac[(k // 8) % 4]
        if k % 8 in (0, 3, 6): poe(o, q, pizz(hz(c[0]) * tom / 2, .5), .9)
        if k % 8 in (1, 2, 4, 5, 7): [poe(o, q + i * .008, pizz(hz(n) * tom, .28), .34) for i, n in enumerate(c[1:])]
        if k % 2: poe(o, q, ruidinho(.04, 5000, 12000, 90), .1)
        q += s; k += 1
    poe(M, a, pontas(o, .002, .004), g)
def galope(a, b, g=.8):
    o = np.zeros(int((b - a) * TX)); s = .0775; k = 0; q = 0.
    while q < b - a: poe(o, q, pizz(hz(("E4", "A4", "C5", "A4", "E5", "C5", "A4", "D#4")[k % 8]) * (1.06 ** (k // 8)), .16), .7); (k % 2 == 0) and poe(o, q, pizz(hz("A2"), .2), .8); q += s; k += 1
    poe(M, a, pontas(o, .002, .004), g)
praia(0, t("C1", "@anos.") - .02); sf.write(SONS / "abre.wav", norm(soma(.6, (0, bum(.4), .8), (0, sopro(.4, 700, 7000), .7))) * .9, TX, subtype="PCM_16")
fc = t("C1", "@setenta") + .22; o = np.zeros(int((fc + 1.2) * TX)); q = 0.; k = 0        # relogio da idade: acelera, segura e apita no 86
while q < fc - .03: poe(o, q, toque(1250 + 14 * k + 260 * (k % 2), .05, 85), .55); k += 1; q += float(np.interp(q, [0, 1.5, 1.7, fc - .5, fc], [.13, .055, .1, .1, .045]))
poe(o, fc, sino(1046, .9), 1.); poe(o, fc, toque(2093, .5, 9), .4); sf.write(SONS / "contador.wav", norm(o) * .9, TX, subtype="PCM_16")
clima(ini["C2"], t("C2", "@maturidade.") + .55, (73.4, 110, 146.8), .4); m = T.em("C2", "@maturidade.") + ini["C2"] + .6; galope(m, m + 1.0, 1.)
clima(ini["C3"], ini["C4"], (65.4, 98, 116.5, 155.6), .75)
for i, n in enumerate(("G4", "Eb4", "C4", "D4", "Eb4", "C4", "G3", "C4")): poe(M, ini["C3"] + .1 + i * .48, sino(hz(n), 1.2), .32)
clima(ini["C4"], ini["C5"] - .1, (55, 58.3, 82.4), .9); fu = norm(funebre_()); d = t("C5", "@hoje") - .06 - ini["C5"]; print("marcha", round(len(fu) / TX, 1), "para", round(d, 1)); poe(M, ini["C5"], corta(np.pad(fu, (0, TX * 8)), d, .02), .8); clima(ini["C5"], ini["C5"] + d, (49, 73.4, 98), .35)
praia(t("C5", "@hoje") - .04, ini["C6"] - .02, 1., 150, 1.122); clima(t("C6", "@Na") - .02, t("C7", "@murcha"), (65.4, 98, 130.8), .7, .46); clima(t("C7", "@murcha"), ini["C8"], (58.3, 87.3, 116.5), .7, .46)
clima(ini["C8"], t("C8", "@voltou"), (65.4, 98, 130.8, 164.8), .5); praia(t("C8", "@voltou"), t("C8", "@O") - .1, .8, 120); clima(t("C8", "@O") - .1, ini["C9"] - .5, (73.4, 110, 174.6), .5); praia(ini["C9"], FIM, .9)
sf.write(SONS / "trilha.wav", M / np.abs(M).max() * .8, TX, subtype="PCM_16"); print(len(E), "efeitos; trilha", round(FIM, 1), "s"); print(" | ".join(f"{n} {len(y) / TX:.2f}" for n, y in E.items()))
