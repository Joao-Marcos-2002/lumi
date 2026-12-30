// palco: titulo na cena: NOTA DO SONO (quadro 0). Quarto de manha e a sala de aula dos participantes
// Pecas comuns do video 34 em diante: gente, ouvido, cerebro, atleta, biceps, laudo, carimbo, balao de fala, medidor. ferramentas/junta.sh as poe antes da cena; o motor nao muda.
const W=(c,p,n,f)=>em(c,p,n,f),so_=(L,...v)=>L.forEach(m=>m.visible=v.includes(m)),VM="#D8313A",VZ="#2F6FB0";
FIG.gente={R:105,H:250,pele:'#F0B48A',corR:'#333333',cab:'#3A2418',cam:'#2F6FB0',corte:0};
CORPOS.gente=o=>{const R=o.R,cy=-R*1.45;P(rr(-R*.92,-R*.62,R*1.84,R*.9,46),o.cam,INK,11);P(rr(-24,-R*.86,48,50,14),mescla(o.pele,'#5A2010',.2),INK,8);if(o.corte==1)P(rr(-R*.98,cy-R*.86,R*1.96,R*1.75,70),o.cab,INK,10);
 const f=()=>{g.moveTo(-R*.76,cy-R*.2);g.bezierCurveTo(-R*.76,cy-R*1.12,R*.76,cy-R*1.12,R*.76,cy-R*.2);g.bezierCurveTo(R*.8,cy+R*.3,R*.6,cy+R*.78,0,cy+R*.8);g.bezierCurveTo(-R*.6,cy+R*.78,-R*.8,cy+R*.3,-R*.76,cy-R*.2)};corpo2(f,o.pele,0,cy,R*.9,'rgba(255,240,220,.6)','rgba(120,40,30,.25)');
 if(o.corte!=2)P(()=>{g.moveTo(-R*.8,cy-R*.18);g.bezierCurveTo(-R*.92,cy-R*1.24,R*.92,cy-R*1.24,R*.8,cy-R*.18);g.quadraticCurveTo(R*.5,cy-R*.66,-R*.1,cy-R*.6);g.quadraticCurveTo(-R*.6,cy-R*.56,-R*.8,cy-R*.18)},o.cab,INK,9);return{yo:cy-4,e:R*.32,r:R*.21,yb:cy+R*.42,oy:-R*.3,ox:R*.9,topo:-o.H,bs:.5}};
FIG.ouvido={R:118,H:330,pele:'#E9A0C4',corR:'#7A2F6A'};
CORPOS.ouvido=o=>{const R=o.R;const anel=(x,y,a,b,r)=>{for(const[c,w]of[[INK,46],[mescla(o.pele,'#FFFFFF',.25),25]]){g.beginPath();g.ellipse(x,y,a,b,r,0,TAU);g.strokeStyle=c;g.lineWidth=w;g.stroke()}};anel(-62,-236,58,74,-.55);anel(64,-240,58,74,.5);anel(0,-268,50,84,0);
 const sp=[];for(let i=0;i<=46;i++){const a=i/46*TAU*2.1,r=78-66*i/46;sp.push([R*1.12+Math.cos(a+2.6)*r,-58+Math.sin(a+2.6)*r])}for(const[c,w]of[[INK,44],[mescla(o.pele,'#C04A8A',.35),24]]){g.beginPath();sp.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.stroke()}
 corpo2(el(0,-R*.9,R,R*.92),o.pele,0,-R*.9,R,'rgba(255,240,250,.75)','rgba(110,20,80,.35)');return{yo:-R*1.08,e:38,r:28,yb:-R*.52,oy:-R*.62,ox:R*.9,topo:-o.H,bs:.62}};
FIG.cerebro={R:170,H:290,pele:'#F29BAE',corR:'#A83E63'};
CORPOS.cerebro=o=>{const R=o.R,c=[[-112,-92,76],[112,-92,76],[-122,-168,72],[122,-168,72],[-62,-226,72],[62,-226,72],[0,-120,120],[-60,-58,66],[60,-58,66]];for(const[x,y,r]of c)P(el(x,y,r,r),INK,INK,26);for(const[x,y,r]of c)P2(el(x,y,r,r),o.pele);g.save();g.beginPath();for(const[x,y,r]of c){g.moveTo(x+r,y);g.arc(x,y,r,0,TAU)}g.clip();g.fillStyle=degR(-60,-230,10,330,'rgba(255,245,245,.7)','rgba(140,20,60,.35)');g.fillRect(-260,-340,520,400);g.restore();
 const s=mescla(o.pele,'#8A1F4A',.5);traco([[0,-292],[6,-262],[-4,-232],[2,-206]],11,s);for(const d of[-1,1]){traco([[d*150,-200],[d*110,-216],[d*96,-186],[d*128,-168]],10,s);traco([[d*48,-262],[d*70,-236],[d*44,-216],[d*76,-204]],10,s);traco([[d*172,-120],[d*140,-104],[d*150,-74]],10,s);traco([[d*96,-34],[d*74,-52],[d*48,-36]],10,s)}return{yo:-138,e:50,r:34,yb:-78,oy:-70,ox:R*.98,topo:-o.H,bs:.72}};
{const nm=naMao,ac=acess2;naMao=(o,s,bx,by)=>{nm(o,s,bx,by);if(s>0&&o.obj.includes('cel')){P(rr(bx-46,by-104,96,158,16),'#1D1420',INK,8);P(rr(bx-36,by-94,34,34,9),'#4A4460',INK,4);P2(el(bx-19,by-77,9,9),'#8FA6CC');P2(rr(bx-34,by-20,72,5,2),'#4A4460')}};
 acess2=(o,F,fx,m)=>{ac(o,F,fx,m);if(o.venda){P(rr(-84,F.yo-30,168,56,14),'#2B2438',INK,8);traco([[-70,F.yo-8],[0,F.yo-12],[70,F.yo-8]],6,'#6A6088',1,1)}}}
