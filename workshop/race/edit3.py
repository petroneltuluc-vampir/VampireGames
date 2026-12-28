import re
s=open('fleet.js').read()
def must(a,b):
    global s; assert a in s,a[:70]; s=s.replace(a,b,1)
must(re.search(r"  \{ id: 'bird'.*\n",s)[0],"  { id: 'trex', name: 'T-rex skull', ammo: 'green', shoots: 'green plasma balls', text: '66 million years old, and still hungry.', paint: '#a8794a', trim: '#4aff7a' },\n")
must(re.search(r"  \{ id: 'coffin'.*\n",s)[0],"  { id: 'squid', name: 'Flying squid', ammo: 'ink', shoots: 'ink blobs', text: 'Ten arms, no brakes, very good eyes.', paint: '#e0506e', trim: '#ffc2a8' },\n")
must("Perfectly smooth. Nobody knows who is inside.","Solid silver, perfectly smooth. Nobody knows who is inside."); must("text: 'Every side is the front.', paint: '#23232d'","text: 'Every side is the front. Do not spill anything on it.', paint: '#1d2a24'")
must("bats: '#ff4a5e'","ink: '#9a6aff'")
must("glowTex, mirror })","glowTex, mirror, polish })"); must("mirror: what polished metal reflects","mirror: what polished metal reflects; polish: the same for plain silver")
must("    glass: new","    silver: new THREE.MeshPhongMaterial({ vertexColors: true, shininess: 220, specular: '#ffffff', envMap: polish || mirror || null, combine: THREE.MixOperation, reflectivity: .78 }),\n    glass: new")
s=s.replace("['gloss', 'matte', 'metal', 'chrome']","['gloss', 'matte', 'metal', 'chrome', 'silver']")
def block(n,new):
    global s; a=s.index(f"    {n}(B, who, C"); b=s.index("\n    },\n",a)+8; s=s[:a]+new+s[b:]
