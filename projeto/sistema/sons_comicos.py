"""Efeitos comicos e exagerados, sintetizados do zero (sem amostra de terceiros).
Em audio/faz_sons.py: from sons_comicos import * (ja traz sons_extra e sons_base) e V.E(suspense=suspense(), ...).
Amostra para ouvir: sons_comicos.py PASTA. Lista e quando usar: CATALOGO, abaixo."""
from sons_extra import *
AH = ((820, 90, 1), (1250, 120, .7), (2700, 200, .35)); OH = ((480, 80, 1), (850, 100, .6), (2500, 200, .2)); UU = ((320, 70, 1), (750, 90, .4), (2300, 200, .1)); EH = ((560, 80, 1), (1850, 130, .7), (2600, 200, .4))
def assobio(a, b, d): return pontas(np.sin(fase(np.geomspace(a, b, int(d * TX)))), min(.02, d / 4), min(.05, d / 3))      # o de sons_base falha abaixo de 0,05 s
def _some(d, *xs): return norm(soma(d, *xs))
def _tremor(f, d, v=6., am=.03): return f * (1 + am * np.sin(PI2 * v * tt(d)))


# reacoes de gente
def suspiro_plateia():
    """Plateia puxa o ar, em choque."""
    return _some(1.0, *[(.012 * k, pontas(norm(banda(R.standard_normal(int(.62 * TX)), 500 + 120 * k, 3200 + 300 * k)) * (tt(.62) / .62) ** 1.6, .02, .03), .5) for k in range(5)], *[(.05 + .02 * k, corta(voz([f, f * 1.25, f * 1.5], .5, AH, .3), .48, .05) * np.linspace(.1, 1, int(.48 * TX)), .3) for k, f in enumerate((210, 290, 370))])
def aah_decepcao():
    """Plateia decepcionada: desce junto."""
    return _some(1.7, *[(.03 * k, pontas(voz([f, f * 1.02, f * .82, f * .66], 1.5, OH if k % 2 else AH, .08), .12, .4), .5) for k, f in enumerate((150, 185, 220, 262, 330, 392))])
def uuh_plateia():
    """Plateia provoca: 'uuuh', sobe e desce."""
    return _some(1.6, *[(.04 * k, pontas(voz([f * .85, f * 1.2, f * 1.25, f * .9], 1.4, UU, .06), .15, .35), .5) for k, f in enumerate((165, 208, 247, 311, 392))])
def risada_fraca():
    """Uma pessoa so ri, sem conviccao, e desiste."""
    return _some(2.0, *[(a, corta(voz([f, f * 1.08, f * .85], .16, AH, .25), .15, .05), g) for a, f, g in ((0, 215, 1), (.2, 205, .85), (.42, 190, .6), (.9, 178, .35))])
def tosse_silencio():
    """Tosse isolada numa sala muda."""
    return reverb(_some(.9, *[(a, _some(.22, (0, chi(.2, 350, 3200, 20), 1), (0, corta(voz([190, 150, 120], .16, EH, .6), .15, .05), .6)), g) for a, g in ((0, 1), (.3, .7))]), .9, .25)
def pigarro():
    """Limpa a garganta antes de dizer bobagem."""
    u = tt(.7); return norm(pontas(voz([120, 135, 110, 145], .7, EH, .7)[:len(u)] * (.35 + .65 * (np.sin(PI2 * 17 * u) > -.2)), .03, .12))
def soluco():
    """Soluco curto, com som de rolha."""
    return _some(.4, (0, corta(voz([260, 520, 700], .11, EH, .1), .1, .012), 1), (.09, assobio(700, 240, .06), .5), (.09, bum(.12), .4))
def engole_seco():
    """Gole de nervoso."""
    return _some(.6, (0, assobio(190, 95, .12), .7), (.12, bum(.12), .8), (.2, assobio(130, 420, .11), 1), (.3, toque(300, .1, 30), .5))
def grito_abafado():
    """Grito dentro do travesseiro."""
    return norm(pontas(banda(corta(voz([420, 560, 590, 540, 430], 1.2, AH, .25), 1.18, .1), 90, 520), .03, .1))