const bolha=(t,x,y,k,c,d)=>{if(k<=0)return;const q=salto(lim(k));g.save();g.translate(x,y);g.scale(q,q);g.font='800 64px Montserrat';const w=g.measureText(t).width+76;const f=()=>{g.roundRect(-w/2,-62,w,124,40);g.moveTo(d*(w/2-70),58);g.lineTo(d*(w/2-14),104);g.lineTo(d*(w/2-24),44)};P(f,INK,INK,18);P(f,c,null);P2(rr(-w/2,-62,w,124,40),c);texto(t,0,4,64,INK);g.restore()};
const carimbo=pai=>{const c=grupo(pai);poe(c,caixa(1.9,.75,.4,.08),'#D8313A');poe(c,cil(.14,.22,.8),'#8A5230',[0,0,.55],[Math.PI/2,0,0]);poe(c,bola(.3),'#8A5230',[0,0,1.05]);return c};
// relatorio de papel com carimbo
const laudo=(pai,de,tx,c,w=1.9,h=2.5)=>{const a=grupo(pai);poe(a,caixa(w,h,.08,.04),'#FFFDF5',[0,h/2,0]);placaP(a,[0,h-.34,.06],de,w*.86,.42,{c:'#2B3A5E',t:'#FFF6E2',k:.72});for(let i=0;i<3;i++)poe(a,caixa(w*(.72-.1*i),.07,.03,.01),'#B9B2A8',[-w*.05-i*w*.04,h*.68-i*.2,.05]);a.s={};for(const[t,k]of tx){const s=grupo(a,[0,h*.24,.08]);s.rotation.z=.09;placaP(s,[0,0,0],t,w*.88,h*.24,{c:k,t:'#FFFDF5',k:.8});a.s[t]=s}a.mostra=t=>{for(const k in a.s)a.s[k].visible=k==t};a.mostra(tx[0][0]);return a};
FIG.atleta={R:100,H:330,pele:'#C98250',corR:'#F6B91C',cab:'#3B1A20',cam:'#18A58A',calca:'#2B2F63',corte:1,faixaC:'#E8402F',braco:190};
CORPOS.atleta=o=>{const R=o.R,T=150,cy=-T-R*.84;if(o.corte==1)P(()=>{g.moveTo(R*.5,cy-R*.62);g.bezierCurveTo(R*1.5,cy-R*.95,R*1.62,cy+R*.2,R*1.2,cy+R*.75);g.bezierCurveTo(R*1.2,cy+R*.2,R*.95,cy-R*.1,R*.55,cy-R*.1)},o.cab,INK,10);if(o.corte==3)P(el(0,cy-R*1.02,R*.36,R*.32),o.cab,INK,10);
 corpo2(()=>{g.moveTo(-R*.5,-T-4);g.quadraticCurveTo(-R*.86,-T+2,-R*.8,-T+48);g.lineTo(-R*.6,-10);g.quadraticCurveTo(0,26,R*.6,-10);g.lineTo(R*.8,-T+48);g.quadraticCurveTo(R*.86,-T+2,R*.5,-T-4);g.quadraticCurveTo(0,-T+26,-R*.5,-T-4)},o.cam,0,-T*.5,R*.9,'rgba(255,255,255,.35)','rgba(30,10,50,.28)');P(rr(-21,-T-26,42,40,12),mescla(o.pele,'#5A2010',.2),INK,8);
 corpo2(()=>{g.moveTo(-R*.76,cy-R*.2);g.bezierCurveTo(-R*.76,cy-R*1.12,R*.76,cy-R*1.12,R*.76,cy-R*.2);g.bezierCurveTo(R*.8,cy+R*.3,R*.6,cy+R*.78,0,cy+R*.8);g.bezierCurveTo(-R*.6,cy+R*.78,-R*.8,cy+R*.3,-R*.76,cy-R*.2)},o.pele,0,cy,R*.9,'rgba(255,240,220,.5)','rgba(120,40,30,.25)');
 if(o.corte==2)P(()=>{g.moveTo(-R*.74,cy+R*.1);g.quadraticCurveTo(-R*.4,cy+R*.22,0,cy+R*.2);g.quadraticCurveTo(R*.4,cy+R*.22,R*.74,cy+R*.1);g.bezierCurveTo(R*.66,cy+R*.95,-R*.66,cy+R*.95,-R*.74,cy+R*.1)},o.cab,INK,8);
 else P(()=>{g.moveTo(-R*.8,cy-R*.18);g.bezierCurveTo(-R*.92,cy-R*1.24,R*.92,cy-R*1.24,R*.8,cy-R*.18);g.quadraticCurveTo(R*.5,cy-R*.62,-R*.1,cy-R*.56);g.quadraticCurveTo(-R*.6,cy-R*.54,-R*.8,cy-R*.18)},o.cab,INK,9);
 if(o.faixaC&&o.corte!=2)traco([[-R*.82,cy-R*.4],[-R*.3,cy-R*.72],[R*.3,cy-R*.74],[R*.82,cy-R*.4]],26,INK,1,1),traco([[-R*.8,cy-R*.4],[-R*.3,cy-R*.72],[R*.3,cy-R*.74],[R*.8,cy-R*.4]],13,o.faixaC,1,1);
 return{yo:cy-2,e:R*.32,r:R*.21,yb:cy+R*.44,oy:-T+26,ox:R*.7,topo:cy-R*.95,bs:.52}};
FIG.biceps={R:140,H:270,pele:'#E0524A',corR:'#8E2430',braco:170};
CORPOS.biceps=o=>{const R=o.R,H=o.H,cy=-H*.5;P(()=>{g.moveTo(-R*.42,-H+34);g.quadraticCurveTo(-26,-H-20,-34,-H-74);g.lineTo(34,-H-74);g.quadraticCurveTo(26,-H-20,R*.42,-H+34)},'#FFF0E0',INK,11);for(const x of[-12,12])traco([[x,-H-64],[x*1.2,-H-10]],6,'#D9B9A4');
 corpo2(el(0,cy,R,H*.5),o.pele,0,cy,R,'rgba(255,214,200,.75)','rgba(110,10,40,.35)');g.save();g.beginPath();g.ellipse(0,cy,R-8,H*.5-8,0,0,TAU);g.clip();g.globalAlpha=.5;for(let i=-4;i<5;i++)if(i)traco([[i*13,-H],[i*33,cy],[i*13,0]],8,'#A82C32',.5,.5);g.globalAlpha=1;g.restore();
 return{yo:cy-H*.1,e:R*.36,r:R*.26,yb:cy+H*.17,oy:cy+H*.08,ox:R*.93,topo:-H,bs:.72}};
const halt=(x,y,s=1)=>{g.save();g.translate(x,y);g.scale(s,s);P(rr(-52,-12,104,24,8),'#C9D2DA',INK,9);for(const d of[-1,1]){P(rr(d*66-20,-58,40,116,13),'#2B2F3E',INK,10);P(rr(d*96-13,-40,26,80,10),'#F6B91C',INK,9)}g.restore()};
{const nm=naMao,ac=acess2;naMao=(o,s,x,y)=>{nm(o,s,x,y);if(s>0&&o.halter)halt(x,y+16,o.halter);if(s<0&&o.relog){const X=x-34,Y=y+34;P(el(X,Y,29,29),'#FFF6E2',INK,10);traco([[X,Y],[X,Y-18]],7,INK,1,1);traco([[X,Y],[X+13,Y+4]],7,INK,1,1)}
  if(s>0&&o.trem)for(const[d,r]of[[1,62],[1,92],[1,122]]){g.beginPath();g.arc(x,y-20,r,d>0?-.5:Math.PI-.5,d>0?.5:Math.PI+.5);g.strokeStyle='#FFF6E2';g.lineWidth=11;g.globalAlpha=o.trem;g.stroke();g.globalAlpha=1}};
 acess2=(o,F,fx,m)=>{ac(o,F,fx,m);if(o.mascara){traco([[-o.R*.8,F.yo],[0,F.yo-8],[o.R*.8,F.yo]],20,INK,1,1);P(()=>{g.moveTo(-60,F.yo-28);g.quadraticCurveTo(0,F.yo-40,60,F.yo-28);g.quadraticCurveTo(70,F.yo+34,28,F.yo+34);g.quadraticCurveTo(0,F.yo+8,-28,F.yo+34);g.quadraticCurveTo(-70,F.yo+34,-60,F.yo-28)},'#8A5AD0',INK,9);for(const d of[-1,1])traco([[d*32-15,F.yo-2],[d*32,F.yo+9],[d*32+15,F.yo-2]],7,'#FFF6E2',.7,.7)}}}
