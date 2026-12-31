{
/* ---------- la casa: punti di vista, passaggi, stanze (metri; x lungo l'ala, y in larghezza, z in alto) ---------- */
const EYE = 1.5, D2R = Math.PI / 180;
const NODES = {
  st1: [2.35, 1.95, 'studio'], bi1: [2.02, 3.82, 'neonata'], di1: [3.2, 4.35, 'corridoio'], co1: [4.9, 4.95, 'corridoio'],
  co2: [7.2, 4.95, 'corridoio'], co3: [9.55, 4.95, 'corridoio'], ca1: [5.05, 3.55, 'camera'], ca2: [4.95, 1.0, 'camera'],
  sa1: [9.95, 3.55, 'salotto'], sa2: [9.85, .95, 'salotto'], cu1: [11.75, 2.75, 'cucina'], cu2: [11.7, 1.2, 'cucina'],
  ba1: [9.95, 6.45, 'bagno'], at1: [12.0, 5.75, 'attesa'], at2: [13.85, 6.0, 'attesa'], wc1: [11.75, 6.95, 'wc'],
  se1: [14.7448, 3.7568, 'sedute'], se2: [15.3381, 2.5642, 'sedute'],
  se3: [14.9110, 1.2264, 'sedute'], se4: [16.0404, 3.9409, 'sedute']
};
/* i punti intermedi fanno passare il percorso al centro delle porte */
const EDGES = [
  ['st1', 'di1', [3.05, 2.9], [3.14, 3.45]], ['bi1', 'di1', [2.24, 4.26], [2.54, 4.33]], ['di1', 'co1', [3.75, 4.85]], ['co1', 'co2'], ['co2', 'co3'],
  ['co1', 'ca1', [6.1, 4.85], [6.2, 4.38], [6.0, 3.8]], ['co2', 'ca1', [6.35, 4.8], [6.22, 4.38], [6.0, 3.8]], ['ca1', 'ca2'],
  ['co3', 'sa1', [10.02, 4.75], [10.06, 4.2]], ['sa1', 'sa2'], ['sa1', 'cu1', [10.8, 3.15]], ['cu1', 'cu2'],
  ['co3', 'ba1', [10.08, 5.3], [10.12, 5.9]], ['co3', 'at1', [10.5, 5.0], [11.25, 5.05]], ['at1', 'at2', [13.1, 5.6]],
  ['at1', 'wc1', [11.56, 6.2], [11.53, 6.6]], ['at2', 'se1', [13.93, 4.86], [14.42, 4.37]], ['se1', 'se2'], ['se2', 'se3'],
  ['se1', 'se4'], ['se2', 'se4']
];
/* punti a pavimento che si vedono davvero da ogni posizione (calcolati sulla geometria) */
const SEE = {
  st1: ['di1'], bi1: ['di1', 'co1'], di1: ['st1', 'bi1', 'co1', 'co2'], co1: ['bi1', 'di1', 'co2', 'co3'], co2: ['di1', 'co1', 'co3', 'ca1'],
  co3: ['co1', 'co2', 'sa1', 'at2'], ca1: ['co2', 'ca2'], ca2: ['ca1'], sa1: ['co3', 'sa2', 'cu1', 'ba1'], sa2: ['sa1'], cu1: ['sa1', 'cu2'], cu2: ['cu1'],
  ba1: ['sa1'], at1: ['at2', 'se4'], at2: ['co3', 'at1', 'se1', 'se2'], wc1: [], se1: ['at2', 'se2', 'se3', 'se4'], se2: ['at2', 'se1', 'se3', 'se4'],
  se3: ['se1', 'se2', 'se4'], se4: ['se1', 'se2', 'se3']
};
const ROOMS = {
  salotto: { n: 'Salotto', m: '13,4 m²', at: 'sa1', yaw: 252, p: [9.2, 2.1], d: 'Divano in bouclé su base di rovere, boiserie a listelli dietro la TV e lampade di carta. Scacchiera sul tavolino, console a portata di mano, balcone davanti.' },
  cucina: { n: 'Cucina', m: '14,5 m²', at: 'cu2', yaw: 62, p: [12.35, 1.3], d: 'Fronti neri, piano effetto cemento e colonne in rovere. Tavolo tondo con panca imbottita sotto un lampadario a forma di dado da venti; ramen e bonsai in pixel art alle pareti.' },
  camera: { n: 'Camera', m: '15,9 m²', at: 'ca2', yaw: 42, p: [5.75, 2.1], d: 'Letto basso con pedana in rovere, testata a listelli e fasi lunari. Armadio a tutta parete con ante effetto shoji; sul comodino il globo è un D20.' },
  studio: { n: 'Studio', m: '11,9 m²', at: 'st1', yaw: 338, p: [2.0, 1.4], d: 'Due scrivanie una di fronte all’altra. Da un lato il computer da gaming davanti ai listelli; dall’altro la macchina da ricamo Brother Innov-is NV880E e un iMac rosa, con i fili ordinati per colore alla parete. L’angolo retrogaming è fra le due, accanto alla finestra.' },
  neonata: { n: 'Stanza della neonata', m: '5,9 m²', at: 'bi1', yaw: 128, p: [1.0, 4.6], d: 'Lettino a sbarre lontano dalla finestra, con dentro solo il materasso. Poltrona a dondolo per allattare, fasciatoio con cassetti e palestrina in legno; sulla parete colline, luna e Orsa minore, in alto un sistema solare di feltro.' },
  corridoio: { n: 'Corridoio', m: '10,9 m²', at: 'co1', yaw: 8, p: [6.6, 5.0], d: 'Mensola lunga quasi cinque metri con luce sotto: robot, razzi e macchine fotografiche. Sopra, il codice Konami, un labirinto e l’attrattore di Lorenz.' },
  bagno: { n: 'Bagno', m: '4,5 m²', at: 'ba1', yaw: 62, p: [9.9, 6.95], d: 'Mobile in rovere con lavabo d’appoggio, specchio tondo retroilluminato e doccia in mosaico bianco con un cuore a pixel.' },
  attesa: { n: 'Sala d’attesa', m: '9 m²', at: 'at1', yaw: 335, p: [13.65, 5.2], s: 1, d: 'Due poltrone davanti alla boiserie, scaffale di giochi da tavolo e libri da sfogliare, angolo tisane. È cieca, quindi la luce è pensata anche per il giorno.' },
  wc: { n: 'Antibagno e WC', m: '2,4 m²', at: 'wc1', yaw: 40, p: [11.75, 7.2], s: 1, d: 'Lavabo con mensola in rovere e specchio ovale; il WC è un piccolo ambiente color argilla con un gatto a pixel.' },
  sedute: { n: 'Sala sedute', m: '18,7 m²', at: 'se4', yaw: 263, p: [15.85, 1.75], s: 1, d: 'Verso la finestra la zona gioco: tenda per leggere, trenino, tavolo della sabbia, lavagna e tavolino da disegno ad altezza di bambino. Verso l’ingresso la scrivania per i colloqui, con due sedie per i genitori.' }
};
const START = 'salotto';
/* riquadro della pianta (metri) */
const PLAN = { x0: -.6, x1: 18.5, y0: -2.6, y1: 8.5 };

const $ = id => document.getElementById(id), cv = $('c');
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), smooth = (a, b, x) => { x = clamp((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); };
const adiff = (a, b) => { let d = (a - b) % 360; if (d > 180) d -= 360; if (d < -180) d += 360; return d; };

/* ---------- grafo e percorsi ---------- */
const SOON = new Set([]); // punti non ancora pronti
for (const k of SOON) delete NODES[k];
for (const k in SEE) SEE[k] = SEE[k].filter(n => NODES[n]);
const NEXT = {}; for (const k in NODES) NEXT[k] = [];
function curve(pts) {               // spezzata -> curva morbida campionata per lunghezza
  for (let r = 0; r < 3 && pts.length > 2; r++) {
    const o = [pts[0]];
    for (let i = 0; i < pts.length - 1; i++) {
      const a = pts[i], b = pts[i + 1];
      if (i) o.push([a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25]);
      if (i < pts.length - 2) o.push([a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75]);
    }
    o.push(pts[pts.length - 1]); pts = o;
  }
  const L = [0]; for (let i = 1; i < pts.length; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  return { pts, L, len: L[L.length - 1] };
}
for (const [a, b, ...w] of EDGES) {
  if (!NODES[a] || !NODES[b]) continue;
  const A = NODES[a], B = NODES[b], p = [A, ...w, B].map(q => [q[0], q[1]]);
  NEXT[a].push({ to: b, c: curve(p), door: w[0] || null }); NEXT[b].push({ to: a, c: curve([...p].reverse()), door: w[w.length - 1] || null });
}
function along(c, s) {
  s = clamp(s, 0, c.len); let i = 1; while (i < c.L.length - 1 && c.L[i] < s) i++;
  const t = (s - c.L[i - 1]) / (c.L[i] - c.L[i - 1] || 1), a = c.pts[i - 1], b = c.pts[i];
  return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
}
function route(a, b) {              // percorso piu' corto fra due punti (Dijkstra, 19 nodi)
  const d = { [a]: 0 }, from = {}, todo = new Set(Object.keys(NODES));
  while (todo.size) {
    let u = null; for (const k of todo) if (d[k] !== undefined && (u === null || d[k] < d[u])) u = k;
    if (u === null || u === b) break; todo.delete(u);
    for (const e of NEXT[u]) { const n = d[u] + e.c.len; if (d[e.to] === undefined || n < d[e.to]) { d[e.to] = n; from[e.to] = u; } }
  }
  const r = []; for (let k = b; k !== a; k = from[k]) r.unshift(k); return r;
}

/* ---------- stato ---------- */
const S = { node: 'sa1', mode: 'd', pos: [9.95, 3.55], yaw: 252, pitch: -7, zoom: 1, tr: null, queue: [], v: 0, steer: true, end: null, fade: null, hold: false, vy: 0, vp: 0, rings: 1 };
const DRIFT = { on: !calm, t: 0 };
let prevNode = null;

/* ---------- WebGL ---------- */
let gl, P = {}, slots = [], lo = {}, depth = {}, geo = null, geoData = null, quad, POOL = (navigator.deviceMemory || 8) <= 4 ? 2 : 3, resScale = 1, W = 1, H = 1;
const FACE = ['px', 'nx', 'py', 'ny', 'pz', 'nz'], HD = 2048, LO = 256, DS = 512, DN = .08, DF = 60;
const FDIR = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]];
const HEAD = '#version 300 es\nprecision highp float;precision highp int;precision highp samplerCube;precision highp samplerCubeShadow;\n';
const CUBE = `
uniform samplerCube aH,aL,bH,bL; uniform float mA[6],mB[6]; uniform vec3 gA,gB; // gA,gB: adattamento dell'occhio fra i due punti
vec3 tone(vec3 c){c=1.-pow(1.-clamp(c,0.,1.),vec3(1.16));float l=dot(c,vec3(.2126,.7152,.0722));return mix(vec3(l),c,1.05);} // un filo piu' luminoso
int face(vec3 d){vec3 a=abs(d);return a.x>=a.y&&a.x>=a.z?(d.x>0.?0:1):a.y>=a.z?(d.y>0.?2:3):(d.z>0.?4:5);}
vec3 colA(vec3 d){float k=mA[face(d)];vec3 l=textureLod(aL,d,0.).rgb;return gA*(k>0.?mix(l,textureLod(aH,d,0.).rgb,k):l);}
vec3 colB(vec3 d){float k=mB[face(d)];vec3 l=textureLod(bL,d,0.).rgb;return gB*(k>0.?mix(l,textureLod(bH,d,0.).rgb,k):l);}
`;
const SRC = {
  sky: [`in vec2 q;out vec3 d;uniform mat3 cam;uniform vec2 tn;void main(){d=cam*vec3(q*tn,-1.);gl_Position=vec4(q,0.,1.);}`,
    CUBE + `in vec3 d;out vec4 o;uniform float s;uniform bool far;uniform vec3 eA,eB;uniform samplerCubeShadow aD,bD;
void main(){vec3 c;if(far){vec3 a=normalize(d)*400.+eA,b=normalize(d)*400.+eB; // l'esterno, solo da chi lo vede davvero
float wa=(texture(aD,vec4(a,.9995))+.01)*max(1.-s,.004),wb=(texture(bD,vec4(b,.9995))+.01)*max(s,.004);c=(wa*colA(a)+wb*colB(b))/(wa+wb);}
else{c=s<1.?colA(d):vec3(0.);if(s>0.)c=s<1.?mix(c,colB(d),s):colB(d);}o=vec4(tone(c),1.);}`],
  /* fotografie sferiche dei due punti proiettate sulla geometria, con controllo di visibilita' */
  mesh: [`in vec3 p;out vec3 w;uniform mat4 vp;invariant gl_Position;void main(){w=p;gl_Position=vp*vec4(p,1.);}`,
    CUBE + `in vec3 w;out vec4 o;uniform vec3 A,B;uniform float s;uniform samplerCubeShadow aD,bD;
float tap(samplerCubeShadow D,vec3 v,float z){float n=${DN},f=${DF}.;return texture(D,vec4(v,.5*((f+n)/(f-n)-2.*f*n/((f-n)*max(z,n)))+.5));}
/* x: il punto si vede da qui? y: lo stesso, scartando i bordi degli oggetti davanti */
vec2 vis(samplerCubeShadow D,vec3 v){vec3 a=abs(v);float m=max(a.x,max(a.y,a.z)),z=m*.99-.02,h=z-m*.012;vec3 t=normalize(cross(v,a.z<m*.9?vec3(0.,0.,1.):vec3(1.,0.,0.)))*m*.0055,u=normalize(cross(v,t))*m*.0055;
float c=tap(D,v,z);return vec2(c,c*tap(D,v+t+u,h)*tap(D,v-t+u,h)*tap(D,v+t-u,h)*tap(D,v-t-u,h));}
void main(){vec3 a=w-A,b=w-B;vec3 n=normalize(cross(dFdx(w),dFdy(w)));
vec2 va=vis(aD,a),vb=vis(bD,b);
float wa=(va.x*.02+va.y)*(.12+abs(dot(n,normalize(a))))*max(1.-s,.004),wb=(vb.x*.02+vb.y)*(.12+abs(dot(n,normalize(b))))*max(s,.004);
vec3 c=(wa*colA(a)+wb*colB(b))/max(wa+wb,1e-7);
float k=smoothstep(.05,.7,max(va.x,vb.x));
if(k<1.){vec3 q=mix(gA*textureLod(aL,a,4.5).rgb,gB*textureLod(bL,b,4.5).rgb,.15+.7*s);c=mix(q,c,k);}
o=vec4(tone(c),1.);}`],
  z: [`in vec3 p;uniform mat4 vp;invariant gl_Position;void main(){gl_Position=vp*vec4(p,1.);}`, `out vec4 o;void main(){o=vec4(1.);}`],
  ring: [`in vec2 q;out vec2 u;out vec3 w;uniform mat4 vp;uniform vec3 c;void main(){u=q;w=c+vec3(q*.34,0.);gl_Position=vp*vec4(w,1.);}`,
    `in vec2 u;in vec3 w;out vec4 o;uniform vec3 A;uniform float k,h;uniform samplerCubeShadow aD;uniform bool hasD;
float vis(vec3 v){vec3 a=abs(v);float z=max(a.x,max(a.y,a.z));z=z*.985-.03;float n=${DN},f=${DF}.;float d=(f+n)/(f-n)-2.*f*n/((f-n)*max(z,n));return texture(aD,vec4(v,d*.5+.5));}
void main(){float r=length(u),e=fwidth(r)*1.2;float ri=smoothstep(.52-e,.52+e,r)*(1.-smoothstep(.66-e,.66+e,r)),di=1.-smoothstep(.40-e,.40+e,r),sh=(1.-smoothstep(.5,1.,r))*.30;
float a=max(ri*.95,di*mix(.35,.9,h));vec3 c=vec3(1.);float al=a+sh*(1.-a);c*=a/max(al,1e-3);float v=hasD?vis(w-A):1.;o=vec4(c,al*k*v);}`]
};
function program([v, f]) {
  const p = gl.createProgram();
  for (const [t, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) {
    const h = gl.createShader(t); gl.shaderSource(h, HEAD + s); gl.compileShader(h);
    if (!gl.getShaderParameter(h, gl.COMPILE_STATUS) && !gl.isContextLost()) throw Error(gl.getShaderInfoLog(h)); gl.attachShader(p, h);
  }
  gl.bindAttribLocation(p, 0, 'p'); gl.bindAttribLocation(p, 0, 'q'); gl.linkProgram(p);
  if (!gl.getProgramParameter(p, gl.LINK_STATUS) && !gl.isContextLost()) throw Error(gl.getProgramInfoLog(p));
  const u = {}; for (let i = 0; i < gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i++) { const n = gl.getActiveUniform(p, i).name.replace('[0]', ''); u[n] = gl.getUniformLocation(p, n); }
  gl.useProgram(p); ['aH', 'aL', 'bH', 'bL', 'aD', 'bD'].forEach((n, i) => u[n] && gl.uniform1i(u[n], i)); return { p, u };
}
function cube(size, fmt, levels, filter) {
  const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE7); gl.bindTexture(gl.TEXTURE_CUBE_MAP, t); gl.texStorage2D(gl.TEXTURE_CUBE_MAP, levels, fmt, size, size);
  for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, levels > 1 ? gl.LINEAR_MIPMAP_LINEAR : filter], [gl.TEXTURE_MAG_FILTER, filter], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_CUBE_MAP, k, v);
  return t;
}
function setupGL() {
  gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
  P = {}; for (const k in SRC) P[k] = program(SRC[k]);
  slots = Array.from({ length: POOL }, () => ({ tex: cube(HD, gl.RGBA8, 1, gl.LINEAR), key: null, m: new Float32Array(6), up: [0, 0, 0, 0, 0, 0], used: 0 }));
  lo = {}; depth = {}; geo = null; queueUp.length = 0;
  quad = gl.createVertexArray(); gl.bindVertexArray(quad); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  gl.bindVertexArray(null);
  if (geoData) uploadGeo();
}
function uploadGeo() {
  const v = gl.createVertexArray(); gl.bindVertexArray(v);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, geoData.v, gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, geoData.i, gl.STATIC_DRAW); gl.bindVertexArray(null);
  geo = { vao: v, n: geoData.i.length, fb: gl.createFramebuffer() }; wake();
}

