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
  salotto: { n: 'Salotto', m: '13,4 m²', at: 'sa1', yaw: 252, p: [9.2, 2.1], d: 'Divano in bouclé su base di rovere, boiserie a listelli dietro la TV e lampade di carta. Una poltrona da orsetto, un capibara e un onigiri di peluche; scacchiera sul tavolino e balcone con vista sui tetti.', k: 'Divano rosa cicciotto, tappeto scozzese, tende a quadretti e lampade di carta. Una poltrona da orsetto, un capibara e un onigiri di peluche; dal balcone si vedono tetti, cupola e colline di pasta modellabile.' },
  cucina: { n: 'Cucina', m: '14,5 m²', at: 'cu2', yaw: 62, p: [12.35, 1.3], d: 'Fronti neri, piano effetto cemento e colonne in rovere. Tavolo tondo con panca imbottita sotto un lampadario a forma di dado da venti; tazze con le orecchie da gatto e un poster di sushi sorridenti.', k: 'Fronti corallo, piastrelle bianche e rosa, colonne color panna e sedie con il cuscino a margherita. Tavolo tondo con panca imbottita sotto un lampadario a forma di dado da venti; tazze con le orecchie da gatto e un poster di sushi sorridenti.' },
  camera: { n: 'Camera', m: '15,9 m²', at: 'ca2', yaw: 42, p: [5.75, 2.1], d: 'Letto basso con pedana in rovere, testata a listelli e fasi lunari. Armadio a tutta parete con ante effetto shoji; sul comodino il globo è un D20 e un axolotl aspetta fra i cuscini.', k: 'Letto basso con copriletto rosa, coperte a quadretti e scozzesi e cuscini colorati. Perlinato di legno chiaro dietro la testata, tappeto a scacchi e armadio con ante effetto shoji; fra i cuscini aspetta un axolotl.' },
  studio: { n: 'Studio', m: '11,9 m²', at: 'st1', yaw: 338, p: [2.0, 1.4], d: 'Due scrivanie una di fronte all’altra. Da un lato il computer da gaming davanti ai listelli; dall’altro la macchina da ricamo Brother Innov-is NV880E e un iMac rosa, con i fili ordinati per colore alla parete. L’angolo retrogaming è fra le due, accanto alla finestra, e la sedia ha le orecchie da gatto.', k: 'Due scrivanie una di fronte all’altra, tutte tonde. Da un lato il computer da gaming, con la sedia verde dalle orecchie da gatto; dall’altro la macchina da ricamo Brother Innov-is NV880E e un iMac rosa, con una poltroncina a margherita. Accanto alla finestra, un piccolo televisore sorride.' },
  neonata: { n: 'Stanza della neonata', m: '5,9 m²', at: 'bi1', yaw: 128, p: [1.0, 4.6], d: 'Lettino a sbarre lontano dalla finestra, con dentro solo il materasso. Poltrona a dondolo per allattare, fasciatoio con cassetti e palestrina in legno; sulla parete colline, luna e Orsa minore, in alto un sistema solare di feltro.' },
  corridoio: { n: 'Corridoio', m: '10,9 m²', at: 'co1', yaw: 8, p: [6.6, 5.0], d: 'Mensola lunga quasi cinque metri con luce sotto: robot, razzi, macchine fotografiche e piccoli mochi. Sopra, il codice Konami, un labirinto e l’attrattore di Lorenz.' },
  bagno: { n: 'Bagno', m: '4,5 m²', at: 'ba1', yaw: 62, p: [9.9, 6.95], d: 'Mobile in rovere con lavabo d’appoggio, specchio tondo retroilluminato con le orecchie da gatto e doccia in mosaico bianco con un cuore a pixel.', k: 'Mobile color biscotto con lavabo d’appoggio, specchio tondo retroilluminato con le orecchie da gatto e doccia in piastrelle rosa e crema con un cuore a pixel. Il pavimento è a scacchi azzurri.' },
  attesa: { n: 'Sala d’attesa', m: '9 m²', at: 'at1', yaw: 335, p: [13.65, 5.2], s: 1, d: 'Due poltrone davanti alla boiserie, sgabelli a fungo per i più piccoli, scaffale di giochi da tavolo, angolo tisane. È cieca, quindi la luce è pensata anche per il giorno.' },
  wc: { n: 'Antibagno e WC', m: '2,4 m²', at: 'wc1', yaw: 40, p: [11.75, 7.2], s: 1, d: 'Lavabo con mensola in rovere e specchio ovale; il WC è un piccolo ambiente color argilla con un gatto a pixel.', k: 'Lavabo con mensola in legno chiaro e specchio ovale; il WC è un piccolo ambiente color pesca con un gatto a pixel.' },
  sedute: { n: 'Sala sedute', m: '18,7 m²', at: 'se4', yaw: 263, p: [15.85, 1.75], s: 1, d: 'Verso la finestra la zona gioco: tenda per leggere, trenino, tavolo della sabbia, lavagna, tavolino da disegno e quattro mochi delle emozioni. Verso l’ingresso la scrivania per i colloqui, con due sedie per i genitori.' }
};
/* la cameretta cresce: a 3 e 6 anni cambia la stanza intera (bi1) e cio' che se ne vede dal corridoio */
const AGES = [0, 3, 6], GROWS = { bi1: 'px nx py ny pz nz', di1: 'nx nz', co1: 'nx', co2: 'nx', co3: 'nx' };
const GROWN = {
  0: { n: ROOMS.neonata.n, d: ROOMS.neonata.d },
  3: { n: 'Cameretta, 3 anni', d: 'Letto basso a casetta, da cui si scende da soli. Giochi e libri stanno alla sua altezza, il tavolino ha gli sgabelli a fungo e sul metro ci sono i primi tre compleanni. Murale, pianeti e orsetto sono rimasti.' },
  6: { n: 'Cameretta, 6 anni', d: 'Letto singolo con i cassettoni e la testata da gatto, scrivania sotto la finestra e libreria con le orecchie. Lo zainetto è pronto per la scuola, il metro arriva a 116 centimetri e l’orsetto dorme ancora lì.' }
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
const S = { node: 'sa1', mode: 'd', pos: [9.95, 3.55], yaw: 252, pitch: -7, zoom: 1, age: 0, style: 'f', tr: null, queue: [], v: 0, steer: true, end: null, endP: -6, fade: null, wantMode: null, wantAge: null, wantStyle: null, hold: false, vy: 0, vp: 0, rings: 1 };
const DRIFT = { on: !calm, t: 0 };
let prevNode = null;

/* ---------- WebGL ---------- */
let gl, P = {}, slots = [], lo = {}, depth = {}, geo = null, geoData = null, quad, POOL = (navigator.deviceMemory || 8) <= 4 ? 2 : 3, resScale = 1, W = 1, H = 1;
const FACE = ['px', 'nx', 'py', 'ny', 'pz', 'nz'], HD = 2048, LO = 256, DS = 512, DN = .08, DF = 60;
const FDIR = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]];
const HEAD = '#version 300 es\nprecision highp float;precision highp int;precision highp samplerCube;precision highp samplerCubeShadow;\n';
const CUBE = `
uniform samplerCube aH,aL,bH,bL; uniform float mA[6],mB[6]; uniform vec3 gA,gB; uniform float dolce; // gA,gB: adattamento dell'occhio fra i due punti; dolce: luci alte smorzate (kawaii)
vec3 tone(vec3 c){c=1.-pow(1.-clamp(c,0.,1.),vec3(1.16));float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,1.05);float m=max(c.r,max(c.g,c.b));return c*(1.-dolce*.45*max(m-.83,0.)/max(m,.01));} // un filo piu' luminoso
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
  buio: [`in vec3 p;out vec3 w;uniform mat4 vp;invariant gl_Position;void main(){w=p;gl_Position=vp*vec4(p,1.);}`, // tutto in ombra, tranne cio' che sta nelle scatole del mobile scelto
    `in vec3 w;out vec4 o;uniform vec4 c[3],h[3];uniform int n;uniform float f;void main(){float k=1.;for(int i=0;i<n;i++){vec2 q=w.xy-c[i].xy;float s=sin(c[i].w),t=cos(c[i].w);
vec3 l=vec3(t*q.x+s*q.y,t*q.y-s*q.x,w.z-c[i].z),b=h[i].xyz;float e=h[i].w<.5?length(max(abs(l)-b,0.)):h[i].w<1.5?max((length(l.xy/b.xy)-1.)*min(b.x,b.y),abs(l.z)-b.z):max((length(l.xz/b.xz)-1.)*min(b.x,b.z),abs(l.y)-b.y);
k=min(k,max(smoothstep(0.,.02,e),b.z<.06?0.:1.-smoothstep(.028,.045,w.z)));}o=vec4(0.,0.,0.,k*f);}`],
  fondo: [`in vec2 q;void main(){gl_Position=vec4(q,1.,1.);}`, `out vec4 o;uniform float f;void main(){o=vec4(0.,0.,0.,f);}`],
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
  lo = {}; depth = {}; geo = null; ageGeo = {}; queueUp.length = 0;
  quad = gl.createVertexArray(); gl.bindVertexArray(quad); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  gl.bindVertexArray(null);
  if (geoData) uploadGeo();
}
function vao(g) {
  const v = gl.createVertexArray(); gl.bindVertexArray(v);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, g.v, gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, g.i, gl.STATIC_DRAW); gl.bindVertexArray(null);
  return { vao: v, n: g.i.length, nb: g.nb };
}
function uploadGeo() { geo = { ...vao(geoData), fb: gl.createFramebuffer() }; for (const a in ageData) ageGeo[a] = vao(ageData[a]); wake(); }
const ageData = {}, ageWait = {}; let ageGeo = {};
function loadAge(a) { return ageWait[a] = ageWait[a] || fetch(`geo-${a}.json`).then(r => { if (!r.ok) throw Error(r.status); return r.json(); }).then(unpack).then(g => { ageData[a] = g; if (geo) { ageGeo[a] = vao(g); wake(); } }).catch(e => { delete ageWait[a]; throw e; }); }
const dk = n => S.age && GROWS[n] ? n + S.age : n; // la profondita' vista da un punto dipende dall'eta' solo se da li' si vede la cameretta
const solid = n => geo && !(S.age && GROWS[n] && !ageGeo[S.age]);
function house() {                  // la casa, piu' la cameretta dell'eta' scelta
  const k = S.age && ageGeo[S.age]; gl.bindVertexArray(geo.vao); gl.drawElements(gl.TRIANGLES, S.age ? geo.nb : geo.n, gl.UNSIGNED_INT, 0);
  if (k) { gl.bindVertexArray(k.vao); gl.drawElements(gl.TRIANGLES, k.n, gl.UNSIGNED_INT, 0); }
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
    const [dir, k] = path(key), b = await blob(`${dir}lo-${k}.webp`), im = await Promise.all(FACE.map((_, i) => bitmap(b, i * LO, 0, LO, LO)));
    const x = cube(LO, g.RGBA8, 9, g.LINEAR); im.forEach((m, i) => { g.texSubImage2D(g.TEXTURE_CUBE_MAP_POSITIVE_X + i, 0, 0, 0, g.RGBA, g.UNSIGNED_BYTE, m); m.close && m.close(); });
    g.generateMipmap(g.TEXTURE_CUBE_MAP); if (lo[key] === t) t.tex = x; wake();
  })();
  t.ready.catch(() => { if (lo[key] === t) delete lo[key]; }); return t.ready;
}
const queueUp = []; let decoding = 0; const queueDec = [];
const keyOf = (n, m = S.mode, a = S.age, k = S.style) => m + (a && GROWS[n] ? a : '') + '-' + n + (k === 'k' ? '~' : ''); // la tilde segna lo stile kawaii
const path = key => key.endsWith('~') ? ['k/', key.slice(0, -1)] : ['t/', key];
const tile = (key, i) => { const [dir, k] = path(key), n = k.slice(k.indexOf('-') + 1); return `${dir}${k[1] === '-' || GROWS[n].includes(FACE[i]) ? k : k[0] + '-' + n}-${FACE[i]}.webp`; }; // le facce che non cambiano sono le stesse per ogni eta'
function pinned() {
  const k = new Set([keyOf(S.node)]);
  if (S.tr) { k.add(keyOf(S.tr.a)); k.add(keyOf(S.tr.b)); }
  if (S.fade) k.add(S.fade.from); return k;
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
  for (const i of ord) queueDec.push({ s, key, i, u: tile(key, i), extra }); pump();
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
  const here = S.node, m = S.mode, k0 = S.style, moved = () => S.node !== here || S.mode !== m || S.style !== k0;
  idleT = setTimeout(async function step() {
    if (moved() || S.tr) return;
    const s = slots.find(q => q.key === keyOf(here)); if (!s || s.up.some(x => !x)) { idleT = setTimeout(step, 250); return; }
    const best = ahead(here, S.yaw) || NEXT[here][0], order = [best.to, ...near.filter(n => n !== best.to)];
    if (POOL > 2) { lookahead = new Set([keyOf(best.to)]); wantHD(keyOf(best.to), true); }
    const list = T.next ? [keyOf(T.next.n, m, T.next.a ?? S.age)] : []; if (here === 'bi1') { for (const a of AGES) if (a !== S.age) { if (a) loadAge(a).catch(() => { }); loadLo(keyOf(here, m, a)).catch(() => { }); list.push(keyOf(here, m, a)); } }
    const twin = keyOf(here, m, S.age, other(k0)); loadLo(twin).catch(() => { }); // per ultimo lo stesso punto nell'altro stile
    for (const k of [...list, ...order.map(n => keyOf(n)), twin]) for (let i = 0; i < 6; i++) { if (moved()) return; try { await blob(tile(k, i)); } catch (e) { return; } }
  }, 350);
}
async function unpack(j) {
  const raw = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
  let b = raw(j.i), k = 0; const rd = () => { let r = 0, s = 0, c; do { c = b[k++]; r |= (c & 127) << s; s += 7; } while (c & 128); return r >>> 0; };
  const I = new Uint32Array(j.nt * 3); let hw = 0;
  for (let i = 0; i < I.length; i++) { const d = rd(); I[i] = d ? hw - d : hw++; if (i % 150000 === 149999) await new Promise(r => setTimeout(r)); }
  b = raw(j.v); k = 0; const V = new Float32Array(j.nv * 3);
  for (let c = 0; c < 3; c++) { let p = 0; for (let i = 0; i < j.nv; i++) { const z = rd(); p += (z >>> 1) ^ -(z & 1); V[i * 3 + c] = p * j.q + j.o[c]; } await new Promise(r => setTimeout(r)); }
  return { v: V, i: I, nb: (j.nb || j.nt) * 3 };
}
async function loadGeo() {
  const j = await (await fetch('geo.json')).json(), u = await unpack(j), g = { f: {}, k: {} }; for (const [t, G] of [['f', j.g || {}], ['k', j.gk || {}]]) for (const k in G) { g[t][k] = G[k]; g[t][k.slice(3) + k.slice(0, 3)] = { d: G[k].d.map(v => 1 / v), e: G[k].e.map(v => 1 / v) }; }
  geoData = { ...u, g }; uploadGeo(); if (S.age) loadAge(S.age).catch(() => { });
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
  if (!solid(n)) return false;
  let d = depth[dk(n)];
  if (!d) {
    d = depth[dk(n)] = { tex: cube(DS, gl.DEPTH_COMPONENT16, 1, gl.LINEAR), k: 0 };
    gl.texParameteri(gl.TEXTURE_CUBE_MAP, gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE); gl.texParameteri(gl.TEXTURE_CUBE_MAP, gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL);
  }
  if (d.k > 5) return true;
  gl.bindFramebuffer(gl.FRAMEBUFFER, geo.fb); gl.viewport(0, 0, DS, DS); gl.useProgram(P.z.p); gl.enable(gl.DEPTH_TEST); gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(1.5, 2);
  const e = [NODES[n][0], NODES[n][1], EYE];
  while (d.k < 6 && max-- > 0) {
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_CUBE_MAP_POSITIVE_X + d.k, d.tex, 0); gl.drawBuffers([gl.NONE]); gl.clear(gl.DEPTH_BUFFER_BIT);
    const [r, u, f] = CUBECAM[d.k]; gl.uniformMatrix4fv(P.z.u.vp, false, viewProj({ r, u, f }, e, 1, 1, DN, DF)); house(); d.k++;
  }
  gl.disable(gl.POLYGON_OFFSET_FILL); gl.bindFramebuffer(gl.FRAMEBUFFER, null); return d.k > 5;
}
function depthIdle() {
  const seen = new Set([S.node]), q = [S.node];
  while (q.length) { const n = q.shift(); const d = depth[dk(n)]; if ((!d || d.k < 6) && solid(n)) { depthFaces(n, 1); return true; } for (const e of NEXT[n]) if (!seen.has(e.to)) { seen.add(e.to); q.push(e.to); } }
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
  else if (S.fade) { a = S.fade.from; s = smooth(0, 1, S.fade.t); }
  let g = S.tr && geoData && geoData.g[S.style][S.tr.a + S.tr.b]; g = g ? g[S.mode] : [1, 1, 1];
  const kw = k => k.endsWith('~') ? 1 : 0, dolce = kw(a) * (1 - s) + kw(b) * s, gains = p => { gl.uniform1f(p.u.dolce, dolce); gl.uniform3f(p.u.gA, ...g.map(v => Math.pow(v, s))); gl.uniform3f(p.u.gB, ...g.map(v => Math.pow(v, s - 1))); };
  gl.viewport(0, 0, cv.width, cv.height); gl.disable(gl.BLEND); gl.disable(gl.DEPTH_TEST);
  const deep = !!(S.tr && geo && depthFaces(S.tr.a, 6) & depthFaces(S.tr.b, 6)); gl.viewport(0, 0, cv.width, cv.height); gl.disable(gl.DEPTH_TEST);
  const bindDepth = () => { gl.activeTexture(gl.TEXTURE4); gl.bindTexture(gl.TEXTURE_CUBE_MAP, deep ? depth[dk(S.tr.a)].tex : dummyDepth()); gl.activeTexture(gl.TEXTURE5); gl.bindTexture(gl.TEXTURE_CUBE_MAP, deep ? depth[dk(S.tr.b)].tex : dummyDepth()); };
  gl.useProgram(P.sky.p); bindDepth(); gl.uniform1i(P.sky.u.far, deep ? 1 : 0);
  if (deep) for (const [u, n] of [['eA', S.tr.a], ['eB', S.tr.b]]) gl.uniform3f(P.sky.u[u], S.pos[0] - NODES[n][0], S.pos[1] - NODES[n][1], 0);
  bindView(P.sky, a, 0); bindView(P.sky, b, 2); gains(P.sky); gl.uniform1f(P.sky.u.s, s);
  gl.uniformMatrix3fv(P.sky.u.cam, false, [...B.r, ...B.u, -B.f[0], -B.f[1], -B.f[2]]); gl.uniform2f(P.sky.u.tn, tx, ty); gl.bindVertexArray(quad); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  if (deep) {
    const A = NODES[S.tr.a], Z = NODES[S.tr.b], p = P.mesh; gl.enable(gl.DEPTH_TEST); gl.clear(gl.DEPTH_BUFFER_BIT);
    gl.useProgram(P.z.p); gl.uniformMatrix4fv(P.z.u.vp, false, vp); gl.colorMask(false, false, false, false); house(); // prima solo la profondita': ogni pixel si colora una volta
    gl.colorMask(true, true, true, true); gl.depthFunc(gl.LEQUAL); gl.useProgram(p.p); gains(p);
    bindView(p, a, 0); bindView(p, b, 2); bindDepth();
    gl.uniform3f(p.u.A, A[0], A[1], EYE); gl.uniform3f(p.u.B, Z[0], Z[1], EYE); gl.uniform1f(p.u.s, s); gl.uniformMatrix4fv(p.u.vp, false, vp);
    house();
  }
  if (K.f > .01 && K.sel && geo && !S.tr) {
    const p = P.buio, b = K.sel.b, f = .56 * K.f; gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL); gl.clear(gl.DEPTH_BUFFER_BIT);
    gl.useProgram(P.z.p); gl.uniformMatrix4fv(P.z.u.vp, false, vp); gl.colorMask(false, false, false, false); house(); gl.colorMask(true, true, true, true);
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.useProgram(p.p); gl.uniformMatrix4fv(p.u.vp, false, vp); gl.uniform1i(p.u.n, b.length); gl.uniform1f(p.u.f, f);
    const u = new Float32Array(12), v = new Float32Array(12); b.forEach((q, i) => { u.set([q[0], q[1], q[2], q[6] * D2R], i * 4); v.set([q[3], q[4], q[5], q[7] || 0], i * 4); }); gl.uniform4fv(p.u.c, u); gl.uniform4fv(p.u.h, v); house();
    gl.useProgram(P.fondo.p); gl.uniform1f(P.fondo.u.f, f); gl.bindVertexArray(quad); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); gl.disable(gl.BLEND); gl.disable(gl.DEPTH_TEST);
  }
  if (S.rings > .01) {
    const p = P.ring, d = depth[dk(S.node)]; gl.useProgram(p.p); gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.disable(gl.DEPTH_TEST); gl.bindVertexArray(quad);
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
    const r = NODES[e.to][2]; if (done.has(r)) continue; done.add(r); const el = document.createElement('button'), sp = document.createElement('span'); el.className = 'tag'; sp.textContent = nameOf(r); el.append(sp);
    el.onclick = () => { S.end = null; walkTo(e.to); }; $('tags').append(el); const p = e.door || NODES[e.to]; tagEls.push({ el, p: [p[0], p[1], 1.18] });
  }
  if (!C.on) roomInfo(here); ageUI(); pallini();
  const m = S.wantMode, a = S.wantAge, k = S.wantStyle; S.wantMode = S.wantAge = S.wantStyle = null; if (m) light(m); if (a !== null) grow(a); if (k) style(k);
}
const yawOf = r => r === 'neonata' && S.age ? 150 : ROOMS[r].yaw; // da grande si guarda verso la finestra: scrivania e letto insieme
const nameOf = r => r === 'neonata' ? GROWN[S.age].n : ROOMS[r].n, slug = r => r === 'neonata' && S.age ? r + '-' + S.age : r;
function address() { try { history.replaceState(null, '', '#' + (T.on ? 'tour' : shown) + (C.on ? '-casetta' : S.style === 'k' ? '-kawaii' : K.on ? '-mobili' : '')); } catch (e) { } }
function parse(h) { const m = /^#?([a-z]+)(?:-(3|6))?(?:-kawaii|-casetta|-mobili)?$/.exec(h), r = m && ROOMS[m[1]]; return r && NODES[r.at] ? { r: m[1], a: m[1] === 'neonata' ? +(m[2] || 0) : null } : null; }
const dressed = (o, k = 'd') => S.style === 'k' && o.k || o[k]; // il testo giusto per lo stile
let shown = null, told = '';
function roomInfo(r) {
  const k = slug(r); if (told === k + S.style) return; told = k + S.style; shown = k; const R = ROOMS[r]; $('rn').textContent = nameOf(r); $('rm').textContent = R.m; $('rd').textContent = dressed(r === 'neonata' ? GROWN[S.age] : R); if (!T.on) $('live').textContent = nameOf(r);
  document.querySelectorAll('#big button').forEach(b => b.setAttribute('aria-current', b.dataset.r === r)); address();
}
function project(vp, p) { const x = vp[0] * p[0] + vp[4] * p[1] + vp[8] * p[2] + vp[12], y = vp[1] * p[0] + vp[5] * p[1] + vp[9] * p[2] + vp[13], w = vp[3] * p[0] + vp[7] * p[1] + vp[11] * p[2] + vp[15]; return w > .05 ? [(x / w * .5 + .5) * W, (.5 - y / w * .5) * H, w] : null; }
function tags(vp) {
  const busy = S.tr || S.rings < .5;
  for (const t of tagEls) {
    const q = busy ? null : project(vp, t.p), on = !!q && q[0] > 10 && q[0] < W - 10 && q[1] > 90 && q[1] < H - 60; t.el.classList.toggle('on', on); t.el.tabIndex = on ? 0 : -1;
    if (on) { t.w = t.w || t.el.offsetWidth; t.el.style.transform = `translate3d(${clamp(q[0] - t.w / 2, 8, W - t.w - 8).toFixed(1)}px,${(q[1] - 22).toFixed(1)}px,0)`; }
  }
  for (const t of K.pin) {            // il pallino sta sul primo punto del mobile che si vede bene, e ci resta finche' e' inquadrato
    let q = null; if (!busy && !K.sel) for (let i = t.k, n = 0; n < t.p.length; i = (i + 1) % t.p.length, n++) { const s = project(vp, t.p[i]); if (s && libero(s[0], s[1])) { q = s; t.k = i; break; } }
    const on = !!q; if (on !== t.on) { t.on = on; t.el.classList.toggle('on', on); t.el.tabIndex = on ? 0 : -1; }
    if (on) t.el.style.transform = `translate3d(${(q[0] - 18).toFixed(1)}px,${(q[1] - 18).toFixed(1)}px,0)`;
  }
  lastVP = vp;
}
let lastVP = null;
const bearing = (n, e) => { const p = NODES[n], q = e.door || NODES[e.to]; return Math.atan2(q[1] - p[1], q[0] - p[0]) / D2R; };
function ahead(n, yaw, not, lim = 62) { let b = null, s = lim; for (const e of NEXT[n]) { if (e.to === not) continue; const d = Math.abs(adiff(bearing(n, e), yaw)); if (d < s) { s = d; b = e; } } return b; }
function ringAt(x, y, s = 46) { let b = null; if (lastVP && !S.tr) for (const n of around) { const q = project(lastVP, [NODES[n][0], NODES[n][1], .03]); if (q) { const d = Math.hypot(q[0] - x, (q[1] - y) * 1.3); if (d < s) { s = d; b = n; } } } return b; }

/* ---------- camminare ---------- */
function walkTo(n, end) {
  hideHint(); chiudi(); DRIFT.on = false; const from = S.tr ? S.tr.b : S.node; S.queue = n === from ? [] : route(from, n); S.end = end || null; S.endP = -6; S.steer = true;
  if (!S.tr) { if (S.queue.length) hop(); else if (end) turnTo(end, S.endP); } wake();
}
function hop() {
  const a = S.node, b = S.queue.shift(), e = NEXT[a].find(q => q.to === b); S.fade = null; prevNode = a; S.tr = { a, b, c: e.c, s: 0 };
  if (!S.queue.length && S.end === null && S.steer && !S.hold) S.end = facing(a, b);
  loadLo(keyOf(b)).catch(() => { if (S.tr && S.tr.b === b) { S.tr = null; S.queue = []; S.end = null; S.v = 0; S.pos = NODES[a].slice(0, 2); arrive(); wake(); } }); // rete assente: si torna indietro
  wantHD(keyOf(b)); if (S.queue[0]) loadLo(keyOf(S.queue[0])).catch(() => { });
}
function facing(a, b) {              // arrivando, lo sguardo va verso la stanza e non contro il muro
  const c = NEXT[a].find(e => e.to === b).c, n = c.pts.length, h = Math.atan2(c.pts[n - 1][1] - c.pts[n - 2][1], c.pts[n - 1][0] - c.pts[n - 2][0]) / D2R, R = ROOMS[NODES[b][2]];
  const y = yawOf(NODES[b][2]); if (R.at === b && Math.abs(adiff(y, h)) < 115) return y; const e = ahead(b, h, a, 75); return e ? bearing(b, e) : null;
}
let turn = null; function turnTo(yaw, pitch = -6) { turn = { yaw, pitch }; wake(); }
let frozen = false; // solo per le prove: ferma il cammino a meta' strada
function step(dt) {
  let busy = false; if (frozen) return false;
  if (S.tr) {
    busy = true; let left = S.tr.c.len - S.tr.s; let k = S.tr.b; for (const n of S.queue) { left += NEXT[k].find(e => e.to === n).c.len; k = n; }
    if (S.hold && !S.queue.length && S.tr.s > S.tr.c.len * .35) { const e = ahead(S.tr.b, S.yaw, S.tr.a, 55); if (e) { S.queue.push(e.to); left += e.c.len; loadLo(keyOf(e.to)).catch(() => { }); } }
    const ready = lo[keyOf(S.tr.b)] && lo[keyOf(S.tr.b)].tex, vmax = calm ? 9 : T.play ? (left > 5 ? 2.5 : 1.5) : left > 5 ? 3 : 1.75; S.v = Math.min(S.v + 3 * dt, vmax, Math.sqrt(2 * 2.4 * left) + .06); if (!ready && S.tr.s > S.tr.c.len * .1) S.v = 0;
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
        S.yaw += adiff(y, S.yaw) * (1 - Math.exp(-dt * w)); S.pitch += ((S.queue.length ? -6 : S.endP) - S.pitch) * (1 - Math.exp(-dt * 1.5));
      }
    } else if (S.end !== null && S.steer) { turnTo(S.end, S.endP); S.end = null; }
  }
  if (turn) { const d = adiff(turn.yaw, S.yaw), p = turn.pitch - S.pitch, k = calm ? 1 : 1 - Math.exp(-dt * 4); S.yaw += d * k; S.pitch += p * k; if (Math.abs(d) < .15 && Math.abs(p) < .15) turn = null; busy = true; }
  if (S.fade) { S.fade.t += dt / (calm ? .15 : .7); if (S.fade.t >= 1) S.fade = null; busy = true; }
  if (!drag && (Math.abs(S.vy) > .5 || Math.abs(S.vp) > .5)) { S.yaw += S.vy * dt; S.pitch = clamp(S.pitch + S.vp * dt, -85, 85); const k = Math.exp(-dt * 4.5); S.vy *= k; S.vp *= k; busy = true; }
  if (keys.size && !S.tr || keys.size && turnKeys()) { const t = turnKeys(); if (t) { S.steer = false; turn = null; S.yaw += t * 78 * dt; busy = true; } }
  if (DRIFT.on) { DRIFT.t += dt; S.yaw += Math.cos(DRIFT.t * .33) * 1.5 * dt; busy = true; if (DRIFT.t > 24) DRIFT.on = false; }
  if (T.play && tourStep(dt)) busy = true;
  const kf = K.sel && !S.tr ? 1 : 0; if (K.f !== kf) { K.f = clamp(K.f + (kf ? dt * 4 : -dt * 7), 0, 1); busy = true; }
  const rt = S.tr || T.on || K.sel ? 0 : 1; if (S.rings !== rt) { S.rings = clamp(S.rings + (rt ? dt * 4 : -dt * 7), 0, 1); busy = true; }
  for (const s of slots) for (let i = 0; i < 6; i++) if (s.up[i] && s.m[i] < 1) { s.m[i] = Math.min(1, s.m[i] + dt * 5); busy = true; }
  return busy;
}

/* ---------- ciclo ---------- */
let raf = 0, last = 0, slow = 0, cnt = 0;
function wake() { if (!raf && gl) { raf = requestAnimationFrame(frame); } }
function frame(t) {
  raf = 0; if (gl.isContextLost()) return; const gap = t - last, dt = clamp(gap / 1000, .001, .05); last = t;
  const up = uploadOne(), busy = step(gap > 300 ? .016 : dt); draw(); marker(); progress(); if (T.on) tourBar();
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
const ptr = new Map(); let quiet = false, drag = false, moved = 0, pinch = 0, tDown = 0, hinted = false; const keys = new Set();
function hideHint() { if (!hinted) { hinted = true; $('hint').classList.add('off'); try { localStorage.setItem('casa-hint', '1'); } catch (e) { } } }
cv.addEventListener('pointerdown', e => {
  cv.focus({ preventScroll: true }); try { cv.setPointerCapture(e.pointerId); } catch (x) { } ptr.set(e.pointerId, [e.clientX, e.clientY]); quiet = T.play; tourPause(); DRIFT.on = false; turn = null; S.vy = S.vp = 0;
  if (ptr.size === 1) { drag = true; moved = 0; tDown = e.timeStamp; cv.classList.add('drag'); lastMove = e.timeStamp; } else pinch = spread(); wake();
});
const spread = () => { const [a, b] = [...ptr.values()]; return Math.hypot(a[0] - b[0], a[1] - b[1]) || 1; }; let lastMove = 0;
cv.addEventListener('pointermove', e => {
  const p = ptr.get(e.pointerId);
  if (!p) { const h = K.sel ? null : ringAt(e.clientX, e.clientY, K.on ? 26 : 46); if (h !== hover) { hover = h; cv.classList.toggle('hit', !!h); wake(); } return; }
  const dx = e.clientX - p[0], dy = e.clientY - p[1]; p[0] = e.clientX; p[1] = e.clientY;
  if (ptr.size > 1) { const d = spread(); S.zoom = clamp(S.zoom * pinch / d, .38, 1.2); pinch = d; moved = 99; wake(); return; }
  moved += Math.abs(dx) + Math.abs(dy); if (moved < 6) return; hideHint(); S.steer = false; S.end = null;
  const k = 2 * Math.atan(tans()[1]) / D2R / H * (e.pointerType === 'mouse' ? 1.15 : 1.1), y = dx * k, q = dy * k, t = Math.max(4, e.timeStamp - lastMove) / 1000; lastMove = e.timeStamp;
  S.yaw += y; S.pitch = clamp(S.pitch + q, -85, 85); S.vy = S.vy * .6 + y / t * .4; S.vp = S.vp * .6 + q / t * .4; wake();
});
function up(e) {
  if (!ptr.delete(e.pointerId)) return; if (ptr.size) return; drag = false; cv.classList.remove('drag');
  if (e.timeStamp - lastMove > 90 || calm) S.vy = S.vp = 0; S.vy = clamp(S.vy, -260, 260); S.vp = clamp(S.vp, -160, 160);
  if (!quiet && e.type === 'pointerup' && moved < 6 && e.timeStamp - tDown < 500) tap(e.clientX, e.clientY); wake();
}
cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
function verso(x, y) { const B = basis(), [tx, ty] = tans(), a = (x / W * 2 - 1) * tx, b = (1 - y / H * 2) * ty; return [0, 1, 2].map(i => B.f[i] + B.r[i] * a + B.u[i] * b); } // direzione di un punto dello schermo
function tap(x, y) {
  S.vy = S.vp = 0; const r = K.sel ? null : ringAt(x, y, K.on ? 26 : 46); if (r) { walkTo(r); return; }
  const d = verso(x, y);
  if (K.on && !S.tr) { const q = tocca(d); if (q) { scheda(q[0], q[1]); return; } if (K.sel || K.lista) { chiudi(); return; } }
  const yaw = Math.atan2(d[1], d[0]) / D2R, from = S.tr ? S.tr.b : S.node;
  const far = d[2] < -.02 ? Math.min(6, -EYE / d[2] * Math.hypot(d[0], d[1])) : 6; let best = null, s = 1;
  for (const e of NEXT[from]) {
    const q = e.door || NODES[e.to], L = Math.hypot(q[0] - NODES[from][0], q[1] - NODES[from][1]), v = Math.abs(adiff(bearing(from, e), yaw)) / 48 + Math.max(0, L * .45 - far) * .8; if (v < s) { s = v; best = e.to; }
  }
  if (best) walkTo(best);
}
cv.addEventListener('wheel', e => { e.preventDefault(); tourPause(); S.zoom = clamp(S.zoom * Math.exp(e.deltaY * .0012), .38, 1.2); wake(); }, { passive: false });
const turnKeys = () => (keys.has('ArrowLeft') || keys.has('q') ? 1 : 0) - (keys.has('ArrowRight') || keys.has('e') ? 1 : 0);
function go(dir) { if (S.tr) return; const e = ahead(S.node, S.yaw + dir, null, 60); if (!e) return; const y = S.yaw; S.end = null; walkTo(e.to); if (dir) { S.steer = false; S.end = null; S.yaw = y; } }
addEventListener('keydown', e => {
  if (e.metaKey || e.ctrlKey || e.altKey) return; if ($('plan').classList.contains('on')) { if (e.key === 'Escape') plan(false); return; } if (e.target.closest('button') && (e.key === 'Enter' || e.key === ' ')) return;
  if (T.on && tourKey(e)) return; if (C.on && casKey(e)) return; if (K.on && e.key === 'Escape') { e.preventDefault(); if (K.sel || K.lista) chiudi(); else mobili(false); return; }
  const k = e.key.length === 1 ? e.key.toLowerCase() : e.key; if (!['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'w', 'a', 's', 'd', 'q', 'e', 'm', 'l', 'k'].includes(k)) return; e.preventDefault(); DRIFT.on = false; hideHint();
  if (k === 'm') { plan(true); return; } if (k === 'l') { light(S.mode === 'd' ? 'e' : 'd'); return; } if (k === 'k') { style(other(S.style)); return; } if (keys.has(k)) return; keys.add(k);
  if (k === 'ArrowUp' || k === 'w') { S.hold = true; go(0); } else if (k === 'ArrowDown' || k === 's') go(180); else if (k === 'a') go(90); else if (k === 'd') go(-90); wake();
});
addEventListener('keyup', e => { const k = e.key.length === 1 ? e.key.toLowerCase() : e.key; keys.delete(k); if (k === 'ArrowUp' || k === 'w') S.hold = false; });
addEventListener('blur', () => { keys.clear(); S.hold = false; });
const wb = $('walk'), stop = () => { S.hold = false; };
wb.addEventListener('pointerdown', e => { e.preventDefault(); try { wb.setPointerCapture(e.pointerId); } catch (x) { } S.hold = true; hideHint(); DRIFT.on = false; if (!S.tr) { if (ahead(S.node, S.yaw)) go(0); else turnTo(bearing(S.node, ahead(S.node, S.yaw, null, 181))); } });
['pointerup', 'pointercancel', 'lostpointercapture'].forEach(t => wb.addEventListener(t, stop)); wb.addEventListener('contextmenu', e => e.preventDefault());
wb.addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && !e.repeat) { e.preventDefault(); if (ahead(S.node, S.yaw)) go(0); else turnTo(bearing(S.node, ahead(S.node, S.yaw, null, 181))); } });
const lit = m => { $('day').setAttribute('aria-pressed', m === 'd'); $('eve').setAttribute('aria-pressed', m === 'e'); };
const has = key => lo[key] && lo[key].tex; let sun = null; // l'ultima luce chiesta
async function light(m) {
  sun = m; lit(m); if (C.on) mostra(); if (S.tr) { S.wantMode = m; return; } if (S.mode === m) return; // camminando si aspetta l'arrivo
  try { await loadLo(keyOf(S.node, m)); } catch (e) { if (sun === m) lit(S.mode); return; }
  if (sun !== m || S.mode === m) return; if (S.tr) { S.wantMode = m; return; } if (!has(keyOf(S.node, m))) return light(m); // vince l'ultimo tocco; se intanto e' cambiato altro si ricomincia
  const from = keyOf(S.node); S.mode = m; S.fade = { from, t: 0 };
  onRest(); try { localStorage.setItem('casa-luce', m); } catch (e) { } wake();
}
/* ---------- la cameretta cresce ---------- */
const sharp = (key, ms) => new Promise(ok => { const t0 = performance.now(), f = () => { const s = slots.find(q => q.key === key); if (!s || s.up.every(x => x) || performance.now() - t0 > ms) ok(); else setTimeout(f, 40); }; f(); });
let goal = 0;
async function grow(a) {
  goal = a; ageUI(); if (C.on) mostra(); if (S.tr) { S.wantAge = a; return; } if (S.age === a) return; const n = S.node, m = S.mode;
  if (GROWS[n]) {                   // prima si preparano immagine e geometria, poi la dissolvenza
    const k = keyOf(n, m, a); try { await Promise.all([loadLo(k), a ? loadAge(a).catch(() => { }) : 0]); } catch (e) { if (goal === a) { goal = S.age; ageUI(); } return; }
    if (goal !== a) return; if (!S.tr && S.node === n && S.mode === m) { wantHD(k); await sharp(k, 1200); }
    if (goal !== a) return; if (S.tr) { S.wantAge = a; return; } if (!has(keyOf(S.node, S.mode, a))) return grow(a);
  } else if (a) loadAge(a).catch(() => { });
  const from = keyOf(S.node); S.age = a; if (keyOf(S.node) !== from) S.fade = { from, t: 0 };
  dress(); if (C.on) roomInfo(C.r);
  if (GROWS[S.node]) arrive(); onRest(); wake();
}
/* ---------- realistica o kawaii: stessa casa, stesso punto, altre immagini ---------- */
const other = k => k === 'k' ? 'f' : 'k', worn = k => { $('real').setAttribute('aria-pressed', k === 'f'); $('kaw').setAttribute('aria-pressed', k === 'k'); }; let look = null; // l'ultimo stile chiesto
async function style(k) {
  look = k; worn(k); if (k === 'f' && C.on) casetta(false); if (k === 'k') mobili(false); if (S.tr) { S.wantStyle = k; return; } if (S.style === k) return;
  const key = keyOf(S.node, S.mode, S.age, k); try { await loadLo(key); } catch (e) { if (look === k) worn(S.style); return; }
  if (look === k && !S.tr) { wantHD(key); await sharp(key, 1200); }   // si aspetta un attimo l'immagine nitida, poi la dissolvenza
  if (look !== k || S.style === k) return; if (S.tr) { S.wantStyle = k; return; } if (!has(keyOf(S.node, S.mode, S.age, k))) return style(k);
  const from = keyOf(S.node); S.style = k; S.fade = { from, t: 0 }; dress(); roomInfo(C.on ? C.r : NODES[S.node][2]); if (T.on) tourText(); onRest();
  try { localStorage.setItem('casa-stile', k); } catch (e) { } wake();
  setTimeout(() => { const pin = pinned(), twin = keyOf(S.node, S.mode, S.age, other(S.style)); for (const q in lo) if (has(q) && q.endsWith('~') !== (S.style === 'k') && q !== twin && !pin.has(q)) { gl.deleteTexture(lo[q].tex); delete lo[q]; } }, 2500); // le miniature dell'altro stile non servono piu'
}
function dress() {                  // pianta, colori dei comandi ed etichette seguono stile ed eta'
  const kw = S.style === 'k', p = kw ? 'plan-k' : 'plan'; document.documentElement.classList.toggle('kw', kw); if (kw) font('Zen+Maru+Gothic:wght@500;700');
  document.querySelectorAll('.pl .all').forEach(i => { if (i.getAttribute('src') !== p + '.webp') i.src = p + '.webp'; }); document.querySelectorAll('.pl .grow').forEach(i => { if (S.age) i.src = `${p}-${S.age}.webp`; i.hidden = !S.age; }); const l = document.querySelector('#big [data-r=neonata] span'); if (l) l.textContent = nameOf('neonata');
}
const ag = $('age'); let agp = null; // null, oppure la posizione del dito sul cursore (0-2)
function ageUI() {
  const on = !T.on && (C.on ? C.r : NODES[S.tr ? S.tr.b : S.node][2]) === 'neonata'; ag.classList.toggle('off', !on); ag.tabIndex = on ? 0 : -1;
  const i = AGES.indexOf(goal); ag.style.setProperty('--i', agp ?? i); ag.setAttribute('aria-valuenow', goal); ag.setAttribute('aria-valuetext', goal ? goal + ' anni' : 'neonata'); [...ag.children].slice(1).forEach((c, k) => c.classList.toggle('on', k === Math.round(agp ?? i)));
}
const agAt = e => { const b = ag.getBoundingClientRect(); return clamp((e.clientX - b.left - 4) / (b.width - 8) * 3 - .5, 0, 2); };
ag.addEventListener('pointerdown', e => { e.preventDefault(); try { ag.setPointerCapture(e.pointerId); } catch (x) { } agp = agAt(e); ag.classList.add('drag'); ageUI(); });
ag.addEventListener('pointermove', e => { if (agp === null) return; agp = agAt(e); const a = AGES[Math.round(agp)]; if (a !== goal && Math.abs(agp - Math.round(agp)) < .3) grow(a); ageUI(); });
ag.addEventListener('pointerup', () => { if (agp === null) return; const a = AGES[Math.round(agp)]; agp = null; ag.classList.remove('drag'); grow(a); });
ag.addEventListener('pointercancel', () => { agp = null; ag.classList.remove('drag'); ageUI(); });
ag.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1, Home: -9, End: 9 }[e.key]; if (!d) return; e.preventDefault(); e.stopPropagation(); grow(AGES[clamp(AGES.indexOf(goal) + d, 0, 2)]); });

/* ---------- la visita guidata ---------- */
const TOUR = [
  { n: 'sa1', y: [298, 215], p: -9, s: 9, r: 'Salotto', t: 'Boiserie a listelli dietro la TV, balcone in fondo e un divano in bouclé su base di rovere.', k: 'Tutto più tondo e colorato: divano rosa, tappeto scozzese, tende a quadretti e il balcone sui tetti.' },
  { n: 'sa2', y: [152, 78], p: -9, s: 8, r: 'Salotto', t: 'La poltrona è un orsetto. Sul divano abitano un onigiri e un capibara con lo yuzu in testa.' },
  { n: 'cu2', y: [98, 18], p: -9, s: 9, r: 'Cucina', t: 'Fronti neri e colonne in rovere. Le tazze hanno le orecchie da gatto e i mochi in tavola sorridono.', k: 'Fronti corallo, piastrelle rosa e cuscini a margherita. Le tazze hanno le orecchie da gatto e i mochi in tavola sorridono.' },
  { n: 'ba1', y: [82, 2], p: -4, s: 7, r: 'Bagno', t: 'Doccia in mosaico con un cuore a pixel. Lo specchio retroilluminato ha le orecchie.' },
  { n: 'ca2', y: [84, 14], p: -9, s: 8, r: 'Camera', t: 'Letto basso, testata a listelli e fasi lunari. Un axolotl e un gatto dormono fra i cuscini.' },
  { n: 'st1', y: [228, 146], p: -9, s: 8, r: 'Studio', t: 'Il lato gaming: tre schermi, sedia con le orecchie e la libreria dei giochi.' },
  { n: 'st1', y: [302, 372], p: -13, s: 8, r: 'Studio', t: 'Di fronte, la macchina da ricamo Brother e l’iMac rosa, con i fili in ordine di colore.' },
  { n: 'bi1', y: [196, 102], p: -15, s: 8, r: 'La cameretta, da neonata', t: 'Lettino vicino al murale, poltrona per allattare, fasciatoio e palestrina in legno.', a: 0 },
  { n: 'bi1', y: [102, 198], p: -15, s: 8, r: 'La cameretta a 3 anni', t: 'Letto a casetta da cui si scende da soli, giochi e libri alla sua altezza, sgabelli a fungo.', a: 3 },
  { n: 'bi1', y: [198, 104], p: -15, s: 8, r: 'La cameretta a 6 anni', t: 'Letto con cassettoni, scrivania sotto la finestra e libreria da gatto. L’orsetto è sempre lui.', a: 6 },
  { n: 'co1', y: [66, 6], p: -6, s: 6, r: 'Corridoio', t: 'Una mensola lunga quasi cinque metri, con robot, razzi e piccoli mochi.' },
  { n: 'at1', y: [342, 276], p: -10, s: 7, r: 'Sala d’attesa', t: 'Da qui comincia lo studio professionale: due poltrone, giochi da tavolo e sgabelli per i più piccoli.', a: 0 },
  { n: 'se4', y: [356, 284], p: -10, s: 8, r: 'Sala sedute', t: 'La scrivania per i colloqui, con due sedie per i genitori.' },
  { n: 'se2', y: [302, 234], p: -12, s: 10, r: 'Sala sedute', t: 'La zona gioco: tenda, sabbia, lavagna e i quattro mochi delle emozioni, felice, triste, arrabbiato e sorpreso.' }
];
let typed = false; addEventListener('keydown', () => { typed = true; }, true); addEventListener('pointerdown', () => { typed = false; }, true); // il contorno di selezione serve solo a chi usa la tastiera
const T = { on: false, play: false, i: 0, t: 0, st: '', w: 0, next: null, lock: null };
const panAt = (s, t) => { const u = clamp(t / s.s, 0, 1), k = u < .15 ? u * u / .3 : u > .85 ? .85 - (1 - u) * (1 - u) / .3 : u - .075; return s.y[0] + (s.y[1] - s.y[0]) * (calm ? .5 : k / .85); }; // parte e si ferma con dolcezza
const tourAge = i => { let a = 0; for (let k = 0; k <= i; k++) if (TOUR[k].a !== undefined) a = TOUR[k].a; return a; };
async function jump(n) {            // dissolvenza da un punto a un altro, senza attraversare la casa
  const i = T.i, dip = !!S.tr; try { await Promise.all([loadLo(keyOf(n)), dip && new Promise(r => { S.queue = []; cv.style.opacity = 0; setTimeout(r, 240); })]); } catch (e) { cv.style.opacity = 1; tourPause(); return; }
  cv.style.opacity = 1; if (!T.play || T.i !== i) return; const from = keyOf(S.node); S.tr = null; S.queue = []; S.end = null; S.v = 0; S.node = n; S.pos = NODES[n].slice(0, 2); if (!dip) S.fade = { from, t: 0 }; arrive(); onRest(); wake();
}
const tourText = () => { const s = TOUR[T.i]; $('tn').textContent = s.r; $('tt').textContent = dressed(s, 't'); };
function tourGo(skip) {             // raggiunge la tappa corrente
  const s = TOUR[T.i], from = S.tr ? S.tr.b : S.node; T.st = 'go'; T.w = 0; T.next = TOUR[T.i + 1] || null; turn = null; S.vy = S.vp = 0; S.zoom = 1;
  tourText(); $('live').textContent = s.r + '. ' + dressed(s, 't'); const age = tourAge(T.i); if (age !== goal) grow(age);
  let far = 0, k = from; for (const n of route(from, s.n)) { far += NEXT[k].find(e => e.to === n).c.len; k = n; }
  if (far > .1 && (calm || far > (skip ? 4 : 14))) jump(s.n);
  else { walkTo(s.n, panAt(s, T.t)); S.endP = s.p; if (!S.tr) turnTo(panAt(s, T.t), s.p); }
  loadLo(keyOf(s.n)).catch(() => { }); wake();
}
function tourStep(dt) {
  const s = TOUR[T.i];
  if (T.st === 'go') {
    if (S.tr || S.queue.length || S.fade || turn) return true;
    if (S.node !== s.n || S.age !== goal || S.wantAge !== null) { if ((T.w += dt) > 9) tourPause(); return true; } // rete assente: si aspetta il pubblico
    if (Math.abs(adiff(panAt(s, T.t), S.yaw)) > .5 || Math.abs(s.p - S.pitch) > .5) { turnTo(panAt(s, T.t), s.p); return true; }
    const q = slots.find(x => x.key === keyOf(S.node)); if ((!q || q.up.some(x => !x)) && T.w < 5) { T.w += dt; return true; } T.st = 'look'; // si aspetta l'immagine nitida
  }
  T.t += dt; if (!calm) S.yaw = panAt(s, T.t);
  if (T.t >= s.s) { if (T.i < TOUR.length - 1) { T.i++; T.t = 0; tourGo(); } else tourStop(); }
  return true;
}
let tb = ''; function tourBar() { const u = clamp(T.t / TOUR[T.i].s, 0, 1).toFixed(3), k = T.i + '/' + u; if (k === tb) return; tb = k; [...$('ts').children].forEach((e, i) => e.style.setProperty('--u', i < T.i ? 1 : i > T.i ? 0 : u)); }
async function awake(on) { try { if (on && !T.lock && navigator.wakeLock) { const l = await navigator.wakeLock.request('screen'); if (!T.play) { l.release(); return; } T.lock = l; l.addEventListener('release', () => { if (T.lock === l) T.lock = null; }); } else if (!on && T.lock) { const l = T.lock; T.lock = null; await l.release(); } } catch (e) { } }
function tourUI() {
  document.body.classList.toggle('touring', T.on); const b = $('tp'); b.setAttribute('aria-label', T.play ? 'Pausa' : 'Riprendi il tour'); b.classList.toggle('play', !T.play); ageUI(); awake(T.play);
}
function tourStart(i = 0) { casetta(false); mobili(false); hideHint(); DRIFT.on = false; if ($('plan').classList.contains('on')) plan(false); T.on = T.play = true; T.i = i; T.t = 0; tb = ''; tourGo(); tourUI(); address(); if (typed) $('tp').focus({ preventScroll: true }); }
function tourPause() { if (!T.play) return; T.play = false; if (S.tr) { S.queue = []; S.end = null; } else turn = null; tourUI(); wake(); }
function tourPlay() { if (T.play) return; T.play = true; tourGo(true); tourUI(); }
function tourMove(d) { if (d < 0 && (T.t > 2.5 || T.i === 0)) d = 0; if (T.i + d >= TOUR.length) { tourStop(); return; } T.i += d; T.t = 0; T.play = true; tourGo(true); tourUI(); }
function tourStop() { if (!T.on) return; const f = typed && $('tour').contains(document.activeElement); if (S.tr) S.queue = []; T.on = T.play = false; T.next = null; tourUI(); address(); if (f) $('go').focus({ preventScroll: true }); wake(); }
function tourKey(e) { const f = { ' ': () => T.play ? tourPause() : tourPlay(), Escape: tourStop, ArrowRight: () => tourMove(1), ArrowLeft: () => tourMove(-1) }[e.key]; if (!f) return false; e.preventDefault(); f(); return true; }
$('ts').append(...TOUR.map(() => document.createElement('i')));
$('go').onclick = () => tourStart(); $('tp').onclick = () => T.play ? tourPause() : tourPlay(); $('tb').onclick = () => tourMove(-1); $('tf').onclick = () => tourMove(1); $('tx').onclick = tourStop;
document.addEventListener('visibilitychange', () => { if (!document.hidden && T.play) { T.lock = null; awake(true); } });

$('day').onclick = () => light('d'); $('eve').onclick = () => light('e'); $('real').onclick = () => style('f'); $('kaw').onclick = () => style('k');
$('room').onclick = () => { const b = $('room'); b.setAttribute('aria-expanded', b.getAttribute('aria-expanded') !== 'true'); };
let back = null; function plan(on) { if (on) { tourPause(); chiudi(); } $('plan').classList.toggle('on', on); if (on) { back = document.activeElement; $('close').focus(); } else if (back) back.focus({ preventScroll: true }); }
$('map').onclick = () => plan(true); $('close').onclick = () => plan(false);
$('big').style.setProperty('--ar', (PLAN.y1 - PLAN.y0) / (PLAN.x1 - PLAN.x0));
for (const r in ROOMS) {
  const R = ROOMS[r], b = document.createElement('button'), s = document.createElement('span'); s.textContent = R.n; b.append(s); b.dataset.r = r; if (R.s) b.className = 's';
  b.style.left = (R.p[1] - PLAN.y0) / (PLAN.y1 - PLAN.y0) * 100 + '%'; b.style.top = (R.p[0] - PLAN.x0) / (PLAN.x1 - PLAN.x0) * 100 + '%'; b.disabled = !NODES[R.at]; if (b.disabled) b.title = 'In arrivo'; b.onclick = () => { plan(false); visit(r); }; $('big').append(b);
}
function visit(r) { tourStop(); walkTo(ROOMS[r].at, yawOf(r)); }
for (const e of [$('me1'), $('me2')]) e.innerHTML = '<svg viewBox="-28 -28 56 56"><path d="M0 0-14-24A28 28 0 0 1 14-24Z" opacity=".45"/><circle r="6" stroke="#fff" stroke-width="2.4"/></svg>';
addEventListener('hashchange', () => { if (/-kawaii$|-casetta$/.test(location.hash)) style('k'); { const h = /-mobili$/.test(location.hash) && parse(location.hash); if (h) { style('f'); mobili(true); if (h.a !== null) grow(h.a); if (NODES[S.node][2] !== h.r) visit(h.r); address(); return; } } { const h = /-casetta$/.test(location.hash) && parse(location.hash); if (h) { if (h.a !== null) grow(h.a); casetta(true, h.r); return; } } if (/^#tour(-kawaii)?$/.test(location.hash)) { if (!T.on) tourStart(); return; } const h = parse(location.hash); if (h && h.r + (h.a ? '-' + h.a : '') !== shown) { if (h.a !== null) grow(h.a); if (NODES[S.node][2] !== h.r) visit(h.r); } });

/* ---------- la casetta: la stanza vista da fuori, come in un videogioco (solo kawaii) ---------- */
const VIE = ['salotto', 'cucina', 'camera', 'neonata', 'studio', 'corridoio', 'bagno', 'attesa', 'sedute', 'wc']; // giro delle stanze
const LATO = { salotto: 1, camera: 3, corridoio: 1, neonata: 1, attesa: 2, sedute: 2 }; // da che lato si comincia (0 se non c'e'); ogni casetta ne ha quattro
const C = { on: false, r: null, l: 0, z: 1, x: 0, y: 0, su: 0, key: '', p: new Map(), d: 0, m: 0, t: 0 };
const casa_ = r => r === 'neonata' && goal ? 'neo' + goal : r, foto = (r, l, m) => `c/${m}-${casa_(r)}${(l + 4) % 4}.webp`, cs = $('cst'), ci = [...cs.children], luce = () => sun || S.mode;
const posa = () => { const q = C.q * (C.z - 1) / 2 + C.q * .12 * (C.z > 1.01); C.x = clamp(C.x, -q, q); C.y = clamp(C.y, -q, q); cs.style.transform = `translate3d(${C.x.toFixed(1)}px,${C.y.toFixed(1)}px,0) scale(${C.z.toFixed(3)})`; };
function misura() { const w = innerWidth, h = innerHeight, basso = h < 480; C.q = Math.min(w, h - (basso ? 0 : w < 700 ? 150 : 100)); cs.style.setProperty('--lato', C.q + 'px'); cs.style.marginTop = (-C.q / 2 + (basso ? 0 : w < 700 && h < 760 ? 12 : -10)) + 'px'; posa(); }
async function mostra() {             // si aspetta l'immagine pronta, poi la dissolvenza
  const m = luce(), src = foto(C.r, C.l, m); $('cas').classList.toggle('sera', m === 'e'); $('cas').classList.toggle('bimba', C.r === 'neonata'); if (C.key === src) return; C.key = src; const i = 1 - C.su, im = ci[i]; im.classList.remove('su'); im.src = src; $('cas').setAttribute('aria-busy', true);
  try { await im.decode(); } catch (e) { if (C.key === src) { C.key = ''; $('cas').removeAttribute('aria-busy'); } return; }
  if (C.key !== src) return; $('cas').removeAttribute('aria-busy'); C.su = i; im.style.zIndex = 1; ci[1 - i].style.zIndex = 0; im.classList.add('su'); im.alt = `${nameOf(C.r)} vista da fuori, come una casetta`; ci[1 - i].alt = '';
  clearTimeout(C.w); C.w = setTimeout(() => { if (C.su === i) ci[1 - i].classList.remove('su'); }, 300);
  const v = VIE[(VIE.indexOf(C.r) + 1) % VIE.length]; clearTimeout(C.pre); C.pre = setTimeout(() => { if (C.on) { C.cache = [foto(C.r, C.l + 1, m), foto(C.r, C.l - 1, m), foto(C.r, C.l, m === 'd' ? 'e' : 'd'), foto(v, lato0(v), m)].map(u => { const q = new Image(); q.src = u; return q; }); loadLo(keyOf(ROOMS[C.r].at)).catch(() => { }); } }, 350);
}
const lato0 = r => LATO[casa_(r)] || 0;
function stanza(r) { C.r = r; C.l = lato0(r); C.z = 1; C.x = C.y = 0; posa(); roomInfo(r); ageUI(); address(); mostra(); }
function casetta(on, r) {
  if (on === C.on) { if (on && r && r !== C.r) stanza(r); return; } if (on && S.style !== 'k' && look !== 'k') return;
  C.on = on; document.body.classList.toggle('casing', on); $('iso').setAttribute('aria-pressed', on);
  if (on) { if (T.on) { C.on = false; tourStop(); C.on = true; } hideHint(); DRIFT.on = false; S.queue = []; misura(); stanza(r || NODES[S.tr ? S.tr.b : S.node][2]); } else { C.key = ''; ci.forEach(i => i.classList.remove('su')); roomInfo(NODES[S.node][2]); ageUI(); address(); size(); }
}
function gira(d) { C.l = (C.l + d + 4) % 4; C.z = 1; C.x = C.y = 0; posa(); scoperto(); mostra(); }
function scoperto() { $('ch').classList.add('off'); try { localStorage.setItem('casa-giro', '1'); } catch (e) { } }
function passa(d) { stanza(VIE[(VIE.indexOf(C.r) + d + VIE.length) % VIE.length]); }
async function entra() {              // dentro la stanza, senza attraversare la casa
  const r = C.r, n = ROOMS[r].at; try { await loadLo(keyOf(n)); } catch (e) { return; } if (!C.on || C.r !== r || !has(keyOf(n))) return;
  S.tr = null; S.queue = []; S.end = null; S.v = S.vy = S.vp = 0; S.fade = null; turn = null; S.node = n; S.pos = NODES[n].slice(0, 2); S.yaw = yawOf(r); S.pitch = -7; S.zoom = 1; arrive(); onRest(); casetta(false); wake();
}
function casKey(e) { const k = e.key.length === 1 ? e.key.toLowerCase() : e.key, f = { ArrowLeft: () => passa(-1), ArrowRight: () => passa(1), ArrowUp: () => gira(1), ArrowDown: () => gira(-1), r: () => gira(1), Enter: entra, Escape: () => casetta(false), c: () => casetta(false) }[k]; if (k === 'l' || k === 'k') return false; if (f) { e.preventDefault(); f(); } return true; }
function ingrandisci(k, x, y) { const z = clamp(C.z * k, 1, 4), q = z / C.z, a = x - innerWidth / 2, b = y - innerHeight / 2; C.x = a - (a - C.x) * q; C.y = b - (b - C.y) * q; C.z = z; if (z === 1) C.x = C.y = 0; posa(); }
{
  const el = $('cas'), due = () => { const [a, b] = [...C.p.values()]; return [Math.hypot(a[0] - b[0], a[1] - b[1]) || 1, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; };
  el.addEventListener('pointerdown', e => { if (e.target.closest('button')) return; try { el.setPointerCapture(e.pointerId); } catch (x) { } C.p.set(e.pointerId, [e.clientX, e.clientY]); if (C.p.size === 1) { C.d = C.m = 0; C.solo = true; } else { C.solo = false; C.due = due(); } });
  el.addEventListener('pointermove', e => {
    const p = C.p.get(e.pointerId); if (!p) return; const dx = e.clientX - p[0], dy = e.clientY - p[1]; p[0] = e.clientX; p[1] = e.clientY; C.m += Math.abs(dx) + Math.abs(dy);
    if (C.p.size > 1) { const n = due(), o = C.due; C.x += n[1] - o[1]; C.y += n[2] - o[2]; ingrandisci(n[0] / o[0], n[1], n[2]); C.due = n; scoperto(); return; }
    if (C.z > 1.01) { C.x += dx; C.y += dy; posa(); } else if (C.solo) { C.d += dx; cs.style.transform = `translate3d(${(C.d * .25).toFixed(1)}px,0,0)`; }
  });
  const fine = e => {
    if (!C.p.delete(e.pointerId) || C.p.size) { if (C.p.size === 1) C.solo = false; return; }
    if (C.solo && C.z <= 1.01 && Math.abs(C.d) > 44 && e.type === 'pointerup') { gira(C.d < 0 ? 1 : -1); return; } posa();
    if (C.solo && C.m < 8 && e.type === 'pointerup') { if (e.timeStamp - C.t < 330) { C.t = 0; ingrandisci(C.z > 1.3 ? 1 / C.z : 2.3, e.clientX, e.clientY); } else C.t = e.timeStamp; }
  };
  el.addEventListener('pointerup', fine); el.addEventListener('pointercancel', fine);
  el.addEventListener('wheel', e => { e.preventDefault(); ingrandisci(Math.exp(-e.deltaY * .0016), e.clientX, e.clientY); }, { passive: false });
  addEventListener('resize', () => { if (C.on) misura(); }); try { if (localStorage.getItem('casa-giro')) $('ch').classList.add('off'); } catch (e) { }
  $('iso').onclick = () => casetta(!C.on); $('cpr').onclick = () => passa(-1); $('cne').onclick = () => passa(1); $('cgi').onclick = () => gira(1); $('cin').onclick = entra;
}

/* ---------- i mobili veri: si tocca un mobile e compare quello che si puo' comprare (solo realistica) ---------- */
const NEGOZI = { m: ['Mondo Convenienza', 'Trasporto e montaggio a parte'], d: ['Deghi', ''], i: ['IKEA', 'Consegna a parte, oppure ritiro in negozio'], j: ['JYSK', 'Consegna a parte, oppure ritiro in negozio'] }; for (const [k, n] of Object.entries({ k: 'SKLUM', b: 'Beliani', t: 'benuta', l: 'Lampade.it', g: 'SONGMICS', o: 'Miliboo' })) NEGOZI[k] = [n, 'Da vedere sul sito'];
const K = { on: false, f: 0, sel: null, lista: false, pin: [], dati: null, alt: {}, j: 0 }; try { K.alt = JSON.parse(localStorage.getItem('casa-mobili')) || {}; } catch (e) { }
const euro = (v, tondo) => { const [a, b] = (tondo || Number.isInteger(v) ? Math.round(v) + '' : v.toFixed(2)).split('.'); return a.replace(/\B(?=(\d{3})+$)/g, '.') + (b ? ',' + b : '') + '\u00a0€'; };
const mid = m => m.r + '-' + m.i, quale = m => { const a = K.alt[mid(m)]; return typeof a === 'string' ? Math.max(0, m.p.findIndex(x => x[0] === a)) : a && m.p[a] ? +a : 0; }; // la scelta di chi guarda, se c'e' ancora; altrimenti la prima
const scelto = m => m.p[quale(m)], costo = m => { const [s, q] = scelto(m); return K.dati.prodotti[s].p * q; }, gma = d => d.split('-').reverse().map(Number).join('/');
const ce = m => m.e === undefined || m.e === S.age, qui = () => K.dati ? K.dati.mobili.filter(m => m.r === NODES[S.node][2] && ce(m)) : [];
const E = (t, c, x, ...f) => { const e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; e.append(...f); return e; };
const fotina = (p, grande) => { const b = E('span', 'fo'), i = new Image(); i.alt = ''; i.referrerPolicy = 'no-referrer'; if (p.s === 'k') i.style.objectPosition = '50% ' + (/lampad/i.test(p.n) ? 12 : /specchi/i.test(p.n) ? 30 : /testier|sedi/i.test(p.n) ? 62 : 88) + '%'; i.loading = grande ? 'eager' : 'lazy'; i.decoding = 'async'; i.onerror = () => { i.remove(); b.classList.add('no'); b.textContent = grande ? 'La foto è sul sito del negozio' : ''; }; i.src = p.f + (p.s === 'i' ? '?f=' + (grande ? 'm' : 'xxs') : ''); b.append(i); return b; };
async function mobili(on) {
  if (on === K.on) return; if (on && (S.style === 'k' || T.on) && look !== 'f') return; const b = $('mob');
  K.on = on; b.setAttribute('aria-pressed', on); document.body.classList.toggle('mobing', on); if (!on) { chiudi(); pallini(); suggerisci(''); address(); wake(); return; }
  DRIFT.on = false; $('room').setAttribute('aria-expanded', false); address();
  if (!K.dati) { b.setAttribute('aria-busy', true); try { const r = await fetch('mobili.json'); if (!r.ok) throw Error(r.status); K.dati = await r.json(); } catch (e) { if (K.on) { mobili(false); suggerisci('Non riesco a caricare i mobili: controlla la connessione e riprova', 4000); } return; } finally { b.removeAttribute('aria-busy'); } }
  if (K.on) { pallini(); suggerisci('Tocca un mobile per vedere quello vero', 7000); wake(); }
}
let sugT = 0; function suggerisci(t, ms) { const h = $('hint'); clearTimeout(sugT); if (t) { h.textContent = t; h.classList.remove('off'); sugT = setTimeout(() => h.classList.add('off'), ms); } else h.classList.add('off'); }
function pallini() {                 // un pallino su ogni mobile che si vede da qui, e il totale della stanza
  $('pins').textContent = ''; K.pin = []; const on = K.on && K.dati; $('pil').hidden = !on; if (!on) return; if (K.sel && !ce(K.sel)) chiudi();
  for (const [k, j, ...x] of K.dati.punti[dk(S.node)] || []) { const m = K.dati.mobili[k], el = E('button', 'pin'); el.setAttribute('aria-label', m.n); el.title = m.n; el.tabIndex = -1; el.onclick = () => scheda(m, j); $('pins').append(el); const p = []; for (let i = 0; i < x.length; i += 3) p.push(x.slice(i, i + 3)); K.pin.push({ el, p, k: 0, on: false }); }
  const q = qui(); $('pn').textContent = q.length + ' mobili qui'; $('pe').textContent = 'circa ' + euro(q.reduce((s, m) => s + costo(m), 0), true) + ' in tutto'; document.body.classList.toggle('culla', NODES[S.node][2] === 'neonata'); if (K.lista) elenco();
}
/* dove tocca un raggio: prima la geometria della casa, poi la scatola piu' piccola che contiene quel punto */
function raggio(o, d) {
  let t = 1e9; const prova = (v, I, n) => {
    for (let k = 0; k < n; k += 3) {
      const a = I[k] * 3, b = I[k + 1] * 3, c = I[k + 2] * 3, ax = v[a], ay = v[a + 1], az = v[a + 2], ux = v[b] - ax, uy = v[b + 1] - ay, uz = v[b + 2] - az, wx = v[c] - ax, wy = v[c + 1] - ay, wz = v[c + 2] - az;
      const px = d[1] * wz - d[2] * wy, py = d[2] * wx - d[0] * wz, pz = d[0] * wy - d[1] * wx, det = ux * px + uy * py + uz * pz; if (det > -1e-9 && det < 1e-9) continue;
      const sx = o[0] - ax, sy = o[1] - ay, sz = o[2] - az, u = (sx * px + sy * py + sz * pz) / det; if (u < 0 || u > 1) continue;
      const qx = sy * uz - sz * uy, qy = sz * ux - sx * uz, qz = sx * uy - sy * ux, w = (d[0] * qx + d[1] * qy + d[2] * qz) / det; if (w < 0 || u + w > 1) continue;
      const r = (wx * qx + wy * qy + wz * qz) / det; if (r > .05 && r < t) t = r;
    }
  };
  prova(geoData.v, geoData.i, S.age ? geoData.nb : geoData.i.length); const g = S.age && ageData[S.age]; if (g) prova(g.v, g.i, g.i.length); return t < 1e9 ? [0, 1, 2].map(i => o[i] + d[i] * t) : null;
}
const dentro = (b, p) => {           // scatola dritta, tonda (1) o tonda appesa al muro (2)
  const x = p[0] - b[0], y = p[1] - b[1], z = p[2] - b[2], c = Math.cos(b[6] * D2R), n = Math.sin(b[6] * D2R), u = (c * x + n * y) / b[3], v = (c * y - n * x) / b[4], w = z / b[5];
  return b[7] === 1 ? u * u + v * v <= 1 && Math.abs(w) <= 1 : b[7] === 2 ? u * u + w * w <= 1 && Math.abs(v) <= 1 : Math.abs(u) <= 1 && Math.abs(v) <= 1 && Math.abs(w) <= 1;
};
function tocca(d) {
  if (!K.dati || !geoData) return null; const p = raggio([S.pos[0], S.pos[1], EYE], d); if (!p) return null; let m = null, s = 1e9;
  for (const q of K.dati.mobili) if (ce(q)) q.b.forEach((b, j) => { const v = b[3] * b[4] * b[5]; if (v < s && dentro(b, p)) { s = v; m = [q, j]; } });
  return m;
}
const libero = (x, y) => { const c = H <= 480; return x > 14 && x < W - 14 && y > 14 && y < H - 14 && !(x > W - (c ? 244 : 134) && y < (c ? 134 : 244)) && !(x < 200 && y < 96) && !(y > H - 166 && x < (W < 800 ? 114 : 152)) && !(y > H - 104 && x > W - 104); }; // lontano dai comandi
const basso = () => W < 700 && H > 480; // telefono in verticale: la scheda sta sotto, altrimenti di lato
function guarda(m, j) {             // gira lo sguardo: il mobile resta nella parte di schermo libera dalla scheda
  const b = m.b[j], dx = b[0] - S.pos[0], dy = b[1] - S.pos[1], [tx, ty] = tans(), r = $('sch').getBoundingClientRect(); let yaw = Math.atan2(dy, dx) / D2R, pitch = Math.atan2(b[2] - EYE, Math.max(.6, Math.hypot(dx, dy))) / D2R;
  if (basso()) pitch -= Math.atan(r.height / H * .92 * ty) / D2R; else yaw += Math.atan(r.right / W * tx) / D2R; turnTo(yaw, clamp(pitch, -70, 40));
}
const ico = (l, p, f) => { const b = E('button', 'ib'); b.setAttribute('aria-label', l); b.innerHTML = `<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="${p}"/></svg>`; b.onclick = f; return b; };
const ICX = 'M5 5l14 14M19 5 5 19', ICB = 'M14.5 5 8 12l6.5 7';
function apri(...f) { const s = $('sch'); if (s.hidden) K.da = document.activeElement; s.replaceChildren(...f); s.hidden = false; s.scrollTop = 0; document.body.classList.add('scheda'); $('room').setAttribute('aria-expanded', false); suggerisci(''); if (typed) s.querySelector('.ib:last-child').focus({ preventScroll: true }); }
function chiudi() {
  if (!K.sel && !K.lista) return; const f = typed && $('sch').contains(document.activeElement); K.sel = null; K.lista = K.daLista = false; $('sch').hidden = true; document.body.classList.remove('scheda'); if (f) (K.da && K.da.isConnected ? K.da : $('mob')).focus({ preventScroll: true }); wake();
}
function scheda(m, j = 0) {
  const c = quale(m), [id, n, nota] = m.p[c], p = K.dati.prodotti[id], [neg, tra] = NEGOZI[p.s], nuovo = K.sel !== m || K.j !== j; K.sel = m; K.j = j; const daL = K.daLista; K.lista = false;
  const su = E('header', '', '', ...(daL ? [ico('Torna alla lista', ICB, elenco)] : []), E('p', '', 'Al posto di: ' + m.n.toLowerCase(), E('small', '', /\d$/.test(m.d) ? m.d + ' cm' : m.d)), ico('Chiudi', ICX, chiudi));
  const fo = fotina(p, true), fb = E('button', 'fb', '', fo); fb.setAttribute('aria-label', 'Ingrandisci la foto'); fb.onclick = () => { const g = $('sch').classList.toggle('foto'); fb.setAttribute('aria-label', g ? 'Rimpicciolisci la foto' : 'Ingrandisci la foto'); };
  const pr = E('p', 'pr', '', E('b', '', euro(p.p))); if (p.o) pr.append(E('s', '', euro(p.o)), E('em', '', '−' + Math.round((1 - p.p / p.o) * 100) + '%'));
  const mi = /\d$|\)$|telo$/.test(p.m) ? p.m.replace(/( \(altezza\)| \(larghezza\)| a telo)?$/, ' cm$1') : p.m || '', corta = mi.length < 27; // le misure brevi stanno accanto alla foto, quelle lunghe nell'elenco
  const te = E('div', 'te', '', E('span', 'ne', neg), E('h2', '', p.n), pr); if (n > 1) te.append(E('p', 'qt', `Ne servono ${n}: ${euro(Math.round(p.p * n * 100) / 100)}`));
  if (mi && corta) te.append(E('p', 'qt', mi));
  if (p.z) te.append(E('p', 'qt', 'Esaurito adesso: scegline un altro.'));
  const al = []; if (m.p[1]) al.push(E('div', 'al', '', ...m.p.map(([s, q], k) => { const o = K.dati.prodotti[s], b = E('button', o.z ? 'z' : '', '', fotina(o), E('small', '', euro(o.p * q, true))); b.setAttribute('aria-label', `Scelta ${k + 1} di ${m.p.length}: ${o.n}, ${euro(Math.round(o.p * q * 100) / 100)}, ${NEGOZI[o.s][0]}` + (o.z ? ', esaurito' : '')); b.setAttribute('aria-pressed', k === c); b.onclick = () => { K.alt[mid(m)] = s; try { localStorage.setItem('casa-mobili', JSON.stringify(K.alt)); } catch (e) { } const t = $('sch').scrollTop; K.daLista = daL; scheda(m, j); pallini(); $('sch').scrollTop = t; if (typed) $('sch').querySelectorAll('.al button')[k].focus({ preventScroll: true }); }; return b; })));
  const dl = E('dl'); for (const [t, d] of [['Misure', corta ? '' : mi], ['Materiali', p.a], ['Spedizione', p.sp ? euro(p.sp) : tra], ['Codice', p.c]]) if (d) dl.append(E('div', '', '', E('dt', '', t), E('dd', '', d)));
  const nuova = (K.dati.novita || []).find(x => x.r === m.r && x.i === m.i && x.ora === p.n), no = [p.x, nota, m.w, nuova && (nuova.t === 'tornato' ? `Di nuovo disponibile dal ${gma(nuova.d)}.` : `Entrato il ${gma(nuova.d)} al posto di ${nuova.via}, ${{ finito: 'che non si vende più', caro: 'diventato troppo caro', cieco: 'che non si riesce più a controllare' }[nuova.t] || 'esaurito'}.`)].filter(Boolean).join(' '), pz = []; if (no) pz.push(E('p', 'no', no));
  const a = E('a', 'va', 'Vedi su ' + neg); a.href = p.u; a.target = '_blank'; a.rel = 'noopener noreferrer';
  $('sch').classList.remove('foto'); $('sch').setAttribute('aria-label', m.n + ': mobile vero'); apri(su, E('div', 'pz', '', fb, te), ...al, dl, ...pz, E('p', 'vi', `Controllato il ${gma(p.v || K.dati.visto)}. La lista si aggiorna da sola ogni giorno.`), E('footer', '', '', a)); K.daLista = daL;
  $('live').textContent = `${m.n}: ${p.n}, ${euro(p.p)}, ${neg}`; if (nuovo) guarda(m, j); wake();
}
function elenco() {                  // tutti i mobili della stanza, con il totale
  const q = qui(), t = l => euro(l.reduce((s, m) => s + costo(m), 0), true), tutti = K.dati.mobili.filter(ce); K.sel = null; K.lista = true;
  apri(E('header', '', '', E('p', '', nameOf(NODES[S.node][2]) + ': circa ' + t(q), E('small', '', 'Tutta la casa: circa ' + t(tutti))), ico('Chiudi', ICX, chiudi)),
    E('ul', '', '', ...q.map(m => { const [s, n] = scelto(m), p = K.dati.prodotti[s], b = E('button', '', '', fotina(p), E('span', '', m.n, E('small', '', p.n + (n > 1 ? `, ${n} pezzi` : ''))), E('b', '', euro(costo(m), true))); b.onclick = () => { K.daLista = true; scheda(m); }; return E('li', '', '', b); })),
    E('p', 'vi', 'Spedizione e montaggio esclusi.')); $('sch').classList.remove('foto'); $('sch').setAttribute('aria-label', 'Mobili della stanza'); K.daLista = false; wake();
}
$('mob').onclick = () => mobili(!K.on); $('pil').onclick = elenco;

/* ---------- avvio ---------- */
const fonts = new Set(); function font(f) { if (!inked || fonts.has(f)) return; fonts.add(f); const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = `https://fonts.googleapis.com/css2?family=${f}&display=swap`; document.head.append(l); }
let inked = false; // i caratteri arrivano dopo la prima immagine
async function start() {
  gl = cv.getContext('webgl2', { alpha: false, antialias: true, depth: true, powerPreference: 'high-performance' });
  if (!gl) { $('err').style.display = 'grid'; return; }
  try { if (localStorage.getItem('casa-hint')) { hinted = true; $('hint').classList.add('off'); } if (localStorage.getItem('casa-luce') === 'e') { S.mode = 'e'; $('day').setAttribute('aria-pressed', false); $('eve').setAttribute('aria-pressed', true); } if (localStorage.getItem('casa-stile') === 'k') S.style = 'k'; } catch (e) { } if (/-kawaii$|-casetta$/.test(location.hash)) S.style = 'k'; if (/-mobili$/.test(location.hash)) S.style = 'f'; worn(S.style); const veri = /-mobili$/.test(location.hash) && parse(location.hash); const fuori = /-casetta$/.test(location.hash);
  const auto = /^#tour(-kawaii)?$/.test(location.hash), h = parse(location.hash) || { r: START }; S.age = goal = h.a || 0; S.node = ROOMS[h.r].at; S.yaw = yawOf(h.r); if (auto) { S.node = TOUR[0].n; S.yaw = TOUR[0].y[0]; S.pitch = TOUR[0].p; } S.pos = NODES[S.node].slice(0, 2);
  cv.addEventListener('webglcontextlost', e => { e.preventDefault(); cancelAnimationFrame(raf); raf = 0; });
  cv.addEventListener('webglcontextrestored', () => { POOL = 2; resScale = Math.min(resScale, .8); S.tr = null; S.queue = []; S.pos = NODES[S.node].slice(0, 2); setupGL(); size(); arrive(); onRest(); });
  setupGL(); new ResizeObserver(size).observe(cv); size(); dress(); arrive(); if (fuori && parse(location.hash)) casetta(true, h.r);
  const first = loadLo(keyOf(S.node)); wantHD(keyOf(S.node));
  try { await first; } catch (e) { } inked = true; font('Zen+Kaku+Gothic+New:wght@400;500;700'); dress(); wake(); onRest(); if (auto && !T.on) tourStart(); if (veri) mobili(true);
  loadGeo().catch(() => setTimeout(() => loadGeo().catch(() => { }), 3000));
  for (const n of Object.keys(NODES)) { try { await loadLo(keyOf(n)); } catch (e) { } }
}
window.casa = { S, wake, near: n => { const e = NEXT[n][0]; return { to: e.to, yaw: bearing(n, e) }; }, N: NODES, hd: n => { loadLo(keyOf(n)); wantHD(keyOf(n), false); }, reset: () => { S.tr = null; S.queue = []; arrive(); onRest(); wake(); },
  pose: (b, u) => { const a = S.tr ? S.tr.a : S.node, c = NEXT[a].find(e => e.to === b).c; S.tr = { a, b, c, s: c.len * u }; S.pos = along(c, c.len * u); S.rings = 0; frozen = true; draw(); marker(); }, visit, walkTo, light, grow, style, key: keyOf, C, K, mobili, scheda, elenco, chiudi, tocca, verso, casetta, gira, passa, entra, T, TOUR, tour: tourStart, tourMove, slots: () => slots, ready: () => ({ geo: !!geo, depth: Object.values(depth).filter(d => d.k > 5).length, lo: Object.values(lo).filter(l => l.tex).length, hd: slots.map(s => [s.key, s.up.join('')]) }) };
start();
}