// pessoa sentada (35), sem etiqueta
FIG.sentado={R:104,H:560,pele:'#C98250',corR:'#1B141F',cab:'#3A2418',cam:'#F2EDE0',cal:'#2B2F63',perna:0,semPerna:1,braco:150};
CORPOS.sentado=o=>{const R=o.R,cy=-o.H+R*1.02;
 for(const d of[-1,1]){traco([[d*52,-196],[d*58,-110],[d*60,-34]],70,INK,1,1);traco([[d*52,-196],[d*58,-110],[d*60,-34]],48,o.cal,1,1);P(()=>{const x=d*62;g.moveTo(x-44,2);g.quadraticCurveTo(x-48,-44,x,-46);g.quadraticCurveTo(x+48,-44,x+44,2);g.closePath()},'#1B141F',INK,8)}
 corpo2(()=>{g.moveTo(-R*.4,-404);g.quadraticCurveTo(-R*1.05,-398,-R*.98,-330);g.lineTo(-R*.8,-180);g.lineTo(R*.8,-180);g.lineTo(R*.98,-330);g.quadraticCurveTo(R*1.05,-398,R*.4,-404);g.closePath()},o.cam,0,-300,R,'rgba(255,255,255,.6)','rgba(90,70,60,.3)');
 for(const d of[-1,1])corpo2(rr(d*54-52,-242,104,78,36),o.cal,d*54,-206,60,'rgba(160,170,240,.45)','rgba(5,5,40,.4)');
 P(rr(-24,cy+R*.62,48,56,14),mescla(o.pele,'#5A2010',.2),INK,8);
 corpo2(()=>{g.moveTo(-R*.76,cy-R*.2);g.bezierCurveTo(-R*.76,cy-R*1.12,R*.76,cy-R*1.12,R*.76,cy-R*.2);g.bezierCurveTo(R*.8,cy+R*.3,R*.6,cy+R*.78,0,cy+R*.8);g.bezierCurveTo(-R*.6,cy+R*.78,-R*.8,cy+R*.3,-R*.76,cy-R*.2)},o.pele,0,cy,R*.9,'rgba(255,240,220,.5)','rgba(120,40,30,.25)');
 P(()=>{g.moveTo(-R*.8,cy-R*.18);g.bezierCurveTo(-R*.92,cy-R*1.24,R*.92,cy-R*1.24,R*.8,cy-R*.18);g.quadraticCurveTo(R*.5,cy-R*.62,-R*.1,cy-R*.56);g.quadraticCurveTo(-R*.6,cy-R*.54,-R*.8,cy-R*.18)},o.cab,INK,9);
 return{yo:cy-2,e:R*.32,r:R*.21,yb:cy+R*.44,oy:-352,ox:R*.88,topo:cy-R*.95,bs:.52}};
// Recursos de desenho animado e de camera (29/12/2026). ferramentas/junta_cine.sh junta este arquivo; o motor nao muda.
// Regra: so em personagem e objeto da historia. Nunca em orgao, grafico ou parte do corpo que esteja ensinando o mecanismo.
// est = altura do corpo (1 = normal; .8 achata; 1.2 estica; o volume se conserva). Funciona em qualquer ator, boneco ou objeto apoiado no chao.
const amassa=(m,est=1,base=1)=>{m.scale.set(base/Math.sqrt(est),base*est,base/(m.isGroup?Math.sqrt(est):1));return m};
// batida: achata e volta quicando no instante t0 (queda, susto, empurrao). f = forca, d = duracao
const batida=(T,t0,f=.28,d=.6)=>T<t0||T>t0+d?1:1-f*Math.exp(-5*(T-t0)/d)*Math.cos((T-t0)/d*TAU*1.5)*(1-(T-t0)/d);
// salta: antecipa (abaixa), sobe esticado, cai e amassa. Devolve {y, est, noAr}. t0 = instante em que sai do chao
const salta=(T,t0,{alto=1.2,ar=.5,ant=.24,f=.24}={})=>{if(T<t0-ant)return{y:0,est:1,noAr:0};if(T<t0)return{y:0,est:1-f*vai(seg(T,t0-ant,t0-.04)),noAr:0};
 if(T<t0+ar){const u=(T-t0)/ar;return{y:4*alto*u*(1-u),est:1+f*.8*Math.abs(1-2*u),noAr:1}}return{y:0,est:batida(T,t0+ar,f*1.1,.55),noAr:0}};