block('egg','''    egg(B, who, C) { // lies on its side, the round end behind
      const pts = []; for (let i = 0; i <= 36; i++) { const a = i / 36 * PI, y = -Math.cos(a), r = Math.sin(a) * (y > 0 ? 1 - .16 * y * y : 1); pts.push(new THREE.Vector2(Math.max(.0005, r * .84), y * (y > 0 ? 1.42 : 1.08))); }
      const g = new THREE.LatheGeometry(pts, 48); g.computeVertexNormals(); B.put('silver', C.paint, g, 0, .36, -.1, PI / 2); return { jets: [[0, -.42, -.2, 1.2]], jetCol: '#58a8ff' };
    },
''')
block('cube','''    cube(B, who, C) { // a circuit board on every side
      const a = .86; B.put('metal', C.paint, new THREE.BoxGeometry(a * 2 - .06, a * 2 - .06, a * 2 - .06), 0, .42, 0); const e = (x, y, z, sx, sy, sz) => B.put('glow', C.light, new THREE.BoxGeometry(sx, sy, sz), x, y + .42, z), w = .05;
      for (const s of [-1, 1]) for (const t of [-1, 1]) { e(s * a, t * a, 0, w, w, a * 2 + w); e(s * a, 0, t * a, w, a * 2 + w, w); e(0, s * a, t * a, a * 2 + w, w, w); }
      const G1 = '#2fe874', G2 = '#1fae58', GOLD = '#ffd67a', F = [], add = (m, c, g, z = 0) => { g.translate(0, 0, a - .03 + z); F.push([m, c, g]); };
      const line = (c, x0, y0, x1, y1, th) => { const l = Math.hypot(x1 - x0, y1 - y0); add('glow', c, new THREE.PlaneGeometry(l + th * .6, th).rotateZ(Math.atan2(y1 - y0, x1 - x0)).translate((x0 + x1) / 2, (y0 + y1) / 2, 0), .02); }, pad = (x, y, r) => { add('glow', GOLD, new THREE.RingGeometry(r * .45, r, 10).translate(x, y, 0), .024); }, chip = (x, y, p, q) => add('matte', '#15171a', new THREE.BoxGeometry(p, q, .05).translate(x, y, 0), .03);
      add('matte', '#0f5a30', new THREE.BoxGeometry(1.6, 1.6, .03));
      chip(0, 0, .5, .5); add('glow', C.light, new THREE.CircleGeometry(.05, 12).translate(-.15, .15, 0), .058);
      for (let q = 0; q < 4; q++) { const c = Math.cos(q * PI / 2), s = Math.sin(q * PI / 2), R = (u, v) => [u * c - v * s, u * s + v * c], L = (k, u0, v0, u1, v1) => line(k, ...R(u0, v0), ...R(u1, v1), .021); // from each edge of the chip lines run outwards, spread at 45 degrees and end in golden rings
        for (let i = -3; i <= 3; i++) { const o = i * .066, o2 = i * .15, u1 = .5 - Math.abs(i) * .045, u2 = u1 + Math.abs(o2 - o), u3 = [.74, .62, .74, .66, .74, .6, .74][i + 3], k = i % 2 ? G2 : G1; add('glow', '#d8dde0', new THREE.PlaneGeometry(.05, .03).rotateZ(q * PI / 2).translate(...R(.272, o), 0), .022); L(k, .29, o, u1, o); if (i) L(k, u1, o, u2, o2); L(k, u2, o2, u3, o2); pad(...R(u3, o2), .036); }
        chip(...R(.63, .63), q % 2 ? .2 : .13, q % 2 ? .13 : .2); L(G2, .53, .74, .74, .74); L(G2, .74, .53, .74, .74); pad(...R(.52, .74), .03); }
      for (const [rx, ry] of [[0, 0], [0, PI / 2], [0, PI], [0, -PI / 2], [PI / 2, 0], [-PI / 2, 0]]) for (const [m, c, g] of F) B.put(m, c, g.clone().applyMatrix4(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(rx, ry, 0))), 0, .42, 0);
      F.forEach(f => f[2].dispose()); return { jets: [[0, -.5, 0, 1.4]], jetCol: '#ff4a3a' };
    },
''')
block('bird','''    trex(B, who, C, G) { // the old skull of a tyrannosaur: deep and blunt, with banana teeth and a jaw that snaps
      const bone = C.paint, b2 = new THREE.Color(C.paint).multiplyScalar(.7), dark = '#1a0f0a', tooth = '#f6ead0', D = '#2a2620';
      B.put('matte', bone, loft([[2.42, .3, .1, .1], [2.3, .32, .25, .24, 2.7], [1.85, .36, .31, .29, 2.9], [1.3, .42, .35, .33, 2.9], [.85, .5, .44, .38, 2.7], [.4, .52, .6, .42, 2.6], [.02, .5, .62, .4, 2.6], [-.22, .48, .42, .3, 2.4]], 22));
      const jaw = new THREE.Group(), J = new Parts(); jaw.position.set(0, .16, .15); J.put('matte', b2, loft([[2.05, .0, .1, .06], [1.9, -.02, .22, .11, 2.6], [1.2, -.05, .28, .13, 2.8], [.5, -.02, .4, .2, 2.7], [.05, .02, .42, .16, 2.6], [-.12, .04, .3, .08]], 18)); 
      for (const s of [-1, 1]) {
        const hole = (x, y, z, p, q, r) => B.put('matte', dark, ball(1, p, q, r, 12), s * x, y, z); hole(.36, .5, 1.12, .07, .19, .26); hole(.31, .46, 1.62, .05, .1, .14); hole(.18, .47, 2.24, .08, .09, .13); hole(.53, .58, .48, .12, .17, .16); hole(.6, .5, .02, .08, .23, .15); // windows of the skull, nose, eye
        B.put('glow', C.light, ball(.1, .7, 1, 1, 10), s * .6, .58, .52); B.put('matte', b2, tube([[s * .28, .82, 1.2], [s * .46, .9, .8], [s * .62, .84, .45], [s * .62, .7, .2]], .06, .09, 10, 8)); B.put('matte', b2, tube([[s * .36, .2, 1.1], [s * .55, .18, .6], [s * .66, .24, .1]], .05, .09, 8, 8));
        for (let i = 0; i < 9; i++) { const z = 2.28 - .16 * i, x = s * (.17 + .022 * i), l = [.14, .2, .28, .34, .3, .24, .26, .18, .12][i]; B.put('matte', tooth, tube([[x, .14, z], [x * 1.02, .14 - l * .6, z + .01], [x * .98, .14 - l, z - .05]], .05, .005, 5, 7)); }
        for (let i = 0; i < 8; i++) { const z = 1.9 - .17 * i, x = s * (.13 + .022 * i); J.put('matte', tooth, tube([[x, .05, z], [x, .14, z + .01], [x, .2 + .05 * (i % 2), z - .04]], .04, .005, 4, 6)); }
        J.put('matte', dark, ball(1, .05, .06, .14, 10), s * .4, .0, .45);
        B.put('metal', D, loft([[-.35, .06, .1, .1, 2, s * .56], [-.6, .06, .18, .18, 2, s * .56], [-1.3, .06, .17, .17, 2, s * .56]], 14, 2)); jet(B, s * .56, .06, -1.45, .16); B.put('glow', C.light, new THREE.BoxGeometry(.03, .03, .7), s * .72, .16, -.9); B.limb('metal', D, [s * .3, .25, -.1], [s * .5, .1, -.55], .06);
      }
      J.into(jaw); G.add(jaw);
      for (let i = 0; i < 6; i++) { const z = -.38 - .27 * i, k = 1.15 - .1 * i, y = .3 - .02 * i * i; B.put('matte', bone, ball(.16 * k, 1.2, 1, .8, 10), 0, y, z); B.put('matte', b2, spike([0, y + .08, z], [0, y + .3 * k, z - .1], .07, .02, 6)); } B.put('matte', '#3a241a', loft([[-.42, .5, .28, .06, 3], [-.8, .5, .32, .07, 3], [-1.25, .56, .26, .07, 3]], 14, 2));
      rider(B, who, { hip: [0, .72, -.85], lean: .3, hands: [.24, .98, -.05], feet: [.46, .2, -.7], knee: .2, cape: 1.05 }); return { jets: [[-.56, .06, -1.7, .9], [.56, .06, -1.7, .9]], jetCol: '#5aff8a', anim: t => { const k = Math.sin(t * .0042), q = Math.max(0, Math.sin(t * .0011)) > .93 ? Math.abs(Math.sin(t * .02)) : .55 + .12 * k; jaw.rotation.x = .1 + .26 * q; } };
    },
''')
block('coffin','''    squid(B, who, C, G) { // swims through the air with its tip first, the arms trail behind
      const sk = C.paint, lt = C.trim, dk = new THREE.Color(C.paint).multiplyScalar(.62);
      B.put('gloss', sk, loft([[2.5, .22, .02, .02], [2.2, .2, .15, .14], [1.6, .16, .33, .3], [.8, .12, .46, .4], [0, .1, .49, .42], [-.5, .1, .44, .38], [-.62, .1, .38, .33]], 22, 4)); B.put('gloss', dk, new THREE.TorusGeometry(.4, .05, 8, 22), 0, .1, -.6); B.put('gloss', lt, loft([[-.45, .08, .34, .3], [-.8, .08, .4, .33], [-1.08, .08, .33, .28], [-1.25, .08, .2, .18]], 18));
      const wave = []; // the two fins and the arms move
      for (const s of [-1, 1]) {
        const f = new THREE.Group(), W = new Parts(); f.position.set(s * .12, .22, 1.75); W.put('gloss', sk, loft([[.62, 0, .02, .015, 2, 0], [.35, 0, .2, .035, 2, s * .2], [-.1, 0, .42, .045, 2, s * .42], [-.5, 0, .3, .035, 2, s * .34], [-.8, 0, .04, .015, 2, s * .1]], 12, 3)); W.put('gloss', lt, loft([[.3, .03, .02, .012, 2, s * .3], [-.1, .035, .03, .02, 2, s * .7], [-.45, .03, .02, .012, 2, s * .52]], 8, 2)); W.into(f); G.add(f); wave.push(t => { f.rotation.z = s * (.12 + .28 * Math.sin(t * .009)); });
        B.put('gloss', '#fff8ea', ball(.24, .7, 1, 1, 16), s * .36, .2, -.86); B.put('gloss', '#ffb82a', ball(.17, .5, 1, 1, 14), s * .47, .21, -.84); B.put('gloss', '#120a18', ball(.1, .5, 1.25, .7, 12), s * .53, .21, -.83); B.put('glow', '#ffffff', ball(.03, 1, 1, 1, 6), s * .57, .28, -.8);
        for (let i = 0; i < 5; i++) B.put('gloss', dk, ball(.06 + .02 * (i % 3), 1, .35, 1.2, 8), s * (.2 + .05 * (i % 2)), .5 - .015 * i * i + (i % 2 ? -.02 : 0), .95 - .36 * i * .8);
        B.put('glow', C.light, loft([[1.7, .12, .012, .012, 2, s * .33], [.8, .08, .016, .016, 2, s * .475], [0, .06, .016, .016, 2, s * .505], [-.5, .06, .012, .012, 2, s * .45]], 6, 3));
      }
      for (let g = 0; g < 4; g++) { const o = new THREE.Group(), W = new Parts(), sx = g % 2 ? 1 : -1, up = g > 1 ? 1 : -1; o.position.set(0, .08, -1.1);
        for (let i = 0; i < 2; i++) { const x = sx * (.09 + .11 * i), y = up * (.13 - .07 * i), l = 1.15 + .25 * i, c = i ? sk : dk, P = [[x * .8, y * .8, .05], [x * 1.9, y * 1.7, -.35], [x * 2.3, y * 1.2 - .05, -l * .7], [x * 3.1, y * 2.4, -l], [x * 2.7, y * 3.4, -l - .18]]; W.put('gloss', c, tube(P, .085, .014, 18, 8)); for (let k = 1; k < 6; k++) { const q = k / 6, a = P[Math.floor(q * 4)], b = P[Math.floor(q * 4) + 1], u = q * 4 % 1; W.put('gloss', lt, ball(.034 * (1.2 - q), 1, 1, 1, 6), a[0] + (b[0] - a[0]) * u - sx * .04, a[1] + (b[1] - a[1]) * u - up * .05, a[2] + (b[2] - a[2]) * u); } }
        if (up < 0) { W.put('gloss', lt, tube([[sx * .12, 0, 0], [sx * .42, -.12, -.6], [sx * .4, .02, -1.2], [sx * .62, .0, -1.75]], .045, .03, 16, 6)); W.put('gloss', sk, ball(.12, .8, .45, 1.9, 10), sx * .66, .0, -1.88); } // the two long ones
        W.into(o); G.add(o); wave.push(t => { o.rotation.x = .1 * Math.sin(t * .006 + g * 1.3); o.rotation.y = .13 * Math.sin(t * .0072 + g * 1.7); }); }
      B.put('metal', '#8a92a6', new THREE.CylinderGeometry(.12, .16, .4, 14, 1, true), 0, -.26, -.85, PI / 2); B.put('matte', '#3a2230', loft([[.35, .5, .22, .06, 3], [-.1, .52, .28, .07, 3], [-.5, .5, .22, .07, 3]], 14, 2)); for (const s of [-1, 1]) B.put('matte', '#3a2230', tube([[s * .28, .72, .62], [s * .36, .55, .8], [s * .2, .5, 1.15]], .018, .018, 8, 5));
      rider(B, who, { hip: [0, .7, -.12], lean: .5, hands: [.28, .74, .66], feet: [.52, .06, -.05], knee: .28 }); return { jets: [[0, -.26, -1.1, .9]], jetCol: '#a88aff', anim: t => wave.forEach(f => f(t)) };
    },
''')
must("K.id === 'cube') C.paint = T.clone().multiplyScalar(.45)","K.id === 'cube') C.paint = T"); s=s.replace("K.id === 'skull') C.trim","K.id === 'skull' || K.id === 'trex') C.trim",1).replace("['egg', 'cube', 'skull']","['egg', 'cube', 'skull', 'trex']",1)
open('fleet.js','w').write(s)
f=open('flight.html').read()
def mf(a,b):
    global f; assert a in f,a[:70]; f=f.replace(a,b,1)
