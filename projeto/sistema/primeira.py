"""Primeira palavra de cada cena: da para ouvir? (retorno do video 24)
  primeira.py corrigir PASTA...   sobe ate 6 dB a 1a palavra que saiu baixa; copia da voz original em audio/voz_original
  primeira.py medir PASTA...      compara a palavra com efeitos e trilha na previa (rode depois de lume.py previa; --final mede o master)
Folga abaixo de 3 dB: baixe ou atrase o som que entra junto."""
import json, shutil, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from conf import FF
db = lambda a: 20 * np.log10(np.sqrt((a ** 2).mean()) + 1e-6)
def corrigir(P):
    O = P / "audio/voz_original"
    if not O.exists(): O.mkdir(); [shutil.copy2(f, O) for f in (P / "audio/voz").glob("*.wav")]
    for c, d in json.loads((P / "audio/voz/tempos.json").read_text(encoding="utf-8")).items():
        y, r = sf.read(O / f"{c}.wav", always_2d=True); w = d["palavras"]; a, b = int(w[0]["ini"] * r), int(w[0]["fim"] * r)
        falta = db(y[a:int(w[-1]["fim"] * r)]) - 1.5 - db(y[a:b])
        if falta < 1.5: continue
        g = min(falta, 6.); n = int(.03 * r); e = np.zeros(len(y)); e[max(0, a - n):b] = 1; e = np.convolve(e, np.hanning(2 * n) / np.hanning(2 * n).sum(), "same"); z = y * (10 ** (g * e / 20))[:, None]
        sf.write(P / f"audio/voz/{c}.wav", z / max(1, np.abs(z).max() / .98), r, subtype=sf.info(O / f"{c}.wav").subtype); print(f"  {P.name} {c} '{w[0]['p']}' +{g:.1f} dB")
def medir(P):
    r = 24000; x = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", str(P / f"final/{P.name}_master.mp4" if "--final" in sys.argv else P / "renders/previa.mp4"), "-ac", "1", "-ar", str(r), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); g = 0.; print(P.name)
    for c, d in json.loads((P / "audio/voz/tempos.json").read_text(encoding="utf-8")).items():
        y, q = sf.read(P / f"audio/voz/{c}.wav", always_2d=True); y = y.mean(1); y = np.interp(np.arange(0, len(y) / q, 1 / r), np.arange(len(y)) / q, y); w = d["palavras"]
        m = x[int(g * r):int((g + d["dur"]) * r)]; n = min(len(y), len(m)); y, m = y[:n], m[:n]; k = (y * m).sum() / (y ** 2).sum(); s = slice(int(w[0]["ini"] * r), int(w[0]["fim"] * r)); v, f = db(k * y[s]), db(m[s] - k * y[s]); t = db(k * y[s.start:int(w[-1]["fim"] * r)])
        print(f"  {c} {w[0]['p']:12s} voz {v:6.1f} (media {t:6.1f})  fundo {f:6.1f}  folga {v - f:5.1f}", "<- conferir" if v - f < 3 or v < t - 7 else ""); g += d["dur"]
if __name__ == "__main__":
    for p in [a for a in sys.argv[2:] if a != "--final"]: dict(corrigir=corrigir, medir=medir)[sys.argv[1]](Path(p))
