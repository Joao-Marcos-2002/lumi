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
