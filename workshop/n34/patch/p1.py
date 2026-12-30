# 1.134: the laser of the surfboard starts in the middle; the cube shoots a laser ray with pulses of energy running along it
import sys
R='/home/user/vampiregames/'
class F:
    def __init__(s,n): s.n=R+n; s.t=open(s.n).read()
    def rep(s,a,b,n=1):
        c=s.t.count(a); assert c==n,(c,a[:120]); s.t=s.t.replace(a,b)
    def save(s): open(s.n,'w').write(s.t)
f=F('fleet.js')
f.rep("gun: where the shots start (side, up, forward); cam: 1:","gun: where the shots start (side, up, forward); ray: a laser ray instead of single shots, 2: with pulses of energy that run along it; over: how much higher the camera stands behind the vehicle, so that the driver does not hide the ray; cam: 1:")
f.rep("ammo: 'ray', shoots: 'one long laser beam',","ammo: 'ray', gun: [0, .2, 1.95], ray: 1, over: 1, shoots: 'one long laser beam',")
f.rep("ammo: 'aqua', shoots: 'turquoise plasma balls',","ammo: 'aqua', gun: [0, .42, 1.1], ray: 2, over: .5, shoots: 'a laser ray with pulses of energy',")
# the light of the cube can flare up
f.rep("reflectivity: .55 }), K = carOf(id),","reflectivity: .55 }), K = carOf(id), power = m.userData.power = { value: id === 'cube' ? 1 : 0 }, ")
f.rep("uP: { value: id === 'cube' ? 1 : 0 } });","uP: power }); // power: the cube flares up when it shoots")
f.rep("if (uP > 0.) light = uL*min(shade*2., 1.3) + vec3(smoothstep(.5, 1., shade)*.6);","if (uP > 0.) light = (uL*min(shade*2., 1.3) + vec3(smoothstep(.5, 1., shade)*.6))*uP;")
f.save()
f=F('flight.html')
# camera
f.rep("const long = carOf(bike.userData.car).cam || 0, back = lerp(7.2 + 2 * long, 14.5 + long, far), up = lerp(2.6 + 2.1 * long, 7.6, far) + 1.3 * still;","const K = carOf(bike.userData.car), long = K.cam || 0, back = lerp(7.2 + 2 * long, 14.5 + long, far), up = lerp(2.6 + 2.1 * long + (K.over || 0), 7.6, far) + 1.3 * still;")
# weapon
f.rep("""// The surfboard has no single shots but one long beam. It burns as long as the button is held, grows from the board, and ends at the first thing it meets.
// What it touches loses as much energy per second as from any other gun. The shooter's device decides, the others only see it.
""","""// The surfboard and the cube have no single shots but a laser ray. It burns as long as the button is held, grows out of the middle of the vehicle, and ends at the first thing it meets.
// Surfboard: what the ray touches loses as much energy per second as from any other gun. Cube: pulses of energy run along the ray, one for every shot of another gun and just as fast. Each one hits when it arrives.
// The shooter's device decides, the others only see it.
""")
f.rep("function beamOn(r, target, err = 0) { const b = r.beam ||= { t: 0, len: 0, off: 0, wait: 0, x: 0, y: 0, z: 0, hit: null, spark: 0 }; if (b.t <= 0) { b.len = b.wait = b.age = 0; b.off = clamp(err, -.2, .2); } b.t = ownBike(r) ? BEAM.on : BEAM.far; b.err = err; b.target = target; }",
"""const rayOf = r => carOf(r.car).ray || 0;
function beamOn(r, target, err = 0) {
  const b = r.beam ||= { t: 0, len: 0, off: 0, wait: 0, x: 0, y: 0, z: 0, hit: null, spark: 0, tail: 0, lit: false, pulses: [] }; if (!b.lit) { b.len = b.wait = 0; b.off = clamp(err, -.2, .2); } if (b.t <= 0) b.age = 0;
  b.t = ownBike(r) ? BEAM.on : BEAM.far; b.lit = true; b.err = err; b.target = target; if (rayOf(r) < 2) return;
  b.pulses.push({ a: 0, t: 0 }); r.flare = GUN.clock; const p = posOf(r), [x, y, z] = beamGun(r, p), d = Math.hypot(x - S.x, z - S.z); flash(x, y, z, r.col, 1.9, .12); if (r.me) sfx.shot('aqua', 1, r.id); else if (d < 100) sfx.shot('aqua', .45 * (1 - d / 100), r.id);
}""")
f.rep("const beamGun = p => { const s = Math.sin(p.yaw), c = Math.cos(p.yaw); return [p.x + s * 1.1 - c * .95, p.y - .25, p.z + c * 1.1 + s * .95]; }; // beside the board, so that the rider does not hide it",
"const beamGun = (r, p) => { const [side, up, ahead] = carOf(r.car).gun, s = Math.sin(p.yaw), c = Math.cos(p.yaw); return [p.x + s * ahead - c * side, p.y + up, p.z + c * ahead + s * side]; };")
f.rep("""  const b = r.beam; if (!b || b.t <= 0) return; b.t -= dt; b.wait -= dt; b.age += dt; const o = r.me ? S : r; if (r.me && !GUN.hold.size && b.age > BEAM.on) b.t = 0;
  if (b.t <= 0 || r.gone || o.dead || (r.me ? S.state !== 'fly' : r.crash)) { b.t = 0; return; }
  const p = posOf(r), [x, y, z] = beamGun(p), own = ownBike(r),""","""  const b = r.beam; if (!b?.lit) return; b.t -= dt; b.wait -= dt; b.age += dt; const o = r.me ? S : r, pulses = rayOf(r) > 1; if (r.me && !GUN.hold.size && b.age > BEAM.on) b.t = Math.min(b.t, 0);
  if (r.gone || o.dead || (r.me ? S.state !== 'fly' : r.crash)) { b.t = 0; b.lit = false; b.pulses.length = 0; return; }
  if (b.t > 0) b.tail = 0; else if (!pulses || (b.tail += (b.pulses.length ? LASER.speed : BEAM.speed) * dt) > b.len) { b.lit = false; b.pulses.length = 0; return; } // when the button is let go, the rest of the ray with its last pulses still flies on
  let [x, y, z] = beamGun(r, posOf(r)); const p = posOf(r), own = ownBike(r); if (wallStops(p.x, p.z, x, z, y)) { x = p.x; z = p.z; } // the nose is already through a shield wall: the ray is not
  const""")
