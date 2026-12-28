# camera low / high, a setting for all worlds
SEG='<div class="row"><span class="small">Camera</span>\n      <div class="seg camSeg"><button data-c="low">Low</button><button data-c="high">High</button></div>\n    </div>\n    '
rep('    <div class="row"><span class="small">Sound</span>\n','    '+SEG+'<div class="row"><span class="small">Sound</span>\n')
rep('    <button class="go" id="bResume">Continue</button>\n    <div class="row">','    <button class="go" id="bResume">Continue</button>\n    '+SEG+'<div class="row">')
rep("Press Esc to pause.</li>","Press Esc to pause and C to change the camera.</li>")
rep("function camTarget(out, look) {\n","""let camHigh = store.get('cam', CTF ? 'high' : 'low') === 'high'; // until somebody chooses: high in the forest, low elsewhere
function setCam(high, save = true) { camHigh = high; if (save) store.set('cam', high ? 'high' : 'low'); for (const b of document.querySelectorAll('.camSeg button')) b.classList.toggle('on', (b.dataset.c === 'high') === high); }
for (const s of document.querySelectorAll('.camSeg')) s.addEventListener('click', e => { const c = e.target.dataset && e.target.dataset.c; if (c) setCam(c === 'high'); });
addEventListener('keydown', e => { if (e.key.toLowerCase() === 'c' && !e.repeat && !e.ctrlKey && !e.metaKey && !(e.target && /INPUT|TEXTAREA/.test(e.target.tagName))) setCam(!camHigh); });
setCam(camHigh, false);
function camTarget(out, look) {
""")
rep("far = CTF ? smooth(clamp((logDist(S.x, S.z, 16) - 5) / 9, 0, 1)) : 0; // in the forest far behind","far = !camHigh ? 0 : CTF ? smooth(clamp((logDist(S.x, S.z, 16) - 5) / 9, 0, 1)) : .85; // high: far behind")
rep("so the trees look as big as they are; low inside a hollow trunk","so everything looks as big as it is; always low inside a hollow trunk")
rep("camera.position.copy(camPos); if (CTF) camClear(dt);","camera.position.copy(camPos); if (CTF || camHigh || camK < .995) camClear(dt);")
rep("camLook.y - (CTF ? (1 - camK) * 9 : 0)","camLook.y - (1 - camK) * 9")
rep("let k = 1; for (let i = 1; i <= 12; i++) {","let k = 1; for (let i = 1; i <= 12 && (CTF || camHigh); i++) {")
rep("    if (solid(x, z, .5) < 0 ||","    if (!CTF) { if (tallAt(x, y, z)) { k = Math.max(.3, t - .1); break; } continue; }\n    if (solid(x, z, .5) < 0 ||")
rep("function camClear(dt) {","const tallAt = (x, y, z) => (COLL.get(Math.floor(x / 8) + ',' + Math.floor(z / 8)) || []).some(([a, b, r, h]) => h && Math.hypot(a - x, b - z) < r + .4 && y < groundH(a, b) + h); // a stone or a stem\nfunction camClear(dt) {")
rep("function collAdd(x, z, r) {","function collAdd(x, z, r, h = 0) { // h: how tall, for the camera\n ")
assert s.count("L.push([x, z, r]);")==1 and s.count("a.push([x, z, r]);")==1
s=s.replace("L.push([x, z, r]);","L.push([x, z, r, h]);").replace("a.push([x, z, r]);","a.push([x, z, r, h]);")
rep("collAdd(x, z, T.rad * h * w + .15);","collAdd(x, z, T.rad * h * w + .15, h * .8);")
rep("collAdd(x, z, .17 * h * w * .9 + 0.1);","collAdd(x, z, .17 * h * w * .9 + 0.1, h * .9);")
rep("collAdd(g.x, g.z, H * looks[k].stem * 1.55);","collAdd(g.x, g.z, H * looks[k].stem * 1.55, H);")
rep("collAdd(x, z, w * 1.15);","collAdd(x, z, w * 1.15, h);")
rep("const APP_VERSION = '24'","const APP_VERSION = '25'")
rep("function makeGate(i, finish) {","const GATE_TOPS = []; // the upper part of each gate: out of sight while the high camera flies past it\nfunction makeGate(i, finish) {")
rep("  g.add(arch);\n","  g.add(arch); GATE_TOPS.push([arch, x, z, tx, tz]);\n")
rep("  aimCam(); scatterUpdate();","  for (const [a, x, z, tx, tz] of GATE_TOPS) { const dx = camera.position.x - x, dz = camera.position.z - z, d = dx * tx + dz * tz; a.visible = !(camHigh && d > -11 && d < 2 && Math.abs(dx * tz - dz * tx) < 14); }\n  aimCam(); scatterUpdate();")
rep("lerp(camK, k, 1 - Math.exp(-dt * 25))","lerp(camK, k, 1 - Math.exp(-dt * (CTF ? 25 : 11)))")
