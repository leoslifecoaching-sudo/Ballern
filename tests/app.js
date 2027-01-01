/* Menü und Wege zwischen den Spielen in der fertig gebauten Website. node tests/app.js ORDNER */
const W=process.argv[2],{chromium}=require('playwright'),fs=require('fs'),http=require('http'),bad=[],er=[];
http.createServer((q,r)=>{let u=q.url.split('?')[0].replace(/\/$/,'/index.html'),t={html:'text/html',js:'text/javascript',svg:'image/svg+xml',webmanifest:'application/manifest+json',json:'application/json'}[u.split('.').pop()];fs.readFile(W+u,(e,d)=>{if(e&&!u.includes('favicon'))bad.push('fehlt '+u);r.writeHead(e?404:200,{'content-type':t||'application/octet-stream'});r.end(d)})}).listen(9341);
(async()=>{const b=await chromium.launch(),U='http://localhost:9341';
const mk=async(app,ua)=>{const c=await b.newContext({viewport:{width:360,height:700},...(ua?{userAgent:ua}:{})});if(app)await c.addInitScript(()=>Object.defineProperty(navigator,'standalone',{value:true}));const p=await c.newPage();p.setDefaultTimeout(9000);p.on('pageerror',e=>er.push(e.message));return p};
const eng=async(p,w)=>{if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1))bad.push('zu breit '+w)};
const p=await mk();await p.goto(U+'/hustlebro/');await p.waitForSelector('#inst:visible');await eng(p,'Menü');await p.screenshot({path:'ap1.shot.png',fullPage:true});
const cdp=await p.context().newCDPSession(p),m=await cdp.send('Page.getAppManifest');if(m.errors.length)bad.push(m.errors);const i=await cdp.send('Page.getInstallabilityErrors');console.log('installierbar',JSON.stringify(i.installabilityErrors));
await p.click('a:has-text("Denker-Quiz")');await p.waitForSelector('#hub:visible');await eng(p,'Denker');await p.screenshot({path:'ap2.shot.png'});await p.click('main [data-v=freunde]');await p.fill('#nm','Leo');await p.click('[data-z=neu]');await p.click('#hub');await p.waitForSelector('text=Du bist dran: 1 Spiel wartet');
await p.click('a:has-text("Hit-Jahrgang")');await p.waitForSelector('#hub:visible');await eng(p,'Hit');await p.screenshot({path:'ap3.shot.png'});await p.click('[data-s=host]');await p.waitForSelector('#menu:visible');if(await p.locator('header #hub').isVisible())bad.push('hub im Spiel');await p.click('#menu');await p.click('main .hub, #app .hub');await p.waitForSelector('#l a');
/* Alte Adressen */
await p.goto(U+'/denker/#z=abc');await p.waitForURL('**/hustlebro/denker/');await p.waitForSelector('text=Der Link ist nicht vollständig');
const a=await mk(1);await a.goto(U+'/denker/');await a.waitForSelector('main h2');if(a.url().includes('hustlebro'))bad.push('alte App umgeleitet');await a.goto(U+'/hustlebro/');if(await a.locator('#inst').isVisible())bad.push('Anleitung in der App');await a.goto(U+'/hit/').catch(()=>{});
/* iPhone-Hinweis bei Einladung */
await p.goto(U+'/hustlebro/denker/');await p.waitForSelector('main h2');const l=await p.evaluate(()=>{S.nm='Leo';zNeu();zThema('mix');Z.g.r[0].a[0]=Array.from({length:5},(_,n)=>[B[Z.g.r[0].q[n]].k==='j'?1800:0,3000]);return zLink(Z.g)});
const k=await mk(0,'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) Safari');await k.goto(l);await k.waitForSelector('text=Link für die App kopieren');await eng(k,'Einladung');await k.screenshot({path:'ap4.shot.png',fullPage:true});
/* Ohne Internet */
await p.goto(U+'/hustlebro/');await p.waitForTimeout(800);await p.context().setOffline(true);await p.reload();await p.waitForSelector('#l a');await p.click('a:has-text("Denker-Quiz")');await p.waitForSelector('main h2');
const bb=bad.filter(x=>!/fehlt \/hit\//.test(x));console.log({bad:bb,er});process.exit(bb.length||er.length?1:0)})().catch(e=>{console.log(e,bad,er);process.exit(1)});