// arranca: 0 a 1 com recuo antes de sair e leve passada do ponto ao chegar. Usar em mix(xIni,xFim,...)
const arranca=(T,t0,d=.4,{ant=.22,rec=.08,passa=.06}={})=>{if(T<t0-ant)return 0;if(T<t0)return-rec*vai(seg(T,t0-ant,t0));const u=seg(T,t0,t0+d);if(u<1)return mix(-rec,1+passa,1-(1-u)**3);return 1+passa*Math.exp(-9*(T-t0-d))*Math.cos((T-t0-d)*18)};
// arrasto: inclinacao de quem corre, tirada da propria curva x(T); objetos soltos usam atraso maior e balancam depois
const arrasto=(x,T,f=.12,atraso=.05)=>lim((x(T-atraso)-x(T-atraso-.05))/.05*f*.2,-.45,.45);
// sobra: balanco que continua depois que tudo parou (gravata, placa, tampa, liquido)
const sobra=(T,t0,f=.35,d=1.1,v=2.6)=>T<t0||T>t0+d?0:f*Math.exp(-3.4*(T-t0)/d)*Math.sin((T-t0)*TAU*v)*(1-(T-t0)/d);
// segura: o tempo da cena para em t0 por d segundos e depois corre para alcancar. Usar como T da acao, nunca da boca nem da legenda
const segura=(T,t0,d=.35,rec=.3)=>T<t0?T:T<t0+d?t0:T<t0+d+rec?t0+(T-t0-d)*(d+rec)/rec:T;
// camera: aproxima (com motivo), corte seco de lente e chicote. a, b = {de,para,fov}
const aproxima=(T,a,b,t0,d=.5)=>trilho(T,[[t0,a],[t0+d,b,x=>1-(1-x)**3]]);
const corte=(T,a,...m)=>m.reduce((c,[t,b])=>T>=t?b:c,a);
const chicote=(T,a,b,t0,d=.26)=>({...trilho(T,[[t0,a],[t0+d,b,x=>x*x*(3-2*x)]]),rol:.05*Math.sin(seg(T,t0,t0+d)*Math.PI)});
const tranco=(c,T,t0,f=.09,d=.35)=>{const y=treme(T,t0,f,d);return{...c,de:[c.de[0]+y*.5,c.de[1]+y,c.de[2]],para:[c.para[0]+y*.5,c.para[1]+y,c.para[2]]}};
// linhas na tela (1080 x 1920), para chamar na sobreposicao do plano. corridas: x = faixa ATRAS de quem corre, para nao cobrir o rosto
const corridas=(T,k,{dir=1,x:X=[-50,1130],y=[560,1240],n=11,c='#FFFDF5'}={})=>{if(k<=.02)return;const q=Math.floor(T*15);for(let i=0;i<n;i++){const L=(150+ruido(i+q*3)*330)*k,x=mix(...X,ruido(i*3+q)),Y=mix(...y,ruido(i*7+q*2));g.globalAlpha=.75*k;traco([[x,Y],[x-dir*L*.5,Y],[x-dir*L,Y]],10+ruido(i)*9,c,1,0)}g.globalAlpha=1};
const foco_=(T,k,{x=540,y=860,r=470,n=30,c=INK}={})=>{if(k<=.02)return;const q=Math.floor(T*12);for(let i=0;i<n;i++){const a=(i+ruido(i+q)*.7)/n*TAU,r0=r*(1.02+.25*ruido(i*5+q)),s=[Math.cos(a),Math.sin(a)*1.35];g.globalAlpha=.9*k;g.fillStyle=c;const w=.012+.02*ruido(i+q*2);g.beginPath();g.moveTo(x+s[0]*r0,y+s[1]*r0);g.lineTo(x+Math.cos(a-w)*1500,y+Math.sin(a-w)*2000);g.lineTo(x+Math.cos(a+w)*1500,y+Math.sin(a+w)*2000);g.closePath();g.fill()}g.globalAlpha=1};
LONGE=1;
const pc=(a,x,y,z,s,o)=>{a.position.set(x,y,z);a.rotation.z=0;a.scale.setScalar(s);a.visible=true;a.faz({palp:.1,_p:0,boca:'reta',...o});return a};
const rot=(t,y,T,t0,c,s)=>rotulo(t,540,y,null,null,seg(T,t0-.05,t0+.15),c,s);
const cm=(x,y,d,o={})=>({de:[x+(o.dx||0),y+(o.dy??.5),d+(o.z||0)],para:[x,y,o.z||0],fov:36,...(o.rol?{rol:o.rol}:{})}),O1={abert:.08};
const seta=(p,c,w=26,k=1)=>{if(k<=.03)return;const n=Math.max(2,Math.round(24*k)),q=[];for(let i=0;i<=n;i++){const u=i/24*(p.length-1),a=Math.min(p.length-2,u|0),f=u-a;q.push([mix(p[a][0],p[a+1][0],f),mix(p[a][1],p[a+1][1],f)])}traco(q,w+16,INK,1,1);traco(q,w,c,1,1);const[a,b]=[q.at(-2),q.at(-1)],an=Math.atan2(b[1]-a[1],b[0]-a[0]);g.save();g.translate(b[0],b[1]);g.rotate(an);P(()=>{g.moveTo(w*1.7,0);g.lineTo(-w*.5,-w*1.4);g.lineTo(-w*.5,w*1.4);g.closePath()},c,INK,10);g.restore()};
const PELE='#C98250',AMA='#F6B91C',CRE='#FFFDF5',piscar=(T,s=0)=>pisca(T,s);
const HO=(S,o={},q={})=>ator(S,{corpo:'atleta',pele:PELE,cab:'#2A1A18',cam:AMA,calca:'#2F5FB0',corR:'#E8602F',corte:0,faixaC:null,obj:[],...o},{res:2,w:1200,h:1250,pe:90,...q});
const GE=(S,o={},q={})=>ator(S,{corpo:'gente',pele:PELE,cab:'#2A1A18',cam:AMA,calca:'#2F3560',corR:'#2B2438',corte:0,obj:[],...o},{res:2,w:1200,h:1150,pe:90,...q});
const SE=(S,o={},q={})=>ator(S,{corpo:'sentado',pele:PELE,cab:'#2A1A18',cam:AMA,cal:'#2F3560',obj:[],...o},{res:2,w:1100,h:1150,pe:90,...q});
const coracao=(x,y,s,c='#FF4A5A',b=CRE)=>{if(s<=.02)return;g.save();g.translate(x,y);g.scale(s,s);P(()=>{g.moveTo(0,40);g.bezierCurveTo(-70,-8,-40,-62,0,-24);g.bezierCurveTo(40,-62,70,-8,0,40)},c,INK,12);P(()=>{g.moveTo(0,40);g.bezierCurveTo(-70,-8,-40,-62,0,-24);g.bezierCurveTo(40,-62,70,-8,0,40)},c,b,5);g.restore()};
const curte=(T,cu,si,y=190)=>{rotulo('CURTA',300,y,null,null,seg(T,cu-.05,cu+.12),'#FF8A7A',110);rotulo('E SIGA',770,y,null,null,seg(T,si-.05,si+.12),'#FFE27A',110)};
const visto=(x,y,k,s=1)=>{if(k<=0)return;g.save();g.translate(x,y);g.scale(salto(k)*s,salto(k)*s);P(el(0,0,80,80),'#3ABF6A',INK,13);traco([[-38,4],[-10,32],[42,-30]],26,CRE,1,1);g.restore()};
const xis=(x,y,k,s=1)=>{if(k<=0)return;g.save();g.translate(x,y);g.scale(salto(k)*s,salto(k)*s);P(el(0,0,80,80),'#E8343A',INK,13);traco([[-30,-30],[30,30]],24,CRE,1,1);traco([[30,-30],[-30,30]],24,CRE,1,1);g.restore()};
// objetos na mao (direita da tela: na; esquerda: ne), oculos, bigode, avo
const ITEM={};
{const nm=naMao,ac=acess2;naMao=(o,s,x,y)=>{nm(o,s,x,y);const i=s>0?o.na:o.ne;if(i&&ITEM[i]){g.save();g.translate(x,y);ITEM[i](o,s);g.restore()}};
 acess2=(o,F,fx,m)=>{ac(o,F,fx,m);if(o.costas)return;const esc=o.corpo=='gente'?1:.95;
  if(o.vo&&o.corpo=='gente'){P(el(0,-o.H-30,44,38),o.cab,INK,11);P(el(0,-o.H+1,26,10),'#E8609A',INK,7);traco([[-18,-o.H-44],[4,-o.H-52],[20,-o.H-40]],6,'#C8C0D4',1,1);for(const d of[-1,1])P2(el(d*58,F.yb-8,17,11),'rgba(232,80,90,.45)')}
  if(o.vo||o.ocu){const c=o.ocu||'#F6B91C';for(const d of[-1,1]){P(el(fx+d*F.e,F.yo,F.r*1.32,F.r*1.27),null,INK,15);P(el(fx+d*F.e,F.yo,F.r*1.32,F.r*1.27),null,c,7)}traco([[fx-F.e+F.r*1.27,F.yo],[fx+F.e-F.r*1.27,F.yo]],9,INK,1,1)}
  if(o.big){const y=F.yb-14;P(()=>{g.moveTo(fx,y-6);g.bezierCurveTo(fx+22,y-24,fx+60,y-14,fx+70,y+16);g.bezierCurveTo(fx+46,y+22,fx+18,y+18,fx,y+8);g.bezierCurveTo(fx-18,y+18,fx-46,y+22,fx-70,y+16);g.bezierCurveTo(fx-60,y-14,fx-22,y-24,fx,y-6)},o.big,INK,8)}
  if(o.olheira)for(const d of[-1,1])traco([[fx+d*F.e-F.r*.9,F.yo+F.r*1.05],[fx+d*F.e,F.yo+F.r*1.5],[fx+d*F.e+F.r*.9,F.yo+F.r*1.05]],11,'rgba(90,40,110,'+.75*o.olheira+')',.4,.4);
  if(o.extra)o.extraF&&0;if(typeof acessV=='function')acessV(o,F,fx)}}
