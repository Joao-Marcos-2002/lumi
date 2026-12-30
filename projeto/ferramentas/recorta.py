"""Corrige corte de voz entre cenas: o comeco de uma cena que pertence ao fim da anterior volta para ela, sem gerar voz. Parte de voz_antes_emenda, se existir; depois rodar emenda_voz e fixa.
Uso: recorta.py PASTA C1 C2 fim_da_sobra inicio_real palavras_a_marcar...   ex.: recorta.py P C1 C2 1.02 1.26
As ultimas palavras da 1a cena e as primeiras da 2a precisam de fixa.py depois; os tempos sao os da cena nova."""
import json, shutil, sys, numpy as np, soundfile as sf
from pathlib import Path
P, a, b, fs, ir = Path(sys.argv[1]), sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
D, O, G = P / "audio/voz", P / "audio/voz_antes_emenda", P / "audio/voz_antes_recorte"
B = O if O.exists() else D   # le do estado atual: varios recortes no mesmo video se somam (nao repetir o mesmo)
if not G.exists(): shutil.copytree(O if O.exists() else D, G)
T = json.loads((B / "tempos.json").read_text(encoding="utf-8")); (x, s), (y, _) = (sf.read(B / f"{c}.wav", dtype="float32") for c in (a, b))
def bordas(z):
    h = int(.01 * s); e = np.array([np.sqrt((z[i:i + h] ** 2).mean()) for i in range(0, len(z) - h, h)]); q = np.where(e > .006)[0]; return q[0] * .01, (q[-1] + 1) * .01
fim = bordas(x)[1]; q = y[:int(fs * s)]; ini = bordas(q)[0]; q = q[int(max(0, ini - .03) * s):]; f = int(.008 * s); q = q.copy(); q[:f] *= np.linspace(0, 1, f)[:, None] if q.ndim > 1 else np.linspace(0, 1, f); q[-f:] *= np.linspace(1, 0, f)[:, None] if q.ndim > 1 else np.linspace(1, 0, f)
X = np.concatenate([x[:int((fim + .04) * s)], q, np.zeros((int(.32 * s),) + x.shape[1:], "float32")]); Y = y[int((ir - .13) * s):].copy(); Y[:f] *= np.linspace(0, 1, f)[:, None] if Y.ndim > 1 else np.linspace(0, 1, f)
da, db = (len(X) - len(x)) / s, (len(y) - len(Y)) / s; T[a]["dur"] = round(T[a]["dur"] + da, 4); T[b]["dur"] = round(T[b]["dur"] - db, 4)
for w in T[b]["palavras"]: w["ini"], w["fim"] = round(max(.13, w["ini"] - db), 3), round(max(.16, w["fim"] - db), 3)
if B == O:
    for c in T: shutil.copy2(O / f"{c}.wav", D / f"{c}.wav")
    shutil.rmtree(O)
sf.write(D / f"{a}.wav", X, s); sf.write(D / f"{b}.wav", Y, s); (D / "tempos.json").write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{a} +{da:.2f}s (a sobra entra em {fim + .04 + (ini if ini < .03 else .03) :.2f}); {b} -{db:.2f}s")