/* ---------- caricamento ---------- */
const blobs = new Map();
function blob(u) {
  if (!blobs.has(u)) {
    const get = n => fetch(u).then(r => { if (!r.ok) throw Error(r.status); return r.blob(); }).catch(e => { if (n) return new Promise(r => setTimeout(r, 700)).then(() => get(n - 1)); blobs.delete(u); throw e; });
    blobs.set(u, get(3));
  }
  return blobs.get(u);
}
const OPT = { premultiplyAlpha: 'none', colorSpaceConversion: 'none' };
async function bitmap(b, ...r) { try { return await createImageBitmap(b, ...r, OPT); } catch (e) { return createImageBitmap(b, ...r); } }
async function loadLo(key) {
  if (lo[key]) return lo[key].ready;
  const t = lo[key] = { tex: null }, g = gl;
  t.ready = (async () => {
    const b = await blob(`t/lo-${key}.webp`), im = await Promise.all(FACE.map((_, i) => bitmap(b, i * LO, 0, LO, LO)));
    const x = cube(LO, g.RGBA8, 9, g.LINEAR); im.forEach((m, i) => { g.texSubImage2D(g.TEXTURE_CUBE_MAP_POSITIVE_X + i, 0, 0, 0, g.RGBA, g.UNSIGNED_BYTE, m); m.close && m.close(); });
    g.generateMipmap(g.TEXTURE_CUBE_MAP); if (lo[key] === t) t.tex = x; wake();
  })();
  t.ready.catch(() => { if (lo[key] === t) delete lo[key]; }); return t.ready;
}
const queueUp = []; let decoding = 0; const queueDec = [];
const keyOf = (n, m = S.mode) => m + '-' + n;
function pinned() {
  const k = new Set([keyOf(S.node)]);
  if (S.tr) { k.add(keyOf(S.tr.a)); k.add(keyOf(S.tr.b)); }
  if (S.fade) k.add(S.fade.from + '-' + S.node); return k;
}
function wantHD(key, extra) {       // assegna una texture HD e mette in coda le sei facce, prima quelle inquadrate
  let s = slots.find(q => q.key === key);
  if (!s) {
    const pin = pinned(); if (extra) for (const q of slots) if (q.key && lookahead.has(q.key)) pin.add(q.key);
    s = slots.filter(q => !pin.has(q.key) || q.key === null).sort((a, b) => a.used - b.used)[0]; if (!s) return;
    s.key = key; s.m.fill(0); s.up.fill(0); s.asked = false;
  }
  s.used = performance.now(); if (s.asked) return; s.asked = true;
  const f = forward(), ord = [0, 1, 2, 3, 4, 5].sort((a, b) => dot(FDIR[b], f) - dot(FDIR[a], f));
  for (const i of ord) queueDec.push({ s, key, i, u: `t/${key}-${FACE[i]}.webp`, extra }); pump();
}
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
function pump() {
  queueDec.sort((a, b) => !!a.extra - !!b.extra);
  while (decoding < 3 && queueDec.length) {
    const j = queueDec.shift(); if (j.s.key !== j.key) continue; decoding++;
    blob(j.u).then(b => j.s.key === j.key ? bitmap(b) : null).then(im => { if (im) { queueUp.push({ ...j, im }); wake(); } }).catch(() => { if (j.s.key === j.key) j.s.asked = false; }).finally(() => { decoding--; pump(); });
  }
}
function uploadOne() {              // una faccia per fotogramma: nessuno scatto
  while (queueUp.length) {
    const j = queueUp.shift(); if (j.s.key !== j.key || !slots.includes(j.s)) { j.im.close && j.im.close(); continue; }
    gl.activeTexture(gl.TEXTURE7); gl.bindTexture(gl.TEXTURE_CUBE_MAP, j.s.tex); gl.texSubImage2D(gl.TEXTURE_CUBE_MAP_POSITIVE_X + j.i, 0, 0, 0, gl.RGBA, gl.UNSIGNED_BYTE, j.im); j.im.close && j.im.close(); j.s.up[j.i] = 1; return true;
  }
}
let lookahead = new Set(), idleT = 0;
function onRest() {                 // da fermi: carica qui in HD, poi prepara i vicini
  wantHD(keyOf(S.node)); clearTimeout(idleT);
  const near = NEXT[S.node].map(e => e.to);
  Promise.allSettled([loadLo(keyOf(S.node)), ...near.map(n => loadLo(keyOf(n)))]);
  const net = navigator.connection; if (net && (net.saveData || /2g|3g/.test(net.effectiveType || ''))) return;
  const here = S.node, m = S.mode;
  idleT = setTimeout(async function step() {
    if (S.node !== here || S.mode !== m || S.tr) return;
    const s = slots.find(q => q.key === keyOf(here)); if (!s || s.up.some(x => !x)) { idleT = setTimeout(step, 250); return; }
    const best = ahead(here, S.yaw) || NEXT[here][0], order = [best.to, ...near.filter(n => n !== best.to)];
    if (POOL > 2) { lookahead = new Set([keyOf(best.to)]); wantHD(keyOf(best.to), true); }
    for (const n of order) for (const f of FACE) { if (S.node !== here || S.mode !== m) return; try { await blob(`t/${keyOf(n)}-${f}.webp`); } catch (e) { return; } }
  }, 350);
}
async function loadGeo() {
  const j = await (await fetch('geo.json')).json(), raw = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
  let b = raw(j.i), k = 0; const rd = () => { let r = 0, s = 0, c; do { c = b[k++]; r |= (c & 127) << s; s += 7; } while (c & 128); return r >>> 0; };
  const I = new Uint32Array(j.nt * 3); let hw = 0;
  for (let i = 0; i < I.length; i++) { const d = rd(); I[i] = d ? hw - d : hw++; if (i % 150000 === 149999) await new Promise(r => setTimeout(r)); }
  b = raw(j.v); k = 0; const V = new Float32Array(j.nv * 3);
  for (let c = 0; c < 3; c++) { let p = 0; for (let i = 0; i < j.nv; i++) { const z = rd(); p += (z >>> 1) ^ -(z & 1); V[i * 3 + c] = p * j.q + j.o[c]; } await new Promise(r => setTimeout(r)); }
  const g = {}; for (const k in j.g || {}) { g[k] = j.g[k]; g[k.slice(3) + k.slice(0, 3)] = { d: j.g[k].d.map(v => 1 / v), e: j.g[k].e.map(v => 1 / v) }; }
  geoData = { v: V, i: I, g }; uploadGeo();
}