const PROF='#7A4AC0';
ITEM.cafe=()=>{for(const d of[-34,34]){P(el(d+40,-30,20,22),null,INK,18);P(el(d+40,-30,20,22),null,'#F2894A',7)}for(const d of[-34,34]){P(rr(d-38,-78,76,92,12),'#F2894A',INK,9);P(el(d,-78,38,12),'#3A1A10',INK,7)}};
ITEM.nota3=()=>{P(rr(-80,-190,160,210,8),CRE,INK,10);texto('NOTA',0,-158,38);texto('3',0,-70,130,'#D8313A');P(el(0,-72,64,62),null,'#D8313A',8)};
ITEM.nota9=()=>{P(rr(-80,-190,160,210,8),CRE,INK,10);texto('NOTA',0,-158,38);texto('9',0,-70,130,'#2F9A55');P(el(0,-72,64,62),null,'#2F9A55',8)};
ITEM.giz=()=>{P(rr(-10,-60,20,70,8),'#FFFFFF',INK,7)};
ITEM.regua=()=>{g.save();g.rotate(.35);P(rr(-14,-210,28,230,5),'#E8B45A',INK,8);for(let i=0;i<7;i++)traco([[-12,-190+i*30],[2,-190+i*30]],5,INK,1,1);g.restore()};
function acessV(o,F,fx){if(o.touca){const y=F.topo;P(()=>{g.moveTo(-o.R*.8,y+58);g.quadraticCurveTo(-o.R*.7,y-40,o.R*.1,y-46);g.quadraticCurveTo(o.R*1.0,y-40,o.R*1.25,y+60);g.quadraticCurveTo(o.R*.9,y+30,o.R*.78,y+58);g.closePath()},o.touca,INK,10);P(rr(-o.R*.84,y+42,o.R*1.68,32,14),CRE,INK,9);P(el(o.R*1.25,y+66,20,20),CRE,INK,8)}}
// relogio com cara de professor: corpo relogio + oculos + capelo + pulseira
const REL=(S,o={},q={})=>ator(S,{corpo:'relogio',corR:PROF,pele:'#F4EEFF',hora:8.02,ocu:'#F6B91C',capelo:1,obj:[],...o},{res:2,w:1000,h:1000,pe:90,...q});
{const c0=CORPOS.relogio;CORPOS.relogio=o=>{const R=o.R,cy=-R*.97;for(const d of[-1,1]){const f=()=>{g.moveTo(-R*.42,cy+d*R*.86);g.lineTo(R*.42,cy+d*R*.86);g.lineTo(R*.34,cy+d*R*(d<0?1.32:1.12));g.lineTo(-R*.34,cy+d*R*(d<0?1.32:1.12));g.closePath()};P(f,mescla(PROF,'#1D1420',.35),INK,11)}const F=c0(o);F.capY=cy-R*1.1;return F};
 const a0=acessV;acessV=(o,F,fx)=>{a0(o,F,fx);if(o.capelo){const y=(F.capY??F.topo)-30;P(rr(-70,y-6,140,54,10),'#1D1420',INK,8);P(()=>{g.moveTo(0,y-58);g.lineTo(150,y-14);g.lineTo(0,y+30);g.lineTo(-150,y-14);g.closePath()},'#2B2438',INK,11);traco([[0,y-14],[104,y+4],[112,y+58]],9,'#F6B91C',1,1);P(el(112,y+66,12,16),'#F6B91C',INK,6)}}}
const PIJ={cam:'#8FC4F0',calca:'#6FA4D8',corR:'#F0C9B8',pele:PELE,cab:'#2A1A18'};
// ================= S1: QUARTO ENSOLARADO
const S1=cenario('#FFE2A0',{ceu:'#FFF8E4',chao:'#B87A6A',amb:1.3,sol:'#FFEFC0',forca:2.5,de:[-6,9,8],alvo:[0,2.2,0],area:14});
comodo(S1,{parede:'#F9C86A',z:-2.8,h:18,l:40,rodape:'#FFFDF5',piso:['#C97A5A','#BD6E50','#D58868'],desenho:(w,h)=>{g.fillStyle='#FBD384';for(let i=0;i<4;i++)g.fillRect(i*128,0,64,h)}});
const JAN=grupo(S1,[-1.45,4.9,-2.65]);poe(JAN,caixa(2.4,2.8,.14,.06),'#FFFDF5');poe(JAN,caixa(2.1,2.5,.18,.03),mat('#A8E4FF',{e:.7}));poe(JAN,bola(.42,24),mat('#FFD23F',{e:1}),[.45,.55,.06],[0,0,0],[1,1,.2]);poe(JAN,caixa(.1,2.5,.24,.02),'#FFFDF5');poe(JAN,caixa(2.1,.1,.24,.02),'#FFFDF5');for(const d of[-1,1])for(let i=0;i<3;i++)poe(JAN,cil(.15,.19,3.1,16),i%2?'#F2604A':'#FF8A6A',[d*(1.15+i*.24),-.05,.3]);
const CAMA=grupo(S1,[.1,0,-.9]);poe(CAMA,caixa(3.6,3.4,.24,.24),'#3F9FB0',[0,1.9,-.8]);poe(CAMA,caixa(2.4,1.35,.45,.3),'#FFFFFF',[0,2.65,-.5]);poe(CAMA,caixa(3.4,1.5,1.7,.32),'#5FC0B0',[0,.9,.7]);poe(CAMA,caixa(3.44,.4,1.74,.16),'#FFFDF5',[0,1.62,.7]);
const CRI=grupo(S1,[1.95,0,.5]);poe(CRI,caixa(1.5,1.7,1.2,.1),'#A8623A',[0,.85,0]);poe(CRI,caixa(1.2,.5,.06,.04),'#C97A4A',[0,1.15,.62]);poe(CRI,bola(.08),'#FFE27A',[0,1.15,.7]);
const h1=HO(S1,PIJ),hc=GE(S1,{...PIJ,semPerna:1}),r1=REL(S1),PT1=pato(S1,[-2.1,0,1.3],.5,.42);
const LOU=grupo(S1,[.55,4.3,-2.4]);poe(LOU,caixa(3.9,3.0,.16,.06),'#C98F4A');poe(LOU,caixa(3.6,2.7,.2,.03),'#2F6A54');
const L1=[JAN,CAMA,CRI,h1,hc,r1,PT1,LOU],qr=(...m)=>so_(L1,JAN,...m);
const raios=(T)=>{for(let i=0;i<5;i++){g.save();g.globalAlpha=.16+.05*Math.sin(T*2+i);g.fillStyle='#FFF6C8';g.beginPath();g.moveTo(190+i*20,330);g.lineTo(420+i*210,1920);g.lineTo(560+i*210,1920);g.lineTo(215+i*20,330);g.fill();g.restore()}};
const boletim=(x,y,s,T,t0)=>{const k=seg(T,t0,t0+.18);if(k<=0)return;g.save();g.translate(x,y);g.rotate(-.06);g.scale(s*salto(k),s*salto(k));P(rr(-230,-190,460,390,22),CRE,INK,14);P2(rr(-216,-176,432,86,14),PROF);texto('BOLETIM',0,-130,62,CRE);texto('SONO:',-112,40,60);P(el(110,36,92,88),null,'#D8313A',13);texto('3',110,44,150,'#D8313A');g.restore()};
// ================= S2: SALA DE AULA
const S2=cenario('#C8D8B0',{ceu:'#FFFDF0',chao:'#8A6A4A',amb:1.3,sol:'#FFF0C8',forca:2.2,de:[5,10,9],alvo:[0,2.4,0],area:14});
comodo(S2,{parede:'#B8D49A',z:-2.8,h:18,l:40,rodape:'#FFFDF5',piso:['#B8804A','#AC7442','#C48C54'],desenho:(w,h)=>{g.fillStyle='#A8C68A';g.fillRect(0,h*.7,w,h*.05)}});
const LO2=grupo(S2,[0,4.75,-2.6]);poe(LO2,caixa(4.6,2.5,.16,.06),'#C98F4A');poe(LO2,caixa(4.3,2.2,.2,.03),'#2F6A54');
const mesa=(x,z,s=1)=>{const a=grupo(S2,[x,0,z]);a.scale.setScalar(s);poe(a,caixa(1.5,.14,.9,.05),'#E8B46A',[0,1.35,0]);for(const d of[-.6,.6])poe(a,cil(.05,.05,1.3),'#5A6A7A',[d,.65,.2]);return a};
const AL=[[-1.45,-1.0],[0,-1.0],[1.45,-1.0],[-1.0,.9],[1.0,.9]].map(([x,z],i)=>{const p=GE(S2,{semPerna:1,pele:['#C98250','#E8B48A','#8A5230','#D09464','#F0B48A'][i],cab:['#3A2418','#8A3A24','#1D1420','#B0A8B8','#5A3A20'][i],corte:[0,1,0,1,0][i],cam:['#8FC4F0','#FFC2D4','#FFE08A','#C8B4F0','#A8E0C0'][i],touca:['#4F86F7',null,'#E8605A','#8A5AC8',null][i]},{res:1.7});return{p,m:mesa(x,z+.75),x,z}});
const r2=REL(S2),ci=GE(S2,{ocu:'#4FB4E8',cab:'#1D1420',corte:1,pele:'#8A5230',cam:CRE,obj:['jaleco'],num:' ',calca:'#3A4A6A'});
const DIV=poe(S2,caixa(.1,5.4,.1,.02),CRE,[0,2.7,.9]);
const L2=[...AL.flatMap(a=>[a.p,a.m]),r2,ci,DIV,LO2],au=(...m)=>so_(L2,LO2,...m);
const al=(i,o={},x,z,s=1.35,y=.95)=>{const a=AL[i];a.p.visible=a.m.visible=true;const X=x??a.x,Z=z??a.z;a.m.position.set(X,0,Z+.75);pc(a.p,X,y,Z,s,{boca:'reta',mE:[-20,60],mD:[20,60],...o})};
const lousa=(t,T,t0,c=CRE,tam=100,dy=0)=>{const k=seg(T,t0,t0+.15);if(k<=0)return;const p=naTela([0,4.75+dy,-2.4]);g.save();g.globalAlpha=k;texto(t,p[0],p[1],tam,c);g.restore()};
const carim=(x,y,t,T,t0,c='#D8313A',tam=84,r=-.1)=>{const k=seg(T,t0,t0+.12);if(k<=0)return;g.save();g.translate(x,y);g.rotate(r);const s=mix(2.2,1,k);g.scale(s,s);g.globalAlpha=k;g.font=`800 ${tam}px Montserrat`;const w=g.measureText(t).width/2+34;P(rr(-w,-tam*.75,w*2,tam*1.5,14),CRE,c,14);texto(t,0,5,tam,c);g.restore()};
// ================= C1
window._q0=(T,k=0)=>{qr(CAMA,h1);pc(h1,0,0,.8,1.75,{boca:'aberta',abre:.55,palp:mix(.75,.05,seg(T,.1,.5)),sobY:.4,mE:[-92,-100-10*Math.sin(T*6)],mD:[92,-100-10*Math.sin(T*6)],maoE:'punho',maoD:'punho',est:1+.03*Math.sin(T*6)});return[S1,cm(0,3.1,mix(10.8,10.2,k)),O1,()=>{raios(T);rotulo('NOTA DO SONO',540,215,null,null,1,'#FFE27A',118)}]};
{const a=W('C1','ótimo')-.08,b=W('C1','Aí')-.1,c=W('C1','nota')-.12;
 plano(0,a,(t,k,T)=>_q0(T,k));
 plano(a,b,(t,k,T)=>{qr(CAMA,h1,PT1);const j=salta(T,a+.2,{alto:.45,ar:.35});pc(h1,.1,j.y,.7,1.6,{boca:'sorriso',palp:.05,sobY:.7,mE:[-90,-80],mD:[90,-80],est:j.est});return[S1,cm(0,3.0,mix(11.8,11.4,k)),O1,()=>{raios(T);rotulo('8H00: ÓTIMO',540,215,null,null,seg(t,0,.13),'#A8E8A0',116);const p=naTela([.1,3.6,.7]);brilhos(p[0],p[1],t,6,1.6)}]});
 plano(b,c,(t,k,T)=>{qr(CRI,h1,r1);const u=salto(seg(t,.05,.35));pc(r1,1.18,mix(.6,1.7,u),.8,.92,{boca:'reta',sob:.8,olho:[-.7,.3],mE:[-40,40],mD:[50,-60],na:'regua',palp:.25});pc(h1,-1.1,0,.3,1.55,{boca:'o',palp:.05,olho:[.8,.1],mE:[-40,90],mD:[40,90]});return[S1,cm(.1,3.05,mix(11.0,10.2,k)),O1,()=>{rot('AÍ O RELÓGIO...',205,T,b+.15,'#D0B4FF',100)}]});
 plano(c,INI.C2,(t,k,T)=>{const tr=W('C1','três');qr(CRI,r1,h1);pc(r1,.85,1.72,.9,1.35,{boca:'triste',sob:1,olho:[-.6,.3],mE:[-70,-40],mD:[50,-60],na:'regua',palp:.3});pc(h1,-1.35,0,-.4,1.45,{boca:T>tr?'o':'reta',arreg:T>tr?.5:0,olho:[.8,0],palp:.05,sobY:.5});return[S1,tranco(cm(.1,3.35,mix(10.4,9.8,k)),T,tr,.05),O1,()=>{boletim(330,560,1.0,T,tr-.12)}]})}
