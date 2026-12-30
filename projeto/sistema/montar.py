"""Montagem: quadros + voz + efeitos + trilha + legendas -> final/<video>_master.mp4, _sem_legenda.mp4, _pt-BR.srt e _capa.png.  Uso: montar.py <pasta> [previa]
Efeitos e trilha sao sintetizados aqui (originais, sem amostras de terceiros)."""
import json, re, shutil, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from conf import AMB, C as CONF, FF, FP
from faixas import FONTE, LARG, altura_legenda, grupos, titulo, trecho
from letra import ARQ as TTF
from tempo import Tempos, limpa
PREVIA = "previa" in sys.argv[2:]
P = Path(sys.argv[1]); ep = json.loads((P / "roteiro/episodio.json").read_text(encoding="utf-8")); T = Tempos(P); TX = 48000
rng = np.random.default_rng(5); tmp = P / "renders" / ("montagem_previa" if PREVIA else "montagem"); tmp.mkdir(parents=True, exist_ok=True); FPS = 30
for d in ("final", "legendas"): (P / d).mkdir(exist_ok=True)
M2 = ep.get("metodo") == 2; LY = altura_legenda(ep)
CORES = {"amarelo": "&H0000BEFF&", "coral": "&H004A5CFF&", "branco": "&H00FFFFFF&", "verde": "&H0098E23C&", "azul": "&H00FFC84A&"}


# ------------------------------------------------------------ sintese
def tt(d): return np.arange(int(d * TX)) / TX
def ruido(d): return rng.standard_normal(int(d * TX))
def banda(x, lo, hi):
    f = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / TX); return np.fft.irfft(f / (1 + (lo / np.maximum(q, 1)) ** 4) / (1 + (q / hi) ** 4), len(x))
def modos(d, fs, dec, amp=None):
    t = tt(d); return sum((a) * np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k, a in zip(fs, dec, amp or [1 / (i + 1) for i in range(len(fs))]))
def norm(x): return x / (np.abs(x).max() + 1e-9)
def pontas(x, a=.004, b=.03):
    n, m = int(a * TX), int(b * TX); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x
def varre(d, f0, f1, q=.35):
    t = tt(d); n = ruido(d); out = np.zeros_like(n); k = 24; h = len(n) // k + 1
    for i in range(k):
        c = f0 * (f1 / f0) ** (i / k); out += banda(n, c * (1 - q), c * (1 + q)) * np.exp(-((np.arange(len(n)) - (i + .5) * h) / h) ** 2)
    return out * np.sin(np.pi * t / d) ** 1.5
def _ronco(d=1.15):
    """Barriga roncando: borbulhas graves irregulares sobre um rugido curto que sobe e desce."""
    n = int(d * TX); out = np.zeros(n); r = np.random.default_rng(11); p = 0.
    while p < d - .16:
        L = r.uniform(.045, .11); t = tt(L); f = 85 + 95 * np.sin(np.pi * p / d) + r.uniform(-18, 25)
        x = np.sin(2 * np.pi * np.cumsum(f * (1 + .55 * t / L)) / TX) + .5 * np.sin(4 * np.pi * np.cumsum(f * (1 + .4 * t / L)) / TX) + .25 * np.sin(6 * np.pi * np.cumsum(f * (1 + .3 * t / L)) / TX)
        i = int(p * TX); out[i:i + len(t)] += x * np.sin(np.pi * t / L) ** .7 * r.uniform(.5, 1); p += L * r.uniform(.45, .85)
    out += .5 * banda(r.standard_normal(n), 70, 330) * 3 * (.5 + .5 * np.sin(2 * np.pi * 15 * tt(d) + 3 * np.sin(2 * np.pi * 2 * tt(d)))[:n])
    return pontas(norm(out * np.sin(np.pi * np.arange(n) / n) ** .5), .03, .2)