/* ---------- matrici ---------- */
function forward(yaw = S.yaw, pitch = S.pitch) { const y = yaw * D2R, p = pitch * D2R; return [Math.cos(y) * Math.cos(p), Math.sin(y) * Math.cos(p), Math.sin(p)]; }
function basis() { const f = forward(), y = S.yaw * D2R, r = [Math.sin(y), -Math.cos(y), 0], u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]; return { r, u, f }; }
function viewProj({ r, u, f }, e, tx, ty, n, F) { // proiezione * vista, per colonne
  const a = 1 / tx, b = 1 / ty, c = -(F + n) / (F - n), d = -2 * F * n / (F - n), m = new Float32Array(16), er = -dot(r, e), eu = -dot(u, e), ef = dot(f, e);
  for (let i = 0; i < 3; i++) { m[i * 4] = a * r[i]; m[i * 4 + 1] = b * u[i]; m[i * 4 + 2] = -c * f[i]; m[i * 4 + 3] = f[i]; }
  m[12] = a * er; m[13] = b * eu; m[14] = c * ef + d; m[15] = -ef; return m;
}
function tans() { const a = W / H, v = a >= 1.6 ? 60 : a >= 1 ? 72 - (a - 1) * 20 : 72 + (1 - a) * 34, t = Math.tan(v * D2R / 2) * S.zoom; return [t * a, t]; }

