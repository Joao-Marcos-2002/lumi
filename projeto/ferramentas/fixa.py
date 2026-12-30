"""Corrige a marcacao de palavras a mao. fixa.py PASTA C3:2=1.14-1.20 ...   (indice da palavra a partir de 0; use ilhas.py antes; rode depois da emenda)"""
import json, re, sys
from pathlib import Path
f=Path(sys.argv[1])/"audio/voz/tempos.json"; T=json.loads(f.read_text(encoding="utf-8"))
for a in sys.argv[2:]:
    c,i,x,y=re.fullmatch(r"(C\d+):(\d+)=([\d.]+)-([\d.]+)",a).groups(); p=T[c]["palavras"][int(i)]; p["ini"],p["fim"]=float(x),float(y); print(c,p["p"],x,y)
for c,d in T.items():
    for a,b in zip(d["palavras"],d["palavras"][1:]):
        if b["ini"]<a["ini"]: print("FORA DE ORDEM",c,a["p"],b["p"])
f.write_text(json.dumps(T,ensure_ascii=False,indent=1),encoding="utf-8")