f.rep("""  if ((b.spark -= dt) <= 0 && (hit || wall)) { b.spark = .07; const sh = hit && (hit.me ? S : hit).sh > 0, col = sh ? shieldCol(hit) : r.col; sparks(b.x, b.y, b.z, col, 3, 9); flash(b.x, b.y, b.z, col, 2.6, .1); }
  if (hit && own && b.wait <= 0 && canHit(hit)) { b.wait = gunGap(o); boltHit(hit, r.id); }
  const d = Math.min(Math.hypot(x - S.x, z - S.z), Math.hypot(b.x - S.x, b.z - S.z)); sfx.beam(r.me ? 1 : .5 * (1 - d / 90));""","""  const sh = hit && (hit.me ? S : hit).sh > 0, col = sh ? shieldCol(hit) : r.col; if ((b.spark -= dt) <= 0 && (hit || wall)) { b.spark = .07; sparks(b.x, b.y, b.z, col, pulses ? 1 : 3, 9); flash(b.x, b.y, b.z, col, pulses ? 1.5 : 2.6, .1); }
  if (!pulses) { if (hit && own && b.wait <= 0 && canHit(hit)) { b.wait = gunGap(o); boltHit(hit, r.id); } }
  else for (let i = b.pulses.length - 1; i >= 0; i--) {
    const q = b.pulses[i], a = q.a; q.a += LASER.speed * dt; q.t += dt; if (q.a < len) continue; b.pulses.splice(i, 1); if (a > len + 4 || !hit && !wall) continue; // somebody crossed the ray behind this pulse, or it is lost in the distance
    sparks(b.x, b.y, b.z, col, 9, 11); flash(b.x, b.y, b.z, col, 4, .2); if (hit && own && canHit(hit)) boltHit(hit, r.id);
  }
  const d = Math.min(Math.hypot(x - S.x, z - S.z), Math.hypot(b.x - S.x, b.z - S.z)); if (b.t > 0) sfx.beam(r.me ? 1 : .5 * (1 - d / 90), pulses ? 'aqua' : 'ray');""")
