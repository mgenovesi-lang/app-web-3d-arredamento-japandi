// visita guidata: parte da sola con #tour, pausa col dito, avanti, indietro, chiusura; con 'tutto' la segue fino in fondo a velocita' accelerata
process.chdir(__dirname);require('fs').mkdirSync('../out',{recursive:true});
(async()=>{const T=require('./t1.js');const all=process.argv[2]==='tutto',x=await T.open({hash:all?'':'#tour'});const p=x.p;let bad=0;const ok=(n,v,i='')=>{if(!v)bad++;console.log((v?'ok   ':'FAIL ')+n+' '+i)};
const st=()=>p.evaluate(()=>({n:casa.S.node,a:casa.S.age,h:location.hash,i:casa.T.i,t:+casa.T.t.toFixed(1),on:casa.T.on,play:casa.T.play,st:casa.T.st,y:+casa.S.yaw.toFixed(0),r:tn.textContent}));
await p.waitForFunction(()=>window.casa&&casa.ready().geo,null,{timeout:60000});
if(all){ // tappe accorciate a 0,4 s: conta che ognuna arrivi al punto, all'eta' e allo sguardo giusti
  await p.evaluate(()=>{casa.TOUR.forEach(s=>s.s=.4);window.L=[];const f=()=>{const T=casa.T;if(T.on&&T.st==='look'&&(!L.length||L[L.length-1].i!==T.i))L.push({i:T.i,n:casa.S.node,a:casa.S.age,y:casa.S.yaw,p:casa.S.pitch});setTimeout(f,20)};f()});
  await p.click('#go');await p.waitForFunction(()=>L.length&&!casa.T.on,null,{timeout:220000});const L=await p.evaluate(()=>[L,casa.TOUR]);let a=0;
  L[1].forEach((s,i)=>{if(s.a!==undefined)a=s.a;const q=L[0][i]||{},d=((q.y-s.y[0])%360+540)%360-180;ok('tappa '+(i+1)+' '+s.r,q.n===s.n&&q.a===a&&Math.abs(q.p-s.p)<1&&d*Math.sign(s.y[1]-s.y[0])>-1&&Math.abs(d)<=Math.abs(s.y[1]-s.y[0])+1,JSON.stringify(q))});
  ok('alla fine tornano i comandi',await p.isVisible('#go')&&await p.isVisible('#walk')&&!await p.isVisible('#tour'));
}else{
  await p.waitForFunction(()=>casa.T.on&&casa.T.st==='look'&&casa.T.t>1.5,null,{timeout:60000});let s=await st();ok('parte da sola',s.play&&s.h==='#tour'&&s.i===0,JSON.stringify(s));await p.screenshot({path:'../out/tour1.png'});
  ok('barra dentro lo schermo',await p.evaluate(()=>{const r=tour.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&r.bottom<=innerHeight&&document.documentElement.scrollWidth<=innerWidth}));
  await p.touchscreen.tap(200,300);await p.waitForTimeout(400);const a=await st();await p.waitForTimeout(700);const b=await st();ok('un tocco mette in pausa e non cammina',!a.play&&a.on&&b.t===a.t&&b.n===s.n&&b.y===a.y,JSON.stringify(b));
  await p.click('#tp');await p.waitForFunction(t=>casa.T.play&&casa.T.t>t+.5,b.t,{timeout:20000});ok('riprende da dov\'era',true);
  await p.click('#tf');await p.waitForFunction(()=>casa.T.i===1&&casa.T.st==='look',null,{timeout:40000});ok('avanti',true,JSON.stringify(await st()));
  await p.click('#eve');await p.waitForFunction(()=>casa.S.mode==='e'&&!casa.S.fade,null,{timeout:20000});ok('sera durante il tour',(await st()).play);await p.click('#day');
  await p.click('#tb');await p.waitForTimeout(100);await p.click('#tb');await p.waitForFunction(()=>casa.T.i===0&&casa.T.st==='look',null,{timeout:40000});ok('indietro',true);
  await p.evaluate(()=>{casa.tour(8)});await p.waitForFunction(()=>casa.T.i===8&&casa.T.st==='look',null,{timeout:40000});s=await st();ok('tappa a 3 anni',s.n==='bi1'&&s.a===3,JSON.stringify(s));await p.waitForTimeout(500);await p.screenshot({path:'../out/tour9.png'});
  await p.click('#tx');await p.waitForTimeout(300);s=await st();ok('chiude e resta li\'',!s.on&&s.h==='#neonata-3'&&await p.isVisible('#age')&&await p.isVisible('#walk'),JSON.stringify(s));
}
const err=x.log.filter(l=>/PAGEERR|error/i.test(l)&&!/ERR_FAILED/.test(l));ok('nessun errore',!err.length,err.slice(0,4).join('|'));console.log(bad?'FAILED '+bad:'ALL OK');await x.done()})().catch(e=>{console.log('CRASH',e.message.slice(0,500));process.exit(1)})
