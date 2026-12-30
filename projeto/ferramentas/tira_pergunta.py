"""Tira do audio externo ja pago a pergunta da ultima cena (do comeco dela ate a palavra com '?'), sem gerar voz de novo.
Uso: tira_pergunta.py VIDEO   (antes de mudar o texto do episodio). Grava <nome>_sem_pergunta.wav e aponta roteiro/voz_externa.txt para ele. Depois: mudar logs/textos.py, portoes, lume.py voz."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "sistema"))
import numpy as np, soundfile as sf
from alinhar import TX, alinhar, energia
P = Path(__file__).parents[2] / "videos" / sys.argv[1]; x = P / "roteiro/voz_externa.txt"; o = Path(x.read_text(encoding="utf-8").strip())
fs = [c.get("fala", c["texto"]).replace("~", " ") for c in json.loads((P / "roteiro/episodio.json").read_text(encoding="utf-8"))["cenas"]]
if "?" not in fs[-1] or "_sem_pergunta" in o.name: raise SystemExit("nada a tirar")
a, sr = sf.read(o, dtype="float32"); a = a.mean(1) if a.ndim > 1 else a
b = np.interp(np.arange(int(len(a) * TX / sr)) * sr / TX, np.arange(len(a)), a).astype("float32") if sr != TX else a
W = alinhar(b, fs); e = energia(b); ps = fs[-1].split(); q = max(i for i, p in enumerate(ps) if "?" in p)
def sil(i, j):
    p, r = int(i * 100), max(int(j * 100) + 1, int(i * 100) + 3); k = p + int(np.argmin(np.convolve(e[p:r], np.ones(5), "same"))); print(f"corte em {k / 100:.2f} s, entre {i:.2f} e {j:.2f}, energia {e[k]:.0f} dB")
    if e[k] > -45: print("AVISO: corte fora do silencio, conferir")
    return int(k / 100 * TX)
u = sil(W[-2][-1, 1], W[-1][0, 0]); v = sil(W[-1][q, 1], W[-1][q + 1, 0]); f = TX // 200; p, r = b[:u].copy(), b[v:].copy(); p[-f:] *= np.linspace(1, 0, f); r[:f] *= np.linspace(0, 1, f)
n = o.with_name(o.stem + "_sem_pergunta.wav"); sf.write(n, np.concatenate([p, r]), TX, subtype="PCM_16"); x.write_text(str(n), encoding="utf-8"); print(n.name, f"{len(b) / TX:.1f} -> {(len(p) + len(r)) / TX:.1f} s")
