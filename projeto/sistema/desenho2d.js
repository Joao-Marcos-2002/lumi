// Lume Explica: pecas de desenho 2D em canvas. Coordenadas de 1080x1920. Usado por videos com cenas/cena.js (ver render2d.mjs)
const cv=document.getElementById('c'),G=cv.getContext('2d',{willReadFrequently:true});let g=G;
const lim=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,seg=(t,a,b)=>lim((t-a)/(b-a)),sai=x=>1-(1-x)**3,entra=x=>x**3,vai=x=>x*x*(3-2*x),salto=x=>x<=0?0:x>=1?1:1+2.2*(x-1)**3+1.2*(x-1)**2;
const ruido=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const K={pele:'#C98250',peleS:'#A9663A',cab:'#3B1A20',cabL:'#5A2A30',moc:'#18A58A',mocS:'#0E7F6B',alca:'#E8402F',oc:'#F6B91C',blush:'#EE6A4E',tr:'#1D1420',calca:'#2B2F63',creme:'#F7EBD6'};
const TAU=Math.PI*2;
function P(f,fill,st=K.tr,w=9){g.beginPath();f();if(fill){g.fillStyle=fill;g.fill()}if(st&&w){g.strokeStyle=st;g.lineWidth=w;g.lineJoin=g.lineCap='round';g.stroke()}}
const el=(x,y,a,b,r=0)=>()=>g.ellipse(x,y,a,b,r,0,TAU),rr=(x,y,w,h,r)=>()=>g.roundRect(x,y,w,h,r);
function braco(x0,y0,x1,y1,x2,y2){for(const[c,w]of[[K.tr,98],[K.moc,80]]){g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo(x1,y1,x2,y2);g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.stroke()}P(el(x2,y2,50,46),K.pele)}
// mascote: origem no queixo. e: susto | grito | alivio | tensa
function lume(x,y,s,e,t=0,maos='barriga',o={}){g.save();g.translate(x,y);g.scale(s,s);
 P(rr(-128,560,116,300,40),K.calca);P(rr(12,560,116,300,40),K.calca);
 P(()=>{g.moveTo(-150,40);g.bezierCurveTo(-235,140,-215,480,-205,590);g.quadraticCurveTo(0,650,205,590);g.bezierCurveTo(215,480,235,140,150,40);g.quadraticCurveTo(0,95,-150,40)},K.moc);
 P(()=>{g.moveTo(-205,560);g.quadraticCurveTo(0,625,205,560);g.lineTo(203,610);g.quadraticCurveTo(0,680,-203,610);g.closePath()},K.mocS);
 for(const l of[-1,1]){P(()=>{g.moveTo(l*112,52);g.bezierCurveTo(l*150,150,l*140,270,l*150,330);g.lineTo(l*192,322);g.bezierCurveTo(l*190,220,l*185,130,l*152,48);g.closePath()},K.alca,K.tr,7);g.beginPath();g.moveTo(l*42,86);g.quadraticCurveTo(l*52,150,l*(44+6*Math.sin(t*9)),215);g.strokeStyle=K.creme;g.lineWidth=13;g.stroke()}
 // cabelo atras
 P(el(0,-520,112,104),K.cab);P(el(-34,-556,30,18,-.6),K.cabL,null,0);
 P(()=>{for(let i=0;i<13;i++){const a=Math.PI*(1+(i/12)),r=30;const X=Math.cos(a)*262,Y=-265+Math.sin(a)*190;i?g.lineTo(X,Y):g.moveTo(X,Y);g.arc(X,Y,62,a-1.4,a+1.4)}g.lineTo(262,-180);g.lineTo(-262,-180);g.closePath()},K.cab);
 for(const l of[-1,1])P(el(l*252,-190,36,50),K.pele);
 P(()=>{g.moveTo(-246,-260);g.bezierCurveTo(-262,-60,-150,48,0,52);g.bezierCurveTo(150,48,262,-60,246,-260);g.bezierCurveTo(200,-400,-200,-400,-246,-260)},K.pele);
 // franja cacheada
 P(()=>{g.moveTo(-262,-240);for(const[X,Y,q]of[[-190,-318,58],[-105,-332,56],[-15,-338,58],[80,-332,56],[170,-316,58],[262,-240,60]])g.quadraticCurveTo(X-62,Y+88,X,Y);g.bezierCurveTo(250,-470,-250,-470,-262,-240)},K.cab);
 for(const[X,Y]of[[-120,-410],[10,-428],[130,-404]]){g.beginPath();g.arc(X,Y,34,3.5,5.6);g.strokeStyle=K.cabL;g.lineWidth=13;g.stroke()}
 for(const l of[-1,1])P(el(l*172,-74,44,30),K.blush,null,0);
 const big=e=='susto'||e=='grito',R=big?98:86,Rp=e=="susto"?22:e=="neutra"?34:e=='tensa'?40:46;
 for(const l of[-1,1]){const X=l*108,Y=-170;P(el(X,Y,R-6,R-2),'#fff',null,0);
  if(e=='alivio'){g.beginPath();g.arc(X,Y+22,50,3.5,5.92);g.strokeStyle=K.tr;g.lineWidth=15;g.stroke()}
  else{const dx=(e=='tensa'?l*-4+22:0)+(o.dx||0);P(el(X+dx,Y+4+(o.dy||0),Rp,Rp*1.25),K.tr,null,0);P(el(X+dx-Rp*.3,Y-Rp*.4+(o.dy||0),Rp*.32,Rp*.36),'#fff',null,0)}
  g.beginPath();g.ellipse(X,Y,R,R+3,0,0,TAU);g.strokeStyle=K.tr;g.lineWidth=31;g.stroke();g.strokeStyle=K.oc;g.lineWidth=18;g.stroke();
  const by=big?-318:-292,inc=e=="neutra"?0:e=="tensa"?-20:e=='alivio'?6:22;g.beginPath();g.moveTo(X-l*44,by-inc);g.quadraticCurveTo(X,by-26,X+l*46,by+inc*.4);g.strokeStyle=K.cab;g.lineWidth=20;g.stroke()}
 g.beginPath();g.moveTo(-14,-176);g.quadraticCurveTo(0,-190,14,-176);g.strokeStyle=K.tr;g.lineWidth=29;g.stroke();g.strokeStyle=K.oc;g.lineWidth=16;g.stroke();
 P(el(0,-92,24,18),K.peleS,null,0);
 if(e=='susto'){P(el(0,-8,34,40),'#7A1C2A');P(el(0,14,20,14),'#E8707A',null,0)}
 if(e=='grito'){P(()=>{g.moveTo(-88,-40);g.quadraticCurveTo(0,-70,88,-40);g.quadraticCurveTo(70,50,0,46);g.quadraticCurveTo(-70,50,-88,-40)},'#7A1C2A');P(rr(-56,-48,112,20,8),'#fff',null,0);P(el(0,28,36,16),'#E8707A',null,0)}
 if(e=='alivio')P(()=>{g.moveTo(-66,-40);g.quadraticCurveTo(0,-28,66,-40);g.quadraticCurveTo(48,28,0,28);g.quadraticCurveTo(-48,28,-66,-40)},'#7A1C2A');
 if(e=='tensa'){g.beginPath();g.moveTo(-60,-18);for(let i=1;i<=6;i++)g.lineTo(-60+i*20,-18+(i%2?-12:12));g.strokeStyle=K.tr;g.lineWidth=12;g.stroke()}
 if(e=="neutra"){g.beginPath();g.moveTo(-42,-14);g.lineTo(42,-14);g.strokeStyle=K.tr;g.lineWidth=13;g.stroke()}
 if(e!="alivio"&&e!="neutra"){for(const[X,Y]of[[-250,-330],[262,-120]])P(()=>{g.moveTo(X,Y-44);g.quadraticCurveTo(X+30,Y+6,X,Y+16);g.quadraticCurveTo(X-30,Y+6,X,Y-44)},'#8FE0FF',K.tr,6)}
 if(maos=='barriga'){braco(-186,120,-320,360,-86,400);braco(186,120,320,360,86,400)}
 if(maos=='soltos'||maos=='esq'){braco(-186,120,-268,270,-236,430);if(maos=='soltos')braco(186,120,268,270,236,430)}
 if(maos=='biscoito'){braco(-186,120,-330,330,-110,420);braco(186,120,400,190,250,-10);bisc(268,-66,1,o.mordida)}
 g.restore()}
