/* Drei Handys spielen live gegeneinander. node tests/duell.js */
const R=require('path').join(__dirname,'..'),{chromium}=require('playwright'),fs=require('fs'),http=require('http'),vm=require('vm');const{PeerServer}=require(process.env.PEERLIB||'peer');
const F=JSON.parse(fs.readFileSync(R+'/denker/fragen.json')),FO=R+'/../morningshow2grow-links/fonts/',bad=[],er=[];
/* Punkte einzeln nachrechnen */
{const src=fs.readFileSync(R+'/denker/duell.js','utf8'),c={};vm.runInNewContext(src.match(/const SP=.*\n/)[0]+src.match(/function punkte[\s\S]*?\n return o}/)[0]+';this.p=punkte',c);
const f={k:'z',a:['a','b']},P=[{u:'1',se:2},{u:'2',se:0}],s=(...a)=>c.p(...a).map(r=>r.p).join(),eq=(n,a,b)=>a!==b&&bad.push([n,a,b]);
eq('Serie+Tempo',s(f,'',20000,P,{1:{x:'a',ms:4000},2:{x:'a',ms:2000}},{}),'19,18');eq('Risiko',s(f,'risiko',20000,P,{1:{x:'b',ms:1},2:{x:'a',ms:20000}},{}),'-10,26');eq('Joker',s(f,'finale',20000,P,{1:{x:'b',ms:1},2:{x:'a',ms:0}},{1:1,2:1}),'-10,72');eq('Passen',s(f,'risiko',20000,P,{1:{x:null,ms:1}},{1:1}),'0,0');
eq('Jahr',s({k:'j',j:1900},'',20000,P,{1:{x:1900,ms:20000},2:{x:1915,ms:0}},{}),'23,5');
const q={...f,h:1};eq('Reihum richtig',s(q,'',20000,P,{1:{x:'a',ms:20000},2:{x:'a',ms:0}},{},'1'),'20,0');eq('Reihum geklaut',s(f,'finale',20000,P,{1:{x:'b',ms:1},2:{x:'a',ms:9}},{1:1},'1'),'-10,5');eq('Reihum nichts',s(f,'risiko',20000,P,{2:{x:'b',ms:9}},{},'1'),'0,0')}
const T=process.argv[2]==='2'?1:0;/* 1: alle gleichzeitig, 2: reihum */
PeerServer({port:9104+T,host:'0.0.0.0',path:'/'});http.createServer((q,r)=>{let u=q.url.split('?')[0].replace(/\/$/,'/index.html');fs.readFile(u.startsWith('/fonts/')?FO+u.slice(7):R+u,(e,d)=>{r.writeHead(e?404:200,{'content-type':u.endsWith('svg')?'image/svg+xml':u.endsWith('html')?'text/html':u.endsWith('js')?'text/javascript':u.endsWith('json')?'application/json':'application/octet-stream'});r.end(d)})}).listen(9320+T);
(async()=>{const b=await chromium.launch({args:['--disable-features=WebRtcHideLocalIpsWithMdns']}),U='http://localhost:'+(9320+T)+'/denker/';
const mk=async(w,h)=>{const c=await b.newContext({viewport:{width:w,height:h},serviceWorkers:'block'});await c.addInitScript(()=>{window.PEER_OPT={host:'localhost',port:+location.port-216,path:'/',config:{iceServers:[]}};delete Navigator.prototype.share});const p=await c.newPage();p.setDefaultTimeout(15000);p.on('pageerror',e=>er.push(e.message));return p};
const breit=async(p,w)=>{if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1||[...document.querySelectorAll('main *:not(.disc):not(svg *)')].some(e=>e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!=='inline')))bad.push('zu breit: '+w)};
const H=await mk(390,844),A=await mk(320,568),C=await mk(844,390),all=[H,A,C],w=p=>p.evaluate(()=>W&&{ph:W.ph,rid:W.rid,n:W.n,sp:W.sp,P:W.P,j:W.j,k:W.q?.k,x:W.x});
await H.goto(U);await H.click('main [data-v=freunde]');await H.click('[data-v=neues]');await H.click('[data-f=neu]');await H.waitForSelector('text=Gib zuerst deinen Namen');await H.fill('#nm','Leo');await H.screenshot({path:'du1.shot.png',fullPage:true});await H.click('[data-f=neu]');await H.waitForSelector('.qr svg');await H.waitForFunction(()=>!net);
const code=await H.evaluate(()=>R.code);await A.goto(U+'#'+code);await A.waitForSelector('text=Du bist eingeladen');await A.fill('#nm','Mia');await breit(A,'Einladung');await A.screenshot({path:'du2.shot.png'});await A.click('[data-f=rein]');
/* Zweites Handy über den Code, gleicher Name bekommt eine Zahl */
await C.goto(U);await C.click('nav [data-v=freunde]');await C.fill('#nm','Mia');await C.fill('#cd',code.toLowerCase());await C.click('[data-f=code]');await H.waitForFunction(()=>W.P.length===3);if((await w(H)).P.map(p=>p.n).join()!=='Leo,Mia,Mia 2')bad.push((await w(H)).P);

