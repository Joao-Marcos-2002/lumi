"""Instante absoluto de cada palavra, com a cauda das cenas. uso: tempos.py VIDEO"""
import json,sys
from pathlib import Path
T=json.loads(((Path(__file__).resolve().parents[2] / "videos")/sys.argv[1]/"audio/voz/tempos.json").read_text(encoding="utf8")); a=0
for c,d in T.items(): print(f"{c} {a:.2f}: "+" ".join(f"{a+p['ini']:.1f} {p.get('t') or p.get('texto') or p.get('palavra') or p.get('p')}" for p in d["palavras"])); a+=d["dur"]
print("fim",round(a,2))
