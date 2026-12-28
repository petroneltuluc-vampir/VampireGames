s=open('base.html').read(); bad=[]
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: bad.append((c,a[:140])); return
    s=s.replace(a,b)
R("APP_VERSION = '37'","APP_VERSION = '38'")
R('<button data-t="megalith">Forgotten Megaliths</button></div>','<button data-t="megalith">Forgotten Megaliths</button><button data-t="darkmega">Dark Megaliths</button></div>')
R("// Five worlds, and","// Six worlds, and"); R("(forest|desert|dust|mushroom|megalith)-","(forest|desert|dust|mushroom|megalith|darkmega)-")
R("MEGA = WORLD === 'megalith',","DARKW = WORLD === 'darkmega', MEGA = WORLD === 'megalith' || DARKW,")
R("megalith: 'Forgotten Megaliths' };","megalith: 'Forgotten Megaliths', darkmega: 'Dark Megaliths' };")
R("  'megalith-race': 'The planet","""  'darkmega-race': 'Black sand under a dead sun. Something that was not human has built these statues, and their eyes still glow. Race under the great worm, and up the spine of a stone giant and out through its jaws.',
  'darkmega-flag': 'Capture the flag in the dark, at the feet of alien statues. The four-armed watcher guards one base, the king on the throne the other.',
  'megalith-race': 'The planet""")
R("MEGA ? '#d5e2c4' : DESERT","DARKW ? '#47203a' : MEGA ? '#d5e2c4' : DESERT")
R("const SUN_DIR = MEGA ?","const SUN_DIR = DARKW ? new THREE.Vector3(-0.4, 0.46, 0.79).normalize() : MEGA ?")
R("MEGA ? new THREE.HemisphereLight(","DARKW ? new THREE.HemisphereLight('#a3a4e6', '#3c2e4c', 1.6) : MEGA ? new THREE.HemisphereLight(")
R("SHROOM ? '#b8e4ff' : DUST || MEGA","SHROOM ? '#b8e4ff' : DARKW ? '#ffb79a' : DUST || MEGA"); R("SHROOM ? 1.5 : MEGA ? 2.2","SHROOM ? 1.5 : DARKW ? 2.3 : MEGA ? 2.2")
R("MEGA ? '#2c8a9c' : DESERT","DARKW ? '#0d0a20' : MEGA ? '#2c8a9c' : DESERT"); R("DUST ? wreckFrag : MEGA ?","DUST ? wreckFrag : DARKW ? eclipseFrag : MEGA ?")
R("  const wreckFrag = ","""  // the dark megaliths: a black sun with a burning rim, a red horizon, stars, a broken moon, and black needles of rock far away
  const eclipseFrag = nightFrag.slice(0, nightFrag.indexOf('void main')) + `
    void main(){ vec3 d = normalize(vP); float h = d.y, az = atan(d.x, d.z), wv = .016*sin(az*3.) + .008*sin(az*7. + 1.);
      vec3 vio = vec3(.13, .05, .2); vec3 c = mix(mid, mix(mid, vio, .4), st(.08, h + wv)); c = mix(c, mix(mid, vio, .75), st(.16, h - wv)); c = mix(c, vio, st(.26, h + wv)); c = mix(c, mix(vio, top, .55), st(.4, h - wv)); c = mix(c, top, st(.58, h + wv));
      vec3 bn = normalize(vec3(-.5, .4, .75)); float bd = dot(d, bn), band = exp(-pow(bd*3.4, 2.)), cl = band*(n3(d*4.)*.6 + n3(d*11.)*.4); c += vec3(.02, .1, .07)*(st(.42, cl) + st(.56, cl))*smoothstep(.12, .35, h);
      c = mix(c, vec3(.86, .92, 1.), min(1., star(d, 95., .986) + star(d, 200., .982)*.6)*smoothstep(.16, .36, h));
      vec3 ux = normalize(cross(vec3(0., 1., 0.), sun)), uy = cross(sun, ux); float e = dot(d, sun); if (e > .2) { vec2 q = vec2(dot(d, ux), dot(d, uy))/e; float r = length(q), a = atan(q.y, q.x), ray = .05*sin(a*5. + 1.) + .035*sin(a*11.) + .02*sin(a*23. + 2.);
        c += vec3(.5, .12, .12)*(.2*(1. - st(.62 + ray*2., r)) + .24*(1. - st(.42 + ray*1.6, r))); c = mix(c, vec3(1., .42, .2), .75*(1. - st(.285 + ray*.9, r))); c = mix(c, vec3(1., .86, .6), 1. - st(.215 + ray*.25, r)); c = mix(c, vec3(.012, .006, .03), 1. - st(.19, r)); }
      vec3 m = normalize(vec3(.72, .4, -.56)); vec3 mx = normalize(cross(vec3(0., 1., 0.), m)), my = cross(m, mx); float f = dot(d, m); if (f > .5) { vec2 q = vec2(dot(d, mx), dot(d, my))/f/.15; float l = length(q), cut = q.x*.8 + q.y*.6 + .16*sin(q.y*7.) + .1*sin(q.y*17.), lit = 1. - st(.95, length(q - vec2(-.35, .3)));
        vec3 pc = mix(vec3(.16, .14, .26), vec3(.52, .5, .66), lit)*(1. - .2*st(.58, n3(vec3(q*4., 5.)))); c = mix(c, pc, (1. - st(1., l))*(1. - st(.42, cut))); for (int i = 0; i < 7; i++) { float k = float(i); vec2 o = vec2(.75 + .17*k, .62 + .1*k + .24*sin(k*2.6)); vec2 w = q - o; c = mix(c, vec3(.46, .44, .6), 1. - st(.17 - .017*k, abs(w.x)*.9 + abs(w.y + w.x*.4)*.8)); } }
      float nx = az*7., ni = floor(nx), nf = fract(nx) - .5, nr = h1(vec3(ni - 44.*floor(ni/44.), 3., 5.)), nh = .03 + .13*nr*nr - abs(nf - .3*(nr - .5))*(.3 + .5*nr); c = mix(c, mix(mid, vec3(.09, .04, .13), .55), st(0., nh - h));
      float g2 = .03 + .016*sin(az*5. + 2.) + .01*sin(az*11.); c = mix(c, mix(mid, vec3(.09, .04, .13), .3), st(0., g2 - h)); c = mix(mid, c, smoothstep(-.03, .03, h)); gl_FragColor = vec4(c, 1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
    }`;
  const wreckFrag = """)
