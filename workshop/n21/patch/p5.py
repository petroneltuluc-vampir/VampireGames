# no texts during a race; in capture the flag one small line with notices about the flag
import sys,re
F='/home/user/vampiregames/flight.html'; s=open(F,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    if s.count(a)!=n: print('NOT',s.count(a),'times:',a[:150]); sys.exit(1)
    s=s.replace(a,b)
# ---- looks
rep("""  #msg { position:absolute; left:0; right:0; top:28%; text-align:center; font-size:2.4rem; font-weight:800;
    text-shadow:0 2px 12px rgba(0,0,0,.7); transition:opacity .25s; opacity:0; }
  #msg.on { opacity:1; }
  #msg .s { display:block; font-size:1rem; font-weight:600; margin-top:4px; }
""","""  /* signs without words: the start lamps; the clock turns red when seconds are added; the arrow turns red in the wrong direction */
  #lamps { position:absolute; left:50%; top:calc(max(14px,env(safe-area-inset-top)) + 54px); transform:translateX(-50%); display:flex; gap:9px; padding:7px 10px; border-radius:99px; background:rgba(8,14,10,.55); opacity:0; transition:opacity .3s; }
  #lamps.on { opacity:1; } #lamps i { width:20px; height:20px; border-radius:50%; background:#4a201c; } #lamps i.r { background:#ff3a2c; box-shadow:0 0 12px #ff3a2c; } #lamps.go i { background:#37e07c; box-shadow:0 0 14px #37e07c; } .hud.open #lamps { top:calc(max(6px,env(safe-area-inset-top)) + 104px); }
  .hud .tl.pen { animation:pen 1.2s; } @keyframes pen { 0%,65% { background:#cf2417; } } #tLap.new { animation:lap 1.8s; } @keyframes lap { 0%,75% { color:var(--gold); } }
  #arrow.bad { scale:1.6; animation:blink .3s infinite alternate; } #arrow.bad path { fill:#ff2f22; } @keyframes blink { to { opacity:.35; } }
  #steer { position:absolute; left:0; right:0; top:22%; display:flex; justify-content:space-between; padding:0 24vw; } #steer svg { width:52px; height:52px; fill:none; stroke:#fff; stroke-width:3.4; stroke-linecap:round; stroke-linejoin:round; filter:drop-shadow(0 1px 5px #000); animation:blink .55s infinite alternate; }
""")
rep("text-align:center; font-weight:800; font-size:.95rem; line-height:1.15;","text-align:center; font-weight:700; font-size:.8rem; line-height:1.15;")
rep('  <div id="msg"></div>\n','  <div id="lamps"><i></i><i></i><i></i></div>\n  <div id="steer" class="hide"><svg viewBox="0 0 24 24"><path d="M15 4 7 12l8 8"/></svg><svg viewBox="0 0 24 24"><path d="M9 4l8 8-8 8"/></svg></div>\n')
# ---- functions
rep("""function showMsg(text, sub = '', dur = 1.6) {
  const m = $('msg'); m.innerHTML = ''; m.append(text); if (sub) { const s = document.createElement('span'); s.className = 's'; s.textContent = sub; m.append(s); }
  m.classList.add('on'); S.msgT = dur;
}
""","""// During a race no text comes up. In capture the flag there is one small line at the top: where to go, and for a moment what happened to a flag.
function flagNote(text) { S.note = text; S.noteT = performance.now() + 2400; }
const blip = (e, c) => { e.classList.remove(c); void e.offsetWidth; e.classList.add(c); };
function penalty(seconds) { S.penalty += seconds; blip($('tTime').parentElement, 'pen'); }
function lamps(n) { const l = $('lamps'); l.className = n > 3 ? 'on go' : 'on'; [...l.children].forEach((e, k) => { e.className = k < n && n < 4 ? 'r' : ''; }); if (n > 3) setTimeout(() => { if (l.className === 'on go') l.className = ''; }, 900); }
function steerSign() { $('steer').classList.remove('hide'); clearTimeout(steerSign.t); steerSign.t = setTimeout(() => $('steer').classList.add('hide'), 4500); } // hold the left or the right side of the screen
const wrongWay = on => { if (S.bad !== on) { S.bad = on; $('arrow').classList.toggle('bad', on); } };
""")
rep("lastNear: 0, msgT: 0, best","lastNear: 0, best")
rep("  S.state = 'count'; S.count = 3.6; S.lastBeep = 4;","  S.state = 'count'; S.count = 3.6; S.lastBeep = 4; lamps(0); wrongWay(false); S.noteT = 0; $('tTime').parentElement.classList.remove('pen');")
rep("function openStep(dt) { if (edgeStep(S, dt) && S.msgT <= 0) showMsg('The edge of the ' + PLACE, 'You are turned around', .6); }\n","")
rep("  if (CTF) { openStep(dt); if (S.state","  if (CTF) { edgeStep(S, dt); if (S.state")
rep("const PLACE = CANYON ? 'canyon' : FOREST ? 'forest' : SHROOM ? 'valley' : DARKW ? 'black sand' : MEGA ? 'meadows' : 'desert', THING","const THING")
# ---- the flag
i=s.index("  if (type === 'take') { if (mine) { sfx.miss();"); j=s.index("}\nfunction ctfDraw(now)",i)
s=s[:i]+"""  if (type === 'take') { if (mine) { sfx.miss(); navigator.vibrate?.(120); } else sfx.gate(); flagNote(mine ? who + ' took your flag' : (me ? 'You have' : who + ' has') + ' the ' + c + ' flag'); }
  else if (type === 'cap') { if (mine) sfx.miss(); else sfx.lap(); flagNote(who + ' captured ' + (mine ? 'your' : 'the ' + c) + ' flag · ' + score); }
  else if (type === 'drop') { if (mine) sfx.pick(1); else sfx.thud(); flagNote(who + ' lost ' + (mine ? 'your' : 'the ' + c) + ' flag'); }
  else if (type === 'tag' || type === 'ret') { if (mine) sfx.gate(); else sfx.miss(); flagNote(mine ? who + ' saved your flag' : 'The ' + c + ' flag is back at its base'); }
  else if (type === 'back') flagNote(mine ? 'Your flag is back at your base' : 'The ' + c + ' flag is back at its base');
"""+s[j:]
rep("if (PUT.col !== c) { PUT.col = c; $('arrow').firstElementChild.setAttribute('fill', c); $('aim').style.color = c; }\n  put('aim', s);","const note = now < S.noteT && now > S.noteT - 9999, k = note ? '#fff' : c; if (PUT.col !== c) { PUT.col = c; $('arrow').firstElementChild.setAttribute('fill', c); } if (PUT.aimC !== k) $('aim').style.color = PUT.aimC = k;\n  put('aim', note ? S.note : s);")
# ---- the race
rep("  if (S.msgT > 0) { S.msgT -= dt; if (S.msgT <= 0) $('msg').classList.remove('on'); }\n","")
rep("sfx.beep(false); showMsg(String(n), '', .8); } }","sfx.beep(false); lamps(4 - n); } }"); rep("sfx.beep(true); showMsg('Go!', '', .8); }","sfx.beep(true); lamps(4); }")
rep("G.missed = true; S.misses++; S.penalty += 5; sfx.miss(); showMsg('Missed a gate', '+5 seconds', 1.4); }","G.missed = true; S.misses++; penalty(5); sfx.miss(); }")
rep("G.missed = true; S.misses++; S.penalty += 5; S.gate++; updateGateLooks(); sfx.miss(); showMsg('Missed a gate', '+5 seconds', 1.4);","G.missed = true; S.misses++; penalty(5); S.gate++; updateGateLooks(); sfx.miss();")
rep("sfx.lap(); showMsg(S.lap === LAPS - 1 ? 'Last lap!' : 'Lap ' + (S.lap + 1), 'Lap time ' + fmt(lt), 1.8);","sfx.lap(); blip($('tLap'), 'new');")
rep("""  if (off > 75) { S.penalty += 3; placeAt(Math.max(0, S.idx - 5), 18); S.invuln = 2; snapCamera(); showMsg('Back on the trail', '+3 seconds', 1.5); }
  else if (off > 40) { if (S.msgT <= 0) showMsg('Too far from the trail', 'Follow the arrow', .5); }
  else if (dirDot < -0.4 && S.msgT <= 0) showMsg('Wrong way!', 'Turn around', .5);
""","""  if (off > 75) { penalty(3); placeAt(Math.max(0, S.idx - 5), 18); S.invuln = 2; snapCamera(); }
  wrongWay(off > 40 && off <= 75 || dirDot < -.4);
""")
rep("S.crashes++; if (!CTF) S.penalty += 2; sfx.crash(); S.shake = 1;\n      showMsg('Crash!', CTF ? '' : '+2 seconds', 1.3); navigator.vibrate?.(250);","S.crashes++; if (!CTF) penalty(2); sfx.crash(); S.shake = 1; navigator.vibrate?.(250);")
rep("if (e === 'land') { const d = Math.hypot(S.x - S.jx, S.z - S.jz); sfx.thud(); S.shake = Math.max(S.shake || 0, .25); if (d > 40 && d < 260 && S.msgT <= 0) showMsg(d > 95 ? 'Huge jump!' : d > 65 ? 'Big jump!' : 'Jump!', Math.round(d) + ' m through the air', 1.1); }","if (e === 'land') { sfx.thud(); S.shake = Math.max(S.shake || 0, .25); }")
rep("  showMsg('Get ready', IN.mode === 'tilt' ? 'Hold the phone the way you want to fly' : IN.mode === 'touch' ? 'No tilt sensor: hold the left or right side of the screen to steer' : 'Move the mouse to steer', 1.4);\n","  $('steer').classList.add('hide'); if (IN.mode === 'touch') steerSign();\n")
rep("$('tiltDot').classList.add('hide'); showMsg('No tilt sensor found', 'Hold the left or right side of the screen to steer', 3); } }, 1500);","$('tiltDot').classList.add('hide'); steerSign(); } }, 1500);")
rep("$('bCenter').onclick = () => { recenter(); showMsg('Centered', '', .6); };","$('bCenter').onclick = () => { recenter(); blip($('tiltDot'), 'ok'); };")
rep("  #tiltDot i { position:absolute;","  #tiltDot.ok { animation:ok .6s; } @keyframes ok { 0%,60% { background:#fff; } }\n  #tiltDot i { position:absolute;")
rep("sfx.shield(true); showMsg('+' + ITEM_SHIELD[it.kind] + '% shield', '', .9); }","sfx.shield(true); }")
rep("snapCamera(); showMsg(CTF ? 'Back at your base' : S.gate ? 'Back at the last gate' : 'Back at the start', 'Full energy', 1.5); }","snapCamera(); }")
rep("S.shake = 1.2; showMsg(h ? h.name + ' shot you down' : 'Shot down', CTF ? 'You start again at your base' : S.gate ? 'You start again at the last gate' : 'You start again at the start', 2.2); navigator","S.shake = 1.2; navigator")
rep("r.crashT = 2.4; if (h?.me) showMsg('You shot down ' + r.name + '!', '', 1.6); }","r.crashT = 2.4; }")
# ---- how to play
rep("""      <li class="rule">Missing a gate costs 5 seconds. A crash costs time too.</li>
    </ul>
    <ul class="how hide" id="howKeys">""","""      <li>No tilt sensor? Then hold the left or the right side of the screen to steer.</li>
      <li class="rule">Missing a gate costs 5 seconds, a crash 2 seconds. Then the clock turns red for a moment.</li>
      <li class="lane">The arrow at the top shows the way to the next gate. It turns red when you fly in the wrong direction.</li>
    </ul>
    <ul class="how hide" id="howKeys">""")
rep("""      <li class="rule">Missing a gate costs 5 seconds. A crash costs time too.</li>
""","""      <li class="rule">Missing a gate costs 5 seconds, a crash 2 seconds. Then the clock turns red for a moment.</li>
      <li class="lane">The arrow at the top shows the way to the next gate. It turns red when you fly in the wrong direction.</li>
""")
rep("  for (const e of document.querySelectorAll('.rule')) e.innerHTML =","  for (const e of document.querySelectorAll('.lane')) e.remove();\n  for (const e of document.querySelectorAll('.rule')) e.innerHTML =")
left=[m.start() for m in re.finditer(r"showMsg|msgT|\$\('msg'\)|PLACE\b",s)]
print('left over:',[s[a-60:a+60] for a in left])
open(F,'w',encoding='utf-8').write(s); print('ok')
