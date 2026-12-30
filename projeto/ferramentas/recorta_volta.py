"""Inverso do recorta.py: a sobra no FIM de uma cena que pertence ao comeco da seguinte vai para ela, sem gerar voz. Rodar antes da emenda; depois fixa.py nas primeiras palavras.
Uso: recorta_volta.py PASTA C1 C2 inicio_da_sobra fim_da_sobra fim_real_da_1a"""
import json, shutil, sys, numpy as np, soundfile as sf
from pathlib import Path
P, a, b, i0, i1, fr = Path(sys.argv[1]), sys.argv[2], sys.argv[3], *map(float, sys.argv[4:7])
D, G = P / "audio/voz", P / "audio/voz_antes_recorte"
if (P / "audio/voz_antes_emenda").exists(): sys.exit("ja emendada: rode antes da emenda")
if not G.exists(): shutil.copytree(D, G)
T = json.loads((D / "tempos.json").read_text(encoding="utf-8")); (x, s), (y, _) = (sf.read(D / f"{c}.wav", dtype="float32") for c in (a, b))
def ponta(z):
    z = z.copy(); f = int(.008 * s); r = np.linspace(0, 1, f); r = r[:, None] if z.ndim > 1 else r; z[:f] *= r; z[-f:] *= r[::-1]; return z
q = ponta(x[int((i0 - .03) * s):int((i1 + .03) * s)]); z = lambda d: np.zeros((int(d * s),) + x.shape[1:], "float32")
ini = T[b]["palavras"][0]["ini"]; h = next(k for k in range(0, len(y), 200) if np.sqrt((y[k:k + 400] ** 2).mean()) > .006) / s
Y = np.concatenate([z(.1), q, z(.03), ponta(y[int(max(0, h - .03) * s):])]); X = ponta(x[:int((fr + .36) * s)]) if fr + .36 < i0 else np.concatenate([ponta(x[:int((fr + .05) * s)]), z(.31)])
db = (len(Y) - len(y)) / s; T[a]["dur"] = round(len(X) / s, 4); T[b]["dur"] = round(T[b]["dur"] + db, 4)
for w in T[b]["palavras"]: w["ini"], w["fim"] = round(w["ini"] + db, 3), round(w["fim"] + db, 3)
sf.write(D / f"{a}.wav", X, s); sf.write(D / f"{b}.wav", Y, s); (D / "tempos.json").write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding="utf-8"); print(a, T[a]["dur"], b, f"+{db:.2f}s: sobra entra em 0.13")
