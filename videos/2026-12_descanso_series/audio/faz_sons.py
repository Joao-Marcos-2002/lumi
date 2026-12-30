import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "projeto/sistema")); from sons_base import *
V = Som(__file__); t, i = V.t, V.i
bip = lambda f=1480, d=.09: pontas(np.sin(PI2 * f * tt(d)) + .3 * np.sin(PI2 * 2 * f * tt(d)), .004, .02)
def esforco(d): q = tt(d); return pontas(np.tanh(1.6 * np.sin(fase(120 + 40 * q / d + 5 * np.sin(PI2 * 13 * q))) * (.6 + .4 * np.sin(PI2 * 27 * q))), .05, .1)
V.E(bipe=norm(bip()), bipes=norm(soma(.95, *[(k * .15, bip(1480, .05), .6 + .06 * k) for k in range(6)])), treme=norm(soma(.8, *[(k * .055, chi(.04, 1500, 6000, 80), .5 + .3 * (k % 2)) for k in range(13)])),
 passos=norm(soma(.4, (0, chi(.07, 150, 1300, 55), 1), (.2, chi(.07, 150, 1300, 55), .8))), forca=esforco(.75), ferro=norm(soma(.8, (0, bum(.45), 1), (0, ferro(1)[:int(.7 * TX)], .7), (.13, ferro(1)[:int(.4 * TX)], .25))),
 assovio=norm(soma(.85, (0, assobio(1250, 1700, .28), 1), (.34, assobio(1650, 1080, .42), .9))), sobe=norm(soma(.4, (0, assobio(320, 760, .24), .8), (.2, chi(.05, 1500, 6000, 80), .5))), placar=norm(soma(.3, (0, chi(.05, 400, 3500, 60), 1), (.02, toque(520, .2, 22), .6))),
 conta=norm(soma(1.5, *[(k * .17, toque(660 * 2 ** (k / 12), .12, 30), 1) for k in range(8)])), carrega=pontas(np.sin(fase(np.geomspace(240, 620, int(1.5 * TX)))) * (.55 + .45 * np.sin(PI2 * 11 * tt(1.5))), .05, .25), sino=norm(soma(1.0, (0, toque(1319, .9, 6), 1), (.1, chi(.05, 500, 3000, 70), .7))),
 tada=norm(soma(.9, *[(q, np.tanh(1.5 * sum(np.sin(PI2 * f * h * tt(d)) / h for h in range(1, 6))) * np.exp(-tt(d) * 3), .4) for q, d, ns in ((0, .12, (523,)), (.13, .7, (659, 784, 1047))) for f in ns])),
 cama=norm(soma(.6, (0, sopro(.3, 200, 1800), 1), (.12, bum(.35), .5))), ronco=norm(soma(1.35, (0, pontas(banda(R.standard_normal(int(.7 * TX)), 90, 750) * (.3 + .7 * (np.sin(PI2 * 26 * tt(.7)) > 0)), .15, .15) * 3, 1), (.85, sopro(.45, 900, 3500), .35))),
 tosse=norm(soma(.5, (0, chi(.12, 350, 2600, 26), 1), (.2, chi(.15, 300, 2200, 22), .85))))
b = lambda c, r: t(c, r)
V.praia(.05, i["C2"], .6, 138); V.praia(i["C2"], b("C2", "@O") - .05, .6, 138); V.espia(b("C2", "@O"), b("C2", "@chão.") + .1, .6, .19)
V.espia(i["C3"], b("C3", "@Saíram") - .1, .6); V.praia(b("C3", "@Saíram"), b("C3", "@repetições.") + .05, .6, 144); V.espia(b("C3", "@Antes") - .1, i["C4"], .55)
V.valsa(i["C4"], i["C5"], .5); V.valsa(i["C5"], b("C5", "@Quanto") - .1, .5); V.espia(b("C5", "@Quanto"), i["C6"], .55)
V.espia(i["C6"], b("C6", "@peso"), .6, .28); V.praia(b("C6", "@subiu."), b("C6", "@Gostou") - .1, .7, 144); V.valsa(b("C6", "@Gostou"), b("C6", "@mais.") + .1, .5, .34); V.valsa(i["C7"], b("C7", "@séries?."), .5, .34); V.fim()