mf("const texMirror = (() => {","const makeMirror = plain => {"); mf("g.fillRect(0, 0, 256, 128); g.globalAlpha = .5;","g.fillRect(0, 0, 256, 128); if (plain) { l = g.createLinearGradient(0, 0, 0, 128); [['#ffffff', 0, .75], ['#dfe6f0', .36, .7], ['#ffffff', .49, .9], ['#5a6472', .57, .6], ['#aab4c0', 1, .55]].forEach(([c, t, k]) => l.addColorStop(t, c + Math.round(k * 255).toString(16))); g.fillStyle = l; g.fillRect(0, 0, 256, 128); } else g.globalAlpha = .5;")
a=f.index("const makeMirror"); h=f[a:a+2200]; h=h.replace("const c = document.createElement('canvas'); c.width = 256; c.height = 128; const g = c.getContext('2d'), l =","const c = document.createElement('canvas'); c.width = 256; c.height = 128; const g = c.getContext('2d'); let l =",1).replace("P = FOREST","P;",0)
h=h.replace("for (let k = 0; k < 14; k++) {","for (let k = plain ? 14 : 0; k < 14; k++) {",1).replace("return t;\n})();","return t;\n};",1).replace("mirror: texMirror }","mirror: makeMirror(), polish: makeMirror(true) }",1); f=f[:a]+h+f[a+2200:]
mf("kind === 'bats') { v('triangle', 2400, 3300, .05, .08); v('triangle', 2700, 2100, .06, .08, .06); noiseBurst(.1, 1400, 500, .12 * k, .8); }","kind === 'ink') { v('sine', 420, 90, .16, .3); v('sine', 160, 340, .08, .14, .1); noiseBurst(.12, 700, 220, .16 * k, .8); }")
i=f.index("  { const wing = s =>"); j=f.index("\n",i)
f=f[:i]+"  { const B = inst(new THREE.IcosahedronGeometry(1, 2), mat(1)), G = inst(ballG, halo()), dark = new THREE.Color('#2a1450'), hi = new THREE.Color('#b89aff'); out.ink = S([B, G], (n, b, w, t, fx, fz) => { const z = Math.sin(b.age * 30 + n), q = w * .46; for (let k = 0; k < 5; k++) { const r = k ? q * (.62 - .11 * k) : q, a = b.age * 9 + k * 2.1; at(B, n * 6 + k, b.x - fx * k * .62 * w + Math.sin(a) * .16 * k * w * fz, b.y + Math.cos(a) * .1 * k * w, b.z - fz * k * .62 * w - Math.sin(a) * .16 * k * w * fx, 0, b.yaw, 0, r * (1 + .12 * z), r * (1 - .12 * z), r * 1.25, dark); } at(B, n * 6 + 5, b.x + fz * q * .3, b.y + q * .72, b.z - fx * q * .3, 0, b.yaw, 0, q * .3, q * .2, q * .3, hi); at(G, n, b.x, b.y, b.z, 0, 0, 0, q * 2.1, q * 2.1, q * 2.1, b.col); }); }"+f[j:]
f=f.replace("r.car === 'surf' || r.car === 'skull' ?","r.car === 'surf' || r.car === 'skull' || r.car === 'trex' || r.car === 'squid' ?")
open('flight.html','w').write(f)