// ================= C2: cansaco depois da nota
{const bo=W('C2','bocejo')-.1,ca=W('C2','café')-.12,o_=W('C2','O')-.1,de=W('C2','depois')-.1;
 plano(INI.C2,bo,(t,k,T)=>{const u=vai(seg(T,W('C2','olheira')-.3,W('C2','olheira')+.1));qr(CAMA,h1);pc(h1,0,mix(0,-.15,u),.8,2.15,{olheira:u,palp:mix(.05,.55,u),pal2:.1*u,boca:u>.5?'triste':'reta',sob:.7*u,mE:[-30,110],mD:[30,110],inc:.05*u});return[S1,cm(0,3.55,mix(9.6,8.8,k)),O1,()=>rot('OLHEIRA',205,T,W('C2','olheira')-.08,'#D0B4FF',124)]});
 plano(bo,ca,(t,k,T)=>{qr(CAMA,h1);const u=Math.sin(Math.PI*lim(k*1.05));pc(h1,.1,0,1.15,1.65,{olheira:1,palp:.55+.44*u,boca:'aberta',abre:.4+1.3*u,mE:[-50,90],mD:[mix(60,46,u),-46],est:1+.05*u,inc:-.05*u});return[S1,cm(0,3.1,mix(10.8,10.4,k),{dx:.6}),O1,()=>rot('BOCEJO',205,T,bo+.05,'#A8DCFA',124)]});
 plano(ca,o_,(t,k,T)=>{qr(CRI,h1,r1);pc(h1,-.45,0,.8,1.75,{olheira:1,palp:.6,pal2:.12,boca:'torta',na:'cafe',mE:[-40,100],mD:[66,-54]});pc(r1,1.65,1.72,.3,.95,{boca:'sorriso',sob:.6,olho:[-.8,0],mE:[-40,30],mD:[40,30]});return[S1,cm(.1,3.1,mix(11,10.5,k)),O1,()=>rot('CAFÉ DUPLO',205,T,ca+.05,'#FFB07A',120)]});
 const lin=(T,x,h,t,c,k)=>{if(k<=0)return;g.save();g.translate(x,820);g.scale(salto(k),salto(k));P(rr(-225,-300,450,600,30),CRE,INK,14);P2(rr(-211,-286,422,112,20),c);texto(h,0,-226,88,CRE);texto(t,0,236,62);g.restore()};
 plano(o_,INI.C3,(t,k,T)=>{const q2=T>de;qr(CRI,h1,r1);so_(L1,JAN);h1.visible=false;return[S1,cm(0,3.1,11),O1,()=>{const kk=(x,o)=>{g.save();g.translate(x,1000);g.scale(.62,.62);figura({corpo:'atleta',...PIJ,corte:0,faixaC:null,obj:[],...o});g.restore()};lin(T,285,'8H00','ÓTIMO','#3AA85A',seg(t,0,.16));if(t>.12)kk(285,{boca:'sorriso',palp:.05,sobY:.5,mE:[-70,-90],mD:[70,-90]});
   const kn=seg(T,o_+.45,o_+.6);lin(T,795,'8H01','ACABADO','#8A5AC8',seg(T,de-.05,de+.12));if(T>de+.08)kk(795,{boca:'triste',palp:.6,olheira:1,sob:.7,mE:[-26,110],mD:[26,110]});carim(540,1215,'NOTA 3',T,o_+.4,'#D8313A',92,-.06);rotulo(q2?'SÓ DEPOIS DA NOTA':'O CANSAÇO',540,205,null,null,1,'#FFE27A',q2?86:112)}]})}