/* ---------- profondita' vista da ogni punto (una faccia alla volta) ---------- */
const CUBECAM = [[[0, 0, -1], [0, -1, 0], [1, 0, 0]], [[0, 0, 1], [0, -1, 0], [-1, 0, 0]], [[1, 0, 0], [0, 0, 1], [0, 1, 0]], [[1, 0, 0], [0, 0, -1], [0, -1, 0]], [[1, 0, 0], [0, -1, 0], [0, 0, 1]], [[-1, 0, 0], [0, -1, 0], [0, 0, -1]]];
function depthFaces(n, max) {
  if (!geo) return false;
  let d = depth[n];
  if (!d) {
    d = depth[n] = { tex: cube(DS, gl.DEPTH_COMPONENT16, 1, gl.LINEAR), k: 0 };
    gl.texParameteri(gl.TEXTURE_CUBE_MAP, gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE); gl.texParameteri(gl.TEXTURE_CUBE_MAP, gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL);
  }
  if (d.k > 5) return true;
  gl.bindFramebuffer(gl.FRAMEBUFFER, geo.fb); gl.viewport(0, 0, DS, DS); gl.useProgram(P.z.p); gl.bindVertexArray(geo.vao); gl.enable(gl.DEPTH_TEST); gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(1.5, 2);
  const e = [NODES[n][0], NODES[n][1], EYE];
  while (d.k < 6 && max-- > 0) {
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_CUBE_MAP_POSITIVE_X + d.k, d.tex, 0); gl.drawBuffers([gl.NONE]); gl.clear(gl.DEPTH_BUFFER_BIT);
    const [r, u, f] = CUBECAM[d.k]; gl.uniformMatrix4fv(P.z.u.vp, false, viewProj({ r, u, f }, e, 1, 1, DN, DF)); gl.drawElements(gl.TRIANGLES, geo.n, gl.UNSIGNED_INT, 0); d.k++;
  }
  gl.disable(gl.POLYGON_OFFSET_FILL); gl.bindFramebuffer(gl.FRAMEBUFFER, null); return d.k > 5;
}
function depthIdle() {
  const seen = new Set([S.node]), q = [S.node];
  while (q.length) { const n = q.shift(); if (!depth[n] || depth[n].k < 6) { depthFaces(n, 1); return true; } for (const e of NEXT[n]) if (!seen.has(e.to)) { seen.add(e.to); q.push(e.to); } }
  return false;
}

