import re
s=open('g_film.js').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("function stage() {","function stage(noSign) {"); r(": stage(); if (!st)",": stage(f.k === 'walls'); if (!st)")
r("const v = bad * 9 +","if (noSign) for (const g of SIGNS) { const p = W(sd * 8, -1); if (Math.hypot(g[0] - p.x, g[1] - p.z) < 7.5) bad += 9; } const v = bad * 9 +")
r("at3(st, s * (1.7 - t * .3), .75, -2.4 + t * .5)","at3(st, s * (.2 - t * .3), .7, -3.4 + t * .5)")
open('g_film.js','w').write(s)
c=open('ed_church.py').read()
def q(a,b):
    global c; assert c.count(a)==1,(c.count(a),a[:80]); c=c.replace(a,b)
q("+ up*q2*.62; ","+ up*q2*.62; ") if "+ up*q2*.62; " in c else None
q("p.y += up*q2*.62; p.z -= up*t*.34*(1.2 - t*.45);","p.y += up*q2*.42; p.z -= up*t*.24*(1.2 - t*.45);")
c+='''
# the sword cut
s=open('b_city.js').read()
r("else if (R() < .06 && h > 9) { const n = pick(","else if (R() < .06 && h > 9) { { const g = P(.5, 0, 1); SIGNS.push([g.x ?? g[0], g.z ?? g[2]]); } const n = pick(")
s='const SIGNS = [];\\n'+s if False else s
open('b_city.js','w').write(s)
s=open('a_core.js').read(); s+='\\nconst SIGNS = [];\\n'; open('a_core.js','w').write(s)
s=open('d_game.js').read()
i=s.index("const slash = new THREE.Group()"); j=s.index("\\n",s.index("slash.visible = false; scene.add(slash); }"))
s=s[:i]+"""const slashM = new THREE.ShaderMaterial({ uniforms: { h: { value: 0 }, o: { value: 1 } }, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, vertexShader: 'varying vec2 u; void main(){ u = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position, 1.); }',
  fragmentShader: 'varying vec2 u; uniform float h, o; void main(){ float d = h - u.x; if (d < 0.) discard; float tail = exp(-d*3.4), w = sin(clamp(u.x, 0., 1.)*3.1416), e = smoothstep(1. - .85*w - .1, 1., u.y), edge = smoothstep(.8, .97, u.y)*smoothstep(1., .985, u.y), tip = exp(-d*38.)*smoothstep(.1, .5, u.y); vec3 c = vec3(1.,.16,.24)*e*e*.9*tail + vec3(1.,.92,.95)*(edge*1.5*tail + tip*.9)*min(1., w*2.5); gl_FragColor = vec4(c*o, 1.); }' }); let slashT = 0, slashS = 1;
const slash = new THREE.Group(); { const p = [], uv = [], ix = [], N = 48; for (let k = 0; k <= N; k++) { const u = k / N, a = (u - .5) * 2.7; for (const v of [0, 1]) { const R = lerp(.75, 2.15, v); p.push(Math.sin(a) * R, lerp(-.12, .3, v), Math.cos(a) * R); uv.push(u, v); } if (k < N) ix.push(k * 2, k * 2 + 1, k * 2 + 2, k * 2 + 2, k * 2 + 1, k * 2 + 3); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); const m = new THREE.Mesh(g, slashM); m.frustumCulled = false; slash.add(m); slash.visible = false; scene.add(slash); }"""+s[j:]
i=s.index("  if (slash.visible = !!m"); j=s.index("\\n",i)
s=s[:i]+"""  if (slash.visible = !!m && G.mode === 'play' && slashT > 0) { slashT -= dt * 3.1; const q = 1 - Math.max(0, slashT); slash.position.set(m.p.x, m.p.y + 1.2, m.p.z); slash.rotation.set(0, m.yaw, slashS * .3); slash.scale.x = slashS; slashM.uniforms.h.value = 1 - Math.pow(1 - Math.min(1, q * 1.7), 2.2); slashM.uniforms.o.value = clamp((1 - q) * 2.6, 0, 1); }"""+s[j:]
r("slashT = 1; slashS = -slashS;","slashT = 1; slashS = -slashS; { const b = $('bHit'); b.classList.remove('cutL', 'cutR'); void b.offsetWidth; b.classList.add(slashS > 0 ? 'cutL' : 'cutR'); }")
r("'M10 7Q9 20 15 33M20 5Q18 20 22 35M30 7Q27 20 30 32'","'M20 27V6L22.5 3L25 6V27M15 27H30M22.5 27V37'")
open('d_game.js','w').write(s)
s=open('head.html').read()
r("M10 7Q9 20 15 33M20 5Q18 20 22 35M30 7Q27 20 30 32","M20 27V6L22.5 3L25 6V27M15 27H30M22.5 27V37")
r("  #bHit.bite {","  #bHit svg { transform-origin:56% 88%; transform:rotate(24deg); } #bHit.bite svg { transform:none; animation:none !important; } #bHit.cutL svg { animation:cutL .36s cubic-bezier(.2,.7,.3,1); } #bHit.cutR svg { animation:cutR .36s cubic-bezier(.2,.7,.3,1); } @keyframes cutL { 0% { transform:rotate(-75deg); } 60% { transform:rotate(75deg); } 100% { transform:rotate(24deg); } } @keyframes cutR { 0% { transform:rotate(75deg); } 60% { transform:rotate(-75deg); } 100% { transform:rotate(24deg); } }\\n  #bHit.bite {")
open('head.html','w').write(s)
'''
c=c.replace("s='const SIGNS = [];\\\\n'+s if False else s\n","").replace("s='const SIGNS = [];\\n'+s if False else s\n","")
open('ed_church.py','w').write(c)
