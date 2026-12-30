import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "projeto/sistema")); from sons_base import *
V = Som(__file__); t, i = V.t, V.i
esf = lambda d, n: soma(d, *[(k * d / n, sopro(d / n * 1.1, 1400 + 500 * (k % 2), 7000), .8) for k in range(n)])
borb = lambda d: norm(soma(d, *[(k * .055, pontas(np.sin(fase(np.linspace(190 + 70 * ((k * 7) % 5), 300 + 60 * ((k * 3) % 4), int(.05 * TX)))), .008, .02), .6 + .1 * (k % 3)) for k in range(int(d / .055) - 1)]))
V.E(envelope=norm(soma(.35, (0, sopro(.18, 1200, 6000), .8), (.15, chi(.06, 500, 4000, 60), 1))), trovao=baque(), mergulho=norm(soma(.8, (0, assobio(300, 900, .12), .7), (.08, sopro(.6, 600, 5000), .9))),
 toc=norm(soma(.6, *[(k * .16, chi(.07, 250, 1800, 55) + .6 * toque(210, .07, 40), 1) for k in range(3)])), grilo=norm(soma(1.0, *[(k * .28 + j * .035, toque(4300, .03, 60), .7) for k in range(3) for j in range(4)])),
 grude=norm(soma(.8, (0, assobio(520, 140, .45), .9), (.42, assobio(260, 620, .07), 1))), gargarejo=borb(.95), plim=toque(1568, .7, 7), coro=norm(soma(1.2, *[(0, pontas(toque(f, 1.1, 2.2), .05, .2), .6) for f in (392, 494, 587, 784)])),
 escovada=norm(esf(1.0, 6)), entala=norm(soma(.6, (0, sopro(.12, 900, 5000), .6), (.1, bum(.3), 1), (.12, assobio(420, 170, .25), .6))), corda=norm(soma(.7, *[(k * .06, chi(.04, 1800, 7000, 80), .7) for k in range(10)])),
 pop=norm(soma(.35, (0, assobio(280, 1100, .08), 1), (.07, bum(.2), .6))),
 porta=norm(soma(.6, (0, assobio(240, 420, .3), .25), (.3, baque()[:int(.29 * TX)], 1))), guarda=norm(soma(.4, (0, sopro(.16, 700, 6000), .8), (.13, chi(.06, 800, 5000, 60), 1))), vira=norm(soma(.35, (0, sopro(.12, 600, 4000), .5), (.1, chi(.07, 300, 2200, 50) + .5 * toque(260, .07, 40), 1))),
 risco=norm(soma(.4, (0, assobio(1500, 260, .13), .8), (.1, assobio(300, 1300, .09), .7), (0, chi(.25, 1500, 7000, 14), .6))),
 lingua=pontas(np.tanh(2.5 * sum(np.sin(fase(np.concatenate([np.geomspace(330, 415, int(.12 * TX)), np.full(int(.42 * TX), 415.), np.geomspace(415, 250, int(.2 * TX))]) * h)) / h for h in range(1, 7))), .01, .06))
metal = lambda f, d: pontas(np.tanh(1.6 * sum(np.sin(PI2 * f * h * tt(d) + .05 * np.sin(PI2 * 5.5 * tt(d))) / h for h in range(1, 7))), .012, .05)
torc = lambda d: pontas(norm(banda(R.standard_normal(int(d * TX)), 450, 2400)) * (.7 + .3 * np.sin(PI2 * 1.7 * tt(d))), .08, .3)
V.E(festa=norm(soma(1.75, (0, torc(1.7), .55), *[(q, metal(f, d), .5) for q, d, ns in ((0, .13, (392, 494)), (.15, .13, (392, 494)), (.3, .13, (392, 494)), (.45, .42, (523, 659)), (.9, .14, (494, 587)), (1.06, .6, (523, 659, 784))) for f in ns])))
b = lambda c, r: t(c, r)
V.espia(0, b("C1", "@aluguel.") + .03, .55); V.valsa(b("C1", "@aluguel.") + .35, b("C3", "@A") - .05, .6); V.valsa(b("C3", "@A"), b("C3", "@poltrona."), .55)
V.espia(i["C4"], i["C5"], .6); V.valsa(i["C5"], b("C5", "@esfregar.") - .02, .5); V.espia(i["C6"], b("C7", "@Então"), .8, .19); V.espia(i["C7"], b("C7", "@cantinho.") + .03, .85, .16)
fv = b("C8", "@vão.")
V.praia(b("C7", "@cantinho.") + .75, fv, .8, 150); poe(V.M, b("C7", "@cantinho.") + 2.2, torc(fv - b("C7", "@cantinho.") - 2.2), .1)
V.praia(i["C9"], b("C9", "@férias?."), .55, 104); V.espia(b("C9", "@férias?.") + .15, V.F, .5); V.fim()