f.rep("if (carOf(r.car).ammo === 'ray') { r.col ||= boltColor(r); const e = r.me ? 0 : (Math.random() - .5) * 2 * spread, [x, y, z] = beamGun(p);","if (rayOf(r)) { r.col ||= boltColor(r); const e = r.me ? 0 : (Math.random() - .5) * 2 * spread, [x, y, z] = beamGun(r, p);")
f.rep("if (carOf(r.car).ammo === 'ray') return beamOn(r, target, 0);","if (rayOf(r)) return beamOn(r, target, 0);")
# sound: the ray of the cube is the same recording, higher and softer, under its shots
f.rep("""  beam(k) { // crackles as long as it is called again and again, then it stops by itself
    if (!AU.ctx || k <= .02) return; const C = AU.ctx, t = C.currentTime, q = SHOT.buf && SHOT.T.loop.ray; let B = AU.beam;""","""  beam(k, kind = 'ray') { // crackles as long as it is called again and again, then it stops by itself. Under the pulses of the cube it is softer and higher
    if (!AU.ctx || k <= .02) return; const C = AU.ctx, t = C.currentTime, q = SHOT.buf && SHOT.T.loop.ray, soft = kind === 'aqua'; let B = (AU.beams ||= {})[kind]; if (soft) { if (!q) return; k *= .4; }""")