R("MEGA ? inkMat(.003, '#22333c')","DARKW ? inkMat(.003, '#07050e') : MEGA ? inkMat(.003, '#22333c')")
R("    if (MEGA) for (const [a, b] of [['vec3(.72","    if (DARKW) for (const [a, b] of [['vec3(.72, .37, .2)', 'vec3(.013, .013, .02)'], ['vec3(.86, .5, .27)', 'vec3(.022, .021, .032)'], ['vec3(.97, .66, .38)', 'vec3(.04, .037, .054)'], ['vec3(.62, .28, .17)', 'vec3(.12, .11, .16)'], ['vec3(.7, .34, .2)', 'vec3(.17, .155, .21)'], ['c*vec3(.8, .7, .72)', 'c*vec3(1.5, 1.4, 1.6)']]) sh.fragmentShader = sh.fragmentShader.replace(a, b); // black sand, and roads of old grey stone\n    else if (MEGA) for (const [a, b] of [['vec3(.72")
# statues
R("[3.3, .15, 1.65, 2.3]] } };","""[3.3, .15, 1.65, 2.3]] },
  watcher: { s: 6.4, up: 1.55, R: 5, foot: [[0, 0, 4.6, 3.45]] }, priest: { s: 6, up: 1.55, R: 5.6, foot: [[0, 0, 4.7, 4.45]] }, mantis: { s: 5.8, up: 1.25, R: 8.6, foot: [[0, -1, 5.1, 8.6]] }, eye: { s: 6.2, up: 1.65, R: 5.6, foot: [[0, 0, 4.85, 4.85]] },
  heads: { s: 5.6, up: .45, R: 8.2, foot: [[0, .3, 7.4, 4.6]] }, worm: { s: 7, up: .35, R: 8.6, foot: [[-4.4, 0, 1.75, 1.75], [6.3, -.2, 3.3, 1.9]] } };
const CAST = DARKW ? ['watcher', 'priest', 'mantis', 'eye', 'heads'] : ['minotaur', 'knight', 'sphinx', 'oracle', 'giant'], STRIDER = DARKW ? 'worm' : 'titan'; // the last one stands over the road""")
R("name === 'titan' ? 30 : q.r * .8","name === STRIDER ? DARKW ? 48 : 30 : q.r * .8")
R("put('minotaur', -334, 0, Math.PI / 2); put('knight', 338, 0, -Math.PI / 2); put('titan', 0, 165, -Math.PI / 2); put('titan', 0, -165, Math.PI / 2); put('giant', 24, 306, Math.PI); put('sphinx', -24, -306, Math.PI / 2); put('oracle', -212, 214, 2.3); put('oracle', 212,","const [A, B, C, O, G] = CAST, t = (DARKW ? 1 : -1) * Math.PI / 2; put(A, -334, 0, Math.PI / 2); put(B, 338, 0, -Math.PI / 2); put(STRIDER, 0, 165, t); put(STRIDER, 0, -165, -t); put(G, 24, 306, Math.PI); put(C, -24, -306, Math.PI / 2); put(O, -212, 214, 2.3); put(O, 212,")
R("put('titan', PATH_X[bi]","put(STRIDER, PATH_X[bi]"); R("['minotaur', 'knight', 'sphinx', 'oracle', 'giant'].forEach(","CAST.forEach("); R("q.name === 'titan'","q.name === STRIDER",2)
R("fetch('./megaliths.bin')","fetch(DARKW ? './darkmegaliths.bin' : './megaliths.bin')"); R("cols = ['#9fb0b5', '#e0aa3e', '#59f0e0', '#26323c']","cols = (DARKW ? ['#5d5876', '#8a5ac8', '#a8ff4a', '#08060f'] : ['#9fb0b5', '#e0aa3e', '#59f0e0', '#26323c'])")
R("mix(vec3(.3, .47, .27), vec3(.45, .62, .34), step2(.52, a))","${DARKW ? 'mix(vec3(.045, .042, .065), vec3(.075, .07, .1), step2(.52, a))' : 'mix(vec3(.3, .47, .27), vec3(.45, .62, .34), step2(.52, a))'}")
# decks
R("const MOUNT = (H, F)","const BONES = { style: 'bones', hw: 6.5, thick: 6.8, wall: () => 9.6, roof: () => 10.6 };\nconst MOUNT = (H, F)")
R("[90, 18]], LOG); else if (MEGA)","[90, 18]], LOG); else if (DARKW) addDeck(f, a, b, [[0, 0], [12, 2], [62, 14], [90, 18]], BONES); else if (MEGA)")
R(": MEGA ? ['obelisk', 'pass', 'obelisk', 'gap'] :",": DARKW ? ['bones', 'pass', 'obelisk', 'gap'] : MEGA ? ['obelisk', 'pass', 'obelisk', 'gap'] :")
R("|| kind === 'obelisk') {","|| kind === 'obelisk' || kind === 'bones') {"); R("kind === 'log' ? LOG : kind === 'obelisk'","kind === 'log' ? LOG : kind === 'bones' ? BONES : kind === 'obelisk'")
R("    if (D.style === 'obelisk') { obeliskDeck(","    if (D.style === 'bones') { bonesDeck(D, at, show, flat, lamp); continue; }\n    if (D.style === 'obelisk') { obeliskDeck(")
R("const build = Q => k === 'glow' ? Q.build() : bare(Q);","const build = Q => k === 'glow' ? Q.build() : nightfall(bare(Q));")
R("rg() < .16 ? '#ffd257' : '#59f0e0'","rg() < .16 ? DARKW ? '#c98aff' : '#ffd257' : DARKW ? '#a8ff4a' : '#59f0e0'"); R("  show(bare(B), mat); show(bare(T), mat, false); const g = new THREE.Mesh(G.geo(), lamp);","  show(nightfall(bare(B)), mat); show(nightfall(bare(T)), mat, false); const g = new THREE.Mesh(G.geo(), lamp);")
R("function obeliskDeck(",r"""// in the dark world every stone is black and violet, whatever colour it has in the green one
function nightfall(g) {
  if (DARKW) { const c = g.attributes.color, a = c.array; for (let i = 0; i < a.length; i += 3) { const r = a[i], b = a[i + 2], l = clamp((r * .3 + a[i + 1] * .6 + b * .1) * 1.25, 0, 1), gold = r > b * 2.4 && r > a[i + 1] * 1.2; a[i] = gold ? .24 : lerp(.02, .24, l); a[i + 1] = gold ? .09 : lerp(.016, .21, l); a[i + 2] = gold ? .52 : lerp(.035, .36, l); } c.needsUpdate = true; } return g;
}
function bonesDeck(D, at, show, mat, lamp) { // a stone giant that lies in the sand: up its spine, between its ribs, and out through its open jaws
  const { P, hw } = D, n = P.length - 1, B = new SurfaceBuilder(), T = new SurfaceBuilder(), E = new SurfaceBuilder(), G = new Metal(), J = v => Math.round(v * n), seed = P[0].x * .11 + 3, e = P[n], BONE = ['#8d86a8', '#6f688c', '#57506f'], SKIN = ['#3b3552', '#312b47', '#453e5f'];
  const pt = (x, w, dy) => { const j = clamp(Math.floor(x), 0, n - 1), t = x - j, a = at(j, w, dy), b = at(j + 1, w, dy); return a.map((q, i) => lerp(q, b[i], t)); }; // x may also lie a little beyond the end
  // the way up: plates of the spine, with a glowing line in the middle
  for (const [a, b] of [[-1, -.7], [-.7, -.12], [-.12, .12], [.12, .7], [.7, 1]]) T.sheet(1, n, (u, v) => at(J(v), lerp(a, b, u) * hw, .03), (u, v) => { const j = J(v), m = Math.abs(a + b) / 2; return [m > .8 ? j % 4 === 0 ? BONE[0] : BONE[2] : m < .1 ? '#241e38' : j % 4 === 0 ? '#4d4668' : (j >> 2) % 2 ? '#8e88a6' : '#7d7796', '#000', 0]; }, false);
  for (let j = 2; j < n - 1; j += 2) for (const s of [-1, 1]) { const q = [pt(j, 0, .1), pt(j, s * .62, .1), pt(j - .5, s * .62, .1), pt(j - .5, 0, .1)]; G.quad(pt(j + .35, 0, .1), pt(j - .35, s * .7, .1), pt(j - .75, s * .7, .1), pt(j - .05, 0, .1), j > n - 9 ? '#ff5a7a' : '#a8ff4a'); }
  // its body, half sunk into the sand
  const cut = [[hw, 0], [hw + 1.6, -.9], [hw + 2.5, -3], [hw + 1.7, -5.4], [hw - 1.6, -6.9]];
  for (const s of [-1, 1]) B.sheet(4, n, (u, v) => { const j = J(v), [w, d] = cut[Math.round((s > 0 ? u : 1 - u) * 4)], c = at(j, s * (w - (j % 4 === 2 ? .35 : 0)), d); c[1] = Math.max(c[1], P[j].lo - 1.4); return c; }, (u, v, k) => { const j = J(v); return [j % 4 === 0 ? BONE[1] : SKIN[(k + (j >> 2)) % 3], '#000', 0]; }, false);
  B.sheet(1, n, (u, v) => { const c = at(J(v), (1 - u * 2) * (hw - 1.6), -6.9); c[1] = Math.max(c[1], P[J(v)].lo - 1.4); return c; }, () => ['#211c33', '#000', 0], false);
  T.sheet(8, 4, (u, v) => { const i = v * 4, [w, d] = cut[Math.round(i)]; return at(n, (u * 2 - 1) * w, d); }, (u, v) => [vnoise(u * 6, v * 5) > .5 ? '#4a3355' : '#3c2947', '#000', 0], false); // under the tongue
  // a bone along a curve. c(t): [along the deck, across, up]
  const bone = (Q, nu, nv, c, rad, from, to) => { const K = t => { const [x, w, y] = c(t), k = clamp(x, 0, n), a = pt(k, w, y), p = P[Math.round(k)], m = (x - k) * 2; return V3(a[0] + p.tx * m, a[1] + p.g * m, a[2] + p.tz * m); };
    Q.sheet(nu, nv, (u, v) => { const p = K(v), d = K(Math.min(1, v + .01)).sub(K(Math.max(0, v - .01))).normalize(), ref = Math.abs(d.y) > .8 ? V3(P[n].tx, 0, P[n].tz) : V3(0, 1, 0), x = ref.cross(d).normalize(), y = d.clone().cross(x), q = u * 6.2832, r = rad(v); p.addScaledVector(x, Math.cos(q) * r).addScaledVector(y, Math.sin(q) * r); return [p.x, p.y, p.z]; }, (u, v) => [mix(from, to, v), '#000', 0]); };
  for (let j = 5, k = 0; j < n - 10; j += 4, k++) for (const s of [-1, 1]) { const big = .82 + .18 * Math.sin(j / n * 3.1), br = (k * 7 + (s > 0 ? 3 : 0)) % 9 === 4 ? .52 : 1; // some are broken
    bone(B, 8, 12, t => { const a = -.35 + 2.0 * t * br; return [j + 1.1 * t, s * (hw + 1.1 + 3.1 * Math.cos(a * .9 - .25) - (t * br > .55 ? (t * br - .55) * 17 : 0)), (1.5 + 10.8 * Math.sin(clamp(a, -1, 1.57))) * big + (1 - big) * 2]; }, t => (1.05 - (br < 1 ? .3 : .78) * t) * (1 + .3 * Math.exp(-t * 14)), BONE[2], BONE[0]); }
  // the skull: a shell over the last metres, inside and outside
  const j0 = n - 9, j1 = n + 2.4, shell = (a, v, k) => { const g = Math.sin(clamp(v * 1.15, 0, 1) * Math.PI), W = 9.6 + 2.8 * g - 1.1 * v - k, H = 10.2 + 4.2 * g + .4 * v - k, c = Math.cos(a), x = lerp(j0, j1, v) - (c < 0 ? 1.6 * v : 0) + .5 * Math.sin(a * 6) * (v > .9 ? .3 : 0); return [x, Math.sin(a) * W * (c < 0 ? 1 + .1 * c : 1), .6 + c * (c > 0 ? H : 6.5)]; }, sk = (a, v, k) => { const [x, w, y] = shell(a, v, k), q = clamp(x, 0, n), p = pt(q, w, y), m = (x - q) * 2; return [p[0] + e.tx * m, p[1] + e.g * m, p[2] + e.tz * m]; }, A = 1.95;
  B.sheet(26, 9, (u, v) => sk((.5 - u) * -2 * A, v, 0), (u, v, k) => { const a = Math.abs(u - .5) * 2 * A; return [a > .75 && a < 1.2 && v > .4 && v < .72 ? '#1b1628' : k % 5 === 0 || vnoise(u * 9 + seed, v * 5) > .62 ? BONE[1] : BONE[0], '#000', 0]; }, false);
  T.sheet(26, 9, (u, v) => sk((.5 - u) * 2 * A, v, 1), (u, v, k) => [k % 3 === 0 ? '#5b3a62' : '#472e52', '#000', 0], false);
  for (const v0 of [0, 1]) B.sheet(26, 1, (u, v) => sk((.5 - u) * 2 * A * (v0 ? 1 : -1), v0, 1 - v), () => [BONE[1], '#000', 0], false);
  const ball = (Q, a, v, k, r, c1, c2) => { const p = sk(a, v, k); ballTo(Q, 12, p[0], p[1], p[2], r, c1, c2); };
  for (const s of [-1, 1]) { ball(E, s * .98, .56, -.85, 1.75, '#8be02c', '#e6ffa0'); ball(E, s * 1.36, .74, 0, .8, '#8be02c', '#e6ffa0'); ball(E, s * .3, .8, .25, .55, '#8be02c', '#e6ffa0');
    bone(B, 9, 10, t => [j0 + 5 - 9 * t + 1.5 * t * t, s * (5.5 + 9 * t - 3.5 * t * t), 13 + 7 * t - 1.2 * t * t], t => 1.7 * (1 - t) ** .8 + .06, BONE[1], '#c9c2dd'); // horns
    for (let i = 0; i < 5; i++) { const [x, w, y] = shell(s * (.16 + .3 * i), .97, .55), L = [4.0, 2.4, 3.6, 2.3, 3.2][i]; bone(T, 7, 5, t => [x + .5 * Math.sin(t * 2.5), w * (1 - .1 * t), y + .3 - L * t], t => .62 * (1 - t) + .04, '#a9a2bd', '#efeaf7'); } // teeth above
    for (let i = 0; i < 4; i++) { const L = [3.6, 2.2, 3, 2][i]; bone(T, 7, 5, t => [n - .3 - i * 1.7 + .6 * t, s * (hw + .7 + .7 * Math.sin(t * 2)), -.6 + L * t], t => .62 * (1 - t) + .04, '#a9a2bd', '#efeaf7'); } }
  // what holds the head up: a pile of black blocks
  { const p = P[n - 6], yaw = Math.atan2(p.tx, p.tz), y0 = groundH(p.x, p.z) - 1.5, top = p.y - 6.4; if (top - y0 > 2.5) { const Q = new SurfaceBuilder(); let y = y0; for (const [w, h] of [[8.6, .4], [7, .35], [5.6, .25]]) { const H = (top - y0) * h; stone(Q, w * 2, H, w * 1.5, p.x, y, p.z, yaw, '#7f9198', '#9fae9f'); y += H; } show(nightfall(bare(Q)), mat); collAdd(p.x, p.z, 6, top - y0); } }
  show(bare(B), mat); show(bare(T), mat, false); scene.add(new THREE.Mesh(bare(E), lamp), new THREE.Mesh(G.geo(), lamp));
}
function obeliskDeck(""")
# scenery
R("  const make = {\n    column:","""  const lit = new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false, side: THREE.DoubleSide }), GR = ['#8be02c', '#e6ffa0'], thorn = (B, x, z, h, lean, a, r, c1 = S2, c2 = S1) => tubeTo(B, 7, 7, t => [x + Math.cos(a) * lean * t * t, h * t, z + Math.sin(a) * lean * t * t], t => r * (1 - t) ** .75 + .004, c1, c2);
  const make = DARKW ? { // what stands in the black sand: nothing grows here
    menhir: [.19, (B, n, E) => { stone(B, .36, .6, .26, 0, 0, 0, .2, S2, S2, .8); stone(B, .29, .4, .21, 0, .6, 0, .2, S1, S1, .3); for (const y of [.26, .42, .56]) stone(E, .13, .035, .275 - y * .06, 0, y, 0, .2, ...GR); return 1; }],
    talon: [.2, B => { for (const [x, z, h, l, a, r] of [[-.08, 0, 1, .5, 0, .13], [.06, .14, .66, .4, 1.6, .095], [.02, -.15, .55, .38, -1.9, .085]]) thorn(B, x, z, h, l, a, r); }],
    crystal: [.24, (B, n, E) => { for (let k = 0; k < 5; k++) thorn(k % 2 ? E : B, .1 * Math.cos(k * 1.9), .1 * Math.sin(k * 1.9), [.95, .6, .75, .42, .5][k], .22, k * 1.9, .085, ...(k % 2 ? GR : [S2, S1])); return 1; }],
    pod: [.3, (B, n, E) => { for (let k = 0; k < 6; k++) thorn(B, .27 * Math.cos(k * 1.047), .27 * Math.sin(k * 1.047), .8, -.2, k * 1.047, .075); ballTo(E, n, 0, .36, 0, .17, ...GR, 1.35); return 1; }],
    ring: [.5, (B, n, E) => { B.sheet(6, 22, (u, v) => { const a = -.9 + v * 5.1, q = u * 6.2832, r = .4 + .085 * Math.cos(q); return [Math.cos(a) * r, .42 + Math.sin(a) * r, .1 * Math.sin(q)]; }, (u, v, k) => [k % 2 ? S1 : S2, '#000', 0]); stone(B, .7, .12, .36, 0, 0, 0); for (let k = 0; k < 5; k++) ballTo(E, 5, Math.cos(k * .9) * .3, .42 + Math.sin(k * .9) * .3, 0, .03, ...GR); return 1; }],
    spike: [.13, (B, n, E) => { stone(B, .34, .1, .34, 0, 0, 0); stone(B, .22, .76, .22, 0, .1, 0, 0, S1, S1, .5); stone(E, .11, .14, .11, 0, .86, 0, 0, ...GR, .04); return 1; }]
  } : {
    column:""")
