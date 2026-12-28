import re
s=open('g_film.js').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# fast stop when gathering
r("-9 * dt, (1.2","-9 * quick * dt, (1.2")
# wall scene
i=s.index("  walls(st) {"); j=s.index("  circle(st, f)",i)
s=s[:i]+'''  walls(st) { // they creep down above the heads of people who look the other way; then they run
    const s = st.sd, W = st.W, [nx, nz] = st.out(-s); for (let i = 0; i < 6; i++) actor('h', W(s * rand(4.2, 5.8), -3.2 + i * 1.25), { st: 'back', yaw: Math.atan2(nx, nz) + rand(-.6, .6) });
    for (let i = 0; i < 8; i++) { const q = -5.6 + i * 1.6, p = roofAt(W, s * 9.2, q); if (p.y < 6) continue; const lead = i === 3, y = Math.min(p.y - 2, 11) - (lead ? .9 : [0, .5, 0, 0, .3, 1, .1, .7][i]), e = actor('v', { ...W(s * 8.2, q), y }, { st: 'wall', tb: 5.1 + (lead ? 0 : .12 + (i * .37) % .55), td: lead ? 0 : (i * .53) % 1.2, cs: clamp((y - 6.3) / 5.2, .24, .6), yj: rand(4.2, 5.2) }), w = W(s * 8.5, q); onWall(e, { nx, nz, h: p.y, x: w.x, z: w.z }, y); e.wall.roll = Math.PI + rand(-.25, .25); e.gx = rand(-.16, .16); e.tilt = 10 + e.wall.roll; if (lead) { FM.lead = e; e.gx = 0; e.type = 0; } }
    if (st.both) perchers(st, -s, 3, 7, .3, 3.4); const L = FM.lead, q0 = L ? -.8 : 0, LY = () => L ? L.p.y : 6;
    FM.shots = [[0, (F, t) => [at3(st, s * (6.9 + t * .06), LY() - 2.1 + t * .22, q0 - 1.5 + t * .12), at3(st, s * 8.35, LY() + .75, q0 + .1)], 0, 46], [3.1, (F, t) => [at3(st, -s * (.4 - t * .35), 1.35, -2.6 + t * .3), at3(st, s * 8, 3.5, 0)], 0, 58], [5.15, (F, t) => [at3(st, s * 5.9, LY() + .35, q0 - 2.6), at3(st, s * 8.3, LY() + .5, q0 + .5)], 1, 60], [6.25, (F, t) => [at3(st, s * (1.7 - t * .3), .75, -2.4 + t * .5), at3(st, s * 7.4, 3.1 - t * .5, .3)], 0, 66], [7.9, orbit(6, 1.4, s * -1.2, .2), 0]]; FM.slow = [[6.45, 7.15, .36]]; FM.T = 11.6; FM.scare = 5.9; },
'''+s[j:]
# other scenes: slow motion on the jumps
r("FM.T = 10.2; FM.scare = .1;","FM.slow = [[4.35, 4.95, .4]]; FM.T = 10.2; FM.scare = .1;")
r("FM.T = 11; FM.scare = 5;","FM.slow = [[4.95, 5.6, .38]]; FM.T = 11; FM.scare = 5;")
r("FM.T = 10.6; FM.scare = 5.7;","FM.slow = [[6.5, 6.95, .45]]; FM.T = 10.6; FM.scare = 5.7;")
# time
r("const F = FM; F.t += dt; const t = F.t, st = F.st;","const F = FM; { const w = F.slow && F.slow.find(w => F.t > w[0] && F.t < w[1]); F.k = lerp(F.k ?? 1, w ? w[2] : 1, 1 - Math.exp(-dt * 14)); dt *= F.k; } F.t += dt; const t = F.t, st = F.st; $('fDark').style.opacity = clamp(Math.max(1 - t / .5, 1 - (F.T - t) / .4), 0, 1); if (F.scare < 90 && t < F.scare && t > .8 && (F.hb = (F.hb ?? 0) - dt) <= 0) { F.hb = lerp(1, .42, t / F.scare); tone(56, 36, .16, 'sine', .55); setTimeout(() => FM === F && tone(48, 32, .16, 'sine', .4), 150); }")
i=s.index("    if (e.st === 'perch' || e.st === 'wall') {"); j=s.index("\n",i)
s=s[:i]+'''    if (e.st === 'perch' || e.st === 'wall') { let go = false;
      if (e.st === 'wall') { if (e.rd > 0) { crawl(e, dt, 0, -1, 0, 2.4); go = (e.rd -= dt) <= 0; } else { const run = t > e.tb; if (run && !e.cry) { e.cry = 1; if (Math.random() < .6) sfx.snarl(e); } if (!crawl(e, dt, run ? e.gx * .4 : e.gx, -1, run ? 5.6 : t < e.td ? 0 : e.p.y < 5.4 ? .12 : e.cs)) e.gx = -e.gx; if (run && e.p.y < e.yj) { e.rd = .26; e.pose = 'gather'; } if ((e.scr = (e.scr ?? e.seed) - dt) <= 0) { e.scr = run ? .13 : rand(.8, 1.3); if (e.d < 12) sfx.scratch(e); } } }
      else if (t > e.t0 - .38) { e.pose = 'coil'; go = t > e.t0; }
      if (go) { const h = choose(live.length ? live : F.h), q = h ? h.p : st.o, a = rand(0, TAU); sfx.swish(); if (Math.random() < .5) sfx.snarl(e); leapTo(e, { x: q.x + Math.sin(a) * 1.3, z: q.z + Math.cos(a) * 1.3 }, clamp(.6 + e.p.y * .04, .75, 1.2), 1.5); } continue; }'''+s[j:]