S = {
 "pop": lambda: pontas(np.sin(2 * np.pi * np.cumsum(np.linspace(420, 980, int(.09 * TX))) / TX) * np.exp(-tt(.09) * 28)),
 "clique": lambda: pontas(norm(banda(ruido(.06), 1800, 9000) * np.exp(-tt(.06) * 120) + .8 * modos(.06, [2400, 3700], [90, 120]))),
 "estalo": lambda: pontas(norm(1.2 * banda(ruido(.5), 300, 7000) * np.exp(-tt(.5) * 38) + .7 * modos(.5, [310, 742, 1190, 2210], [9, 13, 17, 26]) + .9 * modos(.5, [70], [14]))),
 "batida": lambda: pontas(norm(modos(.5, [62, 118, 240], [11, 16, 30]) + .35 * banda(ruido(.5), 200, 2500) * np.exp(-tt(.5) * 45))),
 "metal": lambda: pontas(norm(banda(ruido(1.0), 2200, 7500) * (.4 + .6 * np.abs(np.sin(2 * np.pi * 31 * tt(1.0)))) * np.exp(-tt(1.0) * 3.2) + .5 * modos(1.0, [523, 1377, 2489, 3820], [5, 6, 8, 9])), .004, .2),
 "whoosh": lambda: norm(varre(.55, 350, 2600)), "whoosh_baixo": lambda: norm(varre(.9, 160, 900)),
 "vento": lambda: norm(varre(1.6, 220, 1100, .5)), "agua": lambda: pontas(norm(banda(ruido(2.4), 350, 3800) * (1 + .5 * banda(ruido(2.4), 1, 9) / .02 * .02) * np.minimum(tt(2.4) * 4, 1)), .05, .8),
 "bolhas": lambda: norm(sum(np.pad(np.sin(2 * np.pi * np.cumsum(np.linspace(f, f * 1.9, 2600)) / TX) * np.exp(-np.arange(2600) / 700), (int(p * TX), 80000 - 2600 - int(p * TX))) for f, p in zip(rng.uniform(260, 700, 22), rng.uniform(0, 1.5, 22)))),
 "ranger": lambda: pontas(norm(banda(np.sign(np.sin(2 * np.pi * np.cumsum(60 + 25 * np.sin(2 * np.pi * 1.3 * tt(.7))) / TX)), 300, 1700)), .05, .3),
 "motor": lambda: pontas(norm(sum(np.sin(2 * np.pi * np.cumsum(f * (1 + .02 * np.sin(2 * np.pi * .7 * tt(2.4)))) / TX) / (i + 1) for i, f in enumerate((92, 184, 277, 551))) + .3 * banda(ruido(2.4), 200, 900) * 3), .5, .7),
 "rebobina": lambda: pontas(norm(banda(ruido(.45), 1200, 6000) * (np.sin(2 * np.pi * np.cumsum(np.linspace(18, 46, int(.45 * TX))) / TX) > 0) + .5 * np.sin(2 * np.pi * np.cumsum(np.linspace(300, 1500, int(.45 * TX))) / TX)), .02, .05),
 "ding": lambda: pontas(modos(1.2, [880, 1760, 2640, 1318], [4, 6, 9, 5]), .003, .3),
 "zumbido": lambda: pontas(norm(sum(np.sin(2 * np.pi * f * tt(2.0)) / (i + 1) for i, f in enumerate((120, 240, 360, 600)))), .3, .5),
 "bum": lambda: pontas(norm(modos(1.0, [44, 67, 96], [4, 6, 9]) + .8 * banda(ruido(1.0), 60, 900) * np.exp(-tt(1.0) * 9)), .002, .3),
 "junta": lambda: pontas(norm(banda(ruido(.22), 500, 5200) * np.exp(-tt(.22) * 95) + .9 * modos(.22, [215, 480, 1050], [34, 48, 70]) + .35 * np.pad(banda(ruido(.12), 700, 6000) * np.exp(-tt(.12) * 120), (int(.045 * TX), int(.22 * TX) - int(.12 * TX) - int(.045 * TX)))), .001, .05),   # dedo estalando
 "tique": lambda: pontas(modos(.05, [1900, 2850], [90, 110])),
 "ronco": lambda: _ronco(),
 "alarme": lambda: pontas(norm(np.sin(2 * np.pi * 2900 * tt(1.5)) * (np.sin(2 * np.pi * 3.2 * tt(1.5)) > 0)), .005, .05),
}

for _a in sorted((P / "audio/sons").glob("*.wav")):      # efeitos proprios do video, em 48 kHz
    if _a.stem != "trilha": S[_a.stem] = lambda _a=_a: sf.read(_a)[0]


