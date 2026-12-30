"""Fala que sobrou no lugar errado: som antes da 1a palavra ou depois da ultima de cada cena. Uso: sobras.py VIDEO..."""
import sys, json, numpy as np, wave; from pathlib import Path
def le(p): w = wave.open(str(p)); a = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype("f") / 32768; return a.reshape(-1, w.getnchannels())[:, 0], w.getframerate()
ruim = 0
for v in sys.argv[1:]:
    d = (Path(__file__).resolve().parents[2] / "videos") / v / "audio/voz"; T = json.loads((d / "tempos.json").read_text(encoding="utf8"))
    for c, t in T.items():
        if not isinstance(t, dict) or not t.get("palavras"): continue
        a, r = le(d / f"{c}.wav"); n = r // 100; e = 10 * np.log10(np.mean(a[:len(a) // n * n].reshape(-1, n) ** 2, 1) + 1e-10); q = e > np.percentile(e, 95) - 30; P = t["palavras"]
        z = q[int(P[-1]["fim"] * 100) + 12:]; s = z.sum() * .01                                # som depois da ultima palavra
        cur = [p["p"] for p in P if len(p["p"].strip(".,?!:")) >= 3 and p["fim"] - p["ini"] < .035]      # palavra de 3+ letras espremida
        def furo(p):                                                                               # silencio dentro de uma palavra = palavra esticada por cima de outra
            m = x = 0
            for k in q[int(p["ini"] * 100) + 4:int(p["fim"] * 100) - 4]: x = 0 if k else x + 1; m = max(m, x)
            return m * .01
        fu = [f"{p['p']} ({furo(p):.2f}s)" for p in P if furo(p) >= .20]
        if fu: print(f"GRAVE {v} {c}: silencio dentro de {fu}"); ruim += 1; continue
        if s > .10 or cur: ruim += 1; print(f"CONFERIR {v} {c}: {s:.2f}s de som depois de '{P[-1]['p']}'; espremidas {cur}")
print("sobras:", ruim, "cenas para conferir")
