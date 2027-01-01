// vista casetta: pulsante, stanze, giro, luce, eta', zoom, ingresso, indirizzo, tastiera, schermi diversi
// node casetta.js uno | due
process.chdir(__dirname);require('fs').mkdirSync('../out',{recursive:true});
(async()=>{const T=require('./t1.js');let bad=0;const ok=(n,v,i='')=>{if(!v)bad++;console.log((v?'ok   ':'FAIL ')+n+' '+i)};
const q=p=>p.evaluate(()=>({on:casa.C.on,r:casa.C.r,l:casa.C.l,z:casa.C.z,k:casa.C.key,h:location.hash,t:rn.textContent,n:casa.S.node,m:casa.S.mode,a:casa.S.age,s:casa.S.style,su:[...document.querySelectorAll('#cst img.su')].filter(i=>i.complete&&i.naturalWidth>500).map(i=>i.getAttribute('src'))}));
const vista=(p,k)=>p.waitForFunction(k=>casa.C.key===k&&[...document.querySelectorAll('#cst img.su')].some(i=>i.getAttribute('src')===k&&i.complete&&i.naturalWidth),k,{timeout:20000});
const errori=x=>x.log.filter(l=>/PAGEERR|error/i.test(l)&&!/ERR_FAILED/.test(l));
if(process.argv[2]!=='due'){
 let x=await T.open({hash:'#salotto'}),p=x.p;await p.waitForFunction(()=>window.casa&&casa.ready().lo>0,null,{timeout:40000});
 ok('in realistica il pulsante non c\'e\'',!(await p.isVisible('#iso')));await p.evaluate(()=>casa.casetta(true));ok('in realistica non si apre',!(await q(p)).on);
 await p.click('#kaw');await p.waitForFunction(()=>casa.S.style==='k',null,{timeout:20000});await p.click('#iso');let s=await q(p);await vista(p,s.k);s=await q(p);ok('si apre sulla stanza dove sono',s.on&&s.r==='salotto'&&s.h==='#salotto-casetta',JSON.stringify(s));await p.waitForTimeout(350);await p.screenshot({path:'../out/cas1.png'});
 await p.click('#cgi');s=await q(p);await vista(p,s.k);ok('gira',/salotto2/.test(s.k),s.k);
 await p.mouse.move(300,420);await p.mouse.down();for(let i=1;i<9;i++)await p.mouse.move(300-i*18,420);await p.mouse.up();s=await q(p);await vista(p,s.k);ok('scorrendo gira',/salotto3/.test(s.k),s.k);
 await p.click('#eve');await vista(p,'c/e-salotto3.webp');await p.waitForFunction(()=>casa.S.mode==='e',null,{timeout:20000});ok('sera',await p.evaluate(()=>cas.classList.contains('sera')));
 await p.mouse.move(195,400);await p.mouse.wheel(0,-500);s=await q(p);ok('zoom con la rotella',s.z>1.5,s.z);await p.mouse.down();await p.mouse.move(260,440);await p.mouse.up();ok('zoomata si sposta, non gira',(await q(p)).k==='c/e-salotto3.webp');await p.screenshot({path:'../out/cas2.png'});
 await p.click('#cne');s=await q(p);await vista(p,s.k);ok('stanza dopo, zoom azzerato',s.r==='cucina'&&s.z===1&&s.t==='Cucina',JSON.stringify(s));
 await p.touchscreen.tap(195,420);await p.touchscreen.tap(195,420);ok('doppio tocco ingrandisce',(await q(p)).z>2);
 await p.evaluate(()=>{for(let i=0;i<7;i++)casa.passa(1)});s=await q(p);await vista(p,s.k);ok('raffica: vince l\'ultima',s.r==='sedute'&&s.t==='Sala sedute',s.k);
 await p.click('#cin');await p.waitForFunction(()=>!casa.C.on,null,{timeout:20000});s=await q(p);ok('entra nella stanza',s.n==='se4'&&s.h==='#sedute-kawaii'&&s.m==='e'&&!(await p.isVisible('#cas')),JSON.stringify(s));
 await p.keyboard.press('ArrowRight');await p.click('#iso');await p.click('#iso');s=await q(p);ok('si chiude dallo stesso pulsante',!s.on&&s.n==='se4'&&s.h==='#sedute-kawaii',JSON.stringify(s));
 await p.click('#iso');await p.click('#real');await p.waitForFunction(()=>casa.S.style==='f',null,{timeout:20000});s=await q(p);ok('realistica chiude la casetta',!s.on&&s.h==='#sedute',JSON.stringify(s));
 ok('nessun errore',!errori(x).length,errori(x).slice(0,3).join('|'));await x.done();
}
if(process.argv[2]!=='uno'){
 let x=await T.open({hash:'#neonata-3-casetta'}),p=x.p;await vista(p,'c/d-neo30.webp');let s=await q(p);ok('indirizzo diretto, 3 anni',s.on&&s.r==='neonata'&&/3 anni/.test(s.t)&&s.h==='#neonata-3-casetta',JSON.stringify(s));await p.waitForTimeout(350);await p.screenshot({path:'../out/cas3.png'});
 const b=await p.locator('#age').boundingBox();await p.touchscreen.tap(b.x+b.width*.84,b.y+b.height/2);await p.waitForFunction(()=>casa.S.age===6,null,{timeout:20000});s=await q(p);await vista(p,s.k);ok('cursore: 6 anni',/neo6/.test(s.k)&&/6 anni/.test((await q(p)).t),s.k);await p.touchscreen.tap(b.x+b.width*.16,b.y+b.height/2);await p.waitForFunction(()=>casa.S.age===0,null,{timeout:20000});s=await q(p);await vista(p,s.k);ok('cursore: 0 anni',/neonata/.test(s.k)&&s.h==='#neonata-casetta',s.h);
 await p.evaluate(()=>document.activeElement.blur());await p.keyboard.press('ArrowLeft');ok('freccia: stanza prima',(await q(p)).r==='camera');await p.keyboard.press('ArrowUp');ok('freccia su: gira',(await q(p)).l===0);await p.keyboard.press('Escape');ok('Esc chiude',!(await q(p)).on);
 await p.evaluate(()=>{location.hash='#bagno-casetta'});await p.waitForFunction(()=>casa.C.on&&casa.C.r==='bagno',null,{timeout:10000});ok('indirizzo cambiato',true);
 await p.evaluate(()=>casa.tour(0));s=await q(p);ok('il tour chiude la casetta',!s.on&&await p.isVisible('#tour'));await p.click('#tx');
 for(const r of ['salotto','cucina','camera','neonata','studio','corridoio','bagno','attesa','sedute','wc']){await p.evaluate(r=>casa.casetta(true,r),r);for(let l=0;l<4;l++){const k=(await q(p)).k;try{await vista(p,k)}catch(e){ok('immagine '+k,false)}await p.evaluate(()=>casa.gira(1))}}ok('tutte le stanze, quattro lati',true);
 ok('nessun errore',!errori(x).length,errori(x).slice(0,3).join('|'));
 for(const [w,h] of [[390,844],[320,568],[844,390],[667,375],[1280,800],[820,1180]]){await p.setViewportSize({width:w,height:h});await p.evaluate(()=>casa.casetta(true,'neonata'));await p.waitForTimeout(500);const o=await p.evaluate(()=>{const v=['room','light','style','iso','age','cpr','cgi','cin','cne'].map(i=>[i,document.getElementById(i).getBoundingClientRect()]),r=[];for(const [i,a] of v){if(a.left<0||a.top<0||a.right>innerWidth||a.bottom>innerHeight)r.push(i+' fuori');for(const [j,b] of v)if(i<j&&a.left<b.right&&b.left<a.right&&a.top<b.bottom&&b.top<a.bottom)r.push(i+'/'+j)}return r});ok(`schermo ${w}x${h}`,!o.length,o.join(' '));await p.screenshot({path:`../out/cas_${w}.png`})}
 await x.done();
}
console.log(bad?'FAILED '+bad:'ALL OK')})().catch(e=>{console.log('CRASH',e.message.slice(0,500));process.exit(1)})
