"""Silencio no meio da fala (retorno do video 29). trancos.py PASTA. Lista mudos de 60 a 400 ms longe de pontuacao; antes de p, t, c, q ou b, ate 90 ms e normal."""
import json, sys, numpy as np, soundfile as sf
from pathlib import Path
P=Path(sys.argv[1])/"audio/voz"
for c,d in json.loads((P/"tempos.json").read_text(encoding="utf-8")).items():
    x,s=sf.read(P/f"{c}.wav"); x=x if x.ndim==1 else x[:,0]; h=int(.005*s); e=np.array([20*np.log10(np.sqrt((x[i:i+h]**2).mean())+1e-6) for i in range(0,len(x)-h,h)]); W=d["palavras"]; i=0
    while i<len(e):
        j=i
        while j<len(e) and e[j]<-46: j+=1
        a,b=i*.005,j*.005
        if .06<=b-a<=.4 and i and j<len(e):
            k=max([n for n,p in enumerate(W) if p["ini"]<a+.03] or [0]); perto=" ".join(p["p"] for p in W[max(0,k-1):k+2])
            if not any(p["p"][-1] in ".,:;!?" and abs(p["fim"]-a)<.12 for p in W): print(f"  {c} {a:.2f}s {round((b-a)*1000)} ms: {perto}")
        i=j+1