/* ---------- disegno ---------- */
const ZERO = new Float32Array(6);
function bindView(pr, key, h) {     // h=0 -> A, h=2 -> B
  const s = slots.find(q => q.key === key), l = lo[key]; if (s) s.used = performance.now();
  gl.activeTexture(gl.TEXTURE0 + h); gl.bindTexture(gl.TEXTURE_CUBE_MAP, s ? s.tex : slots[0].tex); gl.activeTexture(gl.TEXTURE1 + h); gl.bindTexture(gl.TEXTURE_CUBE_MAP, l && l.tex || null);
  gl.uniform1fv(pr.u[h ? 'mB' : 'mA'], s ? s.m : ZERO); return !!(l && l.tex);
}
function draw() {
  const B = basis(), [tx, ty] = tans(), e = [S.pos[0], S.pos[1], EYE], vp = viewProj(B, e, tx, ty, .03, 90);
  let a = keyOf(S.node), b = a, s = 0;
  if (S.tr) { a = keyOf(S.tr.a); b = keyOf(S.tr.b); s = smooth(.12, .88, S.tr.s / S.tr.c.len); if (!lo[b] || !lo[b].tex) s = 0; }
  else if (S.fade) { a = S.fade.from + '-' + S.node; s = smooth(0, 1, S.fade.t); }
  let g = S.tr && geoData && geoData.g[S.tr.a + S.tr.b]; g = g ? g[S.mode] : [1, 1, 1];
  const gains = p => { gl.uniform3f(p.u.gA, ...g.map(v => Math.pow(v, s))); gl.uniform3f(p.u.gB, ...g.map(v => Math.pow(v, s - 1))); };
  gl.viewport(0, 0, cv.width, cv.height); gl.disable(gl.BLEND); gl.disable(gl.DEPTH_TEST);
  const deep = !!(S.tr && geo && depthFaces(S.tr.a, 6) & depthFaces(S.tr.b, 6)); gl.viewport(0, 0, cv.width, cv.height); gl.disable(gl.DEPTH_TEST);
  const bindDepth = () => { gl.activeTexture(gl.TEXTURE4); gl.bindTexture(gl.TEXTURE_CUBE_MAP, deep ? depth[S.tr.a].tex : dummyDepth()); gl.activeTexture(gl.TEXTURE5); gl.bindTexture(gl.TEXTURE_CUBE_MAP, deep ? depth[S.tr.b].tex : dummyDepth()); };
  gl.useProgram(P.sky.p); bindDepth(); gl.uniform1i(P.sky.u.far, deep ? 1 : 0);
  if (deep) for (const [u, n] of [['eA', S.tr.a], ['eB', S.tr.b]]) gl.uniform3f(P.sky.u[u], S.pos[0] - NODES[n][0], S.pos[1] - NODES[n][1], 0);
  bindView(P.sky, a, 0); bindView(P.sky, b, 2); gains(P.sky); gl.uniform1f(P.sky.u.s, s);
  gl.uniformMatrix3fv(P.sky.u.cam, false, [...B.r, ...B.u, -B.f[0], -B.f[1], -B.f[2]]); gl.uniform2f(P.sky.u.tn, tx, ty); gl.bindVertexArray(quad); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  if (deep) {
    const A = NODES[S.tr.a], Z = NODES[S.tr.b], p = P.mesh; gl.enable(gl.DEPTH_TEST); gl.clear(gl.DEPTH_BUFFER_BIT);
    gl.bindVertexArray(geo.vao); gl.useProgram(P.z.p); gl.uniformMatrix4fv(P.z.u.vp, false, vp); gl.colorMask(false, false, false, false); gl.drawElements(gl.TRIANGLES, geo.n, gl.UNSIGNED_INT, 0); // prima solo la profondita': ogni pixel si colora una volta
    gl.colorMask(true, true, true, true); gl.depthFunc(gl.LEQUAL); gl.useProgram(p.p); gains(p);
    bindView(p, a, 0); bindView(p, b, 2); bindDepth();
    gl.uniform3f(p.u.A, A[0], A[1], EYE); gl.uniform3f(p.u.B, Z[0], Z[1], EYE); gl.uniform1f(p.u.s, s); gl.uniformMatrix4fv(p.u.vp, false, vp);
    gl.bindVertexArray(geo.vao); gl.drawElements(gl.TRIANGLES, geo.n, gl.UNSIGNED_INT, 0);
  }
  if (S.rings > .01) {
    const p = P.ring, d = depth[S.node]; gl.useProgram(p.p); gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.disable(gl.DEPTH_TEST); gl.bindVertexArray(quad);
    const ok = d && d.k > 5; gl.activeTexture(gl.TEXTURE4); gl.bindTexture(gl.TEXTURE_CUBE_MAP, ok ? d.tex : dummyDepth()); gl.uniform1i(p.u.hasD, ok ? 1 : 0);
    gl.uniform3f(p.u.A, NODES[S.node][0], NODES[S.node][1], EYE); gl.uniformMatrix4fv(p.u.vp, false, vp);
    for (const n of around) { gl.uniform3f(p.u.c, NODES[n][0], NODES[n][1], .03); gl.uniform1f(p.u.k, S.rings); gl.uniform1f(p.u.h, n === hover ? 1 : 0); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); }
  }
  gl.bindVertexArray(null); tags(vp);
}
let dd = null; function dummyDepth() { if (!dd || dd.g !== gl) { dd = { g: gl, t: cube(1, gl.DEPTH_COMPONENT16, 1, gl.NEAREST) }; gl.texParameteri(gl.TEXTURE_CUBE_MAP, gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE); gl.activeTexture(gl.TEXTURE4); } return dd.t; }