function txt(s,x,y,sz,f='#fff',b=K.tr,rot=0,lw=.2){g.save();g.translate(x,y);g.rotate(rot);g.font=`900 ${sz}px Montserrat,"Arial Black",sans-serif`;g.textAlign='center';g.lineJoin='round';g.strokeStyle=b;g.lineWidth=sz*lw;g.strokeText(s,0,0);g.fillStyle=f;g.fillText(s,0,0);g.restore()}
function carteira(x,y,s){g.save();g.translate(x,y);g.scale(s,s);P(rr(-230,0,460,46,12),'#E9A45B');P(rr(-200,46,26,300,6),'#7C8398');P(rr(174,46,26,300,6),'#7C8398');P(()=>{g.moveTo(-90,-4);g.lineTo(70,-4);g.lineTo(90,-34);g.lineTo(-60,-34);g.closePath()},'#fff',K.tr,7);g.restore()}
function baleia(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s,s);P(()=>{g.moveTo(250,60);g.quadraticCurveTo(400,20,420,-150);g.quadraticCurveTo(470,-90,540,-150);g.quadraticCurveTo(520,90,300,210)},'#3D6FD9');P(()=>{g.moveTo(-330,40);g.bezierCurveTo(-340,-230,-40,-290,130,-190);g.bezierCurveTo(300,-90,340,90,280,230);g.bezierCurveTo(100,330,-300,320,-330,40)},'#4F86F7');P(()=>{g.moveTo(-326,80);g.quadraticCurveTo(-100,170,130,130);g.quadraticCurveTo(160,280,20,294);g.bezierCurveTo(-180,310,-316,250,-326,80)},'#DCE8FF');for(let i=0;i<4;i++){g.beginPath();g.moveTo(-250+i*85,150+i*6);g.quadraticCurveTo(-225+i*85,220,-200+i*85,268);g.strokeStyle='#A9BFEA';g.lineWidth=9;g.stroke()}P(el(-120,10,30,34),'#fff',K.tr,8);P(el(-124,14,14,17),K.tr,null,0);P(()=>{g.moveTo(-20,190);g.quadraticCurveTo(-60,330,-140,330);g.quadraticCurveTo(-130,240,-90,180)},'#3D6FD9');if(o.lapis){g.save();g.translate(-150,318);g.rotate(-.7);P(rr(-14,-120,28,150,4),'#FFD02E',K.tr,7);g.restore()}g.restore()}
function cadeira(x,y,s,r){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);P(()=>{g.moveTo(-90,-190);g.quadraticCurveTo(0,-220,90,-190);g.lineTo(80,0);g.lineTo(-80,0);g.closePath()},'#fff');for(const k of[-40,0,40]){g.beginPath();g.moveTo(k,-160);g.lineTo(k,-40);g.strokeStyle='#BFC7DA';g.lineWidth=16;g.stroke()}P(rr(-105,-10,210,40,14),'#fff');for(const k of[-1,1]){P(()=>{g.moveTo(k*92,30);g.lineTo(k*112,170);g.lineTo(k*84,170);g.lineTo(k*66,30);g.closePath()},'#fff');P(rr(k*110-16,-90,32,90,12),'#fff')}g.restore()}
function chapado(c){g.fillStyle=c;g.fillRect(-1200,-1200,3500,4400)}
function cam(z,cx=540,cy=900,r=0,dx=0,dy=0){g.translate(cx+dx,cy+dy);g.rotate(r);g.scale(z,z);g.translate(-cx,-cy)}
function letra(s,x,y,sz,cor=K.tr,al='center'){g.fillStyle=cor;g.textAlign=al;g.font=`800 ${sz}px Montserrat`;g.fillText(s,x,y);g.textAlign='center'}
function tarja(a,b,k=1,y=1165){g.save();g.translate(-1100*(1-sai(lim(k))),0);P(rr(60,y,900,158,10),'#FFD02E');letra(a,94,y+72,58,K.tr,'left');letra(b,94,y+128,38,K.tr,'left');g.restore()}
function bisc(x,y,s=1,m=0){g.save();g.translate(x,y);g.scale(s,s);P(()=>{if(m){g.arc(0,0,82,-.25,TAU-1.35);g.arc(38,-72,34,2.6,.5,true)}else g.arc(0,0,82,0,TAU);g.closePath()},'#D99A4E');for(const[X,Y]of[[-28,-26],[-34,28],[8,40],[42,18],[2,-2]])P(el(X,Y,13,11),'#5B2B17',null,0);g.restore()}
function membro(x0,y0,cx,cy,x1,y1,cor,pele,w=60){for(const[c,l]of[[K.tr,w+18],[cor,w]]){g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo(cx,cy,x1,y1);g.strokeStyle=c;g.lineWidth=l;g.lineCap='round';g.stroke()}P(el(x1,y1,w*.62,w*.58),pele)}
// pessoa seria: origem no pescoco. o: dx,dy olhar | grito | pisca | r | h | cab 'longo','cacho','coque' | jaleco | gravata | escuro (oculos)
function serio(x,y,s,pele,cor,roupa,o={}){g.save();g.translate(x,y);g.scale(s*(o.sx||1),s*(o.sy||1));g.rotate(o.r||0);
 if(o.cab=='longo')P(()=>{g.moveTo(-178,-150);g.bezierCurveTo(-230,60,-200,130,-150,150);g.lineTo(150,150);g.bezierCurveTo(200,130,230,60,178,-150);g.closePath()},cor);if(o.cab=='coque')P(el(0,-322,70,66),cor);
 P(rr(-150,40,300,o.h||420,90),roupa);
 if(o.jaleco){P(()=>{g.moveTo(-34,44);g.lineTo(0,170);g.lineTo(34,44);g.closePath()},'#2B2F63',K.tr,7);g.beginPath();g.moveTo(0,170);g.lineTo(0,(o.h||420)-10);g.strokeStyle=K.tr;g.lineWidth=7;g.stroke()}
 if(o.gravata){P(()=>{g.moveTo(-46,44);g.lineTo(0,140);g.lineTo(46,44);g.closePath()},'#fff',K.tr,7);P(()=>{g.moveTo(-14,72);g.lineTo(14,72);g.lineTo(26,220);g.lineTo(0,252);g.lineTo(-26,220);g.closePath()},o.gravata,K.tr,7)}
 P(el(0,-120,165,170),pele);
 if(o.cab=='cacho')P(()=>{for(let i=0;i<9;i++){const a=Math.PI*(1.02+i*.12);g.arc(Math.cos(a)*150,-140+Math.sin(a)*140,58,a-1.5,a+1.5)}g.quadraticCurveTo(60,-215,0,-200);g.quadraticCurveTo(-80,-205,-172,-120);g.closePath()},cor);
 else P(()=>{g.moveTo(-172,-120);g.bezierCurveTo(-190,-340,190,-340,172,-120);g.quadraticCurveTo(80,-210,-20,-190);g.quadraticCurveTo(-120,-190,-172,-120)},cor);
 for(const k of[-1,1]){if(o.pisca){g.beginPath();g.moveTo(k*60-32,-100);g.lineTo(k*60+32,-100);g.strokeStyle=K.tr;g.lineWidth=11;g.stroke()}else if(!o.escuro){P(el(k*60,-104,38,42),'#fff',K.tr,8);P(el(k*60+(o.dx||0),-100+(o.dy||0),17,20),K.tr,null,0)}}
 if(o.escuro){P(rr(-118,-142,104,74,26),K.tr);P(rr(14,-142,104,74,26),K.tr);g.beginPath();g.moveTo(-16,-118);g.lineTo(16,-118);g.strokeStyle=K.tr;g.lineWidth=12;g.stroke();for(const k of[-92,40]){g.beginPath();g.moveTo(k,-124);g.lineTo(k+22,-124);g.strokeStyle='#fff';g.lineWidth=8;g.stroke()}}
 if(o.grito)P(el(0,4,46*o.grito,56*o.grito),K.tr,K.tr,6);else{g.beginPath();g.moveTo(-30,-8);g.lineTo(30,-8);g.strokeStyle=K.tr;g.lineWidth=11;g.stroke()}g.restore()}
