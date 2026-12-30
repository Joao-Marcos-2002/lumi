"""Tempos medidos pela regua (Kokoro) para montar cenas antes da voz. Nao gera audio nem gasta cota; o `voz` substitui tudo depois. Uso: tempos_provisorios.py <pasta do video>"""
import json, sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "sistema")); from alinhar import guia
import numpy as np, soundfile as sf
P = Path(sys.argv[1]); S = P / "audio/voz"; S.mkdir(parents=True, exist_ok=True); T = S / "tempos.json"
if T.exists() and "PROVISORIO" not in T.read_text(encoding="utf-8"): raise SystemExit("ja existe voz de verdade; nada feito")
ep = json.loads((P / "roteiro/episodio.json").read_text(encoding="utf-8")); cs = ep["cenas"]; G = [guia(c.get("fala", c["texto"]))[1] for c in cs]
esc = sum(len(c["texto"].split()) for c in cs) / (165 if ep.get("metodo") == 2 else 153) * 60 / sum(w[-1, 1] - w[0, 0] for w in G)      # 153 palavras/min, medido nos dois primeiros videos; 165 com o ritmo de 1,08
reg = {}
for c, w in zip(cs, G):
    w = (w - w[0, 0]) * esc + c.get("lead", .1); d = np.ceil((w[-1, 1] + c.get("cauda", .15)) * 30) / 30
    reg[c["id"]] = dict(chave=dict(origem="PROVISORIO"), dur=round(float(d), 4), palavras=[dict(p=p, ini=round(float(a), 3), fim=round(float(b), 3)) for p, (a, b) in zip(c["texto"].split(), w)])
    print(c["id"], f"{d:.2f}s", " ".join(f"{q['p']}@{q['ini']:.2f}" for q in reg[c["id"]]["palavras"]))
for i, r in reg.items(): sf.write(S / f"{i}.wav", np.zeros(int(r['dur'] * 24000), 'float32'), 24000)      # mudo, so para a montagem
T.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8"); print("TOTAL", round(sum(r["dur"] for r in reg.values()), 1))
