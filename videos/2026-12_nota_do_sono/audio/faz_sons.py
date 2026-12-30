import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "projeto/sistema")); from sons_comicos import *
V = Som(__file__); t, i = V.t, V.i
def sineta(d=.8): q = tt(d); return pontas((np.sin(PI2 * 1850 * q) + .6 * np.sin(PI2 * 2770 * q)) * (np.sin(PI2 * 14 * q) > -.1) * np.exp(-1.6 * q), .004, .1)
V.E(acorda=norm(soma(1.0, *[(j * .09, toque(f, .6, 5), .8) for j, f in enumerate((784, 988, 1175, 1568))])), nota=norm(soma(.9, (0, toque(220, .3, 7), 1), (.0, bum(.15), .6), (.22, toque(165, .6, 5), 1))), desce=desce(),
    cafe=norm(soma(.7, *[(k * .15, soma(.14, (0, bum(.1), .8), (.02, assobio(240 + 40 * k, 480 + 50 * k, .08), .7)), 1) for k in range(3)])), carimbo=norm(soma(.5, (0, bum(.2), 1), (0, chi(.08, 200, 2400, 40), .8), (.2, chi(.05, 900, 4000, 70), .3))),
    triste=norm(soma(.9, (0, corda(196, .5, 5), 1), (.24, corda(174.6, .6, 5), 1))), feliz=norm(soma(.7, (0, toque(784, .3, 9), 1), (.13, toque(988, .3, 9), .9))), igual=igual(), vira=norm(soma(.5, (0, sopro(.25, 500, 5000), .8), (.24, bum(.12), .9))),
    caneta=norm(soma(.8, *[(k * .13, chi(.09, 2200, 7000, 26), .8) for k in range(5)])), sinal=sineta(), curte=norm(soma(.9, *[(k * .13, pop_(), .8 - .12 * k) for k in range(4)])))
def manha(a, b, g=.34, p=.18, tom=1., cor_=0):      # caixinha de escola: baixo de cordas e notas de xilofone
    M = [("F2", "A4", "C5", "F5"), ("D2", "A4", "D5", "F5"), ("G2", "Bb4", "D5", "G5"), ("C2", "Bb4", "C5", "E5")]; o = np.zeros(int((b - a) * TX)); q = 0.; k = 0
    while q < b - a - .05:
        c = M[k // 8 % 4]; x = b - a - q
        if k % 4 == 0: poe(o, q, corda(hz(c[0]) * 2 * tom, min(.5, x), 6), .75)
        if k % 8 in (1, 2, 4, 6, 7): poe(o, q, marimba(hz(c[1 + (k * 2 + k // 8) % 3]) * tom, min(.3, x)), .3 if not cor_ else .2)
        if k % 4 == 2 and not cor_: poe(o, q, chi(.03, 4000, 9000, 120), .11)
        q += p; k += 1
    poe(V.M, a, pontas(o, .02, .08), g)
manha(0, t("C1", "@três") - .1); manha(i["C2"], i["C3"] - .08, .3, .235, .84, 1); manha(i["C3"], i["C4"], .32, .17, 1.122); manha(i["C4"], i["C5"] - .1, .26, .2, 1, 1)
manha(i["C5"], i["C6"] - .05, .3, .19); manha(i["C6"], V.F, .36, .165, 1.122); V.fim()
