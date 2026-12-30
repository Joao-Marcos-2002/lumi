import sys,wave; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"projeto"/"sistema")); import numpy as np
from sons_comicos import *
V=1.08; D=49.6/V; N=int(D*TX); E=np.zeros(N); M=np.zeros(N)
def p(t,x,g,B=E):
    i=int(t*TX); x=np.asarray(x)[:max(0,N-i)]; B[i:i+len(x)]+=g*x
def e(t,x,g): p(t/V,x,g)
gr=norm(soma(.5,(0,chi(.3,200,900,6),1)))
for t in (.35,1.55,2.75): e(t,gr,.10)
e(3.5,halter(),.42); e(3.86,sopro(.4,500,5000),.16)
for a,b,g in ((3.86,5.85,.2),(5.9,7.6,.13),(14.2,15.1,.22),(25.2,28.5,.12),(40.85,43.9,.17),(44,45.25,.1)):
    q=a; pas=.2 if g>.15 else .27
    while q<b: e(q,passos(1),g); q+=pas
e(5.95,tique(8,.2),.1); e(9.3,dim(),.13); e(11.05,apito_sobe(1.5),.05); e(12.95,sopro(.8,300,3000),.2)
e(14.2,sopro(.5,400,6000),.24); e(15.1,sopro(.35,300,2000),.14); e(16.2,pop_(),.24); e(17.0,certo(),.13)
for k in range(3): e(17.75+k*.476,pop_(),.17)
for k in range(5): e(19.4+k*.323,toque(620-70*k,.25,14),.13)
e(21.05,sopro(.4,500,4000),.12); e(21.98,norm(soma(.4,(0,chi(.12,1200,8000,30),1),(0,toque(900,.2,22),.6))),.26); e(23.05,pop_(),.18); e(23.4,pop_(),.18); e(24.4,certo(),.1)
e(28.6,desce(),.13); e(30,sopro(.5,250,1800),.14)
for t in (30.3,30.9,31.5,32.4,33.0): e(t,bolha() if 'bolha' in globals() else pop_(),.07)
e(32.95,sobe(),.12); e(34.8,sopro(.3,300,3000),.14)
for k,t in enumerate((35.1,35.55,36.0)): e(t,toque((523,659,784)[k],.5,7),.12)
e(38.72,halter(),.42); e(39.2,sobe(),.12); e(40.82,sopro(.35,500,6000),.18); e(42.9,tique(6,.16),.08); e(45.62,baque(),.45)
e(46.35,pop_(),.18); e(47.05,pop_(),.18); e(48.7,certo(),.12)
def pista(a,b,g,pas=.15,tom=1.,calma=0):
    a/=V;b/=V; C=[("E2","G4","B4","E5"),("C2","G4","C5","E5"),("G2","G4","B4","D5"),("D2","F#4","A4","D5")]; o=np.zeros(int((b-a)*TX)+TX); q=0;k=0
    def w(t,x,h): i=int(t*TX); x=x[:len(o)-i]; o[i:i+len(x)]+=h*x
    while q<b-a-.05:
        c=C[(k//8)%4]; w(q,corda(hz(c[0])*2*tom,.18,14),.6 if k%2==0 else .35)
        if k%4==0 and not calma: w(q,bum(.1),.45)
        if k%4==2: w(q,chi(.04,2500,9000,90),.13)
        if k%8 in(0,3,6): w(q,tecla(hz(c[1+(k//3+k//8)%3])*tom,.3),.24)
        q+=pas;k+=1
    p(a,pontas(o[:int((b-a)*TX)],.02,.08),g,M)
pista(0,7.8,.11,.13); pista(7.82,13.86,.08,.17,1,1); pista(13.86,15.15,.12,.12,1.12); pista(15.15,25.2,.08,.15,.94,1); pista(25.2,29.98,.10,.17,.84); pista(29.98,37.8,.08,.16,1,1); pista(37.8,40.82,.08,.17,1.06,1); pista(40.82,45.3,.11,.12,1.12); pista(46.35,49.6,.09,.15,1.12)
x=np.clip(E+M,-.95,.95)
with wave.open("efeitos.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(TX);w.writeframes((x*32767).astype("<i2").tobytes())
print(D,TX,abs(x).max())