def trilha(d, semente):
    """Fundo discreto: acordes suaves e dedilhado em pentatonica, 96 bpm."""
    r = np.random.default_rng(semente); bpm = 96; b = 60 / bpm; out = np.zeros(int((d + 4) * TX)); tom = 2 ** (r.integers(-2, 4) / 12)
    prog = [[0, 4, 7, 11], [9, 12, 16, 19], [5, 9, 12, 16], [7, 11, 14, 17]] if semente % 2 else [[0, 7, 12, 16], [5, 9, 12, 19], [9, 12, 16, 21], [7, 11, 14, 19]]
    f = lambda n: 130.81 * tom * 2 ** (n / 12); comp = 4 * b; n = int(d / comp) + 1
    padrao = r.permutation([1, 0, 1, 1, 0, 1, 0, 1])
    def soma(t0, x, g):
        i = int(t0 * TX); out[i:i + len(x)] += g * x[:max(0, len(out) - i)]
    for c in range(n):
        ac = prog[c % 4]; t = tt(comp + .8); env = np.minimum(t / .7, 1) * np.minimum((comp + .8 - t) / .8, 1)
        soma(c * comp, sum(np.sin(2 * np.pi * f(k) * t + .8 * np.sin(2 * np.pi * f(k) * t) * .3) for k in ac) * env, .035)
        tb = tt(b * 1.8); soma(c * comp, np.sin(2 * np.pi * f(ac[0] - 12) * tb) * np.exp(-tb * 2.2), .11); soma(c * comp + 2.5 * b, np.sin(2 * np.pi * f(ac[0] - 12) * tb) * np.exp(-tb * 2.8), .07)
        for k in range(8):
            if padrao[k]:
                nt = ac[(k * 2 + c) % 4] + 12 * (1 + (k % 3 == 1)); tp = tt(.7); fq = f(nt)
                soma(c * comp + k * b / 2, (np.sin(2 * np.pi * fq * tp) + .35 * np.sin(2 * np.pi * 4 * fq * tp) * np.exp(-tp * 22)) * np.exp(-tp * 7), .055 * (1 if k % 2 == 0 else .7))
        for k in range(8):
            h = banda(ruido(.05), 6000, 14000) * np.exp(-tt(.05) * 90); soma(c * comp + k * b / 2, h, .02 if k % 2 else .009)
    out = out[:int(d * TX)]; m = int(1.2 * TX); out[-m:] *= np.linspace(1, 0, m) ** .7; return out


# ------------------------------------------------------------ linha do tempo
ini, x = {}, 0.
for c in ep["cenas"]: ini[c["id"]] = x; x += T.dur(c["id"])
total = x; N = int(total * TX); voz = np.zeros(N); fx = np.zeros(N)
for c in ep["cenas"]:
    a, sr = sf.read(P / "audio/voz" / f"{c['id']}.wav"); a = np.interp(np.arange(int(len(a) * TX / sr)) * sr / TX, np.arange(len(a)), a)
    i = int(ini[c["id"]] * TX); a = a[:N - i]; voz[i:i + len(a)] += a
    for nome, ref, g in c.get("sons", []):
        s = S[nome](); i = int((ini[c["id"]] + max(0, T.em(c["id"], ref))) * TX); s = s[:max(0, N - i)]; fx[i:i + len(s)] += .22 * g * s
MUDO = not np.abs(voz).max() > .01      # tempos provisorios: sem narracao
voz = banda(voz, 70, 15000); voz *= 1 if MUDO else 10 ** (-19 / 20) / np.sqrt(np.mean(voz[np.abs(voz) > .01] ** 2))
voz = np.tanh(voz * 1.1) / 1.1
env = np.convolve(np.abs(voz), np.ones(4800) / 4800, "same"); duck = 1 - .45 * np.clip(env / .05, 0, 1)
PROPRIA = P / "audio/sons/trilha.wav"; mus = (np.pad(sf.read(PROPRIA)[0], (0, N))[:N] if PROPRIA.exists() else trilha(total, sum(map(ord, P.name)))[:N]) * duck; falando = env > .02     # trilha 20 dB abaixo da voz enquanto ha fala
rv, rm = (np.sqrt(np.mean(x[falando] ** 2)) for x in (voz, mus)) if not MUDO else (0, 1); mus *= (.012 / np.sqrt(np.mean(mus ** 2)) if MUDO else rv / rm * 10 ** (-20 / 20)) * min(ep.get("trilha", 1.), 1.2)
mix = voz + fx + mus
sf.write(tmp / "som.wav", np.clip(mix * .8, -1, 1), TX, subtype="PCM_24")