// ================= C3: notas falsas
{const pr=W('C3','propósito')-.1,no=W('C3','notas')-.12,fa=W('C3','falsas'),se=W('C3','sessenta')-.1,ins=W('C3','com')-.05;
 plano(INI.C3,pr,(t,k,T)=>{au(...AL.flatMap(a=>[a.p,a.m]),ci);for(let i=0;i<5;i++)al(i,{palp:.45,pal2:.08,boca:'reta',olho:[0,-.5]});AL[3].p.visible=AL[3].m.visible=AL[4].p.visible=AL[4].m.visible=false;pc(ci,.0,0,1.5,1.5,{boca:'sorriso',mE:[-80,-60],mD:[80,-60],sobY:.4});return[S2,cm(0,3.05,mix(12.6,11.8,k)),O1,()=>rot('OS CIENTISTAS',205,T,INI.C3+.12,'#A8DCFA',104)]});
 plano(pr,no,(t,k,T)=>{au(ci);const b=T*9;pc(ci,-.75,0,.8,1.75,{boca:'torta',sob:.7,palp:.3,olho:[.8,-.2],mE:[-40,70],mD:[86,-30]});return[S2,cm(.1,3.2,mix(10.8,10.2,k)),O1,()=>{rot('DE PROPÓSITO',205,T,pr+.05,'#FFB0A0',108);g.save();g.translate(790,800);g.rotate(b);for(let i=0;i<8;i++){P(()=>{g.moveTo(0,0);g.arc(0,0,215,i*TAU/8,(i+1)*TAU/8);g.closePath()},['#E8605A','#FFD84A','#5FC07A','#4F9AE8'][i%4],INK,9);g.save();g.rotate((i+.5)*TAU/8);g.translate(150,0);g.rotate(Math.PI/2);texto('39'[i%2],0,0,84,CRE);g.restore()}P(el(0,0,34,34),CRE,INK,10);g.restore();P(()=>{g.moveTo(790,610);g.lineTo(756,548);g.lineTo(824,548);g.closePath()},'#D8313A',INK,10)}]});
 plano(no,se,(t,k,T)=>{au();al(3,{na:null,boca:'reta'},-1.0,.6,1.6,.8);al(4,{},1.0,.6,1.6,.8);return[S2,cm(0,2.95,mix(10.6,10.2,k)),O1,()=>{for(const[x,n,c]of[[300,'3','#D8313A'],[780,'9','#2F9A55']]){const q=salto(seg(t,.05,.25));g.save();g.translate(x,mix(120,350,q));P(rr(-125,-150,250,300,16),CRE,INK,13);texto('NOTA',0,-100,58);texto(n,0,30,190,c);g.restore()}carim(540,585,'NOTA FALSA',T,fa-.05,'#D8313A',92)}]});
 plano(se,ins,(t,k,T)=>{au();lousaN(T,t);return[S2,cm(0,3.1,12.0),O1,()=>{const n=Math.min(63,Math.floor(63*lim(t/.8)+1));for(let i=0;i<63;i++){if(i>=n)break;const x=120+(i%9)*105,y=455+(i/9|0)*118,c=i%2?'#8FC4F0':'#FFC2D4';P(rr(x-32,y+18,64,46,20),c,INK,8);P(el(x,y,29,31),['#C98250','#E8B48A','#8A5230','#D09464'][(i*7)%4],INK,8);traco([[x-15,y-3],[x-9,y+2],[x-4,y-3]],5,INK,1,1);traco([[x+4,y-3],[x+9,y+2],[x+15,y-3]],5,INK,1,1)}rotulo(n<63?''+n:'63 PESSOAS',540,205,null,null,1,'#FFE27A',118)}]});
 plano(ins,INI.C4,(t,k,T)=>{au();for(let i=0;i<5;i++)al(i,{palp:.12,olheira:.8,arreg:.25,boca:'treme',olho:[Math.sin(T*3+i),-.1]});return[S2,cm(0,2.75,mix(12.2,11.6,k)),O1,()=>rot('COM INSÔNIA',205,T,ins+.05,'#D0B4FF',112)]});
 function lousaN(){}}
// ================= C4: ruim x boa
{const se=W('C4','se')-.1,q2=W('C4','quem',2)-.12,nu=W('C4','Num')-.08,de=W('C4','deu')-.08;
 const cab=(T,k=1)=>{rotulo('NOTA RUIM',285,345,null,null,k,'#FF9A8A',70);rotulo('NOTA BOA',795,345,null,null,k,'#8FE8A0',70)};
 const dup=(T,a,b)=>{au(DIV);DIV.position.set(0,2.7,-1.2);al(3,{...a,mE:[0,64],mD:a.mD&&a.mD[1]==0?[34,26]:[0,64]},-1.02,.4,1.55,.9);al(4,{...b,mE:[0,64],mD:b.mD&&b.mD[1]==0?[34,26]:[0,64]},1.02,.4,1.55,.9)};
 const bar=(T,x,k,c)=>{const h=330*k;P(rr(x-44,700-0,88,0.1,2),c,INK,1)};
 const CAN={palp:.72,pal2:.12,olheira:1,boca:'triste',sob:.8,inc:-.12,mE:[-10,50],mD:[30,-10]},BOA={palp:.22,boca:'reta',sob:0};
 plano(INI.C4,se,(t,k,T)=>{dup(T,{na:null,boca:'triste',olho:[0,-.8]},{boca:'sorriso',olho:[0,-.8]});return[S2,cm(0,3.0,mix(11.6,11.2,k)),O1,()=>{const q=seg(t,.55,.7);rotulo('À NOITE',540,205,null,null,seg(t,0,.14),'#A8B8FF',124);for(const[x,n,c]of[[285,'3','#D8313A'],[795,'9','#2F9A55']]){g.save();g.translate(x,430);g.scale(.9,.9);P(el(0,0,88,88),CRE,INK,12);texto(n,0,6,120,c);g.restore()}rotulo('NOTA RUIM',285,585,null,null,q,'#FF9A8A',70);rotulo('NOTA BOA',795,585,null,null,seg(t,.8,.95),'#8FE8A0',70)}]});
 plano(se,q2,(t,k,T)=>{const u=vai(seg(T,se+.1,se+.6));dup(T,{palp:mix(.2,.8,u),olheira:u,boca:'triste',sob:.8*u,inc:-.2*u,mE:[-10,50],mD:[30,20],pal2:.1*u},{...BOA});return[S2,cm(-.45,2.95,mix(10.2,9.4,k)),O1,()=>{rot('MAIS CANSADO',205,T,W('C4','mais')-.12,'#FF9A8A',110);const p=naTela([-1.02,3.9,.4]);for(let i=0;i<3;i++){const v=(T*.7+i/3)%1;g.globalAlpha=1-v;texto('z',p[0]+120+60*v,p[1]+30-170*v,90+40*v,INK);g.globalAlpha=1}}]});
 plano(q2,nu,(t,k,T)=>{dup(T,{...CAN},{palp:.12,boca:'sorriso',sobY:.3,mE:[-30,30],mD:[30,30]});return[S2,cm(0,3.0,mix(11.6,11.2,k)),O1,()=>{rotulo('CANSAÇO À NOITE',540,205,null,null,seg(t,0,.14),'#FFE27A',92);cab(T);const u=seg(t,.1,.3);if(u>0){seta([[150,590],[150,470]],'#FF8A7A',26,u);texto('MAIS',320,530,96,CRE)}const v=seg(T,W('C4','boa')-.25,W('C4','boa')-.05);if(v>0){seta([[620,470],[620,590]],'#8FE8A0',26,v);texto('MENOS',835,530,86,CRE)}}]});
 plano(nu,de,(t,k,T)=>{const f=Math.floor(T*4);dup(T,{palp:.2,olheira:1,boca:'reta',olho:[.6*Math.sin(T*5),-.8],mE:[-20,40],mD:[40,f%2?0:40]},{palp:.1,boca:'reta',olho:[.6*Math.sin(T*5),-.8],mE:[-20,40],mD:[40,f%2?40:0]});return[S2,cm(0,2.95,mix(11.2,10.8,k)),O1,()=>{rotulo('TESTE DE ATENÇÃO',540,205,null,null,seg(t,0,.14),'#A8DCFA',90);for(const x of[285,795]){P(rr(x-170,370,340,240,20),'#1D2458',INK,13);const F=[()=>P(el(0,0,56,56),'#FFD84A',INK,9),()=>P(rr(-52,-52,104,104,10),'#5FC07A',INK,9),()=>P(()=>{g.moveTo(0,-62);g.lineTo(62,48);g.lineTo(-62,48);g.closePath()},'#FF8A7A',INK,9)];g.save();g.translate(x,490);F[f%3]();g.restore()}}]});
 plano(de,INI.C5,(t,k,T)=>{dup(T,{palp:.35,olheira:1,boca:'o',olho:[.8,0],sobY:.6},{palp:.05,boca:'o',olho:[-.8,0],sobY:.6});return[S2,cm(0,2.95,mix(10.9,11.2,k)),O1,()=>{rot('EMPATE',205,T,W('C4','empate')-.12,'#FFE27A',140);cab(T);for(const x of[285,795]){const h=130*vai(seg(t,.05,.35));P(rr(x-60,425,120,190,14),CRE,INK,12);P2(rr(x-46,601-h,92,h,8),'#4F9AE8')}texto('=',540,525,170,CRE)}]})}
