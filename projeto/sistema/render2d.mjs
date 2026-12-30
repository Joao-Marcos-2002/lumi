// Desenha videos 2D (cenas/cena.js) em canvas, no Chrome sem janela, e grava os quadros PNG que a montagem usa.
// node render2d.mjs PASTA_DO_VIDEO previa|final|folha k/n [segundos,...]     folha: um PNG por instante em renders/previas/f2d; capa: desenha capa()
import {spawn} from 'node:child_process'; import fs from 'node:fs'; import path from 'node:path';
const [,,P,modo,kn='0/1',inst]=process.argv,[k,n]=kn.split('/').map(Number),SIS=import.meta.dirname,RAIZ=path.resolve(SIS,'../..');
const CH=[process.env.LUME_CHROME,'C:/Program Files/Google/Chrome/Application/chrome.exe',(process.env.LOCALAPPDATA||'')+'/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','C:/Program Files/Microsoft/Edge/Application/msedge.exe'].find(f=>f&&fs.existsSync(f));
const le=f=>fs.readFileSync(f,'utf8'),tempos=JSON.parse(le(P+'/audio/voz/tempos.json')),ep=JSON.parse(le(P+'/roteiro/episodio.json')),ids=ep.cenas.map(c=>c.id);
const fonte=fs.readFileSync(RAIZ+'/assets_compartilhados/fontes_tipograficas/Montserrat-ExtraBold.ttf').toString('base64'),L=+process.env.LARG||(modo=='final'||modo=='capa'?1080:modo=='folha'?360:540),passo=modo=='final'?1:2;
// "palco" na 1a linha da cena liga o cenario 3D (palco.js, boneco.js e three.js local); sem isso, tudo segue em 2D plano
const CENA=le(P+'/cenas/cena.js'),PALCO=/palco/.test(CENA.split('\n')[0]),J=f=>JSON.stringify(fs.readFileSync(RAIZ+'/assets_compartilhados/js/'+f).toString('base64')),str=x=>JSON.stringify(x).replaceAll('</','<\\/');
const tres=!PALCO?'':`<script>window.T3P=(async()=>{const d=x=>new TextDecoder().decode(Uint8Array.from(atob(x),c=>c.charCodeAt(0))),b=t=>URL.createObjectURL(new Blob([t],{type:'text/javascript'})),c=b(d(${J('three.core.js')}));window.T3=await import(b(d(${J('three.module.js')}).replaceAll('./three.core.js',c)))})()</script>`;
const codigo=PALCO?`<script>window.CODIGO=${str([le(SIS+'/palco.js'),le(SIS+'/boneco.js'),le(SIS+'/elenco.js'),le(SIS+'/elenco2.js'),le(SIS+'/lugares3d.js'),`montaPalco(${L});`,CENA].join('\n'))}</script>`:`<script>${CENA}</script>`;
const html=`<!DOCTYPE html><meta charset="utf-8"><style>@font-face{font-family:Montserrat;font-weight:100 900;src:url(data:font/ttf;base64,${fonte})}</style><canvas id="c" width="${L}" height="${L/9*16}"></canvas><script>window.falhas=[];onerror=(m,f,l)=>{falhas.push(m+' linha '+l)};const TEMPOS=${JSON.stringify(tempos)},IDS=${JSON.stringify(ids)};</script>${tres}<script>${le(SIS+'/desenho2d.js')}</script><script>
const INI={};let TOT=0;for(const c of IDS){INI[c]=TOT;TOT+=TEMPOS[c].dur}
const limpa=p=>p.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g,'');
function em(c,p,n=1,fim=0){const a=TEMPOS[c].palavras.filter(q=>limpa(q.p)==limpa(p)),e=TEMPOS[c].palavras.filter(q=>q.p.toLowerCase().replace(/[^\\p{L}0-9]/gu,'')==p.toLowerCase());const w=(e.length>=n?e:a)[n-1];if(!w)throw Error(c+': sem a palavra '+p);return INI[c]+(fim?w.fim:w.ini)}
</script>${codigo}<script>
function pinta(t){G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;const e=${L}/1080;G.scale(e,e);G.save();${modo=='capa'?'capa()':'quadro(t)'};G.restore();return cv.toDataURL('image/png').slice(22)}
window.pronto=document.fonts.load('800 40px Montserrat').then(()=>document.fonts.ready).then(async()=>{if(window.CODIGO){await T3P;const s=document.createElement('script');s.textContent=CODIGO;document.head.append(s)}if(falhas.length)throw Error("falha ao abrir a cena: "+falhas.join(" | "));return typeof quadro})
</script>`;
const tmp=`${RAIZ}/temporarios/chr2d_${process.pid}`; fs.mkdirSync(tmp,{recursive:true}); const pag=tmp+'/p.html'; fs.writeFileSync(pag,html);
// Cada tentativa usa um perfil novo: um DevToolsActivePort velho faria ler a porta errada.
let perfil,br; const abreChrome=n=>{perfil=`${tmp}/perfil_${Date.now()}_${n}`; br=spawn(CH,['--headless=new','--remote-debugging-port=0','--user-data-dir='+perfil,'--no-first-run','--no-default-browser-check','--disable-extensions','--ignore-gpu-blocklist','file:///'+pag.replaceAll('\\','/')],{stdio:'ignore'})}; let saida=0;
try{
 const dorme=ms=>new Promise(r=>setTimeout(r,ms)); let porta,alvo; for(let n=0;n<3&&!alvo;n++){br?.kill();porta=0;abreChrome(n); for(let i=0;i<200&&!porta;i++){await dorme(100);try{porta=le(perfil+'/DevToolsActivePort').split('\n')[0]}catch{}}
 for(let i=0;i<80&&!alvo&&porta;i++){try{alvo=(await(await fetch(`http://127.0.0.1:${porta}/json`)).json()).find(a=>a.type=='page'&&a.url.includes('p.html'))}catch{} if(!alvo)await dorme(100)}}
 if(!alvo)throw Error('Chrome nao abriu em 3 tentativas');
 const ws=new WebSocket(alvo.webSocketDebuggerUrl); await new Promise((r,x)=>{ws.onopen=r;ws.onerror=x}); let id=0; const esp={}; ws.onmessage=m=>{const d=JSON.parse(m.data);esp[d.id]?.(d);delete esp[d.id]};
 const js=async e=>{const d=await new Promise(r=>{esp[++id]=r;ws.send(JSON.stringify({id,method:'Runtime.evaluate',params:{expression:e,awaitPromise:true,returnByValue:true}}))});const x=d.result?.exceptionDetails;if(x)throw Error((x.exception?.description||x.text).slice(0,900));return d.result.result.value};
 for(let i=0;i<200&&!await js('document.readyState=="complete"&&!!window.pronto');i++)await dorme(50);
 if(await js('window.pronto')!='function')throw Error('cena.js nao definiu quadro(t): '+await js('falhas.join(" | ")'));
 const lista=[]; let o=0; if(modo=='capa')lista.push([0,`${P}/final/${path.basename(P)}_capa.png`]); else if(modo=='folha'){const d=P+'/renders/previas/f2d';fs.mkdirSync(d,{recursive:true});inst.split(',').forEach((t,i)=>lista.push([+t,`${d}/${String(i).padStart(3,'0')}.png`]))}
 else for(const c of ids){const d=`${P}/renders/${modo=='final'?'quadros':'previa'}/${c}`;fs.mkdirSync(d,{recursive:true});const N=Math.round(tempos[c].dur*30);for(let f=0;f<N;f+=passo)lista.push([o+f/30,`${d}/${String(f).padStart(4,'0')}.png`]);o+=tempos[c].dur}
 const t0=Date.now(); let q=0; for(let i=k;i<lista.length;i+=n){fs.writeFileSync(lista[i][1],Buffer.from(await js(`pinta(${lista[i][0]})`),'base64'));q++}
 console.log(`QUADROS ${q} em ${((Date.now()-t0)/1000).toFixed(0)}s`); ws.close();
}catch(e){console.log('Error',e.message);saida=1}
br?.kill(); await new Promise(r=>setTimeout(r,400)); try{fs.rmSync(tmp,{recursive:true,force:true,maxRetries:8,retryDelay:250})}catch{} process.exit(saida);