/* ---------- punti cliccabili ed etichette delle porte ---------- */
let around = [], hover = null, tagEls = [];
function arrive() {
  around = SEE[S.node];
  $('tags').textContent = ''; tagEls = [];
  const here = NODES[S.node][2], done = new Set([here]);
  for (const e of NEXT[S.node]) {
    const r = NODES[e.to][2]; if (done.has(r)) continue; done.add(r); const el = document.createElement('button'), sp = document.createElement('span'); el.className = 'tag'; sp.textContent = ROOMS[r].n; el.append(sp);
    el.onclick = () => { S.end = null; walkTo(e.to); }; $('tags').append(el); const p = e.door || NODES[e.to]; tagEls.push({ el, p: [p[0], p[1], 1.18] });
  }
  roomInfo(here);
}
let shown = null;
function roomInfo(r) {
  if (shown === r) return; shown = r; const R = ROOMS[r]; $('rn').textContent = R.n; $('rm').textContent = R.m; $('rd').textContent = R.d; $('live').textContent = R.n;
  document.querySelectorAll('#big button').forEach(b => b.setAttribute('aria-current', b.dataset.r === r)); try { history.replaceState(null, '', '#' + r); } catch (e) { }
}
function project(vp, p) { const x = vp[0] * p[0] + vp[4] * p[1] + vp[8] * p[2] + vp[12], y = vp[1] * p[0] + vp[5] * p[1] + vp[9] * p[2] + vp[13], w = vp[3] * p[0] + vp[7] * p[1] + vp[11] * p[2] + vp[15]; return w > .05 ? [(x / w * .5 + .5) * W, (.5 - y / w * .5) * H, w] : null; }
function tags(vp) {
  const busy = S.tr || S.rings < .5;
  for (const t of tagEls) {
    const q = busy ? null : project(vp, t.p), on = !!q && q[0] > 10 && q[0] < W - 10 && q[1] > 90 && q[1] < H - 60; t.el.classList.toggle('on', on); t.el.tabIndex = on ? 0 : -1;
    if (on) { t.w = t.w || t.el.offsetWidth; t.el.style.transform = `translate3d(${clamp(q[0] - t.w / 2, 8, W - t.w - 8).toFixed(1)}px,${(q[1] - 22).toFixed(1)}px,0)`; }
  }
  lastVP = vp;
}
let lastVP = null;
const bearing = (n, e) => { const p = NODES[n], q = e.door || NODES[e.to]; return Math.atan2(q[1] - p[1], q[0] - p[0]) / D2R; };
function ahead(n, yaw, not, lim = 62) { let b = null, s = lim; for (const e of NEXT[n]) { if (e.to === not) continue; const d = Math.abs(adiff(bearing(n, e), yaw)); if (d < s) { s = d; b = e; } } return b; }
function ringAt(x, y) { let b = null, s = 46; if (lastVP && !S.tr) for (const n of around) { const q = project(lastVP, [NODES[n][0], NODES[n][1], .03]); if (q) { const d = Math.hypot(q[0] - x, (q[1] - y) * 1.3); if (d < s) { s = d; b = n; } } } return b; }

/* ---------- camminare ---------- */
function walkTo(n, end) {
  hideHint(); DRIFT.on = false; const from = S.tr ? S.tr.b : S.node; S.queue = n === from ? [] : route(from, n); S.end = end || null; S.steer = true;
  if (!S.tr) { if (S.queue.length) hop(); else if (end) turnTo(end); } wake();
}
function hop() {
  const a = S.node, b = S.queue.shift(), e = NEXT[a].find(q => q.to === b); S.fade = null; prevNode = a; S.tr = { a, b, c: e.c, s: 0 };
  if (!S.queue.length && S.end === null && S.steer && !S.hold) S.end = facing(a, b);
  loadLo(keyOf(b)).catch(() => { if (S.tr && S.tr.b === b) { S.tr = null; S.queue = []; S.end = null; S.v = 0; S.pos = NODES[a].slice(0, 2); arrive(); wake(); } }); // rete assente: si torna indietro
  wantHD(keyOf(b)); if (S.queue[0]) loadLo(keyOf(S.queue[0])).catch(() => { });
}
function facing(a, b) {              // arrivando, lo sguardo va verso la stanza e non contro il muro
  const c = NEXT[a].find(e => e.to === b).c, n = c.pts.length, h = Math.atan2(c.pts[n - 1][1] - c.pts[n - 2][1], c.pts[n - 1][0] - c.pts[n - 2][0]) / D2R, R = ROOMS[NODES[b][2]];
  if (R.at === b && Math.abs(adiff(R.yaw, h)) < 115) return R.yaw; const e = ahead(b, h, a, 75); return e ? bearing(b, e) : null;
}
let turn = null; function turnTo(yaw, pitch = -6) { turn = { yaw, pitch }; wake(); }
let frozen = false; // solo per le prove: ferma il cammino a meta' strada
function step(dt) {
  let busy = false; if (frozen) return false;
  if (S.tr) {
    busy = true; let left = S.tr.c.len - S.tr.s; let k = S.tr.b; for (const n of S.queue) { left += NEXT[k].find(e => e.to === n).c.len; k = n; }
    if (S.hold && !S.queue.length && S.tr.s > S.tr.c.len * .35) { const e = ahead(S.tr.b, S.yaw, S.tr.a, 55); if (e) { S.queue.push(e.to); left += e.c.len; loadLo(keyOf(e.to)).catch(() => { }); } }
    const ready = lo[keyOf(S.tr.b)] && lo[keyOf(S.tr.b)].tex, vmax = calm ? 9 : left > 5 ? 3 : 1.75; S.v = Math.min(S.v + 3 * dt, vmax, Math.sqrt(2 * 2.4 * left) + .06); if (!ready && S.tr.s > S.tr.c.len * .1) S.v = 0;
    S.tr.s += S.v * dt;
    while (S.tr && S.tr.s >= S.tr.c.len - 1e-3) {
      const over = S.tr.s - S.tr.c.len; S.node = S.tr.b; S.tr = null;
      if (S.queue.length) { hop(); S.tr.s = Math.min(over, S.tr.c.len * .5); roomInfo(NODES[S.node][2]); } else { S.v = 0; S.pos = NODES[S.node].slice(0, 2); arrive(); onRest(); }
    }
    if (S.tr) {
      S.pos = along(S.tr.c, S.tr.s);
      if (S.steer && !drag) {
        const u = S.tr.s / S.tr.c.len, q = along(S.tr.c, S.tr.s + .55), r = along(S.tr.c, S.tr.s - .15); let y = Math.atan2(q[1] - r[1], q[0] - r[0]) / D2R, w = 3.4;
        if (!S.queue.length && S.end !== null && u > .35) { y = S.end; w = 3; }
        S.yaw += adiff(y, S.yaw) * (1 - Math.exp(-dt * w)); S.pitch += (-6 - S.pitch) * (1 - Math.exp(-dt * 1.5));
      }
    } else if (S.end !== null && S.steer) { turnTo(S.end); S.end = null; }
  }
  if (turn) { const d = adiff(turn.yaw, S.yaw), p = turn.pitch - S.pitch, k = calm ? 1 : 1 - Math.exp(-dt * 4); S.yaw += d * k; S.pitch += p * k; if (Math.abs(d) < .15 && Math.abs(p) < .15) turn = null; busy = true; }
  if (S.fade) { S.fade.t += dt / (calm ? .15 : .7); if (S.fade.t >= 1) S.fade = null; busy = true; }
  if (!drag && (Math.abs(S.vy) > .5 || Math.abs(S.vp) > .5)) { S.yaw += S.vy * dt; S.pitch = clamp(S.pitch + S.vp * dt, -85, 85); const k = Math.exp(-dt * 4.5); S.vy *= k; S.vp *= k; busy = true; }
  if (keys.size && !S.tr || keys.size && turnKeys()) { const t = turnKeys(); if (t) { S.steer = false; turn = null; S.yaw += t * 78 * dt; busy = true; } }
  if (DRIFT.on) { DRIFT.t += dt; S.yaw += Math.cos(DRIFT.t * .33) * 1.5 * dt; busy = true; if (DRIFT.t > 24) DRIFT.on = false; }
  const rt = S.tr ? 0 : 1; if (S.rings !== rt) { S.rings = clamp(S.rings + (rt ? dt * 4 : -dt * 7), 0, 1); busy = true; }
  for (const s of slots) for (let i = 0; i < 6; i++) if (s.up[i] && s.m[i] < 1) { s.m[i] = Math.min(1, s.m[i] + dt * 5); busy = true; }
  return busy;
}