# ------------------------------------------------------------ legendas
def hms(s): s = max(0, s); return f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"
ev = []
for c in ep["cenas"]:
    cid = c["id"]; o = ini[cid]; ps = T.d[cid]["palavras"]; dest, gr = grupos(c, ps)
    for j, g in enumerate(gr):
        a, b, cru, tam = trecho(gr, j, T.dur(cid))
        abre = not ev and c is ep["cenas"][0]; a = 0 if abre else a      # o quadro 0 ja tem texto, sem animacao de entrada
        anima = "" if abre or c.get("frase") else "\\fscx82\\fscy82\\t(0,90,\\fscx104\\fscy104)\\t(90,150,\\fscx100\\fscy100)"
        tx = " ".join((f"{{\\c{CORES[dest[limpa(p['p'])]]}}}" if limpa(p["p"]) in dest else "{\\c&HFFFFFF&}") + re.sub(r"[.,;:]+$", "", p["p"]) for p in g)
        ev.append(f"Dialogue: 1,{hms(o + a)},{hms(o + b)},Leg,,0,0,0,,{{\\pos(540,{c.get('leg_y', LY)})\\fs{tam}{anima}}}{tx}")
    for t in c.get("titulos", []):
        cor = t[3]; a, b = T.em(cid, t[1]), T.em(cid, t[2]); linhas, tam, larg, alt, y = titulo(t, o + a < .05, M2, LY)
        an = f"\\pos(540,{y:.0f})\\fad(0,120)" if o + a < .05 else f"\\pos(540,{y:.0f})\\fad(120,120)\\fscx70\\fscy70\\t(0,140,\\fscx103\\fscy103)\\t(140,220,\\fscx100\\fscy100)"
        l, h, r_ = int(larg), int(alt), 26
        cx = f"m {-l+r_} {-h} l {l-r_} {-h} b {l} {-h} {l} {-h} {l} {-h+r_} l {l} {h-r_} b {l} {h} {l} {h} {l-r_} {h} l {-l+r_} {h} b {-l} {h} {-l} {h} {-l} {h-r_} l {-l} {-h+r_} b {-l} {-h} {-l} {-h} {-l+r_} {-h}"
        ev.append(f"Dialogue: 2,{hms(o + a)},{hms(o + b)},Cx,,0,0,0,,{{{an}\\p1\\c{CORES[cor]}}}{cx}")
        ev.append(f"Dialogue: 3,{hms(o + a)},{hms(o + b)},Tit,,0,0,0,,{{{an}\\fs{tam}}}{chr(92) + 'N'}".rstrip("\\N") + "\\N".join(linhas))
    for a, b in c.get("rebobina", []): ev.append(f"Dialogue: 4,{hms(o + a)},{hms(o + b)},Reb,,0,0,0,,{{\\pos(540,620)}}◀◀")
