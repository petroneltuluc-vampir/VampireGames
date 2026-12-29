p='/home/user/vampiregames/flight.html'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:140]); t=t.replace(a,b)
sub("const APP_VERSION = '51';","const APP_VERSION = '52';")
sub("#gCar { grid-template-columns:repeat(5,minmax(0,1fr)); }","#gCar { grid-template-columns:repeat(12,minmax(0,1fr)); } #gCar button { grid-column:span 2; } #gCar button:nth-child(7) { grid-column:2 / span 2; }")
sub("background-image:url(racing/cars.webp); background-size:1000% 100%;","background-image:url(racing/cars.webp); background-size:1100% 100%;")
# sounds
sub("else if (kind === 'ring') { v('sine', 1800, 3400, .12, .07); v('sine', 1750, 3300, .12, .05, .05); }","else if (kind === 'ring') { v('sine', 540, 1180, .11, .13); v('sine', 810, 1770, .12, .07, .04); v('triangle', 270, 200, .2, .08); }\n    else if (kind === 'rocket') { noiseBurst(.34, 2600, 420, .42 * k, .5); v('triangle', 230, 70, .16, .2); }")
sub("kind === 'red' ? 260 :","kind === 'aqua' ? 320 :")
# shots
sub("  out.blue = out.green = out.red = plasma();\n","  out.blue = plasma(); // all kinds of plasma, each in its own colour\n")
sub("for (const k of ['blue', 'green', 'red']) if (k !== 'blue') delete SHOTS[k]; // all three kinds of plasma are drawn together\n","")
sub("  return out;\n})();\n","""  { // rockets: a small body with four fins that turns, a flame, and puffs of smoke behind
    const K = 5, P = [], C = [], c = new THREE.Color(), part = (g, col) => { g = g.toNonIndexed(); const a = g.attributes.position.array, n = g.attributes.normal.array; c.set(col); for (let i = 0; i < a.length; i += 3) { const s = .72 + .28 * n[i + 1]; P.push(a[i], a[i + 1], a[i + 2]); C.push(c.r * s, c.g * s, c.b * s); } };
    part(new THREE.CylinderGeometry(.115, .115, .9, 10).rotateX(Math.PI / 2), '#e6dfd0'); part(new THREE.ConeGeometry(.115, .34, 10).rotateX(Math.PI / 2).translate(0, 0, .62), '#d8281a'); part(new THREE.CylinderGeometry(.122, .122, .09, 10).rotateX(Math.PI / 2).translate(0, 0, .2), '#e8841e'); part(new THREE.BoxGeometry(.5, .03, .26).translate(0, 0, -.36), '#4a5058'); part(new THREE.BoxGeometry(.03, .5, .26).translate(0, 0, -.36), '#4a5058');
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3));
    const body = inst(g, mat(1, { vertexColors: true })), flame = inst(new THREE.ConeGeometry(.13, 1, 8).rotateX(-Math.PI / 2).translate(0, 0, -.5), halo()), heart = inst(new THREE.ConeGeometry(.07, .7, 6).rotateX(-Math.PI / 2).translate(0, 0, -.35), mat(1)), puff = inst(new THREE.IcosahedronGeometry(1, 1), mat(.42, { depthWrite: false }), K), cols = ['#ffb45a', '#c8b8a8', '#a49c98', '#8a8486', '#767278'].map(k => new THREE.Color(k)), hot = new THREE.Color('#ffd84a'), glow = new THREE.Color('#ff7a1e');
    out.rocket = S([puff, flame, heart, body], (n, b, w, t, fx, fz) => { const a = b.age * 9 + n, q = .1 * Math.min(1, b.age * 4) * w, x = b.x + fz * Math.cos(a) * q, y = b.y + Math.sin(a) * q, z = b.z - fx * Math.cos(a) * q, f = w * (1.5 + .35 * Math.sin(t * 61 + n * 2)); at(body, n, x, y, z, 0, b.yaw, a, w, w, w); at(flame, n, x - fx * .45 * w, y, z - fz * .45 * w, 0, b.yaw, 0, w * 1.5, w * 1.5, f * 1.3, glow); at(heart, n, x - fx * .45 * w, y, z - fz * .45 * w, 0, b.yaw, 0, w, w, f, hot); for (let k = 0; k < K; k++) { const l = Math.min(b.age * b.v, (1.5 + k * .85) * w), r = w * (.17 + .055 * k), e = b.age * 9 + n - k * .5; at(puff, n * K + k, b.x - fx * l + fz * Math.cos(e) * q, b.y + Math.sin(e) * q + .05 * k * w, b.z - fz * l - fx * Math.cos(e) * q, e, k, 0, r, r, r * 1.15, cols[k]); } });
  }
  return out;
})();
""")
open(p,'w').write(t)
p='/home/user/vampiregames/index.html'; t=open(p).read()
sub("12 aliens, 10 strange vehicles, 7 worlds.","12 aliens, 11 strange vehicles, 7 worlds.")
open(p,'w').write(t); print('ok')