if(T){/* Reihum: jede Runde ist genau eine Person dran, Falsch wird geklaut, Richtig löst sofort auf */
 await C.click('#x');await C.click('#x');await H.waitForFunction(()=>W.P.length===2);await breit(H,'Lobby');await H.screenshot({path:'re1.shot.png',fullPage:true});await H.click('[data-sf=N][data-sv="3"]');await H.click('[data-f=go]');const dr=[],two=[H,A];
 await H.waitForFunction(()=>W?.ph==='q');const own=await H.evaluate(()=>{const o=R,n=[];for(let i=0;i<40;i++)n.push(...auswahl().map(l=>B[l.i]));const k=R.th;const bad=Object.keys(TH).filter(t=>{R.th=t;R.N=8;const L=auswahl();return !L.length||L.length%2||L.at(-1).sp!=='finale'||new Set(L.map(l=>l.i)).size!==L.length});R.th=k;R.N=3;return{own:n.filter(f=>f.o).length/n.length,bad}});console.log('Anteil Redaktion',own.own.toFixed(2));if(own.own>.2||own.bad.length)bad.push(own);
 for(let i=0;i<6;i++){for(const p of two)await p.waitForFunction(i=>W?.ph==='q'&&W.n===i,i);if(i<2)await two[1].screenshot({path:`re${2+i}.shot.png`});for(const p of two)await p.waitForFunction(()=>document.querySelector('#tb'));
  const d=await H.evaluate(()=>W.dr);dr.push(d);const x=two[d],y=two[1-d],f=await H.evaluate(()=>({r:B[R.L[R.n].i].k==='j'?B[R.L[R.n].i].j:B[R.L[R.n].i].a[0],k:W.q.k,T:W.T}));if(await y.locator('.jo').count())bad.push('Joker außer der Reihe');
  const ok=i%3===0,tip=async(p,ok)=>{if(f.k==='j'){await p.evaluate(y=>setY(y),ok?f.r:f.r>1750?f.r-150:f.r+150);await p.click('[data-f=jahr]')}else await p.evaluate(([r,ok])=>[...document.querySelectorAll('[data-lx]')].find(b=>(b.dataset.lx===r)===ok).click(),[f.r,ok])};
  const v=await H.evaluate(()=>W.P.map(p=>p.p));await breit(A,'Reihum');if(!ok)await tip(y,true);await tip(x,ok);for(const p of two)await p.waitForFunction(i=>W.ph==='res'&&W.n===i,i,{timeout:4000}).catch(()=>bad.push('keine Auflösung '+i));
  const n=await H.evaluate(()=>W.P.map(p=>p.p));if(ok?n[d]<v[d]+10||n[1-d]!==v[1-d]:n[1-d]!==v[1-d]+5||n[d]>v[d])bad.push([i,v,n]);if(!new RegExp(ok?'lag richtig':'Geklaut').test(await y.innerText('.er h2')))bad.push('Überschrift '+i);await breit(A,'Auflösung');if(i===1)await y.screenshot({path:'re4.shot.png',fullPage:true});if(f.k==='j'||i===5)await H.screenshot({path:'re5.shot.png',fullPage:true});
  for(const p of two)await p.evaluate(()=>document.querySelector('[data-f=rdy]').click())}
 if(dr.some((d,i)=>i>1&&d!==dr[i-2])||dr[0]===dr[1])bad.push(['Reihenfolge',dr]);for(const p of two)await p.waitForFunction(()=>W.ph==='end');
 console.log({bad,er});process.exit(bad.length||er.length?1:0)}
