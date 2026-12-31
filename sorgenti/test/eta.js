// cursore 0-3-6 anni: tocco, trascinamento, tastiera, corridoio, pianta, indirizzo
process.chdir(__dirname);require('fs').mkdirSync('../out',{recursive:true});
(async()=>{const T=require('./t1.js');const x=await T.open({hash:'#neonata'});const p=x.p;let bad=0;const ok=(n,v,i='')=>{if(!v)bad++;console.log((v?'ok   ':'FAIL ')+n+' '+i)};
const full=()=>p.waitForFunction(()=>{const S=casa.S,k=S.mode+(S.age||'')+'-'+S.node;return !S.fade&&casa.slots().some(s=>s.key===k&&s.up.every(Boolean)&&s.m.every(v=>v>=1))},null,{timeout:45000});
await p.waitForFunction(()=>window.casa&&casa.ready().geo,null,{timeout:60000});await full();
const st=()=>p.evaluate(()=>({n:casa.S.node,a:casa.S.age,h:location.hash,r:rn.textContent,v:age.getAttribute('aria-valuetext'),off:age.classList.contains('off'),pl:[...document.querySelectorAll('.pl .grow')].map(i=>i.hidden?'-':i.getAttribute('src')).join()}));
const age=a=>p.waitForFunction(a=>casa.S.age===a&&!casa.S.fade,a,{timeout:20000});
let s=await st();ok('parte a 0 anni',s.a===0&&!s.off&&s.h==='#neonata',JSON.stringify(s));await p.screenshot({path:'../out/eta0.png'});
const b=await p.locator('#age').boundingBox(),X=i=>b.x+b.width*(i+.5)/3,Y=b.y+b.height/2;
const hit=await p.evaluate(()=>{const r=e=>document.getElementById(e).getBoundingClientRect(),a=r('age');return ['map','walk','go'].every(k=>{const q=r(k);return a.right<=q.left||a.left>=q.right||a.bottom<=q.top||a.top>=q.bottom})});ok('comandi non sovrapposti',hit);
await p.touchscreen.tap(X(1),Y);await age(3);await full();s=await st();ok('tocco: 3 anni',s.h==='#neonata-3'&&/3 anni/.test(s.r)&&s.pl==='plan-3.webp,plan-3.webp',JSON.stringify(s));await p.waitForTimeout(400);await p.screenshot({path:'../out/eta3.png'});
await p.mouse.move(X(1),Y);await p.mouse.down();for(let i=1;i<=10;i++){await p.mouse.move(X(1)+(X(2)-X(1))*i/10,Y);await p.waitForTimeout(16)}await p.mouse.up();await age(6);await full();s=await st();ok('trascinamento: 6 anni',s.h==='#neonata-6',JSON.stringify(s));await p.waitForTimeout(400);await p.screenshot({path:'../out/eta6.png'});
await p.focus('#age');await p.keyboard.press('ArrowLeft');await age(3);await p.keyboard.press('End');await age(6);ok('frecce',(await st()).a===6);
// giorno e sera restano sull'eta' scelta
await p.click('#eve');await p.waitForFunction(()=>casa.S.mode==='e'&&!casa.S.fade,null,{timeout:20000});await full();ok('sera a 6 anni',(await p.evaluate(()=>casa.slots().some(s=>s.key==='e6-bi1'))));await p.screenshot({path:'../out/eta6e.png'});await p.click('#day');await p.waitForFunction(()=>casa.S.mode==='d'&&!casa.S.fade,null,{timeout:20000});
// dal corridoio si vede ancora la stanza di 6 anni
await p.evaluate(()=>casa.walkTo('di1'));await p.waitForFunction(()=>!casa.S.tr&&casa.S.node==='di1',null,{timeout:40000});await full();s=await st();ok('corridoio a 6 anni',s.off&&s.a===6&&s.h==='#corridoio',JSON.stringify(s));await p.evaluate(()=>{casa.S.yaw=195;casa.S.pitch=-10;casa.wake()});await p.waitForTimeout(700);await p.screenshot({path:'../out/etadi.png'});
await p.click('#map');const l=await p.textContent('#big [data-r=neonata]');ok('etichetta sulla pianta',l==='Cameretta, 6 anni',l);await p.waitForTimeout(200);await p.screenshot({path:'../out/etapl.png'});await p.click('#close');
await p.evaluate(()=>{location.hash='#neonata'});await p.waitForFunction(()=>casa.S.node==='bi1'&&!casa.S.tr&&casa.S.age===0&&!casa.S.fade,null,{timeout:40000});ok('indirizzo #neonata: torna a 0',(await st()).a===0);
// raffica di cambi: vince l'ultimo
await p.evaluate(()=>{casa.grow(3);casa.grow(6);casa.grow(0);casa.grow(6);casa.grow(3)});await p.waitForTimeout(2500);s=await st();ok('raffica: vince l\'ultimo',s.a===3&&s.v==='3 anni',JSON.stringify(s));
const err=x.log.filter(l=>/PAGEERR|error/i.test(l)&&!/ERR_FAILED/.test(l));ok('nessun errore',!err.length,err.slice(0,4).join('|'));console.log(bad?'FAILED '+bad:'ALL OK');await x.done()})().catch(e=>{console.log('CRASH',e.message.slice(0,500));process.exit(1)})