// ================= C5: pergunte antes
{const te=W('C5','tela'),pe=W('C5','pergunte')-.1,co=W('C5','como')-.12;
 plano(INI.C5,pe,(t,k,T)=>{qr(CRI,CAMA,h1,r1);const u=vai(seg(T,te-.1,te+.2));pc(h1,-.85,0,.9,1.65,{palp:.2,boca:'reta',olho:[.8,.1],mE:[-40,90],mD:[mix(60,120,seg(t,.2,.6)),mix(60,-30,seg(t,.2,.6))]});pc(r1,1.3,1.72,.6,.95,{costas:u>.5,ocu:u>.5?null:'#F6B91C',boca:'o',mE:[-34,40],mD:[34,40],olho:[-.8,0]});r1.scale.x=.95*Math.max(.08,Math.abs(1-2*u));return[S1,cm(.1,3.1,mix(10.8,10.2,k)),O1,()=>rot('VIRE A TELA',205,T,te-.05,'#D0B4FF',116)]});
 plano(pe,co,(t,k,T)=>{qr(CAMA,h1);pc(h1,0,0,.8,2.1,{palp:.95*Math.sin(Math.PI*lim(k)),boca:'reta',mE:[-40,60],mD:[30,20],olho:[0,-.6]});return[S1,cm(0,3.55,mix(9.4,8.8,k)),O1,()=>raios(T)]});
 plano(co,INI.C6,(t,k,T)=>{qr(CAMA,h1);pc(h1,-.05,0,.8,1.95,{palp:.1,boca:T>W('C5','acordei')+.2?'sorriso':'torta',sobY:.6,olho:[.4,-.9],mE:[-40,80],mD:[34,-40],maoD:'aponta'});return[S1,cm(0,3.4,mix(9.8,9.2,k)),O1,()=>{raios(T);rot('COMO EU ACORDEI?',205,T,co+.05,CRE,92)}]})}
// ================= C6: ele da a nota
{const no=W('C6','nota')-.25,re=W('C6','relógio')-.2,rc=W('C6','recuperação');
 plano(INI.C6,no,(t,k,T)=>{qr(LOU,h1,r1);JAN.visible=false;pc(h1,-.95,0,.6,1.55,{palp:.05,boca:'sorriso',na:'giz',olho:[.7,-.6],mE:[-60,40],mD:[80,-120],capelo:1});pc(r1,1.25,0,.9,.95,{capelo:0,boca:'treme',olho:[-.8,-.8],mE:[-20,90],mD:[20,90]});return[S1,cm(0,3.2,mix(12.2,11.6,k)),O1,()=>rot('HOJE',205,T,INI.C6+.12,'#FFE27A',130)]});
 plano(no,re,(t,k,T)=>{qr(LOU,h1);JAN.visible=false;const w=T<no+.7?Math.sin(T*22):0;pc(h1,-1.0,0,.6,1.55,{palp:.05,boca:'sorriso',na:'giz',olho:[.8,-.8],mE:[-60,40],mD:[92,-126+14*w],capelo:1});return[S1,cm(0,3.35,mix(11.4,10.9,k)),O1,()=>{const p=naTela([.85,4.75,-2.2]);texto('MEU SONO:',p[0]-60,p[1]-70,64,CRE);const z=seg(T,no+.2,no+.6);if(z>0){g.save();g.beginPath();g.rect(p[0]-260,p[1]-20,520*z,240);g.clip();texto('ÓTIMO!',p[0]-40,p[1]+70,130,'#FFE27A');g.restore()}rot('NOTA DELE',205,T,no+.1,'#A8E8A0',116)}]});
 plano(re,INI.C7,(t,k,T)=>{qr(LOU,h1,r1);JAN.visible=false;pc(r1,.98,0,1.2,1.25,{capelo:0,boca:T>rc?'triste':'treme',lagrima:T>rc?.3+.5*((T*.6)%1):0,sob:1,olho:[0,.5],ne:'nota3',mE:[-34,-50],mD:[30,110]});pc(h1,-1.42,0,-.8,1.5,{palp:.1,boca:'sorriso',olho:[.7,.2],mE:[-60,40],mD:[50,30],capelo:1});return[S1,cm(0,2.95,mix(10.8,10.2,k)),O1,()=>rot('RECUPERAÇÃO',205,T,rc-.05,'#FF9A8A',112)]})}
// ================= C7
{const cu=W('C7','curta'),si=W('C7','siga'),fx=TOT-.3;
 plano(INI.C7,fx,(t,k,T)=>{qr(LOU,h1,r1,PT1);JAN.visible=false;const d=vai(seg(T,cu-.35,cu-.02));pc(h1,-.95,0,.4,1.55,{palp:.1,boca:'sorriso',olho:[.7,.1],mE:[-60,40],mD:[mix(50,118,d),mix(30,-40,d)],capelo:1});pc(r1,.95,0,.9,1.2,{capelo:0,boca:T>cu?'sorriso':'triste',palp:T>cu?.9:.3,olho:[-.6,-.6],mE:T>cu?[-60,-60]:[-30,90],mD:T>cu?[60,-60]:[30,90]});return[S1,cm(0,3.05,mix(11.4,10.9,k)),O1,()=>{const p=naTela([1.0,1.75,1.0]),q=salto(seg(T,cu-.05,cu+.2)),b=1+.14*Math.max(0,Math.sin((T-cu)*9));coracao(p[0]+10,p[1]-330,q*b*1.9);curte(T,cu,si)}]});
 plano(fx,TOT+1,()=>_q0(0,0))}
const quadro=T=>rodaPlanos(T);