await H.click('[data-sf=mode][data-sv=alle]');await H.waitForFunction(()=>W.N===10);await H.click('[data-sf=tempo][data-sv="1.5"]');await H.click('[data-sf=N][data-sv="5"]');await breit(H,'Lobby');await H.screenshot({path:'du3.shot.png',fullPage:true});await H.click('[data-f=go]');
const rich=()=>H.evaluate(()=>{const f=B[R.L[R.n].i];return f.k==='j'?f.j:f.a[0]}),antw=async(p,ok)=>{const r=await rich(),k=(await w(p)).k;await p.waitForFunction(()=>document.querySelector('#tb'));if(k==='j'){await p.evaluate(y=>setY(y),ok?r:r>1750?r-150:r+150);await p.click('[data-f=jahr]')}else await p.evaluate(([r,ok])=>[...document.querySelectorAll('[data-lx]:not(:disabled)')].find(b=>(b.dataset.lx===r)===ok).click(),[r,ok])};
for(let i=0;i<5;i++){for(const p of all)await p.waitForFunction(i=>W?.ph==='q'&&W.n===i&&document.querySelector('#tb'),i);
 if(i===0){await H.screenshot({path:'du4.shot.png'});await C.screenshot({path:'du5.shot.png'});for(const p of all)await breit(p,'Frage');
  await A.click('[data-jk=dbl]');await A.waitForSelector('.jo span');if((await w(A)).j.dbl)bad.push('Joker nicht verbraucht')}
 if(i===1){/* Mia lädt mitten in der Frage neu und ist wieder drin */await A.reload();await A.waitForFunction(()=>W?.ph==='q'&&document.querySelector('#tb'));const k=(await w(A)).k;if(k!=='m'){await A.click('[data-jk=half]');await A.waitForFunction(k=>k==='j'?W.H?.lo:document.querySelectorAll('[data-lx]:disabled').length===2,k)}}
 if(i===2){/* Raum-Handy lädt neu */await H.reload();await H.waitForFunction(()=>W?.ph==='q');for(const p of[A,C])await p.waitForFunction(()=>!net&&conn?.open,null,{timeout:20000}).catch(()=>bad.push('nicht zurück'));await H.waitForFunction(()=>W.P.every(p=>p.on)).catch(()=>bad.push('nicht alle da'))}
 if(i===3){await C.evaluate(()=>{const p=peer;clearTimeout(linkT);peer=null;p.destroy()});await H.waitForFunction(()=>!W.P[2].on)}
 await antw(H,true);await antw(A,i!==0);if(i!==3)await antw(C,false);
 if(i===3)await C.evaluate(()=>auf());
 for(const p of all)await p.waitForFunction(i=>W.ph==='res'&&W.n===i,i).catch(()=>bad.push('keine Auflösung '+i));await breit(A,'Auflösung');
 if(i===0){await A.screenshot({path:'du6.shot.png',fullPage:true});await H.screenshot({path:'du7.shot.png',fullPage:true})}
 if(i===4)for(const p of[A,C])await p.waitForFunction(()=>W.ph==='res');
 if(i===3)await H.waitForFunction(()=>W.P.every(p=>p.on));
 for(const p of all)await p.evaluate(()=>document.querySelector('[data-f=rdy]').click())
 if(i===3)continue;
 if(i===4)break}
for(const p of all){await p.waitForFunction(()=>W.ph==='end');await breit(p,'Ende')}
const s=(await w(H)).P.map(p=>p.p).join(),g=await Promise.all(all.map(p=>p.evaluate(()=>S.games.map(g=>g.r.map(r=>r[1]).join()).join('|'))));if(g.some(x=>x!==s))bad.push(['Rangliste',s,g]);if((await w(H)).P[0].r!==5)bad.push('Leo nicht 5 richtig');
await H.screenshot({path:'du8.shot.png',fullPage:true});
/* Mia 2 geht, Revanche zu zweit, Zeit läuft ab */
await C.click('#x');await C.click('#x');await C.waitForSelector('text=Rangliste vom Abend');await H.waitForFunction(()=>!W.P[2].on);await H.click('[data-f=go]');await A.waitForFunction(()=>W.ph==='q'&&W.n===0&&W.P.length===2&&document.querySelector('#tb'));await H.evaluate(()=>{R.at=Date.now()-R.T+2000;raus()});await A.waitForFunction(()=>W.ph==='res').catch(()=>bad.push('Zeit läuft nicht ab'));
await H.evaluate(()=>{R.n=R.L.length-1;weiterR()});await A.waitForFunction(()=>W.ph==='end');
/* Abend: beide Spiele auf beiden Handys gleich. Fremde Runden und alte Abende zählen nicht */
{const ab=p=>p.evaluate(()=>{const h=[...document.querySelectorAll('h3')].find(x=>x.textContent==='Rangliste vom Abend');return h?[h.nextElementSibling.innerText.replace(/\s+/g,' '),h.nextElementSibling.nextElementSibling.textContent].join('|'):''}),x=await ab(H),y=await ab(A);if(!x.includes('|2 Spiele')||x!==y)bad.push(['Abend',x,y]);
const z=await H.evaluate(()=>{const n=Date.now(),alt=S.games,g=(id,t,...r)=>({id,t:n-t*36e5,me:'Leo',r:r.map(x=>[x,5])}),f=(l,ns)=>{S.games=l;return abendS(ns).map(x=>x.id).join()};const r=[f([g('a',20,'Leo','Mia'),g('b',5,'Leo','Mia'),g('c',1,'Leo','Kim'),g('d',0,'Leo','Mia','Kim')],['leo','mia']),f([g('a',20,'Leo','Mia'),g('b',5,'Leo','Mia'),g('c',1,'Leo','Kim')])];S.games=alt;return r.join('|')});if(z!=='d,b|c')bad.push(['Abendgrenze',z])}
if(!/Eure Siege/.test(await A.innerText('main')))bad.push('Bilanz fehlt');
await H.click('#x');await H.click('#x');await A.waitForSelector('text=Der Raum ist geschlossen');await H.screenshot({path:'du9.shot.png',fullPage:true});await H.reload();await H.waitForSelector('text=Gegen Freunde spielen');
console.log({bad,er});process.exit(bad.length||er.length?1:0)})().catch(e=>{console.log(e,bad,er);process.exit(1)});
