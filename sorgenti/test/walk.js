process.chdir(__dirname);require('fs').mkdirSync('../out',{recursive:true});
// cammina fra due punti e fotografa la transizione + tempi per fotogramma
(async()=>{const T=require('./t1.js');const [a,b,m='m']=process.argv.slice(2);const x=await T.open(m==='d'?{viewport:{width:1280,height:720},isMobile:false,hasTouch:false}:{});
await x.p.waitForFunction(()=>window.casa&&casa.ready().lo>0&&casa.ready().geo,null,{timeout:60000});
await x.p.evaluate(async([a,b])=>{casa.S.node=a;const N=casa.N[a];casa.S.pos=[N[0],N[1]];casa.S.steer=true;casa.reset();},[a,b]);
await x.p.waitForFunction(()=>{const k=casa.S.mode+'-'+casa.S.node;const s=casa.slots().find(s=>s.key===k);return s&&s.up.every(Boolean)},null,{timeout:60000});
await x.p.evaluate(b=>{const A=casa.S.pos,B=casa.N[b];casa.S.yaw=Math.atan2(B[1]-A[1],B[0]-A[0])*57.2958;casa.hd(b)},b);
await x.p.waitForFunction(b=>{const k=casa.S.mode+'-'+b;const s=casa.slots().find(s=>s.key===k);return s&&s.up.every(Boolean)},b,{timeout:60000});
await x.p.waitForTimeout(400);const n=[];
for(const u of [0,.2,.4,.6,.8,1]){await x.p.evaluate(([b,u])=>casa.pose(b,u),[b,u]);await x.p.waitForTimeout(150);const f=`../out/w_${a}_${b}_${Math.round(u*100)}.png`;await x.p.screenshot({path:f});n.push(f)}
console.log(x.log.filter(l=>!/GL Driver|404|ERR_FAILED/.test(l)).join('\n'));await x.done();
require('child_process').execSync(`${process.env.PYTHON||'python3'} - <<'P'
from PIL import Image
F="${n.join(' ')}".split(); I=[Image.open(f) for f in F]; w,h=I[0].size; c=6 if h>w else 3; r=(len(I)+c-1)//c; s=Image.new('RGB',(w*c,h*r)); [s.paste(i,(k%c*w,k//c*h)) for k,i in enumerate(I)]; s.save('../out/walk_${a}_${b}.jpg',quality=88)
P`,{shell:'/bin/bash'});
})()
