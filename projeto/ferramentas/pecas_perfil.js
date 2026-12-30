// Pecas opcionais do video de sistemas energeticos (aprovado em 29/12/2026). Uso: junta_cine.sh VIDEO pecas_perfil
// AT(S) cria a atleta de perfil no palco; pz(a,x,y,z,escala,pose) posiciona. Poses: corre(T,cansaco 0-1), terra(q 0-1), {m:'livre',hip,pes,maos,inc,rot,alt}. atleta(pose) desenha direto na tela.
const PEL='#DD9C6A',CAB='#3B1A20',CAMI='#E8402F',CAL='#2B2F63',CRE='#FFFDF5',AM='#F6C945',LAR='#FF9A5A',AZ='#6BD0F2',CIN='#8A8496';
const risca=(p,w,c)=>{g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.stroke()};
const ik=(a,b,l1,l2,s)=>{const dx=b[0]-a[0],dy=b[1]-a[1],d=Math.min(Math.hypot(dx,dy),l1+l2-.5),t=Math.atan2(dy,dx),k=Math.acos(lim((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1));return[a[0]+Math.cos(t-s*k)*l1,a[1]+Math.sin(t-s*k)*l1]};
const ME=(p,a,l)=>[p[0]+Math.sin(a)*l,p[1]+Math.cos(a)*l]; // a=0 aponta para baixo; positivo = frente
function perna(q,j,f,ang,longe){const c=longe?mescla(PEL,'#5A2010',.28):PEL,k=longe?mescla(CAL,'#0A0820',.35):CAL,m=[mix(q[0],j[0],.62),mix(q[1],j[1],.62)];
 risca([q,j],78,INK);risca([j,f],62,INK);g.save();g.translate(...f);g.rotate(ang);P(()=>{g.moveTo(-34,-14);g.quadraticCurveTo(-38,24,-20,24);g.lineTo(62,24);g.quadraticCurveTo(72,0,34,-10);g.lineTo(16,-26);g.closePath()},longe?'#C9BFD0':CRE,INK,13);P2(rr(-26,14,86,9,4),'#F6B91C');g.restore();
 risca([j,f],44,c);risca([q,j],60,c);risca([q,m],62,k)}
function bracoP(o,c,m,longe,pol){const s=longe?mescla(PEL,'#5A2010',.28):PEL,cc=longe?mescla(CAMI,'#4A0820',.35):CAMI,n=[mix(o[0],c[0],.55),mix(o[1],c[1],.55)];
 risca([o,c,m],58,INK);risca([o,c,m],40,s);risca([o,n],46,cc);P(el(...m,27,25),s,INK,9);if(pol){risca([m,[m[0]+44,m[1]-8]],42,INK);risca([m,[m[0]+43,m[1]-8]],26,s)}}
function cabeca(o,r,p){g.save();g.translate(...o);g.rotate(r);const v=p.rabo||0;
 P(()=>{g.moveTo(-52,-40);g.bezierCurveTo(-120,-80+v*20,-175,-40+v*50,-190,40+v*90);g.bezierCurveTo(-150,30+v*60,-105,30+v*20,-56,6)},CAB,INK,12);
 corpo2(()=>{g.moveTo(-74,-10);g.bezierCurveTo(-78,-104,82,-108,80,-14);g.quadraticCurveTo(96,-2,84,14);g.bezierCurveTo(80,82,-66,92,-74,-10)},PEL,4,0,78,'rgba(255,236,210,.75)','rgba(150,70,40,.06)');
 P(()=>{g.moveTo(-78,14);g.bezierCurveTo(-104,-122,84,-132,82,-28);g.quadraticCurveTo(40,-56,-22,-46);g.quadraticCurveTo(-40,-20,-46,20);g.quadraticCurveTo(-64,30,-78,14)},CAB,INK,11);
 risca([[-82,-30],[-20,-60],[40,-64],[84,-42]],28,INK);risca([[-81,-30],[-20,-60],[40,-64],[82,-42]],15,CRE);
 P(el(-34,12,15,19),PEL,INK,9);
 const ab=1-(p.palp??.12);for(const[x,R]of[[60,20],[14,24]]){P(el(x,-4,R,R*1.12),CRE,INK,9);g.save();g.beginPath();g.ellipse(x,-4,R-3,R*1.12-3,0,0,TAU);g.clip();P2(el(x+(p.ox??6),-4+(p.oy||0),9.5,10.5),INK);P2(el(x+(p.ox??6)+3,-8+(p.oy||0),3,3),'#fff');g.fillStyle=mescla(PEL,'#5A2010',.15);g.fillRect(x-40,-40,80,36*(1-ab)*1.7);g.restore();if(ab<.9)risca([[x-R+3,-31+36*(1-ab)*1.7],[x+R-3,-31+36*(1-ab)*1.7]],6,INK)}
 const s=p.sob||0;risca([[-8,-38-s*3],[32,-38+s*13]],12,INK);risca([[48,-38+s*12],[78,-38-s*2]],12,INK);
 const b=p.boca||'reta';if(b=='reta')risca([[26,46],[62,45]],9,INK);if(b=='riso')P(()=>{g.moveTo(16,38);g.quadraticCurveTo(44,46,70,34);g.quadraticCurveTo(56,74,30,66);g.closePath()},'#7A1F2A',INK,8);if(b=='dentes'){P(rr(20,34,50,24,10),CRE,INK,9);risca([[45,36],[45,56]],4,INK)}if(b=='o')P(el(46,48,14+7*(p.abre??.5),9+17*(p.abre??.5)),'#7A1F2A',INK,9);
 if(p.suor)for(let i=0;i<4;i++){const u=(p.suor+i/4)%1;g.globalAlpha=Math.sin(u*Math.PI);P(el(-70-u*150,-60-60*Math.sin(u*3)+i*24,9,13,1),'#8FE4FF',INK,6)}g.globalAlpha=1;g.restore()}
const disco=(x,y,longe)=>{P(el(x,y,86,86),longe?'#1B1F33':'#2F3654',INK,12);if(!longe){P(el(x,y,62,62),null,'#F6B91C',11);P(el(x,y,21,21),'#C9D2DA',INK,8)}};
function atleta(p){let hip,ta,J=[],F=[],A=[0,0],arm=[],bar=null;g.save();
 if(p.m=='corre'){const f=p.f,am=p.am??1,L=k=>{const th=.22+.86*am*Math.sin(k),kn=.28+1.45*am*Math.max(0,Math.cos(k-.45));return[th,kn]},P1=[L(f),L(f+Math.PI)];const al=P1.map(([a,k])=>Math.cos(a)*122+Math.cos(a-k)*116);
  hip=[0,-Math.max(...al)-24-(p.voo??16)*am*Math.abs(Math.cos(f))];ta=p.inc??.2;P1.forEach(([a,k],i)=>{J[i]=ME(hip,a,122);F[i]=ME(J[i],a-k,116);A[i]=lim((k-.28)*.75-(a>.7?.25:0),-.3,1.2)});
  const O=[hip[0]+Math.sin(ta)*150,hip[1]-Math.cos(ta)*150];for(const i of[0,1]){const s=-.05-.95*am*Math.sin(f+i*Math.PI)*(p.br??1),c=ME(O,s,86);arm[i]=[O,c,ME(c,s+(p.cot??1.55),80)]}
 }else if(p.m=='terra'){const q=p.q;hip=[-88*(1-q),mix(-168,-255,q)];ta=mix(.98,-.03,q);F=[[4,-24],[-16,-24]];A=[0,0];const O=[hip[0]+Math.sin(ta)*150,hip[1]-Math.cos(ta)*150],by=p.solta!=null?mix(-232,-86,p.solta):mix(-86,-236,q);bar=[mix(56,48,q),by];const M=p.solta>0?[mix(48,34,p.solta),O[1]+165]:bar;arm=[0,1].map(i=>{const m=[M[0]-i*8,M[1]];return[O,[(O[0]+m[0])/2-6,(O[1]+m[1])/2],m]});J=F.map(f=>ik(hip,f,122,116,1));
 }else{hip=p.hip||[0,-258];ta=p.inc||0;F=p.pes||[[14,-24],[-14,-24]];J=F.map(f=>ik(hip,f,122,116,1));const O=[hip[0]+Math.sin(ta)*150,hip[1]-Math.cos(ta)*150];arm=(p.maos||[[60,-250],[-40,-250]]).map(m=>[O,ik(O,m,88,84,-1),m])}
 if(p.rot){g.translate(0,-(p.alt||0));g.rotate(p.rot)}
 const O=arm[0][0];if(bar)disco(bar[0]+16,bar[1]-10,1);
 bracoP(...arm[1],1);perna(hip,J[1],F[1],A[1],1);perna(hip,J[0],F[0],A[0],0);
 const nx=Math.cos(ta),ny=Math.sin(ta),pt=(k,w)=>[mix(hip[0],O[0],k)+nx*w,mix(hip[1],O[1],k)+ny*w];
 corpo2(()=>{g.moveTo(...pt(-.08,-42));g.quadraticCurveTo(...pt(.6,-60),...pt(1.02,-44));g.quadraticCurveTo(...pt(1.22,0),...pt(1.02,40));g.quadraticCurveTo(...pt(.6,58),...pt(-.08,40));g.closePath()},CAMI,(hip[0]+O[0])/2,(hip[1]+O[1])/2,90,'rgba(255,255,255,.35)','rgba(60,5,40,.32)');
 const h=ta*.55+(p.cab||0),H=[O[0]+Math.sin(ta)*40+Math.sin(h)*62,O[1]-Math.cos(ta)*40-Math.cos(h)*62];risca([O,H],56,INK);risca([O,H],38,mescla(PEL,'#5A2010',.18));cabeca(H,h,p);
 if(bar)disco(...bar);bracoP(...arm[0],0,p.pol);g.restore()}
const AT=S=>recorte(S,1500,950,atleta,{res:1.25,pe:110});
const pz=(a,x,y,z,s,p)=>{a.position.set(x,y,z);a.scale.setScalar(s);a.pose(p)};
// passada: fase ligada ao tempo; cansaço reduz amplitude e ergue o tronco
const PASS=11,corre=(T,c=0,o={})=>{const f=T*(PASS-c*4);return{m:'corre',f:+f.toFixed(3),am:mix(1.02,.6,c),inc:mix(.3,-.03,c),cab:mix(-.05,-.22,c),rabo:+(.4*Math.sin(f*2)-.35*(1-c)).toFixed(3),boca:c>.35?'o':'dentes',abre:+(.5+.5*Math.sin(T*9)).toFixed(2),sob:c>.35?-.9:.9,palp:mix(.12,.4,c),suor:c>.2?+((T*1.2)%1).toFixed(3):0,voo:mix(22,6,c),...o}};
const terra=(q,o={})=>({m:'terra',q:+q.toFixed(3),boca:'dentes',sob:.9,cab:mix(-.55,0,q),rabo:.25,...o});
// na tela: cronometro de 30 s, bateria, medidor de ponteiro e janela redonda com a corredora
const crono=(s,x=880,y=380,e=1)=>{g.save();g.translate(x,y);g.scale(e,e);P(rr(-20,-136,40,34,8),'#F6B91C',INK,10);P(el(0,0,108,108),'#F6B91C',INK,13);P(el(0,0,86,86),CRE,INK,8);g.beginPath();g.moveTo(0,0);g.arc(0,0,80,-Math.PI/2,-Math.PI/2+TAU*Math.min(.9999,s/30));g.closePath();g.fillStyle='#FFB8A8';g.fill();texto(Math.floor(s)+' s',0,5,60,INK);g.restore()};
const bateria=(k,y=360,o={})=>{const x=o.x??90,w=o.w??560;g.save();g.translate(x,y);P(rr(w,24,34,62,10),CIN,INK,11);P(rr(0,0,w,110,22),'#2A1B45',INK,13);const c=k>.55?'#5FD08A':k>.25?'#F6C945':'#FF5A4A';if(k>.01){g.save();g.beginPath();g.roundRect(9,9,w-18,92,15);g.clip();g.fillStyle=c;g.fillRect(9,9,(w-18)*k,92);g.fillStyle='rgba(255,255,255,.3)';g.fillRect(9,16,(w-18)*k,15);g.restore()}texto(o.t||'FOSFOCREATINA',w/2,60,o.s||50,CRE);g.globalCompositeOperation='source-over';g.restore()};
const janela=(T,s,c,k=1)=>{if(k<=0)return;const e=salto(k);g.save();g.translate(180,440);g.scale(e,e);P(el(0,0,138,138),'#7CCDDD',INK,16);g.save();g.beginPath();g.arc(0,0,130,0,TAU);g.clip();g.fillStyle='#C4614E';g.fillRect(-140,70,280,80);g.fillStyle='#FFF1D8';for(let i=0;i<5;i++)g.fillRect(((i*70-T*420)%350+350)%350-160,92,34,8);g.translate(-8,98);g.scale(.33,.33);atleta(corre(T,c));g.restore();P(el(0,0,134,134),null,'#F6B91C',9);g.restore();crono(s,375,440,.72*e)};
const relog=(v,k=1)=>{g.save();g.translate(540,630);const R=300;g.beginPath();g.arc(0,0,R,Math.PI,0);g.lineWidth=104;g.strokeStyle=INK;g.stroke();for(let i=0;i<5;i++){g.beginPath();g.arc(0,0,R,Math.PI+i*Math.PI/5+.015,Math.PI+(i+1)*Math.PI/5-.015);g.lineWidth=78;g.strokeStyle=['#5FD08A','#B8D85A','#F6C945','#FF9A4A','#FF5A4A'][i];g.stroke()}const a=Math.PI+v*Math.PI;risca([[0,0],[Math.cos(a)*285,Math.sin(a)*285]],34,INK);risca([[0,0],[Math.cos(a)*280,Math.sin(a)*280]],16,CRE);P(el(0,0,36,36),'#F6B91C',INK,12);g.restore()};
// moleculas: nuc(S,2)=ADP, nuc(S,3)=ATP, crea(S)=fosfocreatina, glic(S)=glicose em duas metades (a.m)
const etq=(a,t,w,c,p)=>placaP(a,p,t,w,w*.8,{c,t:CRE,k:.95});
const nuc=(S,n)=>{const a=grupo(S);poe(a,caixa(.8,.66,.44,.16),'#8E5FE0',[0,0,0]);etq(a,'A',.5,'#8E5FE0',[0,0,.2]);a.P=[0,1,2].map(i=>{const p=poe(a,bola(.24,28),i==2?'#FFD23F':'#4FD0C4',[.66+i*.46,0,0]);return p});a.P[2].visible=n>2;return a};
const crea=S=>{const a=grupo(S);a.c=poe(a,caixa(.86,.66,.44,.16),'#F07A3A',[0,0,0]);a.l=etq(a,'Cr',.56,'#F07A3A',[0,0,.2]);a.P=poe(a,bola(.24,28),'#FFD23F',[-.68,0,0]);return a};
const glic=S=>{const a=grupo(S);a.m=[-1,1].map(d=>{const b=grupo(a);[-1,0,1].forEach(i=>{const an=(d>0?0:Math.PI)+i*TAU/6;poe(b,bola(.27,24),'#FF9A4A',[Math.cos(an)*.62,Math.sin(an)*.62,0])});poe(b,tubo([-1,0,1].map(i=>{const an=(d>0?0:Math.PI)+i*TAU/6;return[Math.cos(an)*.62,Math.sin(an)*.62,-.06]}),.1,24),'#FFD9A8');return b});return a};
