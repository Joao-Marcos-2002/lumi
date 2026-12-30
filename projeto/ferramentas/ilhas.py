"""Trechos com som (inicio-fim) ao lado das palavras marcadas, para achar palavra espremida. ilhas.py PASTA [C3 ...]"""
import json, sys, numpy as np, soundfile as sf
from pathlib import Path
P=Path(sys.argv[1])/"audio/voz"; T=json.loads((P/"tempos.json").read_text(encoding="utf-8"))
for c in sys.argv[2:] or T:
    x,s=sf.read(P/f"{c}.wav"); x=x if x.ndim==1 else x[:,0]; h=int(.01*s); e=np.array([20*np.log10(np.sqrt((x[i:i+h]**2).mean())+1e-6) for i in range(0,len(x)-h,h)])>-42; o=[]; i=0
    while i<len(e):
        j=i
        while j<len(e) and (e[j] or e[j:j+4].any()): j+=1
        if j-i>2: o.append(f"{i/100:.2f}-{j/100:.2f}")
        i=j+1
    print(c,f"dura {T[c]['dur']:.2f} | som:"," ".join(o)); print("   "," ".join(f"{p['p']}@{p['ini']:.2f}-{p['fim']:.2f}" for p in T[c]["palavras"]))