def choro_bebe_adulto():
    """Choro dramatico em tres solucos."""
    return _some(2.0, *[(a, pontas(voz([f * .9, f * 1.35, f * 1.2, f * .8], d, AH, .12) * (1 + .3 * np.sin(PI2 * 7 * tt(d))), .04, .1), g) for a, f, d, g in ((0, 300, .42, .8), (.5, 330, .42, .9), (1., 360, .85, 1))])
def resmungo(n=6):
    """Adulto reclamando sem palavras."""
    return _some(.14 * n + .3, *[(.14 * k, corta(voz([f, f * 1.12, f * .9], .13, (OH, EH, UU)[k % 3], .08), .125, .02), .9) for k, f in enumerate(([118, 132, 105, 140, 112, 92] * 3)[:n])])
def fala_rapida(n=14):
    """Tagarelice aguda, para objeto que fala demais."""
    f = R.uniform(300, 520, n); return _some(.075 * n + .2, *[(.075 * k, corta(voz([f[k], f[k] * 1.2, f[k] * .95], .07, (AH, EH, OH, UU)[k % 4], .03), .066, .012), .9) for k in range(n)])


# corpo e desenho animado
def estica():
    """Elastico esticando ate o limite."""
    u = tt(1.2); f = np.geomspace(140, 620, len(u)) * (1 + .06 * np.sin(PI2 * 23 * u)); return norm(pontas(np.tanh(2 * np.sin(fase(f))) * (.3 + .7 * (np.sin(fase(np.linspace(24, 70, len(u)))) > -.3)), .03, .02))
def estala_elastico():
    """Elastico solta e acerta alguem."""
    u = tt(.5); return _some(.6, (0, chi(.05, 1500, 9000, 70), 1), (.03, pontas(np.sin(fase(230 * (1 + .35 * np.sin(PI2 * 26 * u) * np.exp(-6 * u)))) * np.exp(-7 * u), .001, .05), .9))
def apito_queda(d=1.6):
    """Apito que cai, cai, e termina em poeira."""
    return _some(d + .7, (0, pontas(np.sin(fase(np.geomspace(1900, 260, int(d * TX)) * (1 + .012 * np.sin(PI2 * 7 * tt(d))))), .03, .04), .6), (d + .02, bum(.5), 1), (d + .03, chi(.4, 200, 1800, 9), .5))
def apito_sobe(d=.7):
    """Apito de embolo para cima."""
    return norm(pontas(np.sin(fase(np.geomspace(380, 1900, int(d * TX)) * (1 + .01 * np.sin(PI2 * 8 * tt(d))))), .02, .05))
def corre_parado():
    """Pernas girando no ar antes de sair correndo."""
    return _some(1.3, *[(.045 * k * (1 - .006 * k), toque((620, 470)[k % 2] * (1 + .012 * k), .05, 45), .8) for k in range(22)], (.95, sopro(.3, 600, 7000), 1))
def rolha():
    """Rolha ou cabeca que solta."""
    return _some(.45, (0, assobio(420, 1500, .045), 1), (.02, chi(.05, 900, 6000, 60), .6), (.05, toque(260, .2, 22), .6))
def balao_foge():
    """Balao solto: guincha em ziguezague."""
    u = tt(1.7); f = 900 + 420 * np.sin(PI2 * 3.1 * u) * np.exp(-.4 * u) + 220 * np.sin(PI2 * 9 * u) - 330 * u; return norm(pontas(np.tanh(2.5 * np.sin(fase(f))) * (.55 + .45 * np.sin(fase(np.linspace(55, 24, len(u))))) + .25 * norm(banda(R.standard_normal(len(u)), 1500, 8000)), .01, .15))
def tapa_gelatina():
    """Algo mole caiu na mesa e ainda treme."""
    return _some(1.0, (0, chi(.08, 250, 2400, 38), 1), (0, bum(.2), .7), *[(.1 + .085 * k, assobio(230 + 15 * k, 150, .06), .6 * .78 ** k) for k in range(8)])
def pisca():
    """Piscada seca, de quem nao acreditou."""
    return _some(.3, (0, toque(1250, .04, 80), 1), (.075, toque(930, .05, 70), .9))
