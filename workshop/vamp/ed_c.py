u=open('ed_u.py').read()
a="open('f_story.js','w').write(s)"; assert u.count(a)==1
u=u.replace(a,r'''# --- finding the clues
r("Math.abs(p.y - m.p.y) < 2.2 && dist(p, m.p) < 2.4 && !m.bite","Math.abs(p.y - m.p.y) < (m.bat ? 6 : 2.6) && dist(p, m.p) < (m.bat ? 4.5 : 3.4) && !m.bite")
r("  if ((saveT -= dt) <= 0 && ch)","  clueGuide(dt); if ((saveT -= dt) <= 0 && ch)")
r("function taskDone(k) {","""let nearC = -1, pingT = 0, guideK = ''; function clueGuide(dt) { // the nearest clue: how far, which way, street or roof
  const m = G.me, l = clueSpots(), open = i => i >= 0 && l[i] && !ST.t.c.includes(i); let b = -1, bd = 1e9; l.forEach((p, i) => { if (open(i) && dist(p, m.p) < bd) { bd = dist(p, m.p); b = i; } }); if (!open(nearC) || b >= 0 && bd < dist(l[nearC], m.p) - 20) nearC = b; const e = $('clueG'); e.classList.toggle('hide', nearC < 0); if (nearC < 0) return;
  const p = l[nearC], d = dist(p, m.p), roof = p.y > 4; $('clueA').style.transform = `rotate(${(-wrapA(Math.atan2(p.x - m.p.x, p.z - m.p.z) - G.cam.yaw)).toFixed(2)}rad)`; const k = Math.round(d) + ' m' + (roof ? m.p.y > p.y - 3 ? ', on this height' : ', on a roof: fly' : m.p.y > 4 ? ', down in the street' : ', in the street'); if (k !== guideK) { guideK = k; $('clueT').textContent = 'Clue ' + k; }
  if (d < 30 && (pingT -= dt) <= 0) { pingT = clamp(d / 14, .45, 2); tone(1320, 1320, .07, 'sine', .07, 0, 4000); tone(1760, 1760, .09, 'sine', .05, .07, 4000); }
}
function taskDone(k) {""")
r("pillar(.32, .32, 15, '#ffc040')","pillar(.5, .5, 75, '#ffc040')")
r("if (d > 150) return; if (d < 90)","if (d > 420) return; if (d < 90)")
r("b.material.uniforms.a.value = .75 * clamp((d - 3) / 9, .1, 1);","const w = clamp(d / 70, 1, 3.4) * (i === nearC ? 1.25 : .8); b.scale.x = b.scale.z = w; b.material.uniforms.a.value = (i === nearC ? 1.15 + .25 * Math.sin(U.t.value * 4) : .6) * clamp((d - 3) / 9, .1, 1);")
r("g.fillStyle = '#ffd040'; g.beginPath(); g.arc(0, 0, 4.1, 0, TAU); g.fill();","if (i === nearC) { const q = 1.35 + .15 * Math.sin(U.t.value * 5); g.scale(q, q); } g.fillStyle = '#ffd040'; g.beginPath(); g.arc(0, 0, 4.1, 0, TAU); g.fill(); if (p.y > 4) { g.beginPath(); g.moveTo(-3.4, -3.6); g.lineTo(0, -8); g.lineTo(3.4, -3.6); g.fill(); }")
r("'None yet. Look for the yellow marks on the map.'","'None yet. Follow the yellow arrow at the top left.'")
r("Open your task list. The yellow marks on the map are things that people left behind.","Open your task list. The yellow arrow shows the way to things that people left behind.")
r("'Yellow marks on the map show where they are.'","'The yellow arrow shows the way to the next one.'")
'''+a)
u=u.replace("open('edit6.py','w').write(e)",r'''q('<div id="goal" aria-live="polite"></div>','<div id="goal" aria-live="polite"></div><div id="clueG" class="hide"><svg id="clueA" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2L20 20L12 15.5L4 20Z"/></svg><b id="clueT"></b></div>')
q("  .cine > *","  #clueG { display:flex; align-items:center; gap:7px; margin-top:7px; font-size:.84rem; color:#ffd040; text-shadow:0 1px 5px #000,0 0 3px #000; max-width:min(230px,52vw); } #clueG.hide,.hud:not(.story) #clueG { display:none; } #clueA { width:24px; height:24px; flex:none; fill:#ffd040; filter:drop-shadow(0 1px 3px #000); }\\n  .cine > *")
e=e.replace("const APP_VERSION = '8'","const APP_VERSION = '9'")
open('edit6.py','w').write(e)''')
open('ed_u.py','w').write(u)
