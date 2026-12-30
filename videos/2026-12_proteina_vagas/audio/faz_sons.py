import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "projeto/sistema")); from sons_base import *
V = Som(__file__); t, i = V.t, V.i
fala_ = lambda f, d=.16: pontas(np.tanh(1.6 * voz([f, f * 1.15, f * .9], d, ((600, 90, 1), (1300, 130, .7), (2500, 200, .3)), .05)), .01, .04)
murm = norm(soma(1.6, *[(.11 * j, fala_(150 + 47 * (j * 5 % 7)), .5 + .5 * (j % 2)) for j in range(12)]))
porta = norm(soma(1.0, (0, ferro(2)[:int(.6 * TX)], .7), (.02, bum(.4), 1), (.05, chi(.4, 200, 1500, 8), .5)))
halter = norm(soma(.9, (0, ferro(1)[:int(.6 * TX)], .8), (0, bum(.25), .6)))
mart = norm(soma(1.3, *[(j * .22, soma(.3, (0, toque(1433, .25, 16), .7), (0, toque(2310, .2, 22), .5), (0, bum(.1), .8)), 1) for j in range(4)]))
carim = norm(soma(.5, (0, bum(.2), 1), (0, chi(.06, 200, 2500, 50), .8), (.1, toque(150, .2, 18), .4)))
cac = lambda f: pontas(np.tanh(2.4 * voz([f, f * 1.7, f * .8], .13, ((1000, 100, 1), (1900, 150, .9), (3000, 200, .5)), .04)), .006, .03)
galo = norm(soma(.8, (0, cac(520), .8), (.15, cac(560), .8), (.31, cac(760), 1)))
pop = norm(soma(.25, (0, assobio(320, 900, .08), 1), (0, chi(.03, 900, 5000, 90), .4)))
graos = norm(soma(.8, *[(.045 * j + .012 * (j * 7 % 5), toque(900 + 130 * (j * 3 % 8), .05, 70), .6 + .4 * (j % 2)) for j in range(14)]))
pote = norm(soma(1.1, (0, assobio(1500, 260, .22), .3), (.2, baque(), 1), (.24, toque(120, .5, 8), .8)))
sobe = norm(soma(1.6, (0, pontas(assobio(330, 990, 1.3), .02, .1), 1), (0, pontas(assobio(332, 995, 1.3), .02, .1), .5)))
trava = norm(soma(.7, (0, toque(330, .3, 14), 1), (.12, toque(247, .5, 9), 1), (0, bum(.15), .7)))
bal = norm(soma(.8, *[(j * .13, toque(700 + 140 * (j % 2), .12, 22), .9 ** j) for j in range(4)], (.5, toque(1319, .3, 12), .8)))
certo = norm(soma(.8, (0, toque(880, .4, 9), 1), (.12, toque(1319, .6, 8), .9)))
vento = norm(soma(2.0, (0, sopro(2.0, 300, 1100), 1)))
V.E(murmurio=murm, porta=porta, halter=halter, martelo=mart, carimbo=carim, cacareja=galo, pop=pop, graos=graos, pote=pote, sobe=sobe, trava=trava, balanca=bal, certo=certo, vento=vento)
RIF = ("E2", None, "E2", "G2", None, "A2", None, "B2", "E2", None, "E2", "G2", "A2", None, "G2", None); AP = (None,) * 8 + ("E5", None, "G5", None, "B5", None, None, None)
bate = lambda f: soma(.2, (0, toque(f, .18, 24), .6), (0, toque(f * 1.61, .1, 40), .4), (0, chi(.02, 2000, 8000, 130), .5))
def obra(a, b, g=.45, p=.16, oit=1., mel=1):              # canteiro: baixo teimoso, martelo no contratempo, apito de turno
    o = np.zeros(int((b - a) * TX)); k = 0; q = 0.
    while q < b - a:
        r = k % 16
        if RIF[r]: poe(o, q, pizz(hz(RIF[r]) * oit, .45), .95); poe(o, q, pizz(hz(RIF[r]) * 2 * oit, .25), .25)
        if r in (4, 12): poe(o, q, bate(1433), .5)
        if r in (6, 14, 15): poe(o, q, bate(2100), .22)
        if r % 4 == 0: poe(o, q, bum(.14), .5)
        if mel and k // 16 % 2 and AP[r]: poe(o, q, assobio(hz(AP[r]) * oit, hz(AP[r]) * 1.01 * oit, .2), .2)
        q += p; k += 1
    poe(V.M, a, pontas(o, .01, .05), g)
# a obra anda enquanto ha vaga; no exame vira pulso; quando a porta fecha, para tudo e fica o vento
obra(.02, i["C2"] - .1, .46); obra(i["C2"], i["C3"] - .1, .42, .15); obra(i["C3"], i["C4"] - .1, .5, .14); obra(i["C4"], t("C4", "@melhor.") - .1, .34, .18, .84, 0); obra(t("C4", "@Você") - .1, i["C5"] - .12, .52, .125, 1.12)
V.clima(i["C5"], i["C6"] - .15, [98, 146.8], .24, 1.6); obra(i["C6"], i["C7"] - .1, .32, .19, 1, 0); obra(i["C7"], t("C7", "@acabaram.") - .1, .4, .16, 1, 0); V.clima(t("C7", "@acabaram.") + .6, i["C8"] - .15, [61.7, 92.5], .22); obra(i["C8"], V.F, .4, .18); V.fim()
