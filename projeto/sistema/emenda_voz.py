"""Encurta silencios no meio da fala, sem gerar voz de novo. emenda_voz.py PASTA C1@1.01 C5@4.26 ... [alvo=0.12]
Corta so o miolo mudo, com cruzamento de 12 ms, e corrige os tempos. Use os pontos de trancos.py; guarda a voz de antes em audio/voz_antes_emenda."""
import json, shutil, sys, math, numpy as np, soundfile as sf
from pathlib import Path
P=Path(sys.argv[1]); D=P/"audio/voz"; O=P/"audio/voz_antes_emenda"; alvo=float(next((a[5:] for a in sys.argv if a.startswith("alvo=")),.12))
if not O.exists(): shutil.copytree(D,O)
T=json.loads((O/"tempos.json").read_text(encoding="utf-8")); pts={}
for a in sys.argv[2:]:
    if "@" in a: c,t=a.split("@"); pts.setdefault(c,[]).append(float(t))
for c,ts in pts.items():
    x,s=sf.read(O/f"{c}.wav",dtype="float32"); h=int(.005*s); f=int(.012*s); cor=[]
    for t in sorted(ts):
        i=int((t+.03)*s); a=b=i; q=lambda k:20*np.log10(np.sqrt((x[k:k+h]**2).mean())+1e-6)<-46
        while a>h and q(a-h): a-=h
        while b<len(x)-h and q(b): b+=h
        m=(b-a)/s-alvo
        if m>.02: k=(a+b)//2; n=int(m*s/2); cor.append((k-n,k+n))
    o=[]; ini=0; som=None
    for a,b in cor+[(len(x),len(x))]:
        t=x[max(0,ini-f if som is not None else 0):a].copy()
        if som is None: som=t
        else: r=np.linspace(0,1,f,dtype="float32"); som=np.concatenate([som[:-f],som[-f:]*(1-r)+t[:f]*r,t[f:]])
        ini=b
    sf.write(D/f"{c}.wav",som,s,subtype="PCM_16"); M=lambda t:t-sum(max(0,min(t,b/s)-a/s) for a,b in cor)
    for p in T[c]["palavras"]: p["ini"],p["fim"]=round(M(p["ini"]),3),round(M(p["fim"]),3)
    tot=sum(b-a for a,b in cor)/s; T[c]["dur"]=round(math.ceil((T[c]["dur"]-tot)*30-1e-6)/30,4); print(c,f"menos {tot:.2f}s; dura {T[c]['dur']:.2f}s")
(D/"tempos.json").write_text(json.dumps(T,ensure_ascii=False,indent=1),encoding="utf-8"); print("total",round(sum(d["dur"] for d in T.values()),2))