/* ---------- ciclo ---------- */
let raf = 0, last = 0, slow = 0, cnt = 0;
function wake() { if (!raf && gl) { raf = requestAnimationFrame(frame); } }
function frame(t) {
  raf = 0; if (gl.isContextLost()) return; const gap = t - last, dt = clamp(gap / 1000, .001, .05); last = t;
  const up = uploadOne(), busy = step(gap > 300 ? .016 : dt); draw(); marker(); progress();
  let more = false; if (!S.tr && geo && !up) more = depthIdle();
  if (S.tr && gap < 300) { slow += gap; if (++cnt === 24) { if (slow / cnt > 24 && resScale > .55) { resScale *= .8; size(); } slow = cnt = 0; } }
  if (busy || up || more || drag || keys.size || queueUp.length) wake();
}
function size() {
  W = cv.clientWidth || innerWidth; H = cv.clientHeight || innerHeight; const d = Math.min(devicePixelRatio || 1, 2) * resScale, w = Math.max(1, Math.round(W * d)), h = Math.max(1, Math.round(H * d));
  if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; } for (const t of tagEls) t.w = 0; wake();
}
function progress() { const s = slots.find(q => q.key === keyOf(S.node)), n = s ? s.up.reduce((a, b) => a + b, 0) : 0, b = $('bar'); b.style.transform = `scaleX(${(n + .4) / 6.4})`; b.style.opacity = n > 5 || S.tr ? 0 : 1; }
let mk = ''; function marker() {
  const l = ((S.pos[1] - PLAN.y0) / (PLAN.y1 - PLAN.y0) * 100).toFixed(1), t = ((S.pos[0] - PLAN.x0) / (PLAN.x1 - PLAN.x0) * 100).toFixed(1), r = (180 - S.yaw).toFixed(0), k = l + t + r; if (k === mk) return; mk = k;
  for (const e of [$('me1'), $('me2')]) { e.style.left = l + '%'; e.style.top = t + '%'; e.style.transform = `rotate(${r}deg)`; }
}