def cabeca_vira():
    """Dobradica rangendo: alguem olha devagar."""
    u = tt(1.1); f = 210 + 90 * u + 35 * np.sin(PI2 * 2.2 * u); return norm(pontas(banda(serra(f, 12) * (.3 + .7 * (np.sin(fase(np.full(len(u), 31.) + 9 * np.sin(PI2 * 1.3 * u))) > .2)), 350, 3200), .06, .15))


# drama e solenidade fora de lugar
def suspense():
    """Tres golpes de novela."""
    return reverb(_some(2.4, *[(a, metal(hz(n), d, .012 if d > 1 else 0), .5) for a, d, ns in ((0, .22, ("D3", "D4", "F4")), (.34, .22, ("D3", "D4", "F4")), (.68, 1.6, ("Bb2", "Bb3", "E4", "G4"))) for n in ns], (0, bum(.3), .4), (.34, bum(.3), .4), (.68, bum(1.2), .8)), 1.0, .25)
def orgao_revelacao():
    """Orgao de filme antigo para revelar uma coisa boba."""
    o = lambda f, d: pontas(sum(np.sin(PI2 * f * h * tt(d)) / k for h, k in ((.5, 1.6), (1, 1), (2, 1.5), (3, 3), (4, 2.6))) * (1 + .1 * np.sin(PI2 * 6.2 * tt(d))), .02, .12); return reverb(_some(2.3, *[(0, o(hz(n), .32), .4) for n in ("A3", "C4", "Eb4")], *[(.4, o(hz(n), 1.7), .4) for n in ("Ab3", "B3", "D4", "F4")]), 1.2, .3)
def tambor_rufa(d=1.6):
    """Rufo que promete muito, com prato no fim."""
    n = int(d / .034); return _some(d + 1.2, *[(.034 * k, chi(.05, 180, 4200, 55), .25 + .75 * (k / n) ** 2) for k in range(n)], (d, chi(1.1, 3000, 14000, 4), 1), (d, bum(.4), .8))
def rufa_sem_fim(d=1.4):
    """Rufo que promete muito e entrega um plim."""
    n = int(d / .034); return _some(d + 1.3, *[(.034 * k, chi(.05, 180, 4200, 55), .25 + .75 * (k / n) ** 2) for k in range(n)], (d + .45, toque(2093, .7, 6), .45))
def fanfarra_murcha():
    """Fanfarra de rei que perde o ar no ultimo tom."""
    x = [(a, metal(hz(n), d), .6) for n, a, d in (("G4", 0, .13), ("G4", .16, .13), ("G4", .32, .13), ("C5", .48, .4))]; u = tt(1.1); return reverb(_some(2.1, *x, (.92, pontas(banda(serra(np.geomspace(659, 190, len(u)) * (1 + .05 * np.sin(PI2 * 8 * u))), 120, 1700), .02, .3), .8)), .5, .15)
def violino_triste():
    """Violino pequeno para uma tragedia menor ainda."""
    v = lambda f, d: pontas(banda(serra(_tremor(f, d, 6.2, .009), 16), 300, 5200), .07, .12); return reverb(_some(2.8, *[(a, v(hz(n), d), .8) for n, a, d in (("E5", 0, .62), ("D5", .56, .42), ("C5", .94, .42), ("B4", 1.32, 1.2))]), .8, .2)
def sino_ringue():
    """Gongo de luta: tres batidas."""
    return _some(1.9, *[(.2 * k, sum(toque(f, 1.2, q) for f, q in ((1180, 4), (1770, 5), (2950, 7), (4010, 9))), 1) for k in range(3)])
def buzina_erro():
    """Resposta errada de programa de auditorio."""
    return norm(pontas(np.tanh(2 * (serra(np.full(int(.85 * TX), 118.), 12) + serra(np.full(int(.85 * TX), 125.), 12))), .005, .04))
def caixa_registradora():
    """Cobranca: gaveta abre e sino."""
    return _some(1.2, (0, chi(.05, 1500, 8000, 60), .7), (.07, chi(.05, 1500, 8000, 60), .7), (.15, bum(.14), .6), (.17, sum(toque(f, .9, k) for f, k in ((2637, 5), (3951, 7), (5274, 9))), .8))
