import fs from 'node:fs';import path from 'node:path';import {spawn} from 'node:child_process';import {pathToFileURL,fileURLToPath} from 'node:url';
const P=path.dirname(fileURLToPath(import.meta.url));
const raiz=path.join(P,'../..').replaceAll('\\','/');const read=f=>fs.readFileSync(path.join(P,f),'utf8');
const words=JSON.parse(read('alinhamento.json')).flatMap(s=>s.palavras);
let caps=[],q=[];
for(let w of words){q.push(w);if(q.length>=5||/[.!?]$/.test(w.p)||/,$/.test(w.p)&&q.length>=2){caps.push({a:q[0].ini-.04,b:q.at(-1).fim+.18,w:q});q=[]}}
if(q.length)caps.push({a:q[0].ini,b:q.at(-1).fim+.2,w:q});
const font=fs.readFileSync(path.join(raiz,'assets_compartilhados/fontes_tipograficas/Montserrat-ExtraBold.ttf')).toString('base64');
const size=+(process.env.LUME_LARG||1080),fps=30,VEL=1.08;
const sis=raiz+'/projeto/sistema';
const ext=f=>fs.readFileSync(f,'utf8'),b64=f=>fs.readFileSync(f).toString('base64');
const palco=ext(sis+'/palco.js').replaceAll('i<56','i<16').replaceAll('f/56.','f/16.').replaceAll('for(int i=0;i<12;i++)','for(int i=0;i<6;i++)').replaceAll('b/12.','b/6.');
const motor=[ext(sis+'/desenho2d.js'),palco,ext(sis+'/boneco.js'),ext(sis+'/elenco.js'),ext(sis+'/elenco2.js'),ext(sis+'/lugares3d.js'),ext(raiz+'/projeto/ferramentas/pecas_comuns.js'),ext(raiz+'/projeto/ferramentas/cinema_comum.js'),`montaPalco(${size});`,read('cena.js'),`
window.paint=t=>{G.setTransform(${size}/1080,0,0,${size}/1080,0,0);G.globalAlpha=1;quadroL(t);
const q=CAPS.find(v=>t>=v.a&&t<v.b);if(q){G.save();G.font='800 48px Montserrat';G.textAlign='center';G.textBaseline='middle';G.lineJoin='round';const s=q.w.map(v=>v.p).join(' '),w=G.measureText(s).width;if(w>930)G.font='800 '+Math.floor(48*930/w)+'px Montserrat';G.strokeStyle='#211426';G.lineWidth=12;G.strokeText(s,540,1435);G.fillStyle='#FFFFFF';G.fillText(s,540,1435);G.restore()}}
`].join('\n');
const safe=x=>JSON.stringify(x).replaceAll('<','\\u003c');
const html=`<!doctype html><meta charset="utf-8"><style>@font-face{font-family:Montserrat;font-weight:800;src:url(data:font/ttf;base64,${font})}body{margin:0}</style><canvas id="c" width="${size}" height="${size*16/9}"></canvas>
<script>const CAPS=${safe(caps)};window.erros=[];onerror=(m,f,l)=>erros.push(m+' '+l);
window.ready=(async()=>{await document.fonts.load('800 40px Montserrat');
const d=x=>new TextDecoder().decode(Uint8Array.from(atob(x),c=>c.charCodeAt(0))),b=t=>URL.createObjectURL(new Blob([t],{type:'text/javascript'}));
let core=b(d(${safe(b64(raiz+'/assets_compartilhados/js/three.core.js'))}));window.T3=await import(b(d(${safe(b64(raiz+'/assets_compartilhados/js/three.module.js'))}).replaceAll('./three.core.js',core)));
let el=document.createElement('script');el.textContent=${safe(motor)};document.head.append(el);
if(!window.paint||erros.length)throw Error(erros.join(' | ')||'Cena não iniciou');return true})().catch(e=>{erros.push(String(e));throw e});</script>`;
const hp=path.join(P,'pagina_'+process.pid+'.html');fs.writeFileSync(hp,html);
const profile=path.join(P,'perfil_render_'+process.pid);
const chrome=[process.env.LUME_CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'].find(fs.existsSync);
const br=spawn(chrome,['--headless=new','--remote-debugging-port=0','--user-data-dir='+profile,'--no-first-run','--no-default-browser-check','--disable-extensions','--disable-background-networking','--ignore-gpu-blocklist',pathToFileURL(hp).href],{stdio:'ignore'});
const sleep=n=>new Promise(r=>setTimeout(r,n));let ws,enc;
try{
 let port;for(let i=0;i<300&&!port;i++){await sleep(100);try{port=fs.readFileSync(profile+'/DevToolsActivePort','utf8').split('\n')[0]}catch{}}
 if(!port)throw Error('Navegador não iniciou');
 let tab;for(let i=0;i<100&&!tab;i++){try{tab=(await(await fetch('http://127.0.0.1:'+port+'/json')).json()).find(x=>x.type==='page'&&x.url.includes('pagina_'))}catch{}if(!tab)await sleep(100)}
 if(!tab)throw Error('Página não abriu');
 ws=new WebSocket(tab.webSocketDebuggerUrl);await new Promise((r,e)=>{ws.onopen=r;ws.onerror=e});
 let id=0;const calls=new Map();ws.onmessage=m=>{let o=JSON.parse(m.data);if(calls.has(o.id)){calls.get(o.id)(o);calls.delete(o.id)}};
 const js=async expression=>{let o=await new Promise(r=>{calls.set(++id,r);ws.send(JSON.stringify({id,method:'Runtime.evaluate',params:{expression,awaitPromise:true,returnByValue:true}}))});let z=o.result;if(z.exceptionDetails)throw Error(z.exceptionDetails.exception?.description||z.exceptionDetails.text);return z.result.value};
 for(let i=0;i<100&&!await js('!!window.ready');i++)await sleep(100);await js('window.ready');
 const frame=async t=>Buffer.from(await js(`(window.paint(${t}),document.getElementById('c').toDataURL('image/jpeg',.94).split(',')[1])`),'base64');
 const [,,modo,A,B]=process.argv,ff=process.env.FF;
 if(modo==='folha'){const dir=path.join(P,'q');fs.mkdirSync(dir,{recursive:true});const T=A.split(',').map(Number);for(let i=0;i<T.length;i++)fs.writeFileSync(path.join(dir,B+String(i).padStart(3,'0')+'.jpg'),await frame(T[i]));console.log('ok',T.length,await js('erros.join()'))}
 else{enc=spawn(ff,['-v','error','-y','-f','image2pipe','-framerate',''+fps,'-vcodec','mjpeg','-i','pipe:0','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',path.join(P,'parte_'+String(A).padStart(4,'0')+'.mp4')],{stdio:['pipe','ignore','inherit']});const done=new Promise((r,e)=>enc.on('exit',c=>c?e(Error('ffmpeg '+c)):r()));
 for(let i=+A;i<+B;i++){if(!enc.stdin.write(await frame(i/fps*VEL)))await new Promise(r=>enc.stdin.once('drain',r))}enc.stdin.end();await done;console.log('parte',A,B,await js('erros.join()'))}
}finally{ws?.close();br.kill();fs.rmSync(hp,{force:true});await sleep(600);try{fs.rmSync(profile,{recursive:true,force:true,maxRetries:5,retryDelay:300})}catch{}}
