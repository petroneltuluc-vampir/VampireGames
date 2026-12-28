import re
rd=lambda f:open(f).read()
def one(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
s=rd('a_core_v3.js'); s=re.sub(r"APP_VERSION = '3'","APP_VERSION = '4'",s); open('a_core.js','w').write(s)
# ---------- the moon in the sky: a real photo ----------
s=rd('c_people_v3.js')
s=one(s,"M: { value: MOON_DIR }, F: { value: FOG } }","M: { value: MOON_DIR }, F: { value: FOG }, mT: { value: MOON_T } }")
s=one(s,"varying vec3 d; uniform float t; uniform vec3 M, F;","varying vec3 d; uniform float t; uniform vec3 M, F; uniform sampler2D mT;")
a=s.index("float cr = fb(q*2.2 + 5.)"); b=s.index("c = mix(c, mc, disc);"); s=s[:a]+"vec4 mp = texture2D(mT, q*.4883 + .5); vec3 mc = mp.rgb*mp.rgb*1.62 + vec3(.05,.008,.006); "+s[b:]
s=one(s,"{ const m = new THREE.Mesh(new THREE.SphereGeometry(100, 32, 20)","const MOON_T = new THREE.TextureLoader().load('vampire-moon.webp'); MOON_T.anisotropy = 4;\n{ const m = new THREE.Mesh(new THREE.SphereGeometry(100, 32, 20)")
open('c_people.js','w').write(s)
# ---------- game ----------
s=rd('d_game_v3.js')
s=one(s,"const g = floorAt(m.p.x, m.p.z, m.p.y + 1), aim = Math.max(g + 5, 9.5); m.vy += ((aim - m.p.y) * 2.6 - m.vy) * (1 - Math.exp(-4 * dt)); m.p.y += clamp(m.vy, -9, 9) * dt;",
"""const g = floorAt(m.p.x, m.p.z, m.p.y + 1); let aim = Math.max(g + 3.6, 9.5);
    if (mag > .15) { const l2 = Math.hypot(dx, dz) || 1; for (let s = 1.5; s < 26; s += 1.5) { const h = hAt(m.p.x + dx / l2 * s, m.p.z + dz / l2 * s); if (h && h + 2.4 > aim && s < 7 + Math.max(0, h - m.p.y) * .85) aim = h + 2.4; } } // a house ahead: rise over it
    m.vy += ((aim - m.p.y) * 2.8 - m.vy) * (1 - Math.exp(-5 * dt)); m.p.y += clamp(m.vy, -10, 17) * dt; const roof = g > 3 && hAt(m.p.x, m.p.z) > 3; if (roof && !G.told.roof && m.p.y > g) { G.told.roof = 1; say('Over the roofs', 'Press Land to stand on this house. Zombies cannot reach you here.', 3); } G.roof = roof;""")
s=one(s,"' energy every second. Press Land to stop.', 3)","' energy every second. Fly at a house and you rise over it.', 3.4)")
s=one(s,"if (m.vy < -9) { sfx.thud(); G.shake = .12; }","if (m.vy < -9) { sfx.thud(); G.shake = .12; } else if (m.vy < -3.5) sfx.step(0, 1.3);")
s=one(s,"m.stepN = s; sfx.step(); }","m.stepN = s; sfx.step(0, .8); }")
s=one(s,"if (--e.hp <= 0) { die(G.z, e); G.stats.z++; sfx.zdie(); }","if (--e.hp <= 0) { die(G.z, e); G.stats.z++; sfx.zdie(e); } else sfx.zhurt(e);")
s=one(s,"if (any) { G.shake = .16; sfx.thud(); }","if (any) { G.shake = .16; sfx.claw(); }")
s=one(s,"if (q) { m.lunge = { e: q, t: .55 }; m.cd = .5; sfx.swish(); return; }","if (q) { m.lunge = { e: q, t: .55 }; m.cd = .5; sfx.swish(); sfx.mine(); return; }")
s=one(s,"sfx.bite(); if (e.k === 'h') sfx.gasp();","sfx.bite(); if (e.k === 'h') sfx.bitten(e); else sfx.snarl(e);")
s=one(s,"pop('+' + e.e, 'Vampire destroyed');","sfx.vdie(e); pop('+' + e.e, 'Vampire destroyed');")
s=one(s,"sfx.growl(e.d);","sfx.growl(e);"); s=one(s,"if (e.mem <= 0) sfx.gasp(e.d); e.mem = 4;","if (e.mem <= 0) sfx.scream(e); e.mem = 4;")
s=one(s,"if (e.mem <= 0 && !weak) { sfx.hiss();","if (e.mem <= 0) sfx.hiss(e); if (e.mem <= 0 && !weak) {")
s=one(s,"else if (e.cd <= 0) { e.wind = .28; }","else if (e.cd <= 0) { e.wind = .28; sfx.zattack(e); }"); s=one(s,"else if (e.cd <= 0) e.wind = .3; }","else if (e.cd <= 0) { e.wind = .3; sfx.snarl(e); } }")
s=one(s,"if (dist(h.p, e.p) < 1.1) { die(G.h, h);","if (dist(h.p, e.p) < 1.1) { sfx.bitten(h); sfx.zattack(e); die(G.h, h);"); s=one(s,"if (dist(h.p, e.p) < 1.2) { die(G.h, h);","if (dist(h.p, e.p) < 1.2) { sfx.bitten(h); die(G.h, h);")
s=one(s,"  G.hunters = hunters; G.danger = near2;","  voices(dt); G.hunters = hunters; G.danger = near2;")
# sounds
s=one(s,"let AC = null, MG,","""/* recorded sounds: vampire-sounds.bin (see THIRD_PARTY_NOTICES.md) */
const RAW = fetch('vampire-sounds.bin').then(r => { if (!r.ok) throw r.status; return r.arrayBuffer(); }).catch(() => null), SND = {}; let sndN = 0; const lastI = {}, lastT = {};
async function sounds() { const b = await RAW; if (!b || !AC) return; const n = new DataView(b).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, n))); for (const [k, o, l] of H) { try { const q = await new Promise((ok, no) => { const p = AC.decodeAudioData(b.slice(4 + n + o, 4 + n + o + l), ok, no); p?.catch?.(() => {}); }); (SND[k] ||= []).push(q); if (k === 'wind') wind(q); } catch {} } }
function wind(b) { const s = AC.createBufferSource(), g = AC.createGain(); s.buffer = b; s.loop = true; s.loopStart = .06; s.loopEnd = b.duration - .06; g.gain.value = .0001; g.gain.linearRampToValueAtTime(.5, AC.currentTime + 3); s.connect(g); g.connect(MG); s.start(); }
function play(k, v = 1, e = null, r = 1, gap = .08) { // e: who makes the sound; it comes from there
  const L = SND[k]; if (!L?.length || !soundOn || !AC) return false; const t = AC.currentTime; if (t - (lastT[k + !e] ?? -9) < gap || sndN > 18) return true; let pan = 0, lp = 0;
  if (e) { const p = e.p, c = camera.position, dx = p.x - c.x, dz = p.z - c.z, d = Math.hypot(dx, dz, p.y - c.y), yaw = G.cam.yaw; v *= clamp(1.25 / (1 + (d / 9) ** 2) + .04, 0, 1) * clamp((46 - d) / 12, 0, 1); if (v < .012) return true; pan = clamp((dz * Math.sin(yaw) - dx * Math.cos(yaw)) / Math.max(d, 4), -1, 1) * .75; lp = clamp(15000 - d * 330 - (e.see === false ? 5000 : 0), 1500, 15000); }
  lastT[k + !e] = t; let i = Math.floor(Math.random() * L.length); if (i === lastI[k] && L.length > 1) i = (i + 1) % L.length; lastI[k] = i;
  const s = AC.createBufferSource(), g = AC.createGain(); s.buffer = L[i]; s.playbackRate.value = r * rand(.95, 1.06); g.gain.value = v; let n = s; if (lp) { const f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = lp; n.connect(f); n = f; } if (pan && AC.createStereoPanner) { const q = AC.createStereoPanner(); q.pan.value = pan; n.connect(q); n = q; } n.connect(g); g.connect(MG); sndN++; s.onended = () => { sndN--; }; s.start(); return true;
}
const woman = e => Math.floor(e.seed * 3.999) % 2 === 1, own = e => .93 + e.seed * .14;
function voices(dt) { // what the others say while they do what they do, and their steps
  for (const L of [G.z, G.h, G.v]) for (const e of L) { if (e.d > 44 || e.held) continue; const q = Math.floor(e.ph / Math.PI); if (q !== e.stepN) { e.stepN = q; if (e.run > .25 && e.d < 26) sfx.step(e, e.k === 'z' ? .75 : .9); }
    if ((e.say = (e.say ?? rand(.5, 6)) - dt) > 0) continue; const on = e.mem > 0;
    if (e.k === 'z') { e.say = on ? rand(1.6, 4) : rand(5, 13); on ? sfx.growl(e) : sfx.moan(e); }
    else if (e.k === 'h') { const z = !on && nearest(G.z, e.p, 11); if (on || z) { e.say = rand(1.8, 4); const k = Math.random(); if (e.d > 9 && k < .3 || !woman(e) && k < .45) sfx.whimper(e); else if (woman(e) && k < .72) sfx.help(e); else sfx.scream(e); } else { e.say = rand(6, 14); if (e.d < 16) sfx.whimper(e); } }
    else { e.say = on ? rand(2, 4.5) : rand(8, 16); if (on || e.d < 20) sfx.hiss(e, on ? 1 : .6); } }
}
let AC = null, MG,""")
s=one(s,"w.connect(f); f.connect(g); g.connect(MG); w.start(); l.start(); }","sounds(); }")
s=re.sub(r"\n  const w = AC\.createBufferSource\(\), f = AC\.createBiquadFilter\(\), g = AC\.createGain\(\), l = .*?sounds\(\); }","\n  sounds(); }",s,flags=re.S)
def sf(name,new):
    global s
    m=re.search(r"(?<=[ {])"+name+r": (?:d|\(\)) => ",s[s.index("const sfx = {"):]); a=s.index("const sfx = {")+m.start(); i=s.index("=> ",a)+3; d=0; j=i; q=None
    while True:
        c=s[j]
        if q: q=None if c==q else q
        elif c in "'`": q=c
        elif c in "({[": d+=1
        elif c in ")}]":
            if d==0: break
            d-=1
        elif c==',' and d==0: break
        j+=1
    old=s[i:j]; s=s[:a]+name+": "+new.replace("OLD",old)+s[j:]; return old
sf('step',"(e, v = .8) => { play('step', v * (e ? .8 : .62), e || null, e ? own(e) : 1, .05) || !e && (OLD); }")
sf('swish',"() => { for (let i = 0; i < 3; i++) noise(.13, 1500 + i * 500, 4200 + i * 700, .2, 1.6, i * .035); }")
sf('bite',"() => { play('bite', .9) || (() => OLD)(); }")
sf('gulp',"() => { play('gulp', .8); (() => OLD)(); }")
sf('zdie',"e => { play('zdie', 1, e, own(e)) || (OLD); }")
sf('growl',"e => { const d = e.d; play('zgrowl', 1, e, own(e), .22) || (() => OLD)(); }")
sf('hiss',"(e, v = 1) => { play('hiss', .95 * v, e, own(e) * (e.type ? 1.1 : 1), .4) || (() => OLD)(); }")
sf('flap',"() => { play('flap', .55, null, 1.1) || (OLD); }")
sf('gasp',"e => { const d = e.d; (OLD); }, scream: e => { play(woman(e) ? 'screamF' : 'screamM', .8, e, own(e), .7) || sfx.gasp(e); }, help: e => { play('help', .8, e, own(e), 1.6); }, whimper: e => { play('whimper', .75, e, woman(e) ? own(e) : .78, .9); }, bitten: e => { play(woman(e) ? 'biteF' : 'biteM', .95, e, own(e)) || sfx.gasp(e); }, moan: e => { play('zmoan', .8, e, own(e), .6); }, zattack: e => { play('zattack', 1, e, own(e), .15); }, zhurt: e => { play('zhurt', 1, e, own(e)); }, snarl: e => { play('snarl', 1, e, own(e), .25); }, vdie: e => { play('vdie', 1, e, own(e)); }, claw: () => { play('claw', .95) ; sfx.thud(); }, mine: () => { play('hiss', .5, null, .9, 1.2); }")
sf('fly',"() => { for (let i = 0; i < 4; i++) tone(rand(5200, 6600), rand(3600, 4400), .05, 'sine', .07, .08 + i * .085); play('flap', .8); (() => OLD)(); }")
s=one(s,"const l2 = Math.hypot","const l2 = Math.hypot")
s=s.replace("$('bFly').classList.toggle('on', !!m.bat);","$('bFly').classList.toggle('on', !!m.bat);",1)
open('d_game.js','w').write(s)
s=rd('d_game.js')
s=one(s,"if (window.__VAMP?.hold) return; const n","if (window.__VAMP?.hold || G.mode === 'menu' && fN > 4) return; const n")
s=one(s,"  lastT[k + !e] = t;","  window.__VAMP?.log?.push([k, +v.toFixed(3), +pan.toFixed(2)]); lastT[k + !e] = t;")
s=one(s,"window.__VAMP = { G,","window.__VAMP = { G, SND, snd: () => ({ AC, MG }), audioInit,")
open('d_game.js','w').write(s)
s=rd('c_people.js'); a=s.index("c += vec3(.75,.24,.16)"); b=s.index("gl_FragColor",a); s=s[:b]+"c = mix(c, F, smoothstep(.012, -.05, v.y)); "+s[b:]; open('c_people.js','w').write(s)
s=rd('c_people.js')
s=one(s,"vec3 mc = mp.rgb*mp.rgb*1.62 + vec3(.05,.008,.006);","vec3 mc = mp.rgb*mp.rgb*vec3(1.45,.95,.85) + vec3(.04,.004,.004);")
s=one(s,"c += vec3(.75,.24,.16)*(pow(max(m, 0.), 60.)*.45 + pow(max(m, 0.), 9.)*.16);","c += vec3(.75,.16,.12)*(pow(max(m, 0.), 60.)*.45 + pow(max(m, 0.), 9.)*.16)*(1. - disc*.86);")
s=one(s,"pow(max(m, 0.), 14.)), k*.8);","pow(max(m, 0.), 14.)), k*.8*(1. - disc*.62));")
s=one(s,"c = mix(c, F, smoothstep(.012, -.05, v.y));","c = mix(c, F*1.45, smoothstep(.012, -.05, v.y));")
open('c_people.js','w').write(s)
