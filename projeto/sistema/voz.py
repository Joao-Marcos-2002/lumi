"""Narracao do video com a Ludo: UM pedido por roteiro; depois, so as cenas cujo texto mudou. Uso: voz.py <pasta do video> [simular]
Le roteiro/episodio.json; grava audio/voz/{cena}.wav e tempos.json (mesmo formato do motor antigo)."""
import hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from alinhar import TX, alinhar, energia
from conf import C, FF
from ludo import CACHE, caminho, falar, pedidos_hoje
from tempo import limpa
from validar import validar
P = Path(sys.argv[1]); S = P / "audio/voz"; S.mkdir(parents=True, exist_ok=True)
ep = json.loads((P / "roteiro/episodio.json").read_text(encoding="utf-8")); cs = ep["cenas"]
falas = [c.get("fala", c["texto"]) for c in cs]
for c, f in zip(cs, falas):
    if len(f.split()) != len(c["texto"].split()): raise SystemExit(f"{c['id']}: texto e fala com numero diferente de palavras (una com ~ as que valem uma so)")
_x = P / "roteiro/voz_externa.txt"               # excecao, so quando o usuario instruir: caminho de um audio de outro servico (ferramentas/voz_externa.py)
EXT = Path(_x.read_text(encoding="utf-8").strip()) if _x.exists() else None
if EXT and not EXT.exists(): raise SystemExit(f"voz externa sumiu: {EXT}")
RIT = float(ep.get("ritmo", C["metodo2"]["ritmo"] if ep.get("metodo") == 2 else 1))      # acelera a voz sem mudar o tom; cenas, cortes e legendas seguem as palavras
if not .95 <= RIT <= C["metodo2"]["ritmo_max"]: raise SystemExit(f"ritmo {RIT} fora da faixa: encurte as frases em vez de acelerar mais")
PMAX = float(ep.get("pausa_max", 0))              # 0 = nao mexe; senao, silencio maior que isto e encurtado para isto (so o silencio, nunca a fala)
def encurta(a):
    if not PMAX: return a
    h = TX // 100; q = np.sqrt(np.convolve(a[:len(a) // h * h].reshape(-1, h).astype(float).__pow__(2).mean(1), np.ones(3) / 3, "same")); mudo = q < np.percentile(q, 90) * 10 ** (-36 / 20); fora = []; i = 0
    while i < len(mudo):
        j = i
        while j < len(mudo) and mudo[j]: j += 1
        if i and j < len(mudo) and (j - i) / 100 > PMAX: m = (i + j) // 2; k = int((j - i) - PMAX * 100); fora.append(((m - k // 2) * h, (m - k // 2 + k) * h))
        i = max(j, i + 1)
    o, ini, f = [], 0, TX // 200
    for x, y in fora:                            # emenda de 5 ms no meio do silencio
        t = a[ini:x].copy(); t[-f:] *= np.linspace(1, 0, f); o.append(t); ini = y
    o.append(a[ini:]); print(f"pausas encurtadas: {len(fora)}, menos {sum(y - x for x, y in fora) / TX:.1f}s"); return np.concatenate(o).astype("float32")
def acelera(a):
    if RIT == 1: return a
    return np.frombuffer(subprocess.run([FF, "-v", "error", "-f", "f32le", "-ar", str(TX), "-ac", "1", "-i", "-", "-af", f"atempo={RIT}", "-f", "f32le", "-"], input=a.astype("<f4").tobytes(), capture_output=True, check=True).stdout, "<f4").copy()
def codigo(c, f):
    k = codigo_(c, f); return k if RIT == 1 and not PMAX else hashlib.sha256((f"{k}|{RIT}" + (f"|{PMAX}" if PMAX else "")).encode()).hexdigest()[:16]
def codigo_(c, f):
    if EXT: return hashlib.sha256((f + hashlib.sha256(EXT.read_bytes()).hexdigest()).encode()).hexdigest()[:16]
    v = C["voz"]; return hashlib.sha256(json.dumps([f, v["id"], v["modelo"], v["estilo"], c.get("variante_voz", ep.get("variante_voz", 0))], ensure_ascii=False).encode()).hexdigest()[:16]
def nivel(a): e = energia(a); return float(10 * np.log10(np.mean(10 ** (e[e > np.percentile(e, 95) - 20] / 10))))
def tom(a):
    """Altura mediana da voz em Hz (autocorrelacao, 70 a 350 Hz)."""
    n, r = 1200, []; lim = np.percentile(np.abs(a), 90) * .4
    for i in range(0, len(a) - n, 480):
        x = a[i:i + n] - a[i:i + n].mean()
        if np.abs(x).max() < lim: continue
        q = np.correlate(x, x, "full")[n - 1:]; j = 68 + int(np.argmax(q[68:343]))
        if q[j] > .5 * q[0]: r.append(TX / j)
    return float(np.median(r)) if r else 0.