function relogio(x,y,s,h,m,sg){g.save();g.translate(x,y);g.scale(s,s);P(el(0,0,250,250),'#E8402F',K.tr,12);P(el(0,0,212,212),'#fff',K.tr,8);for(let i=0;i<12;i++){const a=i*TAU/12;g.beginPath();g.moveTo(Math.sin(a)*(i%3?186:170),-Math.cos(a)*(i%3?186:170));g.lineTo(Math.sin(a)*200,-Math.cos(a)*200);g.strokeStyle=K.tr;g.lineWidth=i%3?8:14;g.stroke()}for(const[a,l,w,c]of[[(h%12+m/60)*TAU/12,112,22,K.tr],[m*TAU/60,164,15,K.tr],[sg*TAU/60,178,6,'#E8402F']]){g.beginPath();g.moveTo(-Math.sin(a)*26,Math.cos(a)*26);g.lineTo(Math.sin(a)*l,-Math.cos(a)*l);g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.stroke()}P(el(0,0,15,15),K.tr);g.restore()}
function microfone(x,y,s,r=0,cor='#4A5568'){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);P(rr(-20,30,40,300,14),'#1A2230');P(el(0,0,48,58),cor);g.beginPath();g.moveTo(-44,16);g.lineTo(44,16);g.strokeStyle=K.tr;g.lineWidth=8;g.stroke();g.restore()}