def microfonia():
    """Alguem chegou perto demais do microfone."""
    u = tt(1.1); return _some(1.4, (0, bum(.12), .7), (.16, bum(.12), .6), (.3, pontas(np.sin(fase(2350 + 60 * np.sin(PI2 * 5 * u) + 300 * u)) * (u / 1.1) ** 1.2, .02, .03), .6))
def desliga():
    """Energia acaba no meio da festa."""
    u = tt(1.3); return norm(pontas(banda(serra(np.geomspace(330, 28, len(u)), 14), 30, 2600) * np.linspace(1, .5, len(u)), .01, .2))
def galinha():
    """Cacarejo fora de hora."""
    return _some(1.5, *[(a, corta(voz([f, f * 1.3, f * .9], d, EH, .18), d - .01, .03), g) for a, f, d, g in ((0, 420, .1, .7), (.17, 430, .1, .7), (.34, 420, .1, .75), (.53, 560, .5, 1))])
def cabra():
    """Berro de cabra no lugar do grito."""
    u = tt(1.1); return norm(pontas(voz([380, 520, 500, 430], 1.1, EH, .2)[:len(u)] * (.35 + .65 * np.abs(np.sin(PI2 * 6.5 * u))), .02, .12))


CATALOGO = {   # nome: (funcao, quando usar)
    "suspiro_plateia": "revelacao que choca todo mundo", "aah_decepcao": "o heroi falhou", "uuh_plateia": "provocacao ou romance", "risada_fraca": "piada que nao deu certo", "tosse_silencio": "depois de uma frase constrangedora", "pigarro": "antes de um discurso inutil", "soluco": "tensao cortada", "engole_seco": "medo disfarcado", "grito_abafado": "panico contido", "choro_bebe_adulto": "drama desproporcional", "resmungo": "reclamacao de fundo", "fala_rapida": "vendedor ou objeto que fala demais",
    "estica": "musculo ou elastico no limite", "estala_elastico": "volta que acerta alguem", "apito_queda": "queda longa", "apito_sobe": "subida rapida ou susto", "corre_parado": "fuga que demora a sair", "rolha": "algo solta ou desentope", "balao_foge": "ego ou ar que se esvazia", "tapa_gelatina": "coisa mole que cai", "pisca": "olhar de descrenca", "cabeca_vira": "virada lenta de cabeca",
    "suspense": "novela por motivo pequeno", "orgao_revelacao": "revelacao boba", "tambor_rufa": "resultado do estudo", "rufa_sem_fim": "resultado decepcionante", "fanfarra_murcha": "entrada triunfal que fracassa", "violino_triste": "tragedia minima", "sino_ringue": "disputa", "buzina_erro": "teoria errada", "caixa_registradora": "cobranca", "microfonia": "discurso", "desliga": "festa interrompida", "galinha": "covardia", "cabra": "grito inesperado"}

def ganho(x):
    """Ganho de partida para o som ficar parecido em volume com os outros (o V.E iguala so o pico)."""
    v = x[np.abs(x) > .02 * np.abs(x).max()] / np.abs(x).max(); return f"{min(1., .22 / np.sqrt((v ** 2).mean())):.2f}"


if __name__ == "__main__":
    import csv, time
    D = Path(sys.argv[1]); D.mkdir(parents=True, exist_ok=True); t0 = time.time(); pos = 0.; faixa = []; L = []
    for k, (n, uso) in enumerate(CATALOGO.items(), 1):
        x = globals()[n](); assert np.isfinite(x).all() and np.abs(x).max() > .1, n; x = x / np.abs(x).max() * .8
        sf.write(D / f"{k:02d}_{n}.wav", x, TX, subtype="PCM_16"); L.append((k, n, f"{int(pos // 60)}:{pos % 60:04.1f}", f"{len(x) / TX:.2f}", ganho(x), uso)); faixa += [x, np.zeros(int(.7 * TX))]; pos += len(x) / TX + .7
    sf.write(D / "00_todos_em_sequencia.wav", np.concatenate(faixa), TX, subtype="PCM_16")
    with open(D / "lista.csv", "w", encoding="utf-8", newline="") as f: csv.writer(f, delimiter=";").writerows([("n", "som", "comeca_em", "duracao_s", "ganho_sugerido", "quando_usar"), *L])
    print(len(L), "sons;", round(pos, 1), "s;", round(time.time() - t0, 1), "s de calculo")