f.rep("s.connect(g); g.connect(AU.master); s.start(t, a + Math.random() * (b - a)); B = AU.beam = { s, g, k: 0, at: 0, end: 0 }; }","if (soft) s.playbackRate.value = 1.6; s.connect(g); g.connect(AU.master); s.start(t, a + Math.random() * (b - a)); B = AU.beams[kind] = { s, g, k: 0, at: 0, end: 0 }; }")
# drawing
f.rep("  out.blue = plasma(); // all kinds of plasma, each in its own colour\n","""  out.blue = plasma(); // all kinds of plasma, each in its own colour
  { // the pulses on the ray of the cube: a long bright drop, and two rings like the ones on its sides
    const glow = inst(ballG, halo()), drop = inst(ballG, mat(.86, { depthWrite: false })), heart = inst(ballG, mat(1)), tor = inst(new THREE.TorusGeometry(1, .13, 6, 26), mat(.95, { depthWrite: false }), 2);
    out.aqua = S([glow, drop, tor, heart], (n, b, w, t, fx, fz) => { const q = w * Math.min(1, .45 + b.age * 7) * (1 + .1 * Math.sin(t * 41 + n * 2)), g = -b.pitch; at(glow, n, b.x, b.y, b.z, g, b.yaw, 0, q * .8, q * .8, q * 1.9, b.col); at(drop, n, b.x, b.y, b.z, g, b.yaw, 0, q * .36, q * .36, q * 1.15, b.col); at(heart, n, b.x + fx * .2 * q, b.y, b.z + fz * .2 * q, g, b.yaw, 0, q * .2, q * .2, q * .8); for (let k = 0; k < 2; k++) { const l = k ? -.5 : .22, r = q * (k ? .46 : .62); at(tor, n * 2 + k, b.x + fx * l * q, b.y + b.pitch * l * q, b.z + fz * l * q, g, b.yaw, 0, r, r, r, b.col); } });
  }
""")
f.rep("""  let nb = 0; for (const r of RACE.list) { const b = r.beam; if (!b || b.t <= 0 || b.len < .5 || nb >= 12) continue; const [x, y, z] = beamGun(posOf(r)), X = b.x - x, Y = b.y - y, Z = b.z - z, h = Math.hypot(X, Z), l = Math.hypot(h, Y), q = 1 + .14 * Math.sin(t * 47) + .08 * Math.sin(t * 83); gP.set(x, y, z); gQ.setFromEuler(gE.set(-Math.atan2(Y, h), Math.atan2(X, Z), 0, 'YXZ')); BEAM_MESH.forEach((m, i) => { const w = i ? 1 + (q - 1) * .5 : q; gM.compose(gP, gQ, gS.set(w, w, l)); m.setMatrixAt(nb, gM); m.setColorAt(nb, i === 2 ? WHITE : r.col); }); nb++; }
""","""  let nb = 0, np = 0; for (const r of RACE.list) {
    const b = r.beam, V = (r.me ? bike : r.mesh)?.userData; if (r.flare != null && V?.coat) { const k = Math.exp((r.flare - GUN.clock) * 8); V.coat.userData.power.value = 1 + 1.6 * k; if (k < .02) r.flare = null; } // the cube flares up with every pulse
    if (!b?.lit || b.len < .5 || nb >= 12) continue; const pulses = rayOf(r) > 1, eyes = r.me && inHelmet(); let x, y, z; if (V?.body) { V.body.updateWorldMatrix(true, false); ({ x, y, z } = V.body.localToWorld(gV.set(...carOf(r.car).gun))); } else [x, y, z] = beamGun(r, posOf(r)); // out of the middle of the vehicle, also when it leans
    const X = b.x - x, Y = b.y - y, Z = b.z - z, h = Math.hypot(X, Z), l = Math.hypot(h, Y), yaw = Math.atan2(X, Z), pitch = Math.atan2(Y, h), f = Math.min(1, b.tail / b.len), q = 1 + (pulses ? .07 * Math.sin(t * 31) : .14 * Math.sin(t * 47) + .08 * Math.sin(t * 83));
    gP.set(x + X * f, y + Y * f, z + Z * f); gQ.setFromEuler(gE.set(-pitch, yaw, 0, 'YXZ')); BEAM_MESH.forEach((m, i) => { const w = (i ? 1 + (q - 1) * .5 : q) * (pulses ? RAY_W[i] : 1) * (eyes ? .5 : 1); gM.compose(gP, gQ, gS.set(w, w, l * (1 - f))); m.setMatrixAt(nb, gM); m.setColorAt(nb, i === 2 ? WHITE : r.col); }); nb++;
    for (const u of b.pulses) { const k = u.a / b.len, px = x + X * k, py = y + Y * k, pz = z + Z * k, d = Math.hypot(px - camera.position.x, py - camera.position.y, pz - camera.position.z); if (k < 1 && np < 90) SHOTS.aqua.draw({ x: px, y: py, z: pz, yaw, pitch, age: u.t, col: r.col }, np++, Math.max(eyes ? Math.min(1, d / 9) : 1, d * .04), t); }
  }
""")
f.rep("const gM = new THREE.Matrix4(), gQ = new THREE.Quaternion(), gE = new THREE.Euler(), gP = new THREE.Vector3(), gS = new THREE.Vector3();","const gM = new THREE.Matrix4(), gQ = new THREE.Quaternion(), gE = new THREE.Euler(), gP = new THREE.Vector3(), gS = new THREE.Vector3(), gV = new THREE.Vector3();")
f.rep("// the beam: a cone that gets a little wider far away, so that it stays visible there\n","// the ray: a cone that gets a little wider far away, so that it stays visible there. RAY_W: the ray of the cube is thinner, the pulses on it are the thick part\nconst RAY_W = [.55, .75, .8];\n")
f.save()
