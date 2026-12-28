import sys
F='/home/user/wizard-repo/vampire.html'; s=open(F,encoding='utf8').read()
def rep(a,b,n=1):
    global s; c=s.count(a)
    if c!=n: sys.exit(f'{c}x instead of {n}x: {a[:110]!r}')
    s=s.replace(a,b)
def cut(a,b,new):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); i=s.index(a); j=s.index(b,i+len(a)); s=s[:i]+new+s[j:]
# ---- key poses
rep("gather: 16, leap: 24, perch: 24, coil: 2, land: 2,","gather: 16, leap: 28, pounce: 28, perch: 24, coil: 2, land: 28, crash: 32,")
rep("function poseOf(k, p, s, M) {","""/* Jumps are drawn from key poses; what lies between them is worked out. In the air: when, how far the head looks down, back and neck forward,
   left arm, right arm, left leg, right leg (upper and lower part: outwards, up, forward). On the ground: when, hips lower and forward, back, neck, head, left hand, right hand, left foot, right foot (places). */
const AIR = {
  leap: [ // a vampire: pushes off, spreads the arms, coat in the wind, feet first
    [0, -.1, .5, -.3, [.35, -.55, .75, .15, .1, 1], [.4, -.7, .55, .2, -.15, .95], [.14, -.93, -.32, .05, -.9, -.42], [.18, -.5, .85, .05, -.96, -.28]],
    [.2, .15, .2, -.2, [.9, .3, .1, .75, .6, .2], [.95, .12, -.05, .8, .45, .3], [.2, -.8, -.55, .05, -.4, -.9], [.24, -.18, .95, .05, -.95, -.3]],
    [.5, .5, .16, .02, [.86, .5, -.18, .55, .8, .1], [.92, .36, -.2, .7, .68, .15], [.24, -.86, -.1, .05, -.45, -.88], [.28, -.35, .88, .06, -.9, -.42]],
    [.78, .45, .12, .06, [.84, .5, -.05, .45, .85, .25], [.9, .3, 0, .6, .7, .35], [.18, -.92, .32, .04, -.97, -.2], [.24, -.8, .55, .05, -.99, .05]],
    [1, .3, .3, .08, [.8, -.1, .4, .4, -.2, .85], [.72, -.3, .55, .25, -.6, .75], [.2, -.78, .6, .05, -.96, -.26], [.24, -.7, .7, .05, -.97, -.22]]],
  pounce: [ // a zombie: throws itself forward, claws ahead, the legs come after and are pulled in
    [0, -.55, .12, -.45, [.4, .5, .75, .15, .75, .6], [.45, .35, .8, .2, .6, .75], [.3, -.8, .5, .12, -.85, -.5], [.34, -.62, .7, .12, -.8, -.6]],
    [.2, -.6, .02, -.5, [.32, .93, .15, .1, .9, .42], [.42, .8, .4, .16, .62, .75], [.2, -.96, -.18, .05, -.78, -.62], [.28, -.84, .46, .08, -.55, -.83]],
    [.52, -.45, .28, -.3, [.4, .78, .48, .12, .55, .82], [.46, .6, .65, .2, .35, .9], [.36, -.62, .7, .08, -.5, -.86], [.42, -.3, .86, .08, -.72, -.69]],
    [.82, -.35, .45, -.15, [.36, .3, .88, .12, -.05, 1], [.42, .12, .9, .16, -.2, .97], [.36, -.42, .83, .06, -.93, -.36], [.42, -.2, .89, .06, -.96, -.2]],
    [1, -.3, .7, 0, [.35, -.25, .9, .1, -.5, .85], [.4, -.4, .82, .14, -.6, .78], [.36, -.35, .86, .06, -.9, -.42], [.42, -.55, .72, .06, -.8, -.6]]]
}, GROUND = {
  land: [
    [0, -.16, .02, .35, .05, .3, [.5, 1, .42], [.42, .8, .5], [.17, .1, .16], [.2, .1, -.12]],
    [.16, -.56, -.02, 1.25, .12, .35, [.62, .86, -.42], [.24, .06, .5], [.2, .1, .24], [.24, .13, -.3]],
    [.45, -.58, -.02, 1.15, -.2, -.3, [.64, .84, -.44], [.24, .06, .5], [.2, .1, .24], [.24, .13, -.3]],
    [.74, -.34, 0, .75, -.1, -.1, [.46, .72, .1], [.32, .5, .42], [.19, .1, .2], [.21, .12, -.28]],
    [1, -.07, .03, .3, .02, .02, [.32, .86, .26], [.34, .88, .12], [.15, .1, .16], [.16, .1, -.18]]],
  crash: [
    [0, -.36, -.06, 1.1, -.2, -.35, [.3, .26, .66], [.32, .18, .56], [.22, .12, .12], [.26, .14, -.2]],
    [.12, -.56, -.1, 3.2, .1, .1, [.34, .05, .66], [.36, .05, .54], [.24, .12, .06], [.3, .14, -.34]],
    [.36, -.5, -.06, 2.8, -.5, -.75, [.34, .05, .74], [.36, .05, .5], [.24, .12, .04], [.3, .14, -.38]],
    [.6, -.38, .02, 1.5, -.45, -.6, [.34, .3, .78], [.34, .06, .46], [.2, .1, .2], [.26, .14, -.4]],
    [.82, -.2, .02, .75, -.25, -.3, [.3, .82, .62], [.34, .55, .5], [.17, .1, .2], [.2, .12, -.3]],
    [1, -.08, 0, .34, -.12, -.1, [.24, 1.12, .54], [.28, .98, .5], [.15, .1, .16], [.16, .1, -.18]]]
};
function keyed(k, p, s) { const G0 = GROUND[k], K = G0 || AIR[k]; let i = 1; while (i < K.length - 1 && p > K[i][0]) i++; const a = K[i - 1], b = K[i], u = soft((p - a[0]) / (b[0] - a[0])), v = j => lerp(a[j], b[j], u), w = (j, q) => [s * lerp(a[j][q], b[j][q], u), lerp(a[j][q + 1], b[j][q + 1], u), lerp(a[j][q + 2], b[j][q + 2], u)], r = s > 0 ? 0 : 1;
  return G0 ? { dy: v(1), dz: v(2), Spine: [0, 1, v(3)], Neck: [0, 1, v(4) + v(3) * .5], nod: v(5), hand: w(6 + r, 0), elbow: [s, .25, -.7], foot: w(8 + r, 0), knee: [s * .5, .3, 1], toes: [s * .28, r && k === 'land' ? -.75 : -.5, .8], claw: 1 }
    : { nod: v(1), Spine: [0, 1, v(2)], Neck: [0, 1, v(3)], UpperArm: w(4 + r, 0), Forearm: w(4 + r, 3), Thigh: w(6 + r, 0), Calf: w(6 + r, 3), claw: 1 }; }
function poseOf(k, p, s, M) {""")
cut("  if (k === 'leap') { const a = soft(p / .3)","  if (k === 'jump') {","  if (AIR[k] || GROUND[k]) return keyed(k, p, s);\n")
cut("  if (k === 'land') return { dy: -.5,","  return { dy: -.45, UpperArm:","")
rep("loop: !/leap|coil|land|jump/.test(k)","loop: !/leap|coil|land|jump|pounce|crash/.test(k)")
rep("['climb', 'dash', 'gather', 'leap', 'jump'].some(","['climb', 'dash', 'gather', 'leap', 'pounce', 'jump'].some(")
# ---- drawing: soft change from pose to pose, coat in the fall
rep("if (e.pk !== undefined && !(e.fade > 0)) { e.fade = e.pose === 'leap' ? .16 : .3; e.fadeC = 0; }","if (e.pk !== undefined && (!(e.fade > 0) || e.land)) { e.fade = e.fd = { leap: .13, pounce: .13, land: .07, crash: .08 }[e.pose] || .3; e.fadeC = 0; }")
rep("full = soft(e.fade / .3); ac = e.fadeC ? fr(s, e.fadeC, 0) : e.lastF || a;","full = soft(e.fade / (e.fd || .3)); ac = e.fadeC ? fr(s, e.fadeC, .3) : e.lastF || a;")
rep("V[11] = e.fall > 0 ? 0 : clamp(e.run + (o.air || 0), 0, 1.5);","V[11] = e.fall > 0 ? 0 : e.drop > .02 ? 2 + Math.min(1, e.drop) : clamp(e.run + (o.air || 0), 0, 1.5);")
rep("float t = aC, run = iG.w, s = iT.w*20., q2 = t*t; p.z -=","float t = aC, dr = iG.w > 1.9 ? iG.w - 2. : 0., run = iG.w > 1.9 ? .32 : iG.w, s = iT.w*20., q2 = t*t; if (dr > 0.) { float fl = sin(uT*17. + q.x*8. + q.y*6. + s)*.05; p.y += q2*dr*(.62 + fl); p.xz *= 1. + q2*dr*(.42 + fl); p.z -= q2*dr*.1; } p.z -=")
rep("m.fade = .22; m.fadeC = 'land';","m.fade = .22; m.fd = .3; m.fadeC = 'land';")
# ---- the flight
cut("function leapTo(e, q, T, hi = 1.2) {","const wallN = () =>","""const PULL = 19, PEEL = .17; // how fast everything falls; how long a body needs to fold away from the wall
function leapTo(e, q, v0 = 3.4) { // v0: how hard it pushes off upwards. From a wall head first: the feet stay on the wall while the body folds away from it, then the legs push
  const p = { x: q.x, y: 0, z: q.z }; pushOut(p, .45); p.y = floorAt(p.x, p.z, (q.y || 0) + 1); const w = e.wall, dive = w && Math.cos(w.roll) < -.2, zo = e.k === 'z', n = w ? [w.nx, w.nz] : [0, 0], a = { ...e.p }; offWall(e); if (dive) { a.x += n[0] * .56; a.y += .36; a.z += n[1] * .56; }
  const h = a.y - p.y, d = dist(a, p), v1 = Math.max(v0, h < 0 ? Math.sqrt(2 * PULL * (.45 - h)) : 0), T = Math.max((v1 + Math.sqrt(Math.max(0, v1 * v1 + 2 * PULL * h))) / PULL, d / 11.5, .3), y1 = Math.atan2(p.x - a.x, p.z - a.z);
  e.leap = { s: { ...e.p }, n, a, b: p, t: dive ? -PEEL : 0, T, vy: PULL * T / 2 - h / T, y0: dive ? Math.atan2(n[0], n[1]) : e.yaw, y1, p0: dive ? 2 : 0, zo }; e.pose = zo ? 'pounce' : 'leap'; e.pph = 0; e.land = null; e.yaw = e.leap.y0; e.tilt = 30 + (dive ? Math.PI : 0); }
const LEAN = [[[0, 0], [.14, .55], [.45, .3], [.8, 0], [1, .08]], [[0, .1], [.2, 1], [.5, 1.12], [.85, .62], [1, .4]]]; // how far a vampire and a zombie lean forward on the way
function flying(e, dt) { const l = e.leap; l.t += dt; if (l.t < 0) { const q = lerp(Math.PI, l.p0, soft(1 + l.t / PEEL)); e.p.x = l.s.x + l.n[0] * .62 * Math.sin(q); e.p.z = l.s.z + l.n[1] * .62 * Math.sin(q); e.p.y = l.s.y + .62 * (1 + Math.cos(q)); e.tilt = 30 + q; return false; }
  const k = Math.min(1, l.t / l.T), t = k * l.T; e.p.x = lerp(l.a.x, l.b.x, k); e.p.z = lerp(l.a.z, l.b.z, k); e.p.y = l.a.y + l.vy * t - PULL * t * t / 2; e.yaw = l.y0 + wrapA(l.y1 - l.y0) * soft(k / .4); e.pph = k; e.run = .5; e.drop = clamp((PULL * t - l.vy) / 11, 0, 1) * soft(k / .25);
  const L = LEAN[+l.zo]; let i = 1; while (i < L.length - 1 && k > L[i][0]) i++; let q = lerp(L[i - 1][1], L[i][1], soft((k - L[i - 1][0]) / (L[i][0] - L[i - 1][0]))); if (l.p0) q = lerp(l.p0, q, soft(k / .5)); e.tilt = 30 + q; if (k < 1) return false;
  const st = l.b.y < 3, f = st ? .42 : 0; e.leap = null; e.tilt = undefined; e.drop = 0; e.v = e.run = 0; e.kx = e.kz = 0; e.p.y = l.b.y; e.pose = l.zo ? 'crash' : 'land'; e.pph = 0; e.land = { t: 0, T: l.zo ? .82 : .66, vx: (l.b.x - l.a.x) / l.T * f, vz: (l.b.z - l.a.z) / l.T * f };
  for (let i = 0; i < 9; i++) { const a = i / 9 * TAU; puff(e.p.x + Math.sin(a) * .35, e.p.y + .1, e.p.z + Math.cos(a) * .35, { s0: .35, s1: 1.25, a: .36, life: .55, vx: Math.sin(a) * 1.5, vz: Math.cos(a) * 1.5, c: [.3, .25, .28] }); } return true; }
function landing(e, dt) { // goes down, slides on a little, looks up, gets up
  const l = e.land, k = Math.min(1, (l.t += dt) / l.T), s = Math.exp(-l.t * 8) * dt; if (s > .001 && (l.vx || l.vz)) { const x = e.p.x + l.vx * s, z = e.p.z + l.vz * s; if (free(nc(x), nc(z))) { e.p.x = x; e.p.z = z; } } e.pph = k; e.v = e.run = 0; if (k < 1 && !(e.stun > .45)) return true; e.land = null; e.pose = null; e.pph = undefined; e.fade = e.fd = .22; e.fadeC = 0; e.v = 1.6; return false; }
""")
# ---- who uses it
rep("const m = G.me; if (e.leap) { if (e.stun > 0) { e.leap.T = Math.min(e.leap.T, e.leap.t + .15); } {","const m = G.me; if (e.land && landing(e, dt)) return true; if (e.leap) { {")
rep("e.d < 30 && sfx.thud2(e); e.stun = .3; e.mem = 6; e.cd = .8; if (!up && dist(e.p, m.p) < 1.3 &&","e.d < 30 && sfx.thud2(e); if (e.d < 7) shake = Math.max(shake, .1); e.mem = 6; e.cd = .8; if (!up && !(e.stun > 0) && dist(e.p, m.p) < 1.35 &&")
rep("if (e.stun > 0) { leapTo(e, { x: e.p.x + w.nx * 1.6, z: e.p.z + w.nz * 1.6 }, .5, 0); return true; }","if (e.stun > 0) { leapTo(e, { x: e.p.x + w.nx * 1.9, z: e.p.z + w.nz * 1.9 }, .4); return true; }")
rep("if (e.rdy <= 0) { const T = clamp(.42 + dist(e.p, q || m.p) * .035, .45, .85);","if (e.rdy <= 0) { const T = .55 + e.p.y * .05;")
rep("leapTo(e, { x: q.x + L, z: q.z + M }, T); e.leap.vic = vic;","leapTo(e, { x: q.x + L, z: q.z + M }, 1.6); e.leap.vic = vic;")
rep("function roofFoe(e, dt, m, P, E) {\n  if (e.leap) { if (!flying(e, dt)) return true; e.d < 34 && sfx.thud2(e); e.stun = .3; e.mem = 6; e.cd = .7;","function roofFoe(e, dt, m, P, E) {\n  if (e.leap) { if (!flying(e, dt)) return true; e.d < 34 && sfx.thud2(e); if (e.d < 7) shake = Math.max(shake, .1); e.mem = 6; e.cd = .7;")
rep("(e.edge = (e.edge || 0) + dt) > .25 && downTo(e, m, dx, dz, h)) return true;","(e.edge = (e.edge || 0) + dt) > .06) { e.pose = 'coil'; step(e, dx, dz, 0, dt); if (e.edge > .42 && downTo(e, m, dx, dz, h)) return true; if (e.edge < .7) { e.p.y = h; return true; } } e.pose = null;")
rep("if (e.stun > 0) step(e, 0, 0, 0, dt); else if (e.mem <= 0) stay(e, zo ? 1.2 : 2, dt); else {\n    const dx","if (e.pose === 'coil' && (e.stun > 0 || e.mem <= 0)) e.pose = null; if (e.stun > 0) step(e, 0, 0, 0, dt); else if (e.mem <= 0) { e.edge = 0; stay(e, zo ? 1.2 : 2, dt); } else {\n    const dx")
rep("leapTo(e, { x, y: g > 3 ? g : 0, z }, clamp(.52 + Math.max(0, h - g) * .05, .6, 1.25), 1); return true;","leapTo(e, { x, y: g > 3 ? g : 0, z }, e.k === 'z' ? 2.4 : 3.6); return true;")
rep("    if (e.held) { e.run *= .8; continue; } if (e.rage > 0) { e.rage -= dt; e.stun = 0; } if (e.roof &&","    if (e.held) { e.run *= .8; continue; } if (e.rage > 0) { e.rage -= dt; e.stun = 0; } if (e.land && landing(e, dt)) continue; if (e.roof &&")
rep("    if (e.leap) { if (flying(e, dt)) { e.st = 'hunt'; e.th = t + .15; sfx.thud2(e); if (e.d < 9) F.shake = .25; } continue; }","    if (e.land && landing(e, dt)) continue; if (e.leap) { if (flying(e, dt)) { e.st = 'hunt'; e.th = t + .5; sfx.thud2(e); if (e.d < 9) F.shake = .25; } continue; }")
rep("leapTo(e, { x: q.x + Math.sin(a) * 1.3, z: q.z + Math.cos(a) * 1.3 }, clamp(.6 + e.p.y * .04, .75, 1.2), 1.5); } continue; }","leapTo(e, { x: q.x + Math.sin(a) * 1.6, z: q.z + Math.cos(a) * 1.6 }, 3.6); } continue; }")
open(F,'w',encoding='utf8').write(s); print('ok',len(s))