r("dist(e.p, o) > 3.4 ? 1.7 : 0, dt, 4)","dist(e.p, o) > 3.6 ? .75 + t * .22 : 0, dt, 4)")
r("{ e.st = 'hunt'; } continue; }","{ e.st = 'hunt'; e.th = t; } continue; }")
r("{ e.st = 'hunt'; sfx.thud2(e);","{ e.st = 'hunt'; e.th = t + .15; sfx.thud2(e);")
r("step(e, h.p.x - e.p.x, h.p.z - e.p.z, e.sp || 6.6, dt); }","step(e, h.p.x - e.p.x, h.p.z - e.p.z, e.th == null ? e.sp || 6.6 : t < e.th ? 0 : Math.min(7, 1.3 * Math.exp((t - e.th) * 2.4)), dt); }")
r("function filmShow(dt) {","function filmShow(dt) { dt *= FM.k ?? 1;")
r("camera.lookAt(fb); G.cam.yaw","{ const q = U.t.value; camera.position.x += Math.sin(q * 1.7) * .018 + Math.sin(q * 3.1) * .008; camera.position.y += Math.sin(q * 2.3 + 1) * .016; fb.y += Math.sin(q * 1.3) * .003; } camera.lookAt(fb); G.cam.yaw")
r("const fov = innerWidth < innerHeight ? 72 : 52;","const f0 = F.shots[i][3] || 52, fov = innerWidth < innerHeight ? Math.min(82, f0 * 1.38) : f0;")
# follow a runner without delay
r("camOut(a); const k = 1 - Math.exp(-dt * 5);","camOut(a); const k = 1 - Math.exp(-dt * (F.shots[i][2] ? 16 : 5));")
open('g_film.js','w').write(s)
c=open('ed_church.py').read()
def q(a,b):
    global c; assert c.count(a)==1,(c.count(a),a[:80]); c=c.replace(a,b)
q('<div id="film" class="hide">','<div id="film" class="hide"><i id="fVig"></i><i id="fDark"></i>')
q("#film .fb { position","#fVig,#fDark { position:absolute; inset:0; background:radial-gradient(ellipse at 50% 46%,transparent 48%,rgba(6,0,6,.62) 100%); } #fDark { background:#000; opacity:0; } #film .fb { position")
q('''r("float u = b > 2''','''r("p.y = max(p.y, .04); }","float wq = iT.w > 5. ? (iT.w > 25. ? iT.w - 30. : iT.w - 10.) : 0.; p.y = max(p.y, .04); float up = max(-cos(wq), 0.); if (iT.w > 5. && iT.w < 25.) { p.z -= q2*(.16 + .05*sin(uT*2.1 + s)); p.x *= 1. + .25*q2; p.x -= sin(wq)*q2*.22; } p.y += up*q2*.62; p.z -= up*t*.34*(1.2 - t*.45); }")
r("float u = b > 2''')
open('ed_church.py','w').write(c)
