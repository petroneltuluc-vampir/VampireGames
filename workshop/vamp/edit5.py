import re
def ed(f,reps):
    s=open(f'{f}_v5.'+('html' if f=='head' else 'js')).read()
    for a,b in reps:
        n=s.count(a); assert n==1,(f,n,a[:90]); s=s.replace(a,b)
    open(f'{f}.'+('html' if f=='head' else 'js'),'w').write(s)
ed('b_city',[("function sees(ax, az, bx, bz) {","function sees(ax, az, bx, bz, y = 0) { const H = Math.max(2, y + .8);"),("lerp(az, bz, i / n)) > 2) return false","lerp(az, bz, i / n)) > H) return false")])
ed('c_people',[
("  if (part > 6.5) { float sg = part < 7.5","""  if (part > 8.5) { // machines
    float amp = min(run, 1.), fold = clamp(iB.x, 0., 1.);
    if (part > 9.5 && part < 13.5) { float hz = part < 11.5 ? .33 : -.33, a = ph + (part < 10.5 || part > 12.5 ? 0. : 3.14159), up = max(cos(a), 0.); if (k > .5) rx(p, n, .36, hz - .115, -(amp*(.12 + .95*up) + fold*2.35 + zo*.22)); rx(p, n, .63, hz, amp*(sin(a)*.62 + .05) + fold*1.25 + zo*.13); }
    if (part > 14.5 && part < 15.5) rx(p, n, .78, .36, .05*sin(uT*1.9 + sd*20.)*(1. - amp) - zo*.22 + act*.45 - fold*.7 + sin(ph*2.)*.04*amp);
    if (part > 9.5 && part < 15.5) { p.y += (abs(sin(ph))*.035 - .012)*amp - fold*.4 - zo*.03; if (part > 13.5) p.z += act*.16; if (act > 0.) rx(p, n, .3, -.3, act*.22); }
    if (part > 19.5 && part < 23.5) { float i = part - 20., cx = mod(i + .1, 2.) < 1. ? -.36 : .36, cz = i < 1.5 ? -.36 : .36, a = uT*41.*(i < .5 || i > 2.5 ? 1. : -1.) + sd*9. + i, c = cos(a), s = sin(a); vec2 q = p.xz - vec2(cx, cz); p.xz = vec2(q.x*c + q.y*s, q.y*c - q.x*s) + vec2(cx, cz); }
  } else if (part > 6.5) { float sg = part < 7.5"""),
("float fall = clamp(iB.x, 0., 1.); if (fall > 0.)","float fall = clamp(iB.x, 0., 1.); if (fall > 0. && part < 8.5)"),
("p *= iB.w; if (part > 6.5) {","p *= iB.w; if (part > 15.5 || part > 6.5 && part < 8.5) {"),
("diffuseColor.rgb *= vT; if (vPart > 5.5","diffuseColor.rgb *= vT; if (vPart > 24.5 && (dot(vViewPosition, vViewPosition) > 90. || mod(floor(gl_FragCoord.x) + floor(gl_FragCoord.y)*2., 5.) > .5)) discard; if (vPart > 5.5"),
("outgoingLight += diffuseColor.rgb*vG*3.; outgoingLight = mix","if (vPart > 8.5 && vG < .1 && uWet > .5) { vec3 V = normalize(vWP - cameraPosition), N = normalize(vWN)*(gl_FrontFacing ? 1. : -1.); float fr = .1 + .7*pow(1. - max(dot(-V, N), 0.), 4.); outgoingLight = mix(outgoingLight, around(vWP, reflect(V, N))*1.6, fr); } if (vPart > 8.5 && vG > .5) outgoingLight = vT*1.25; else outgoingLight += diffuseColor.rgb*vG*3.; outgoingLight = mix"),
("KINDS[name] = { g, max,","KINDS[name] = { g, m, max,"),
("K.g.instanceCount = K.n; if (K.n) for (const a of K.a)","K.g.instanceCount = K.n; K.m.visible = K.n > 0; if (K.n) for (const a of K.a)"),
])
ed('d_game',[
("z: [], h: [], v: [], dead: [], me: null","z: [], h: [], v: [], r: [], f: [], dead: [], me: null"),
("e.k === 'v' && e.e >= Math.floor(G.energy)) continue; const d = dist(e.p, m.p); if (d > 5.2","e.k === 'v' && e.e >= Math.floor(G.energy)) continue; const d = dist(e.p, m.p); if (d > (e.roof && m.bat ? 6.4 : 5.2)"),
("!sees(m.p.x, m.p.z, e.p.x, e.p.z)) continue; const s = d - c","!sees(m.p.x, m.p.z, e.p.x, e.p.z, Math.min(m.p.y, e.p.y))) continue; const s = d - c"),
("e.see = e.d < 40 && sees(e.p.x, e.p.z, m.p.x, m.p.z)","e.see = e.d < 40 && sees(e.p.x, e.p.z, m.p.x, m.p.z, Math.min(e.p.y, m.p.y))"),
("nearest(G.h, e.p, 13, h => !h.held)","nearest(G.h, e.p, 13, h => !h.held && !h.roof)"),
("nearest(G.h, e.p, 18, h => !h.held)","nearest(G.h, e.p, 18, h => !h.held && !h.roof)"),
("{ e.run *= .8; continue; } const z = nearest(G.z, e.p, 11);","{ e.run *= .8; continue; } if (e.roof) { roofHuman(e, dt, m); continue; } const z = nearest(G.z, e.p, 11);"),
("e.e += 10; e.act = 1; } } else wander(e, 2.4, dt); }","e.e += 10; e.act = 1; } } else if (!loot(e, dt)) wander(e, 2.4, dt); }"),
("if (G.h.length < 11) spawn('h', 30, 85);","const rf = new Set(), gr = G.h.filter(h => !h.roof || !rf.add(h.g)).length; if (gr < 11) spawn('h', 30, 85); if (rf.size < 3) roofFolk(24, 90);"),
("  voices(dt); G.hunters","  robots(dt); voices(dt); G.hunters"),
("blob(e.p.x, e.p.y, e.p.z, 1.25, e.fall ? .4 : .62); }","blob(e.p.x, e.p.y, e.p.z, 1.25, e.fall ? .4 : .62); } showRobots(dt);"),
("for (const e of G.h) if (e.d < 90) dot(e, '#ffffff', 2.3);","for (const a of AMB) if (a.d < 90) { const x = a.p.x - m.p.x, z = a.p.z - m.p.z, f = Math.min(1, 47 / (a.d || 1)), q = f < 1 ? .75 : 1; g.save(); g.translate(x * f, z * f); g.rotate(-G.cam.yaw - Math.PI); g.scale(q, q); g.fillStyle = a.bags ? '#fff' : '#8a7f88'; g.fillRect(-3.4, -3.4, 6.8, 6.8); g.fillStyle = a.bags ? '#e0142e' : '#3a323a'; g.fillRect(-.9, -2.6, 1.8, 5.2); g.fillRect(-2.6, -.9, 5.2, 1.8); g.restore(); } for (const l of [G.r, G.f]) for (const e of l) { if (!e.mine && e.d > 90) continue; const x = e.p.x - m.p.x, z = e.p.z - m.p.z, f = Math.min(1, 48 / (Math.hypot(x, z) || 1)), s = f < 1 ? 1.9 : 2.7; g.save(); g.translate(x * f, z * f); g.rotate(-G.cam.yaw - Math.PI); g.fillStyle = e.mine ? '#38e8ff' : '#ffa83a'; g.beginPath(); if (l === G.r) g.rect(-s * .85, -s * .85, s * 1.7, s * 1.7); else { g.moveTo(0, -s * 1.15); g.lineTo(s * 1.1, s); g.lineTo(-s * 1.1, s); } g.fill(); g.restore(); } for (const e of G.h) if (e.d < 90) { if (e.roof) { const x = e.p.x - m.p.x, z = e.p.z - m.p.z, f = Math.min(1, 49 / (e.d || 1)); g.strokeStyle = '#fff'; g.lineWidth = 1.1; g.beginPath(); g.arc(x * f, z * f, f < 1 ? 1.5 : 2.1, 0, TAU); g.stroke(); } else dot(e, '#ffffff', 2.3); }"),
("? 'Land' : 'Fly'; } drawMap();","? 'Land' : 'Fly'; } drawMap(); hudRobots();"),
("if (on || z) { e.say = rand(1.8, 4);","if (e.roof && !on) { e.say = rand(4, 9); if (e.d < 34) woman(e) ? sfx.help(e) : sfx.whimper(e); } else if (on || z) { e.say = rand(1.8, 4);"),
("stats: { h: 0, v: 0, z: 0, got: 0, fly: 0, flyT: 0 }, hurtA: 0 });","r: [], f: [], stats: { h: 0, v: 0, z: 0, got: 0, fly: 0, flyT: 0 }, hurtA: 0 });"),
("spawn('v', 32, 90); $('rank')","spawn('v', 32, 90); roofFolk(18, 45); roofFolk(40, 90); resetRobots(); $('rank')"),
("['Zombies killed', s.z]]","['Zombies killed', s.z], ['Robots hacked', s.hack], ['Blood bags', s.bags]]"),
("G.life = 0; sfx.over();","G.life = 0; use = null; hum(0, 1); sfx.over();"),
("G.v = []; G.z = []; G.h = []; G.dead = []; showOnly('menu');","G.v = []; G.z = []; G.h = []; G.r = []; G.f = []; for (const a of AMB) dropTag(a); G.dead = []; showOnly('menu');"),
("Two buttons: <b>Bite</b> and <b>Fly</b>.'","Buttons: <b>Bite</b> and <b>Fly</b>. <b>Hack</b> appears when a robot is near.'"),
("<b>Space</b>: fly and land. ","<b>Space</b>: fly and land. <b>E</b>: hack a robot, take a blood bag. "),
("'White dots on the map are humans.' : 'White dots on the map are humans. Click = bite, Space = fly.', 3.2","'On the map: white dots are humans, orange marks are robots you can hack.' : 'On the map: white dots are humans, orange marks are robots. Click = bite, Space = fly, E = hack.', 4.2"),
("function gain(n, x, y, z) { G.energy += n;","function gain(n, x, y, z) { const E0 = Math.floor(G.energy); G.energy += n; if (G.energy > 250) for (const v of G.v) if (v.e >= E0 && !v.held) v.e = Math.max(v.e, Math.ceil(G.energy * 1.2)); /* the strong stay ahead, or one bite would double everything */"),
("Math.max(8, Math.min(E * .8, rand(12, 26 + E * .3)))","Math.max(8, Math.min(E * .8, rand(12, 26 + E * .3), rand(70, 130)))"),
("btn('bFly', () => IN.fly = 1);","btn('bFly', () => IN.fly = 1); btn('bUse', () => IN.use = 1);"),
("if (['KeyE', 'KeyF',","if (e.code === 'KeyE') IN.use = 1; if (['KeyF',"),
("const sfx = { step:","""const sfx = { bark: e => play('bark', 1, e, own(e), .25), dgrowl: e => play('dgrowl', .9, e, own(e), .5), snap: e => play('snap', .9, e), clank: e => play('clank', .8, e), servo: e => play('servo', .4, e, own(e), .3), dstep: e => play('dstep', .5, e, own(e) * 1.05, .06), down: e => play('down', .8, e), hack: () => play('hack', .7), hacked: e => play('hacked', .7, e || null), refill: () => play('hacked', .5, null, 1.25), beep: e => play('beep', .55, e), bag: e => play('bag', .8, e || null), sip: e => play('gulp', .9, e), step:"""),
("  for (const e of G.h) wander(e, 1, dt); }" if False else "for (const e of G.h) wander(e, 1, dt); }","for (const e of G.h) e.roof ? roofHuman(e, dt, G.me) : wander(e, 1, dt); }"),
("camera, LIGHTS,","camera, AMB, sees, loot, robots, dogs, drone, hacked, roofFolk, wild, flat, pickUse, HUM, use: () => use, KINDS, LIGHTS,"),
])
ed('a_core',[("const APP_VERSION = '4'","const APP_VERSION = '5'")])
ed('head',[
("  #stick { position:absolute;","""  #bUse { --q:0%; right:calc(30px + var(--sr)); bottom:calc(140px + var(--sb)); width:80px; height:80px; font-size:.82rem; background:linear-gradient(0deg,rgba(40,220,250,.95) var(--q),rgba(8,92,112,.88) var(--q)); border-color:#7df3ff; box-shadow:0 0 20px rgba(60,220,255,.6); } #bUse svg { width:32px; height:32px; }
  #bUse.blood { background:linear-gradient(0deg,rgba(240,40,66,.95) var(--q),rgba(120,12,30,.88) var(--q)); border-color:#ffc4ca; box-shadow:0 0 20px rgba(255,60,84,.6); }
  #crew { display:flex; align-items:center; gap:9px; margin-top:7px; font-size:.8rem; text-shadow:0 1px 5px #000; } #crew b { display:inline-flex; align-items:center; gap:4px; color:#7df3ff; font-size:.95rem; } #crew svg { width:22px; height:18px; fill:#7df3ff; } #crew i { font-style:normal; font-weight:600; }
  #stick { position:absolute;"""),
('aria-label="Life"><i></i></div></div>','aria-label="Life"><i></i></div><div id="crew"></div></div>'),
('  <button class="act" id="bHit">','  <button class="act hide" id="bUse"><svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linejoin="round"><path id="useIcon" d=""/></svg><span id="useTxt">Hack</span></button>\n  <button class="act" id="bHit">'),
("and land on the roof to be safe.</li>","""and land on the roof to be safe.</li>
    <li><b>Humans on roofs</b> are white rings on the map. Zombies cannot reach them. You can.</li>
    <li><b>Robot dogs</b> (orange squares): go close and press <b>Hack</b>. They run behind you and hold back zombies and stronger vampires. Up to 4.</li>
    <li><b>Drones</b> (orange triangles): go close and press <b>Hack</b>. They fly between the nearest ambulance and you, and bring <b>+20 energy</b> each time. Up to 2.</li>
    <li><b>Ambulances</b> (crosses) hold 10 blood bags and are refilled every minute. Stand next to one to take bags yourself. Other vampires steal them and get stronger.</li>"""),
])
