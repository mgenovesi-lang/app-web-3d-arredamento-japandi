process.chdir(__dirname);require('fs').mkdirSync('../out',{recursive:true});
(async()=>{const T=require('./t1.js');const A=process.argv[2]||'st1';const x=await T.open({hash:process.argv[3]||'#studio'});const p=x.p;let bad=0;const ok=(n,v,i='')=>{if(!v)bad++;console.log((v?'ok   ':'FAIL ')+n+' '+i)};
await p.waitForFunction(()=>window.casa&&casa.ready().geo,null,{timeout:60000});await p.waitForFunction(()=>casa.slots().some(s=>s.up.every(Boolean)),null,{timeout:40000});
const st=()=>p.evaluate(()=>({n:casa.S.node,y:+casa.S.yaw.toFixed(1),p:+casa.S.pitch.toFixed(1),m:casa.S.mode,t:!!casa.S.tr,h:location.hash,r:document.getElementById('rn').textContent,z:casa.S.zoom}));const rest=()=>p.waitForFunction(()=>!casa.S.tr&&!casa.S.queue.length,null,{timeout:60000});
let s=await st();ok('start from hash',s.n===A,JSON.stringify(s));
// drag
const c=await p.context().newCDPSession(p);const tch=(t,q)=>c.send('Input.dispatchTouchEvent',{type:t,touchPoints:q.map(([x,y],i)=>({x,y,id:i}))});
await tch('touchStart',[[200,400]]);for(let i=1;i<9;i++){await tch('touchMove',[[200+i*12,400+i*3]]);await p.waitForTimeout(16)}await p.waitForTimeout(150);await tch('touchEnd',[]);await p.waitForTimeout(300);let s2=await st();ok('drag turns',Math.abs(s2.y-s.y)>4&&s2.p!==s.p,JSON.stringify(s2));
// pinch
await tch('touchStart',[[150,400],[250,400]]);await tch('touchMove',[[100,400],[300,400]]);await tch('touchEnd',[]);s2=await st();ok('pinch zooms',s2.z<.7,s2.z);await p.evaluate(()=>{casa.S.zoom=1});
// ring tap towards neighbour
const nb=await p.evaluate(()=>{const b=document.querySelector('.tag');return b&&b.textContent});ok('door tag exists',!!nb,nb);
await p.evaluate(()=>{const n=casa.S.node;const q=casa.near(n);casa.S.yaw=q.yaw;casa.S.pitch=-12;casa.S.vy=casa.S.vp=0;casa.wake()});await p.waitForTimeout(500);await p.screenshot({path:'../out/e1.png'});
await p.touchscreen.tap(195,520);await p.waitForTimeout(300);s2=await st();const moved=s2.t||s2.n!==s.n;ok('tap on floor walks',moved,JSON.stringify(s2));await rest();s2=await st();ok('arrived',s2.n!==A,JSON.stringify(s2));await p.waitForTimeout(500);await p.screenshot({path:'../out/e2.png'});
// light
await p.click('#eve');await p.waitForFunction(()=>casa.S.mode==='e'&&!casa.S.fade,null,{timeout:20000});await p.waitForTimeout(1500);await p.screenshot({path:'../out/e3.png'});ok('evening',(await st()).m==='e');await p.click('#day');await p.waitForFunction(()=>casa.S.mode==='d'&&!casa.S.fade,null,{timeout:20000});
// plan
await p.click('#map');await p.waitForTimeout(200);await p.screenshot({path:'../out/e4.png'});await p.click('#big button[data-r='+(process.argv[4]||'neonata')+']');await p.waitForTimeout(300);await rest();await p.waitForTimeout(1500);s2=await st();ok('plan jump',s2.h.replace('-kawaii','')==='#'+(process.argv[4]||'neonata'),JSON.stringify(s2));
// room text
await p.click('#room');ok('room text',await p.isVisible('#rd'));await p.waitForTimeout(400);await p.screenshot({path:'../out/e5.png'});await p.click('#room');
// hold walk
await p.evaluate(()=>{casa.S.yaw=casa.near(casa.S.node).yaw;casa.wake()});const bx=await p.locator('#walk').boundingBox();await tch('touchStart',[[bx.x+30,bx.y+30]]);await p.waitForTimeout(2500);await tch('touchEnd',[]);await rest();const s3=await st();ok('hold to walk',s3.n!==s2.n,JSON.stringify(s3));
// keyboard
await p.keyboard.down('ArrowLeft');await p.waitForTimeout(500);await p.keyboard.up('ArrowLeft');const s4=await st();ok('keys turn',s4.y>s3.y+5,JSON.stringify(s4));
// layout overflow
ok('no overflow',await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
const err=x.log.filter(l=>/PAGEERR|error/i.test(l)&&!/404|ERR_FAILED/.test(l));ok('no errors',!err.length,err.slice(0,4).join('|'));console.log(bad?'FAILED '+bad:'ALL OK');await x.done()})().catch(e=>{console.log('CRASH',e.message.slice(0,500));process.exit(1)})
