# the house, part 1: files, pictures, rooms, light, windows, candles
from patch import rep
# ---- the light map of the people can be swapped for the one of a storey
rep("half: { value: 1 } };", "half: { value: 1 }, ls: { value: 1024 }, ld: { value: null }, inn: { value: 0 }, amb: { value: 1 } }; // ls: points of the light map, ld: from where the light comes (only indoors), inn: 1 indoors, amb: light of the night sky")
rep("uniform sampler2D uLm; uniform float uHalf; uniform float uFire; uniform float uWet; uniform float uT; varying vec3 vWP; varying vec3 vWN;", "uniform sampler2D uLm, uLd; uniform float uHalf, uFire, uWet, uT, uLs, uIn, uAmb; varying vec3 vWP; varying vec3 vWN;")
rep("vec2 q = (p/(2.*uHalf) + .5)*${LM.toFixed(1)} - .5,", "vec2 q = (p/(2.*uHalf) + .5)*uLs - .5,")
rep("h0 = (i - .5 + w1/a)/${LM.toFixed(1)}, h1 = (i + 1.5 + w3/b)/${LM.toFixed(1)};", "h0 = (i - .5 + w1/a)/uLs, h1 = (i + 1.5 + w3/b)/uLs;")
rep("vec3 lampAt(vec2 p){ vec4 a = lmAt(p); return a.rgb*2.6 + vec3(1.,.42,.12)*a.a*2.8*uFire; }", """vec3 lampAt(vec2 p){ vec4 a = lmAt(p); return a.rgb*2.6 + vec3(1.,.42,.12)*a.a*2.8*uFire; }
vec3 sideAt(vec2 p){ return texture2D(uLd, p/(2.*uHalf) + .5).rgb*2. - 1.; }
float sideL(vec2 p, vec3 n){ return uIn < .5 ? 1. : 1.45*max(1. + dot(n*abs(n), sideAt(p))*1.25, .12); } // indoors: brighter on the side where the lamp is""")
rep("{ uLm: U.lm, uHalf: U.half, uFire: U.fire, uWet: U.wet, uT: U.t });", "{ uLm: U.lm, uHalf: U.half, uFire: U.fire, uWet: U.wet, uT: U.t, uLs: U.ls, uLd: U.ld, uIn: U.inn, uAmb: U.amb });")
# people
rep("L = lampAt(vWP.xz)*(1.1*exp(-max(vWP.y - 4., 0.)*.2)) + vec3(.34,.32,.42); float nv", "L = lampAt(vWP.xz)*(1.1*exp(-max(vWP.y - 4., 0.)*.2)*sideL(vWP.xz, normalize(vWN))) + vec3(.34,.32,.42)*uAmb; float nv", 2)
rep("outgoingLight += (vec3(.42,.18,.18) + L*.4)*rim", "outgoingLight += (vec3(.42,.18,.18)*uAmb + L*(.4 + .85*uIn))*rim", 2)
rep("outgoingLight += vec3(1.,.6,.5)*(pow(mh, 24.)*(.03 + .10*dk) + gloss*pow(mh, 70.)*1.1);", "outgoingLight += vec3(1.,.6,.5)*uAmb*(pow(mh, 24.)*(.03 + .10*dk) + gloss*pow(mh, 70.)*1.1);")
rep("(L*(.22 + 1.5*exp(-13.*h*h)) + vec3(.55,.2,.18)*smoothstep(.2, 1., R.y)); }`}\n        outgoingLight += tx.rgb*glowE", "(L*(.22 + 1.5*exp(-13.*h*h)) + vec3(.55,.2,.18)*uAmb*smoothstep(.2, 1., R.y)); }`}\n        outgoingLight += tx.rgb*glowE")
# ---- the picture of the frame
rep("U.fire.value = .9 + .12 * Math.sin(U.t.value * 11) + .08 * Math.sin(U.t.value * 23.7); showCars(L.far);", "U.fire.value = .9 + .12 * Math.sin(U.t.value * 11) + .08 * Math.sin(U.t.value * 23.7); if (HO) HO.see(c); else { showCars(L.far);")
rep("if (L.shadow && fN % L.shadow === 0) renderer.shadowMap.needsUpdate = true;\n", "if (L.shadow && fN % L.shadow === 0) renderer.shadowMap.needsUpdate = true; }\n")
rep("m.uniforms.ex.value = renderer.toneMappingExposure;", "m.uniforms.ex.value = renderer.toneMappingExposure; m.uniforms.nf.value.set(camera.near, camera.far);")
# ---- the house itself
rep("/* ================= the hunt ================= */", r"""/* ================= the house =================
   One night plays indoors, in an apartment building with three storeys. vampire-house-1.bin, -2.bin and -3.bin hold one storey each: the
   shapes of all rooms, the light that was calculated for them, what shiny things reflect, the light for people, and walls and furniture as
   obstacles. vampire-house-real.bin (or -comic.bin) holds the pictures of all materials and the things that move. Nothing of this is
   loaded before that night comes near. Everything was modelled, painted and lit for this game. */
const HS = { q: {}, tex: null, prop: null }; let HO = null; // HO: the storey in which we are; null: out in the city
const houseFile = k => HS.q[k] ||= cityFile(`vampire-house-${k}.bin`).catch(e => { HS.q[k] = null; throw e; }), STYLE = COMIC ? 'comic' : 'real';
const houseSoon = no => { for (const k of [STYLE, no]) houseFile(k).catch(() => {}); };
const raster = (T, w, h, d) => { const t = new THREE.DataTexture(d, w, h, T); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return t; };
const picture = async (buf, o, mip) => { const t = new THREE.Texture(await bitmap(buf, o)); t.flipY = false; t.generateMipmaps = !!mip; t.magFilter = THREE.LinearFilter; t.minFilter = mip ? THREE.LinearMipmapLinearFilter : THREE.LinearFilter; t.needsUpdate = true; return t; };
/* the shapes: corners as whole numbers. aP: place and material, aT: colour and glow, aU: place in the picture, aL: place in the light map */
function houseShape(all, m, box) {
  const [nv, , ...k] = m, g = new THREE.BufferGeometry(), I = k.pop(), get = (T, o, two) => { const a = undo(T, all, o[0], o[1], nv); return new THREE.BufferAttribute(a, a.length / nv, two); };
  g.setAttribute('aP', get(Int16Array, k[0])); g.setAttribute('aN', get(Int8Array, k[1], true)); g.setAttribute('aT', get(Uint8Array, k[2], true)); g.setAttribute('aU', get(Int16Array, k[3])); if (k[4]) g.setAttribute('aL', get(Uint16Array, k[4], true));
  g.setIndex(new THREE.BufferAttribute(undo(Uint16Array, all, I[0], I[1]), 1)); const P = g.attributes.aP.array; if (box) g.boundingSphere = new THREE.Sphere(v3((box.x0 + box.x1) / 2, box.h / 2, (box.z0 + box.z1) / 2), Math.hypot(box.x1 - box.x0, box.h + 5, box.z1 - box.z0) / 2 + 1); else { let r = 0; for (let i = 0; i < P.length; i += 4) r = Math.max(r, Math.hypot(P[i], P[i + 1], P[i + 2])); g.boundingSphere = new THREE.Sphere(v3(0, 0, 0), r / 1600); } return g;
}
async function housePics() { // two stacks of pictures: materials that repeat, and sheets with doors, posters, book backs and the like
  if (HS.tex) return; const { buf, J, base } = await houseFile(STYLE), { gl, own, array, put, unpack, mips, free } = GLX, at = ([o, l]) => [base + o, l], s = level < 2 ? 1 : 2, S = [512 / s, 1024 / s], lists = [J.mats, J.sheets], tx = [], A = gl.TEXTURE_2D_ARRAY;
  lists.forEach((l, i) => { tx[i] = array(gl.SRGB8_ALPHA8, S[i], l.length, 8); if (i) for (const w of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(A, w, gl.CLAMP_TO_EDGE); if (!COMIC) { tx[i + 2] = array(gl.RGBA8, S[i] / 2, l.length, 2); if (i) for (const w of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(A, w, gl.CLAMP_TO_EDGE); } }); renderer.resetState();
  await pool(4, lists.flatMap((l, k) => l.map(([, c, a], i) => async () => { const [b, x] = await Promise.all([bitmap(buf, at(c), S[k]), a && bitmap(buf, at(a), S[k])]); put(tx[k], i, b, S[k]); if (x) unpack(tx[k + 2], i, x, S[k] / 2); b.close?.(); x?.close?.(); renderer.resetState(); })));
  for (const t of tx) mips(t); if (!COMIC) free(); const T = HS.tex = tx.map(t => { const q = new THREE.Texture(); own(q, t); q.raw = t; return q; }); T.metal = J.mats.findIndex(m => m[0] === 'metal'); renderer.resetState();
  const all = inflate(new Uint8Array(buf, base + J.mesh[0], J.mesh[1]), J.mesh[2]); HS.prop = {}; for (const k in J.props) HS.prop[k] = J.props[k].map(m => m && houseShape(all, [...m.slice(0, 6), 0, m[6]].filter((v, i) => i !== 6), 0));
}
const GL_HOUSE = () => `uniform highp sampler2DArray uCol, uAux; uniform sampler2D uMap, uEnv; uniform vec3 uLo, uHi, uMid; uniform vec2 uTile; uniform float uLift, uMetal; varying vec4 vC; varying vec2 vU, vL; flat varying vec2 vM;
${GL_LM}
vec3 dec(vec3 c){ return exp2(c*13. - 9.5) - .001381; } // the light is kept as a logarithm, from very dark to very bright
${COMIC ? GL_INK + `
vec3 soft4(vec2 u){ vec2 n = vec2(textureSize(uMap, 0)), q = u*n - .5, f = fract(q), i = q - f, g = 1. - f, w0 = g*g*g/6., w1 = (4. - 3.*f*f*(2. - f))/6., w3 = f*f*f/6., a = w0 + w1, b = 1. - a, h0 = (i - .5 + w1/a)/n, h1 = (i + 1.5 + w3/b)/n; return mix(mix(texture2D(uMap, h1).rgb, texture2D(uMap, vec2(h0.x, h1.y)).rgb, a.x), mix(texture2D(uMap, vec2(h1.x, h0.y)).rgb, texture2D(uMap, h0).rgb, a.x), a.y); }` : `
// what a shiny place shows: the picture of its own room, seen from the right spot
vec3 inRoom(vec3 p, vec3 R){ R += vec3(1e-5); vec3 t = (mix(uLo, uHi, step(0., R)) - p)/R, d = p + R*max(min(min(t.x, t.y), t.z), 0.) - uMid; d /= abs(d.x) + abs(d.y) + abs(d.z); vec2 f = d.y >= 0. ? d.xz : (1. - abs(d.zx))*vec2(d.x < 0. ? -1. : 1., d.z < 0. ? -1. : 1.), q = (1. + (f*.5 + .5)*62.)/64.; return dec(texture2D(uEnv, vec2((uTile.x + q.x)/uTile.y, q.y)).rgb); }`}
void main(){
  vec3 N = normalize(vWN), V = normalize(vWP - cameraPosition); vec2 uv = vec2(vU.x, 1. - vU.y); float plain = mod(vM.y, 2.), glow = mod(floor(vM.y*.5), 2.), wet = floor(vM.y*.25); vec4 tx = texture(uCol, vec3(uv, vM.x));
#ifdef MOVE
  vec3 E = lampAt(vWP.xz)*max(1. + dot(N*abs(N), sideAt(vWP.xz))*1.1, .2);
#else
  vec3 E = dec(${COMIC ? 'uWet < 0. ? texture2D(uMap, vL).rgb : soft4(vL)' : 'texture2D(uMap, vL).rgb'});
#endif
  E *= 1. + clamp((E.r - E.b)/(E.r + .001), 0., 1.)*(uFire - .9)*.45; // candles are never quite still
  E += uLift*vec3(.80,.84,1.2)*(.75 + .25*N.y);
${COMIC ? `  float ik = inkAt(tx.a, fwidth(uv)*PX)*(1. - plain); if (plain > .5) tx.rgb = vec3(1.); vec3 c = mix(tx.rgb*vC.rgb, INK, ik)*E;` : `  vec4 ax = texture(uAux, vec3(uv, vM.x)); vec2 dux = dFdx(uv), duy = dFdy(uv); float foot = max(length(dux), length(duy))*PX/512., gloss = ax.b, rel = uWet > .5 ? (1. - smoothstep(.005, .013, foot))*(1. - plain) : 0.; vec3 n = N; if (plain > .5) { tx.rgb = vec3(1.); gloss = .2; } gloss = max(gloss, wet*.85);
  if (rel > 0.) { vec3 r1 = cross(dFdy(vWP), N), r2 = cross(N, dFdx(vWP)), T = r1*dux.x + r2*duy.x, B = r1*dux.y + r2*duy.y; float s = inversesqrt(max(dot(T, T), dot(B, B)) + 1e-20); vec2 q = (ax.rg - .502)*2.*rel; n = normalize(T*s*q.x - B*s*q.y + N*sqrt(max(1. - dot(q, q), .1)));
    vec3 D = normalize(sideAt(vWP.xz + N.xz*.4)*vec3(1.6,1.,1.6) + N*.5 + vec3(0.,.1,0.)); E *= mix(1., clamp(1. + dot(n - N, D)*1.5/max(dot(N, D), .35), .3, 2.2), rel); }
  vec3 c = tx.rgb*vC.rgb*E; bool metal = vM.x == uMetal && plain < .5;
  if (uWet > .5 && gloss > .12) { float f = pow(1. - clamp(dot(-V, n), 0., 1.), 5.); c += inRoom(vWP, reflect(V, n))*gloss*gloss*(metal ? tx.rgb*vC.rgb*1.3 : vec3(.045 + .75*f)); }`}
  c = mix(c, vC.rgb*vC.a, glow); float z = length(vWP - cameraPosition); c = mix(vec3(.030,.020,.036)${COMIC ? '*.4' : ''}, c, exp(-z*z*.00055));
  gl_FragColor = vec4(c, 1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
const houseMat = (big, move, u) => new THREE.ShaderMaterial({ defines: { PX: big ? '1024.' : '512.', ...(move ? { MOVE: 1 } : {}) }, uniforms: { uCol: { value: HS.tex[big] }, uAux: { value: HS.tex[big + 2] || null }, uMetal: { value: big ? -1 : HS.tex.metal }, uLm: U.lm, uLd: U.ld, uHalf: U.half, uFire: U.fire, uWet: U.wet, uT: U.t, uLs: U.ls, uIn: U.inn, uAmb: U.amb, uLift: HLIFT, ...u },
  vertexShader: `attribute vec4 aP; attribute vec3 aN; attribute vec4 aT; attribute vec2 aU, aL; varying vec3 vWP, vWN; varying vec4 vC; varying vec2 vU, vL; flat varying vec2 vM;
  void main(){ vM = vec2(mod(aP.w, 64.), floor(aP.w/64.)); vU = aU/1024.; vL = aL; vC = vec4(aT.rgb*aT.rgb*5., aT.a*aT.a*8.); vec4 p = vec4(aP.xyz/1600., 1.); vWN = aN;
  #ifdef MOVE
    #ifdef USE_INSTANCING
    p = instanceMatrix*p; vWN = mat3(instanceMatrix)*vWN;
    #endif
    p = modelMatrix*p; vWN = mat3(modelMatrix)*vWN;
  #endif
    vWP = p.xyz; gl_Position = projectionMatrix*viewMatrix*p; }`, fragmentShader: GL_HOUSE() }), HLIFT = { value: .045 };
/* small flames with their glow, and the light of the moon that falls through the windows */
function houseLights(J, group) {
  const quad = n => { const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-.5, -.5, 0, .5, -.5, 0, .5, .5, 0, -.5, .5, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.setAttribute('iA', new THREE.InstancedBufferAttribute(new Float32Array(n.flatMap(f => f.slice(0, 4))), 4)); g.instanceCount = n.length; return g; };
  const add = (g, vs, fs, o) => { const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { t: U.t }, vertexShader: vs, fragmentShader: fs, ...o })); m.frustumCulled = false; m.renderOrder = 6; group.add(m); return m; }, g = quad(J.flames), head = 'attribute vec4 iA; varying vec2 v; varying float s; uniform float t; void main(){ v = position.xy*2.; s = fract(iA.x*.37 + iA.z*.71)*9.; vec4 p = viewMatrix*vec4(iA.xyz, 1.); ';
  add(g, head + 'p.xy += (position.xy*vec2(.75, 1.7) + vec2(0., .62))*iA.w; gl_Position = projectionMatrix*p; }', `varying vec2 v; varying float s; uniform float t; void main(){ vec2 p = v; float y = p.y*.5 + .5; p.x += sin(t*7. + s*5. + y*3.)*.16*y*y + sin(t*17. + s)*.05*y; float w = .62*pow(max(sin(pow(y, .62)*3.1416), 0.), .85)*(1. - y*.28), f = smoothstep(w, w*.45, abs(p.x)); vec3 c = mix(vec3(1.,.42,.08), vec3(1.,.86,.52), smoothstep(.95, .1, y)*smoothstep(w*1.05, 0., abs(p.x))); c = mix(vec3(.12,.22,.9), c, smoothstep(.02, .22, y)); gl_FragColor = vec4(c*f*2.6, 1.); }`);
  add(g, head + 'p.xyz *= 1. - .12/max(length(p.xyz), .5); p.xy += (position.xy*' + (COMIC ? '7.' : '11.') + ' + vec2(0., .6))*iA.w; gl_Position = projectionMatrix*p; }', 'varying vec2 v; varying float s; uniform float t; void main(){ float d = length(v); gl_FragColor = vec4(vec3(1.,.5,.18)*pow(max(1. - d, 0.), 2.4)*(' + (COMIC ? '.16' : '.30') + ' + .05*sin(t*9. + s*7.)), 1.); }');
  const M = v3(...J.moon).normalize(), P = [], A = [], I = []; for (const [ax, u0, u1, y0, y1, p, out] of J.wins) { const k = (ax ? M.x : M.z) * out; if (k < .12) continue; const L = Math.min(4.2, (y0 + .6) / Math.max(M.y, .2) + 1.2), c = [[u0 + .05, y0 + .05], [u1 - .05, y0 + .05], [u1 - .05, y1 - .05], [u0 + .05, y1 - .05]].map(([u, y]) => ax ? [p, y, u] : [u, y, p]); for (let i = 0; i < 4; i++) { const b = P.length / 3, a = c[i], e = c[(i + 1) % 4]; for (const [q, s, w] of [[a, 0, 0], [e, 0, 1], [e, 1, 1], [a, 1, 0]]) { P.push(q[0] - M.x * L * s, q[1] - M.y * L * s, q[2] - M.z * L * s); A.push(s, w); } I.push(b, b + 1, b + 2, b, b + 2, b + 3); } }
  if (P.length && !COMIC) { const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); q.setAttribute('uv', new THREE.Float32BufferAttribute(A, 2)); q.setIndex(I); add(q, 'varying vec2 v; varying float z; void main(){ v = uv; vec4 p = viewMatrix*vec4(position, 1.); z = -p.z; gl_Position = projectionMatrix*p; }', 'varying vec2 v; varying float z; void main(){ float e = smoothstep(0., .16, v.y)*smoothstep(1., .84, v.y); gl_FragColor = vec4(vec3(.95,.50,.62)*pow(1. - v.x, 1.4)*(.35 + .65*e)*.055*smoothstep(.2, 1.6, z), 1.); }', { side: THREE.DoubleSide }); }
}
/* what one sees through the windows: the sky and dark houses on the other side of the street */
function houseStreet(no) {
  const g = [], q = mulberry(77 + no), y0 = -.6 - (no - 1) * 3.7, box = (x, z, w, d, h) => { const b = new THREE.BoxGeometry(w, h, d); b.translate(x, y0 + h / 2, z); g.push(b); }, r = (a, b) => a + (b - a) * q(); for (const s of [-1, 1]) { for (let x = -58; x < 58;) { const w = r(9, 17); box(x + w / 2, s * r(30, 33), w - .1, 12, r(9, 21)); x += w; } for (let z = -24; z < 22;) { const w = r(8, 14); box(s * r(42, 45), z + w / 2, 12, w - .1, r(9, 21)); z += w; } }
  const p = [], n = [], ix = []; for (const b of g) { const o = p.length / 3; p.push(...b.attributes.position.array); n.push(...b.attributes.normal.array); for (const i of b.index.array) ix.push(o + i); b.dispose(); } { const o = p.length / 3; for (const [x, z] of [[-80, -80], [80, -80], [80, 80], [-80, 80]]) { p.push(x, y0, z); n.push(0, 1, 0); } ix.push(o, o + 2, o + 1, o, o + 3, o + 2); } const G2 = new THREE.BufferGeometry(); G2.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); G2.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); G2.setIndex(ix);
  const m = new THREE.Mesh(G2, new THREE.ShaderMaterial({ uniforms: { Y: { value: y0 }, M: { value: MOON_DIR } }, vertexShader: 'varying vec3 p, n; void main(){ p = position; n = normal; gl_Position = projectionMatrix*viewMatrix*vec4(position, 1.); }', fragmentShader: `varying vec3 p, n; uniform float Y; uniform vec3 M; float h(vec2 p){ p = fract(p*vec2(.1031,.1130)); p += dot(p, p.yx + 33.33); return fract((p.x + p.y)*p.x*37.); }
    void main(){ vec3 N = normalize(n), c = vec3(.034,.022,.042)*(.7 + 1.2*max(dot(N, M), 0.)); if (abs(N.y) < .5) { vec2 q = vec2(abs(N.x) > .5 ? p.z : p.x, p.y - Y)/vec2(1.9, 3.1), i = floor(q), f = fract(q); float k = h(i + N.xz*13. + floor(p.xz*.02)*7.), w = step(.28, f.x)*step(f.x, .74)*step(.28, f.y)*step(f.y, .8)*step(.5, i.y + .5); w *= 1. - step(abs(f.x - .51), .025); c = mix(c, k > .9 ? vec3(.62,.34,.12)*(.5 + .7*f.y) : vec3(.020,.018,.036), w); c *= .75 + .25*step(.06, f.y); } c = mix(vec3(.050,.026,.050), c, exp(-pow(length(p - cameraPosition)*.016, 2.)));
      gl_FragColor = vec4(c, 1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }` })); m.frustumCulled = false; return m;
}
async function houseOpen(no) { // builds one storey
  const [{ buf, J, base }] = await Promise.all([houseFile(no), housePics()]), at = ([o, l]) => [base + o, l], bytes = ([o, l], n) => inflate(new Uint8Array(buf, base + o, l), n), all = bytes(J.mesh, J.mesh[2]), W = { no, J, rooms: [], group: new THREE.Group(), room: 0, trash: [] };
  const [map, env] = await Promise.all([picture(buf, at(J.lm)), J.env && !COMIC ? picture(buf, at(J.env)) : null]); W.trash.push(map); if (env) W.trash.push(env);
  J.rooms.forEach((r, i) => { const u = { uMap: { value: map }, uEnv: { value: env }, uLo: { value: v3(r.x0, 0, r.z0) }, uHi: { value: v3(r.x1, r.h, r.z1) }, uMid: { value: v3((r.x0 + r.x1) / 2, Math.min(1.7, r.h * .5), (r.z0 + r.z1) / 2) }, uTile: { value: new THREE.Vector2(i, J.envn?.[0] || 1) } }, l = r.g.map((m, big) => { if (!m) return null; const g = houseShape(all, m, r), q = new THREE.Mesh(g, houseMat(big, 0, u)); q.matrixAutoUpdate = false; W.trash.push(g, q.material); W.group.add(q); return q; }).filter(Boolean); W.rooms.push({ ...r, l }); });
  // the light for people: a square map like the one of the city, and a second one that says from where the light comes
  const { w, h, c, d } = J.pl, C = bytes(c, w * h * 3), D2 = bytes(d, w * h * 3), n = 160, q = new Uint8Array(n * n * 4), e = new Uint8Array(n * n * 4).fill(128); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const a = (y * w + x) * 3, o = ((y + 39) * n + x + 3) * 4; for (let k = 0; k < 3; k++) { q[o + k] = Math.min(255, Math.sqrt(Math.max(0, 2 ** (C[a + k] / 255 * (J.lb - J.la) + J.la) - 2 ** J.la) / 2.6) * 255); e[o + k] = D2[a + k]; } }
  W.lm = raster(THREE.RGBAFormat, n, n, q); W.ld = raster(THREE.RGBAFormat, n, n, e); W.trash.push(W.lm, W.ld); houseLights(J, W.group); W.group.add(houseStreet(no));
  W.at = (x, z) => { const i = W.rooms.findIndex(r => x > r.x0 - .13 && x < r.x1 + .13 && z > r.z0 - .13 && z < r.z1 + .13); return i; };
  W.see = c => { const i = W.at(c.x, c.z); if (i >= 0) W.room = i; const on = J.vis[W.room]; W.rooms.forEach((r, k) => { for (const m of r.l) m.visible = on.includes(k); }); }; return W;
}
let cityOff = null, cityWas = null; function houseIn(W) { // the city sleeps while we are in the house
  if (HO) houseLeave(1); HO = W; scene.add(W.group); if (!cityWas) { cityWas = { lm: U.lm.value, half: U.half.value, moon: MOON_DIR.clone(), hemi: HEMI.intensity, sun: moon.intensity, fog: scene.fog.density, ex: renderer.toneMappingExposure }; const keep = new Set([HEMI, moon, moon.target, W.group]); for (const o of scene.children) if ([blobs, pAdd, pSoft].includes(o.geometry)) keep.add(o); cityOff = scene.children.filter(o => o.visible && !keep.has(o)); for (const o of cityOff) o.visible = false; }
  U.lm.value = W.lm; U.ld.value = W.ld; U.half.value = 20; U.ls.value = 160; U.inn.value = 1; U.amb.value = .16; HEMI.intensity = .16; moon.intensity = 0; MOON_DIR.set(...W.J.moon).normalize(); scene.fog.density = .02; renderer.toneMappingExposure = COMIC ? 2.1 : 2.2; camera.near = .1; camera.far = 160; camera.updateProjectionMatrix();
}
function houseLeave(next) { // next: another storey follows at once
  const W = HO; if (!W) return; HO = null; scene.remove(W.group); for (const t of W.trash) t.dispose(); W.group.traverse(o => { if (o.isMesh) { o.geometry.dispose(); o.material.dispose?.(); } }); if (next || !cityWas) return;
  for (const o of cityOff) o.visible = true; const c = cityWas; cityOff = cityWas = null; U.lm.value = c.lm; U.half.value = c.half; U.ls.value = LM; U.inn.value = 0; U.amb.value = 1; U.ld.value = null; HEMI.intensity = c.hemi; moon.intensity = c.sun; MOON_DIR.copy(c.moon); scene.fog.density = c.fog; renderer.toneMappingExposure = c.ex; camera.near = .25; camera.far = 420; camera.updateProjectionMatrix();
  const gl = GLX.gl; if (HS.tex) { for (const t of HS.tex) gl.deleteTexture(t.raw); for (const k in HS.prop) for (const g of HS.prop[k]) g?.dispose(); HS.tex = HS.prop = null; renderer.resetState(); }
}

/* ================= the hunt ================= */""")
rep("showRobots(dt); showChurch(dt); showStory();","showRobots(dt); if (!HO) showChurch(dt); showStory();")
rep("window.__VAMP = { cinema,", "window.__VAMP = { houseOpen, houseIn, houseLeave, houseSoon, HS, HLIFT, get HO() { return HO; }, HEMI, MOON_DIR, cinema,")

# dark cloth is not a black hole indoors: a soft sheen of the light around it
rep("float rim = pow(1. - nv, 3.2); outgoingLight += ", "float rim = pow(1. - nv, 3.2); outgoingLight += min(L, vec3(1.1, .95, .9))*uIn*(.017 + .05*(1. - nv)); outgoingLight += ")