R("for (const t in make) { const g = n => { const B = new SurfaceBuilder(); make[t][1](B, n); return bare(B); }, near = g(10), far = g(6); T[t] = { rad: make[t][0], near: [[near, mat, 1, true], [near, INK, 1, false]], far: [[far, mat, 1, false], [far, INK, 1, false]] }; } T.tree2 = T.tree && { ...T.tree }; return T;",
"for (const t in make) { const g = n => { const B = new SurfaceBuilder(), E = new SurfaceBuilder(), l = make[t][1](B, n, E); return [nightfall(bare(B)), l === 1 && bare(E)]; }, [near, e1] = g(10), [far, e2] = g(6); T[t] = { rad: make[t][0], near: [[near, mat, 1, true], [near, INK, 1, false]], far: [[far, mat, 1, false], [far, INK, 1, false]] }; if (e1) { T[t].near.push([e1, lit, 1, false]); T[t].far.push([e2, lit, 1, false]); } } if (T.tree) T.tree2 = { ...T.tree }; return T;")
R("const wood = MEGA && R() < .55","const wood = MEGA && !DARKW && R() < .55"); R("d < HALF_W + 3 ? .55 : .42; // an open","d < HALF_W + 3 ? .55 : DARKW ? .3 : .42; // an open")
R("if (DESERT && R() < (MEGA ? .25 : .7)) continue;","if (DESERT && R() < (DARKW ? .94 : MEGA ? .25 : .7)) continue;"); R("(FOREST ? 1 : MEGA ? .12 :","(FOREST || DARKW ? 1 : MEGA ? .12 :")
R("MEGA ? '#a3b2b0' : DESERT ? '#e8a880'","DARKW ? '#4c4664' : MEGA ? '#a3b2b0' : DESERT ? '#e8a880'")
R("MEGA ? '#f6ffd8' : DESERT","DARKW ? '#c9a8d8' : MEGA ? '#f6ffd8' : DESERT"); R("P = FOREST ? ['#f4ffd8', '#8fb890', '#d8efc0', '#1c3010', '#0c1606'] :","P = FOREST ? ['#f4ffd8', '#8fb890', '#d8efc0', '#1c3010', '#0c1606'] : DARKW ? ['#5a4c8c', '#8a5a88', '#ff9a78', '#2a1830', '#0c0814'] :")
R("MEGA ? 'meadows' : 'desert'","DARKW ? 'black sand' : MEGA ? 'meadows' : 'desert'")
R("MEGA ? ['golden ring', 'crystal'] :","DARKW ? ['glowing ring', 'crystal'] : MEGA ? ['golden ring', 'crystal'] :"); R("['#ffb02e', '#4a9dff'] : ['#ff8a3a'","['#ffb02e', '#4a9dff'] : DARKW ? ['#a8ff4a', '#5fe6ff'] : ['#ff8a3a'")
R("[new THREE.TorusGeometry(.62, .11, 6, 22), '#ffc247']","[new THREE.TorusGeometry(.62, .11, 6, 22), DARKW ? '#8be02c' : '#ffc247']"); R("k % 2 ? '#fff0a8' : '#e08a2a'","DARKW ? k % 2 ? '#e6ffa0' : '#7a3fc0' : k % 2 ? '#fff0a8' : '#e08a2a'")
R(": MEGA ? 'Drive up the <b>fallen obelisks</b>'",": DARKW ? 'Drive up the <b>spine of the stone giants</b>, between their ribs, out through the open jaws' : MEGA ? 'Drive up the <b>fallen obelisks</b>'")
for b in bad: print(b)
open('/home/user/wizard-repo/flight.html','w').write(s)