/* ---------- comandi ---------- */
const ptr = new Map(); let drag = false, moved = 0, pinch = 0, tDown = 0, hinted = false; const keys = new Set();
function hideHint() { if (!hinted) { hinted = true; $('hint').classList.add('off'); try { localStorage.setItem('casa-hint', '1'); } catch (e) { } } }
cv.addEventListener('pointerdown', e => {
  cv.focus({ preventScroll: true }); try { cv.setPointerCapture(e.pointerId); } catch (x) { } ptr.set(e.pointerId, [e.clientX, e.clientY]); DRIFT.on = false; turn = null; S.vy = S.vp = 0;
  if (ptr.size === 1) { drag = true; moved = 0; tDown = e.timeStamp; cv.classList.add('drag'); lastMove = e.timeStamp; } else pinch = spread(); wake();
});
const spread = () => { const [a, b] = [...ptr.values()]; return Math.hypot(a[0] - b[0], a[1] - b[1]) || 1; }; let lastMove = 0;
cv.addEventListener('pointermove', e => {
  const p = ptr.get(e.pointerId);
  if (!p) { const h = ringAt(e.clientX, e.clientY); if (h !== hover) { hover = h; cv.classList.toggle('hit', !!h); wake(); } return; }
  const dx = e.clientX - p[0], dy = e.clientY - p[1]; p[0] = e.clientX; p[1] = e.clientY;
  if (ptr.size > 1) { const d = spread(); S.zoom = clamp(S.zoom * pinch / d, .38, 1.2); pinch = d; moved = 99; wake(); return; }
  moved += Math.abs(dx) + Math.abs(dy); if (moved < 6) return; hideHint(); S.steer = false; S.end = null;
  const k = 2 * Math.atan(tans()[1]) / D2R / H * (e.pointerType === 'mouse' ? 1.15 : 1.1), y = dx * k, q = dy * k, t = Math.max(4, e.timeStamp - lastMove) / 1000; lastMove = e.timeStamp;
  S.yaw += y; S.pitch = clamp(S.pitch + q, -85, 85); S.vy = S.vy * .6 + y / t * .4; S.vp = S.vp * .6 + q / t * .4; wake();
});
function up(e) {
  if (!ptr.delete(e.pointerId)) return; if (ptr.size) return; drag = false; cv.classList.remove('drag');
  if (e.timeStamp - lastMove > 90 || calm) S.vy = S.vp = 0; S.vy = clamp(S.vy, -260, 260); S.vp = clamp(S.vp, -160, 160);
  if (e.type === 'pointerup' && moved < 6 && e.timeStamp - tDown < 500) tap(e.clientX, e.clientY); wake();
}
cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
function tap(x, y) {
  S.vy = S.vp = 0; const r = ringAt(x, y); if (r) { walkTo(r); return; }
  const B = basis(), [tx, ty] = tans(), a = (x / W * 2 - 1) * tx, b = (1 - y / H * 2) * ty, d = [0, 1, 2].map(i => B.f[i] + B.r[i] * a + B.u[i] * b), yaw = Math.atan2(d[1], d[0]) / D2R, from = S.tr ? S.tr.b : S.node;
  const far = d[2] < -.02 ? Math.min(6, -EYE / d[2] * Math.hypot(d[0], d[1])) : 6; let best = null, s = 1;
  for (const e of NEXT[from]) {
    const q = e.door || NODES[e.to], L = Math.hypot(q[0] - NODES[from][0], q[1] - NODES[from][1]), v = Math.abs(adiff(bearing(from, e), yaw)) / 48 + Math.max(0, L * .45 - far) * .8; if (v < s) { s = v; best = e.to; }
  }
  if (best) walkTo(best);
}
cv.addEventListener('wheel', e => { e.preventDefault(); S.zoom = clamp(S.zoom * Math.exp(e.deltaY * .0012), .38, 1.2); wake(); }, { passive: false });
const turnKeys = () => (keys.has('ArrowLeft') || keys.has('q') ? 1 : 0) - (keys.has('ArrowRight') || keys.has('e') ? 1 : 0);
function go(dir) { if (S.tr) return; const e = ahead(S.node, S.yaw + dir, null, 60); if (!e) return; const y = S.yaw; S.end = null; walkTo(e.to); if (dir) { S.steer = false; S.end = null; S.yaw = y; } }
addEventListener('keydown', e => {
  if (e.metaKey || e.ctrlKey || e.altKey) return; if ($('plan').classList.contains('on')) { if (e.key === 'Escape') plan(false); return; } if (e.target.closest('button') && (e.key === 'Enter' || e.key === ' ')) return;
  const k = e.key.length === 1 ? e.key.toLowerCase() : e.key; if (!['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'w', 'a', 's', 'd', 'q', 'e', 'm', 'l'].includes(k)) return; e.preventDefault(); DRIFT.on = false; hideHint();
  if (k === 'm') { plan(true); return; } if (k === 'l') { light(S.mode === 'd' ? 'e' : 'd'); return; } if (keys.has(k)) return; keys.add(k);
  if (k === 'ArrowUp' || k === 'w') { S.hold = true; go(0); } else if (k === 'ArrowDown' || k === 's') go(180); else if (k === 'a') go(90); else if (k === 'd') go(-90); wake();
});
addEventListener('keyup', e => { const k = e.key.length === 1 ? e.key.toLowerCase() : e.key; keys.delete(k); if (k === 'ArrowUp' || k === 'w') S.hold = false; });
addEventListener('blur', () => { keys.clear(); S.hold = false; });
const wb = $('walk'), stop = () => { S.hold = false; };
wb.addEventListener('pointerdown', e => { e.preventDefault(); try { wb.setPointerCapture(e.pointerId); } catch (x) { } S.hold = true; hideHint(); DRIFT.on = false; if (!S.tr) { if (ahead(S.node, S.yaw)) go(0); else turnTo(bearing(S.node, ahead(S.node, S.yaw, null, 181))); } });
['pointerup', 'pointercancel', 'lostpointercapture'].forEach(t => wb.addEventListener(t, stop)); wb.addEventListener('contextmenu', e => e.preventDefault());
wb.addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && !e.repeat) { e.preventDefault(); if (ahead(S.node, S.yaw)) go(0); else turnTo(bearing(S.node, ahead(S.node, S.yaw, null, 181))); } });
async function light(m) {
  if (S.mode === m || S.tr) return; $('day').setAttribute('aria-pressed', m === 'd'); $('eve').setAttribute('aria-pressed', m === 'e'); const n = S.node, from = S.mode;
  try { await loadLo(m + '-' + n); } catch (e) { $('day').setAttribute('aria-pressed', from === 'd'); $('eve').setAttribute('aria-pressed', from === 'e'); return; }
  if (S.tr || S.node !== n) { S.mode = m; if (S.tr) { loadLo(keyOf(S.tr.a)); loadLo(keyOf(S.tr.b)); wantHD(keyOf(S.tr.b)); } else onRest(); wake(); return; }
  S.fade = { from, t: 0 }; S.mode = m; onRest(); try { localStorage.setItem('casa-luce', m); } catch (e) { } wake();
}
$('day').onclick = () => light('d'); $('eve').onclick = () => light('e');
$('room').onclick = () => { const b = $('room'); b.setAttribute('aria-expanded', b.getAttribute('aria-expanded') !== 'true'); };
let back = null; function plan(on) { $('plan').classList.toggle('on', on); if (on) { back = document.activeElement; $('close').focus(); } else if (back) back.focus({ preventScroll: true }); }
$('map').onclick = () => plan(true); $('close').onclick = () => plan(false);
$('big').style.setProperty('--ar', (PLAN.y1 - PLAN.y0) / (PLAN.x1 - PLAN.x0));
for (const r in ROOMS) {
  const R = ROOMS[r], b = document.createElement('button'), s = document.createElement('span'); s.textContent = R.n; b.append(s); b.dataset.r = r; if (R.s) b.className = 's';
  b.style.left = (R.p[1] - PLAN.y0) / (PLAN.y1 - PLAN.y0) * 100 + '%'; b.style.top = (R.p[0] - PLAN.x0) / (PLAN.x1 - PLAN.x0) * 100 + '%'; b.disabled = !NODES[R.at]; if (b.disabled) b.title = 'In arrivo'; b.onclick = () => { plan(false); visit(r); }; $('big').append(b);
}
function visit(r) { const R = ROOMS[r]; walkTo(R.at, R.yaw); }
for (const e of [$('me1'), $('me2')]) e.innerHTML = '<svg viewBox="-28 -28 56 56"><path d="M0 0-14-24A28 28 0 0 1 14-24Z" fill="#e2502f" opacity=".45"/><circle r="6" fill="#e2502f" stroke="#fff" stroke-width="2.4"/></svg>';
addEventListener('hashchange', () => { const r = location.hash.slice(1); if (ROOMS[r] && NODES[ROOMS[r].at] && r !== shown) visit(r); });

/* ---------- avvio ---------- */
function font() { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap'; document.head.append(l); }
async function start() {
  gl = cv.getContext('webgl2', { alpha: false, antialias: true, depth: true, powerPreference: 'high-performance' });
  if (!gl) { $('err').style.display = 'grid'; return; }
  try { if (localStorage.getItem('casa-hint')) { hinted = true; $('hint').classList.add('off'); } if (localStorage.getItem('casa-luce') === 'e') { S.mode = 'e'; $('day').setAttribute('aria-pressed', false); $('eve').setAttribute('aria-pressed', true); } } catch (e) { }
  const h = ROOMS[location.hash.slice(1)] && NODES[ROOMS[location.hash.slice(1)].at] ? location.hash.slice(1) : START; S.node = ROOMS[h].at; S.yaw = ROOMS[h].yaw; S.pos = NODES[S.node].slice(0, 2);
  cv.addEventListener('webglcontextlost', e => { e.preventDefault(); cancelAnimationFrame(raf); raf = 0; });
  cv.addEventListener('webglcontextrestored', () => { POOL = 2; resScale = Math.min(resScale, .8); S.tr = null; S.queue = []; S.pos = NODES[S.node].slice(0, 2); setupGL(); size(); arrive(); onRest(); });
  setupGL(); new ResizeObserver(size).observe(cv); size(); arrive();
  const first = loadLo(keyOf(S.node)); wantHD(keyOf(S.node));
  try { await first; } catch (e) { } font(); wake(); onRest();
  loadGeo().catch(() => setTimeout(() => loadGeo().catch(() => { }), 3000));
  for (const n of Object.keys(NODES)) { try { await loadLo(keyOf(n)); } catch (e) { } }
}
window.casa = { S, wake, near: n => { const e = NEXT[n][0]; return { to: e.to, yaw: bearing(n, e) }; }, N: NODES, hd: n => { loadLo(keyOf(n)); wantHD(keyOf(n), false); }, reset: () => { S.tr = null; S.queue = []; arrive(); onRest(); wake(); },
  pose: (b, u) => { const a = S.tr ? S.tr.a : S.node, c = NEXT[a].find(e => e.to === b).c; S.tr = { a, b, c, s: c.len * u }; S.pos = along(c, c.len * u); S.rings = 0; frozen = true; draw(); marker(); }, visit, walkTo, light, slots: () => slots, ready: () => ({ geo: !!geo, depth: Object.values(depth).filter(d => d.k > 5).length, lo: Object.values(lo).filter(l => l.tex).length, hd: slots.map(s => [s.key, s.up.join('')]) }) };
start();
}
