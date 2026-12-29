# the program: what the menu script owns now goes, both are connected, and the world is built in small pieces
F = '/home/user/vampiregames/flight.html'; H = open(F, encoding='utf-8').read(); S0 = len(H); M = H.index('<script type="module">')
def sub(a, b, n=1):
    global H
    k = H.count(a, M); assert k == n, (k, a[:140]); H = H[:M] + H[M:].replace(a, b)
def cut(a, b, new=''):
    global H
    assert H.count(a, M) == 1, a[:80]; i = H.index(a, M); j = H.index(b, i); H = H[:i] + new + H[j:]
sub("""const COOL = (() => { try { return (localStorage.getItem('flight-cool') ?? localStorage.getItem('vg-cool')) === '1'; } catch { return false; } })(), setCool = on => { try { localStorage.setItem('flight-cool', on ? '1' : '0'); } catch {} location.reload(); };
""", """const COOL = MENU.cool();
""")
sub('// "Cool phone": 30 pictures a second and a simpler picture. (vg-cool: from the time when two games shared the switch.)\n', '// "Cool phone": 30 pictures a second and a simpler picture.\n')
cut("async function askMotion() {", "addEventListener('keydown', e => { if (e.target && e.target.tagName === 'INPUT') return;")
sub("let TKEY = KEY; // best times are kept per track and number of laps\n", "let TKEY = ''; // where the best times of this world and this number of laps are\n")
sub("TKEY = KEY + (LAPS > 1 ? '-' + LAPS + 'laps' : '');", "TKEY = MENU.timesKey(WORLD, LAPS);")
sub("function fmt(t) { if (t == null) return '–'; const m = Math.floor(t / 60), s = t - m * 60; return m + ':' + (s < 10 ? '0' : '') + s.toFixed(2); }\n", "")
# the menu
cut("const LAPKEY = CTF ? 'flags' : 'laps';\n", "if (CTF) {\n  for (const b of document.querySelectorAll('[data-l=\"99\"]'))", "const LAPKEY = CTF ? 'flags' : 'laps', BOTKEY = CTF ? 'bots-flag' : 'bots', myBots = () => MENU.bots(MODE), myLaps = () => MENU.laps(MODE);\n")
cut("if (CTF) {\n  for (const b of document.querySelectorAll('[data-l=\"99\"]'))", "// Things that need a tap on the screen (motion sensors on iPhone, full screen, sound).", """if (CTF) {
  $('radar').classList.remove('hide'); $('prog').classList.add('hide'); $('hud').classList.add('open');
  $('lLaps').lastElementChild.classList.remove('hide'); $('lLaps').previousElementSibling.textContent = 'Flags to win'; $('roomEntry').querySelector('h1').textContent = 'Play with others'; $('lStart').textContent = 'Start the game';
}
function refreshMenu() { setLaps(myLaps()); MENU.view(); }
refreshMenu();
MENU.sound = on => { AU.on = on; if (AU.ctx) AU.master.gain.value = on ? .8 : 0; hush(); };
""")
cut("    const ok = await askMotion();", "  }\n  audioInit(); hush(true);", """    const ok = await MENU.motion(); sense(true); setTimeout(() => sense(playing()), 6000);
    IN.mode = ok || IN.tiltOK ? 'tilt' : 'touch'; MENU.full();
""")
# the choice of the character and the vehicle
cut("    for (const s of document.querySelectorAll('.stage')) { const set = (q, src, alt)", "    const line = (p, b, t) =>", """    const look = { who: c.id, car: k.id, name: c.name, kind: c.kind.toLowerCase(), vehicle: k.name, long: !!k.cam }; store.set('look', look); for (const s of document.querySelectorAll('.stage')) MENU.dress(s, look);
""")
sub("const open = (from, next = null) => { back = from; then = next; build(); show();", "const open = (from, next = null) => { back = from; then = next; build(); show(); $('garage').querySelector('.bg').src = MENU.pic(TRACK);")
sub("const st = $('stage'); st.onclick = () => open('menu'); $('menu').querySelector('.mcol').addEventListener('click', e => { const q = st.getBoundingClientRect(); if (e.target === e.currentTarget && e.clientY < q.bottom && e.clientX < q.right) open('menu'); }); /* on an upright phone the empty top of the column lies over the picture */ st.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open('menu'); } }; ", "$('stage').onclick = () => open('menu'); ")
# the world is there
sub("  drawn++; shown++;\n", "  drawn++; shown++; if (drawn === 3) MENU.ready(); // by now everything has been drawn once: a race can begin without a stop\n")
sub("addEventListener('resize', () => { camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); setResolution(); wake(); });\n", "{ const fit = () => { camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); setResolution(); wake(); }; addEventListener('resize', fit); if (Math.abs(camera.aspect - innerWidth / innerHeight) > .01) fit(); } // or turned while the world was built\n")
sub("\nVGStore.keep('racing');\n", "\nsetTimeout(() => { if (!document.hidden) MENU.ready(); }, 4000); // in case nothing can be drawn\nVGStore.keep('racing');\n")
open(F, 'w', encoding='utf-8').write(H); print(S0, '->', len(H))
