"""Divide planos longos mantendo as acoes e trocando so a camera.
uso (de um .py): from corta_plano import F; f=F("2026-12_x"); f.corta("INI.C3,ba-.1",["co-.1"],[None,(x,y,dist,alvo_x,alvo_y)]); f.fim()
camera None = a que ja existia. A legenda cai em alvo_y - 0,166*dist: rosto e placa acima disso."""
import re,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../videos/%s/cenas/fonte.js")
class F:
    def __init__(s,v): s.p=D%v; s.s=open(s.p,encoding="utf8").read()
    def r(s,a,b): assert a in s.s,a[:90]; s.s=s.s.replace(a,b,1)
    def corta(s,intervalo,tempos,cams):
        ini="plano(%s,(t,k,T)"%intervalo; assert s.s.count(ini)==1,(intervalo,s.s.count(ini))
        i=s.s.index(ini); n=0; j=i+5
        while True:
            c=s.s[j]; n+=(c=="(")-(c==")"); j+=1
            if n==0: break
        bl=s.s[i:j]; cam=re.search(r"\{de:\[.*?fov:36[^}]*\}",bl)[0]
        p=[0]; d=0
        a,b=intervalo.split(",") if intervalo.count(",")==1 else (None,None); assert a,"intervalo com virgula interna"
        pts=[a,*tempos,b]; out=[]
        for q,c in enumerate(cams):
            nc=cam if c is None else "{de:[%s,%s,mix(%s,%s,k)],para:[%s,%s,0],fov:36}"%(c[0],c[1],c[2],round(c[2]*.93,2),c[3],c[4])
            out.append(bl.replace(ini,"plano(%s,%s,(t,k,T)"%(pts[q],pts[q+1])).replace(cam,nc))
        s.s=s.s[:i]+";\n ".join(out)+s.s[j:]
    def fim(s): open(s.p,"w",encoding="utf8").write(s.s)
