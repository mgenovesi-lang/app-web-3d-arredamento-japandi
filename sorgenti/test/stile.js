// pulsante Realistica / Kawaii: stesso punto e stesso sguardo, altre immagini; anche camminando, con la sera, l'eta', il tour, l'indirizzo e dopo aver ricaricato
process.chdir(__dirname);require('fs').mkdirSync('../out',{recursive:true});
(async()=>{const T=require('./t1.js');const parte=process.argv[2]||'uno';const x=await T.open({hash:parte==='uno'?'#salotto':'#neonata-kawaii'});const p=x.p;let bad=0;const ok=(n,v,i='')=>{if(!v)bad++;console.log((v?'ok   ':'FAIL ')+n+' '+i)};
const full=()=>p.waitForFunction(()=>{const S=casa.S,k=casa.key(S.node);return !S.fade&&!S.tr&&casa.slots().some(s=>s.key===k&&s.up.every(Boolean)&&s.m.every(v=>v>=1))},null,{timeout:45000});
const st=()=>p.evaluate(()=>({s:casa.S.style,n:casa.S.node,m:casa.S.mode,a:casa.S.age,y:+casa.S.yaw.toFixed(1),p:+casa.S.pitch.toFixed(1),z:casa.S.zoom,k:casa.key(casa.S.node),h:location.hash,b:real.getAttribute('aria-pressed')+kaw.getAttribute('aria-pressed'),pl:[...document.querySelectorAll('.pl img:not([hidden])')].map(i=>i.getAttribute('src')).join(),kw:document.documentElement.className}));
const stile=k=>p.waitForFunction(k=>casa.S.style===k&&!casa.S.fade,k,{timeout:20000});
await p.waitForFunction(()=>window.casa&&casa.ready().geo,null,{timeout:60000});await full();let s=await st();
if(parte==='uno'){
  ok('parte realistica',s.s==='f'&&s.b==='truefalse'&&s.h==='#salotto'&&s.pl==='plan.webp,plan.webp'&&!s.kw,JSON.stringify(s));await p.screenshot({path:'../out/stile1.png'});
  await p.evaluate(()=>{casa.S.yaw=300;casa.S.pitch=-3;casa.S.zoom=.8;casa.wake()});const richieste=[];p.on('request',r=>richieste.push(new URL(r.url()).pathname));
  await p.touchscreen.tap(...await p.locator('#kaw').boundingBox().then(b=>[b.x+b.width/2,b.y+b.height/2]));await stile('k');await full();s=await st();
  ok('un tocco: kawaii, stesso punto e stesso sguardo',s.n==='sa1'&&Math.abs(s.y-300)<6&&s.p===-3&&s.z===.8&&s.k==='d-sa1~'&&s.b==='falsetrue',JSON.stringify(s));ok('pianta, colori e indirizzo',s.pl==='plan-k.webp,plan-k.webp'&&s.kw==='kw'&&s.h==='#salotto-kawaii');
  ok('testo della stanza',/scozzese/.test(await p.textContent('#rd')));await p.evaluate(()=>{casa.S.zoom=1;casa.S.yaw=252;casa.wake()});await p.waitForTimeout(300);await p.screenshot({path:'../out/stile2.png'});
  await p.click('#eve');await p.waitForFunction(()=>casa.S.mode==='e'&&!casa.S.fade,null,{timeout:20000});await full();ok('sera kawaii',(await st()).k==='e-sa1~');await p.screenshot({path:'../out/stile3.png'});await p.click('#day');await p.waitForFunction(()=>casa.S.mode==='d'&&!casa.S.fade,null,{timeout:20000});await full();
  // camminando: si arriva nello stile di partenza, poi cambia
  await p.evaluate(()=>casa.walkTo('cu1'));await p.waitForFunction(()=>casa.S.tr,null,{timeout:9000});await p.click('#real');s=await st();ok('camminando aspetta l\'arrivo',s.s==='k'&&s.b==='truefalse',JSON.stringify(s));await stile('f');await full();s=await st();ok('all\'arrivo cambia',s.n==='cu1'&&s.k==='d-cu1'&&s.h==='#cucina'&&s.pl==='plan.webp,plan.webp',JSON.stringify(s));
  // raffica, e luce e stile insieme
  await p.evaluate(()=>{const c=casa;c.style('k');c.style('f');c.style('k');c.light('e');c.style('f');c.style('k');c.light('d');c.light('e')});await p.waitForTimeout(3500);await full();s=await st();ok('raffica: vincono gli ultimi',s.s==='k'&&s.m==='e'&&s.b==='falsetrue'&&await p.evaluate(()=>eve.getAttribute('aria-pressed'))==='true',JSON.stringify(s));
  await p.waitForTimeout(2600);ok('le miniature dell\'altro stile si liberano',await p.evaluate(()=>casa.slots().length>0));
  ok('immagini dalla cartella giusta',richieste.some(r=>/^\/k\/d-sa1-px/.test(r))&&richieste.some(r=>r==='/k/lo-e-cu1.webp')&&richieste.some(r=>r==='/plan-k.webp'));
  // si ricarica: resta l'ultimo stile
  await p.evaluate(()=>history.replaceState(null,'','#salotto'));await p.reload();await p.waitForFunction(()=>window.casa&&casa.ready().lo>0,null,{timeout:60000});s=await st();ok('ricaricando resta kawaii',s.s==='k'&&s.b==='falsetrue'&&s.kw==='kw',JSON.stringify(s));
  await p.focus('#c');await p.keyboard.press('k');await stile('f');ok('tasto K',(await st()).b==='truefalse');
}else{
  ok('indirizzo -kawaii',s.s==='k'&&s.n==='bi1'&&s.a===0&&s.h==='#neonata-kawaii',JSON.stringify(s));await p.evaluate(()=>casa.grow(3));await p.waitForFunction(()=>casa.S.age===3&&!casa.S.fade,null,{timeout:20000});await full();s=await st();ok('3 anni kawaii',s.k==='d3-bi1~'&&s.h==='#neonata-3-kawaii'&&s.pl==='plan-k.webp,plan-k-3.webp,plan-k.webp,plan-k-3.webp',JSON.stringify(s));await p.screenshot({path:'../out/stile4.png'});
  await p.click('#real');await stile('f');await full();s=await st();ok('3 anni realistica',s.k==='d3-bi1'&&s.pl==='plan.webp,plan-3.webp,plan.webp,plan-3.webp'&&s.h==='#neonata-3',JSON.stringify(s));
  await p.evaluate(()=>Promise.all([casa.style('k'),casa.grow(6)]));await p.waitForTimeout(1500);await full();s=await st();ok('stile ed eta\' insieme',s.k==='d6-bi1~',JSON.stringify(s));
  // facce che non cambiano con l'eta': dal corridoio si usano quelle comuni
  await p.evaluate(()=>casa.walkTo('di1'));await p.waitForFunction(()=>!casa.S.tr&&casa.S.node==='di1',null,{timeout:40000});await full();ok('corridoio kawaii a 6 anni',(await st()).k==='d6-di1~');
  // tour: il testo segue lo stile
  await p.evaluate(()=>casa.tour(0));await p.waitForFunction(()=>casa.T.st==='look',null,{timeout:60000});ok('tour kawaii',/scozzese/.test(await p.textContent('#tt'))&&(await st()).h==='#tour-kawaii');await p.screenshot({path:'../out/stile5.png'});await p.click('#real');await stile('f');ok('tour: cambia testo e continua',/bouclé/.test(await p.textContent('#tt'))&&await p.evaluate(()=>casa.T.play));await p.click('#tx');
  // immagine che non arriva: si resta dove si e'
  await p.waitForTimeout(500);await p.route(/\/k\/lo-/,r=>r.abort());await p.click('#eve');await p.waitForFunction(()=>casa.S.mode==='e'&&!casa.S.fade,null,{timeout:20000});await p.evaluate(()=>casa.walkTo('sa2'));await p.waitForFunction(()=>!casa.S.tr&&casa.S.node==='sa2',null,{timeout:40000});await p.click('#kaw');await p.waitForTimeout(4500);s=await st();ok('senza rete resta realistica',s.s==='f'&&s.b==='truefalse',JSON.stringify(s));await p.unroute(/\/k\/lo-/);await p.click('#kaw');await stile('k');ok('poi riprova',(await st()).k==='e-sa2~');
}
const err=x.log.filter(l=>/PAGEERR|error/i.test(l)&&!/ERR_FAILED/.test(l));ok('nessun errore',!err.length,err.slice(0,4).join('|'));console.log(bad?'FAILED '+bad:'ALL OK');await x.done()})().catch(e=>{console.log('CRASH',e.message.slice(0,500));process.exit(1)})