TR = CACHE / "trechos"; TR.mkdir(parents=True, exist_ok=True); cods = [codigo(c, f) for c, f in zip(cs, falas)]; velhos = [(TR / f"{k}.npz").exists() for k in cods]
if "realinhar" in sys.argv and EXT: velhos = [False] * len(cs)              # refaz cortes e tempos com o mesmo audio externo, sem gastar credito
faltam = [n for n, v in enumerate(velhos) if not v]
if faltam:                                       # UM pedido com todas as cenas que mudaram; as outras saem do cache
    ped = []                                     # (cena, guardar?). A cena anterior entra como contexto, para a voz continuar no mesmo tom, e e descartada
    for n in faltam:
        if n and n - 1 not in faltam: ped.append((n - 1, False))
        ped.append((n, True))
    fs = [falas[n] for n, _ in ped]; texto = " ".join(f.replace("~", " ") for f in fs); var = max(cs[n].get("variante_voz", ep.get("variante_voz", 0)) for n in faltam)
    if EXT and len(faltam) < len(cs): faltam = list(range(len(cs))); ped = [(n, True) for n in faltam]; fs = falas; texto = " ".join(f.replace("~", " ") for f in fs)   # o audio externo e sempre do roteiro inteiro
    if EXT: print("VOZ EXTERNA:", EXT.name, "| 0 pedidos ao Gemini")
    else: print("voz nova:", *[cs[n]["id"] for n in faltam], "| reaproveitadas:", len(cs) - len(faltam), "| pedidos:", int(not caminho(texto, variante=var).exists()), f"| hoje: {pedidos_hoje()} de {C['voz']['pedidos_por_dia']}")
    if "simular" in sys.argv: raise SystemExit
    E, _ = validar(P)
    if E and (EXT or not caminho(texto, variante=var).exists()): raise SystemExit("Voz NAO pedida: resolva antes, para nao gastar cota com texto que ainda vai mudar.\n" + "\n".join(E))
    arq = EXT or falar(texto, variante=var); a, sr = sf.read(arq, dtype="float32")
    if a.ndim > 1: a = a.mean(1)
    if sr != TX: a = np.interp(np.arange(int(len(a) * TX / sr)) * sr / TX, np.arange(len(a)), a).astype("float32")
    a = encurta(acelera(a)); W = alinhar(a, fs); e = energia(a); cortes = [0.]
    for x, y in zip(W, W[1:]):                   # corta entre cenas no ponto mais silencioso
        i, j = int((x[-1, 1] - .03) * 100), int((y[0, 0] + .03) * 100) + 1; cortes.append((i + int(np.argmin(np.convolve(e[i:j], np.ones(3), "same")))) / 100 if j - i > 2 else (i + j) / 200)
    cortes.append(len(a) / TX)
    for q, ((n, guarda), w) in enumerate(zip(ped, W)):
        ini = max(cortes[q], w[0, 0] - .06); fim = min(cortes[q + 1], w[-1, 1] + .12)
        if guarda: np.savez(TR / f"{cods[n]}.npz", a=a[int(ini * TX):int(fim * TX)], w=w - ini, origem=arq.name)
elif "simular" in sys.argv: raise SystemExit("voz inteira reaproveitada: 0 pedidos")
Z = [np.load(TR / f"{k}.npz") for k in cods]; Z = [(z["a"], z["w"], str(z["origem"])) for z in Z]; org = [z[2] for z in Z]; base_ = max(set(org), key=org.count)
ref = np.concatenate([z[0] for z in Z if z[2] == base_]); nr, tr = nivel(ref), tom(ref); reg = {}; falado = 0.
for n, (c, (s, w, o)) in enumerate(zip(cs, Z)):
    s = s.copy(); falado += len(s) / TX
    if o != base_:                               # trecho gravado depois: iguala o volume e mede se a voz soa parecida
        g = nr - nivel(s); s *= 10 ** (g / 20); d = 100 * (tom(s) / tr - 1); print(f"{c['id']} emendada: volume {g:+.1f} dB, tom {d:+.0f}% ({tom(s):.0f} contra {tr:.0f} Hz)")
        if abs(d) > 18: print(f"AVISO {c['id']}: tom diferente do resto; ouvir a emenda")
    ult = n == len(cs) - 1; lead, cauda = c.get("lead", .1), c.get("cauda", .45 if ult else .15)
    m = min(120, len(s) // 4); s[:m] *= np.linspace(0, 1, m); s[-m:] *= np.linspace(1, 0, m)
    ps = [dict(p=p, ini=float(x), fim=float(y)) for p, (x, y) in zip(c["texto"].split(), w)]
    for alvo, seg in c.get("pausas", {}).items():
        j = next(i for i, p in enumerate(ps) if limpa(p["p"]) == limpa(alvo)); k = int((ps[j]["fim"] + (ps[j + 1]["ini"] if j + 1 < len(ps) else ps[j]["fim"])) / 2 * TX)
        s = np.concatenate([s[:k], np.zeros(int(seg * TX), "float32"), s[k:]])
        for p in ps[j + 1:]: p["ini"] += seg; p["fim"] += seg
    for p in ps: p["ini"] = round(max(0, p["ini"]) + lead, 3); p["fim"] = round(p["fim"] + lead, 3)
    dur = c.get("dur") or np.ceil((lead + len(s) / TX + cauda) * 30) / 30
    if len(s) / TX + lead > dur + .05: print("AVISO fala maior que a cena", c["id"])
    sf.write(S / f"{c['id']}.wav", np.concatenate([np.zeros(int(lead * TX), "float32"), s]), TX, subtype="PCM_16")
    reg[c["id"]] = dict(chave=dict(origem=o, texto=c["texto"], fala=falas[n]), dur=round(float(dur), 4), palavras=ps)
    print(c["id"], f"{dur:.2f}s", " ".join(f"{p['p']}@{p['ini']:.2f}" for p in ps))
(S / "tempos.json").write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
pal = sum(len(c["texto"].split()) for c in cs); tot = sum(r["dur"] for r in reg.values())
print(f"ritmo {RIT}") if RIT != 1 else None
print(f"TOTAL {tot:.2f}s; {pal} palavras; {pal / falado * 60:.0f} palavras/min; origem {base_}")
ruins = [p["p"] for r in reg.values() for p in r["palavras"] if p["fim"] - p["ini"] < .04]
if ruins: print("AVISO palavras curtas demais, conferir se foram ditas:", ruins)