(tmp / "leg.ass").write_text("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Alignment, Outline, Shadow, MarginL, MarginR, MarginV
Style: Leg,@F@,104,&H00FFFFFF,&H00201418,&H00000000,0,5,9,0,20,20,0
Style: Tit,@F@,60,&H00201418,&H00201418,&H00000000,0,5,0,0,0,0,0
Style: Cx,Segoe UI,20,&H00FFFFFF,&H00201418,&H60000000,0,7,6,0,0,0,0
Style: Reb,Segoe UI Symbol,230,&H20FFFFFF,&H40201418,&H00000000,0,5,8,0,0,0,0
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""".replace("@F@", FONTE) + "\n".join(ev), encoding="utf-8")
shutil.copy(TTF, tmp / "fonte.ttf")

# SRT com os mesmos tempos: ate duas linhas de 42 caracteres
def hs(s): m = round(s * 1000); return f"{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d},{m % 1000:03d}"
blocos, b = [], []
def linhas_de(ps):
    L = [""]
    for p in ps:
        if len(L[-1]) + len(p[0]) + 1 > 42 and L[-1]: L.append("")
        L[-1] = (L[-1] + " " + p[0]).strip()
    return L
for c in ep["cenas"]:
    for p in T.d[c["id"]]["palavras"]:
        p = (p["p"], ini[c["id"]] + p["ini"], ini[c["id"]] + p["fim"])
        if b and len(linhas_de(b + [p])) > 2: blocos.append(b); b = []
        b.append(p)
        if re.search(r"[.?!]$", p[0]) and p[2] - b[0][1] > 1: blocos.append(b); b = []
if b: blocos.append(b)
srt = "\n".join(f"{i}\n{hs(b[0][1])} --> {hs(min(b[-1][2] + .3, blocos[i][0][1] - .02 if i < len(blocos) else total))}\n" + "\n".join(linhas_de(b)) + "\n" for i, b in enumerate(blocos, 1))


# ------------------------------------------------------------ video
qf, passo = ("previa", 2) if PREVIA else ("quadros", 1); lista = []
for c in ep["cenas"]:
    qs = sorted((P / "renders" / qf / c["id"]).glob("[0-9]*.png")); n = len(range(0, round(T.dur(c["id"]) * FPS), passo)); certos = [f"{f:04d}" for f in range(0, n * passo, passo)]
    if [q.stem for q in qs[:n]] != certos: raise SystemExit(f"{c['id']}: faltam quadros ({len(qs)}/{n})")
    if passo == 1: lista += [f"file '{q.as_posix()}'\nduration {1/FPS:.8f}" for q in qs[:n]]
    else: tot = round(T.dur(c["id"]) * FPS); lista += [f"file '{q.as_posix()}'\nduration {min(passo, tot - k * passo)/FPS:.8f}" for k, q in enumerate(qs[:n])]
(tmp / "lista.txt").write_text("\n".join(lista), encoding="utf-8")
def ff(*a): return subprocess.run([FF, "-v", "error", "-y", *map(str, a)], cwd=tmp, check=True, env=AMB)
cinza = "+".join(f"between(t,{ini[c['id']]+a:.3f},{ini[c['id']]+b:.3f})" for c in ep["cenas"] for a, b in c.get("rebobina", []))
pre = (f"hue=s=0:enable='{cinza}'," if cinza else ""); leg = "ass=leg.ass:fontsdir=.,"
TETO = (P / "logs/teto_pico.txt").read_text().strip() if (P / "logs/teto_pico.txt").exists() else "-1.5"   # so para video cujo pico final passou de -1
med = subprocess.run([FF, "-hide_banner", "-nostats", "-i", "som.wav", "-af", f"loudnorm=I=-14:TP={TETO}:LRA=11:print_format=json", "-f", "null", "-"], cwd=tmp, capture_output=True, text=True, encoding="utf-8").stderr
m = json.loads(med[med.rindex("{"):med.rindex("}") + 1])
ln = f"loudnorm=I=-14:TP={TETO}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']},aresample=48000"
ent = ["-f", "concat", "-safe", "0", *([] if PREVIA else ["-r", FPS]), "-i", "lista.txt", "-i", "som.wav"]
def grava(fim, filtro, *cod): ff(*ent, "-vf", filtro + "format=yuv420p", "-af", ln, "-r", FPS, "-c:v", "libx264", *cod, "-profile:v", "high", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.4f}", "-movflags", "+faststart", "-metadata", f"title={ep['titulo']}", fim)
if PREVIA:
    fim = P / "renders/previa.mp4"; grava(fim, pre + leg, "-preset", "veryfast", "-crf", "24"); print("PREVIA", fim, f"{total:.2f}s"); raise SystemExit
F = P / "final"; fim = F / f"{P.name}_master.mp4"
(P / "legendas" / f"{P.name}_pt-BR.srt").write_text(srt, encoding="utf-8"); shutil.copy(P / "legendas" / f"{P.name}_pt-BR.srt", F)
grava(fim, pre + leg, "-preset", "medium", "-crf", "17"); grava(F / f"{P.name}_sem_legenda.mp4", pre, "-preset", "medium", "-crf", "17")
(tmp / "capa.ass").write_text("".join(l for l in (tmp / "leg.ass").read_text(encoding="utf-8").splitlines(True) if not (l.startswith("Dialogue") and ",Leg," in l)), encoding="utf-8")   # capa so com o titulo
ff("-i", F / f"{P.name}_sem_legenda.mp4", "-vf", "ass=capa.ass:fontsdir=.", "-frames:v", "1", F / f"{P.name}_capa.png")
print("MASTER", fim, f"{total:.2f}s")
