import re
F='/home/user/vampiregames/flight.html'; H=open(F,encoding='utf-8').read()
i=H.index("  let felt = null; const motion = "); j=H.index("  function full(again) {")
H=H[:i]+"""  let felt = null; const motion = () => felt ||= (async () => { let a = 'granted'; try { if (typeof DeviceOrientationEvent !== 'undefined' && DeviceOrientationEvent.requestPermission) a = await DeviceOrientationEvent.requestPermission(); } catch (e) { a = 'prompt'; } if (a !== 'granted') felt = null; return a; })();
  if (want === 'bStart' && isTouch) motion().then(a => { if (a === 'prompt' && want === 'bStart' && !felt) { want = null; view(); } }); // Fly was tapped on the page before. If steering by tilting still has to be allowed (iPhone), only a new tap can ask for it
"""+H[j:]
a="const ok = await MENU.motion(); sense(true);"; assert H.count(a)==1
H=H.replace(a,"const ok = await MENU.motion() === 'granted'; sense(true);")
open(F,'w',encoding='utf-8').write(H)
F=('/tmp/claude-0/s/419743353919/scratchpad/n29/t/menutest.js'); H=open(F).read()
def sub(a,b):
    global H
    assert H.count(a)==1,(H.count(a),a[:80]); H=H.replace(a,b)
sub("serviceWorkers: 'block', ...ctx })","serviceWorkers: 'block', permissions: ['accelerometer', 'gyroscope'], ...ctx })")
sub("C.fly = async () => { const p = await open('?track=forest-race', { wait: false });","C.fly = async () => { const p = await open('?track=forest-race', { wait: false, slow: 5 });")
sub("C.flychange = async () => { const p = await open('?track=forest-race', { wait: false });","C.flychange = async () => { const p = await open('?track=forest-race', { wait: false, slow: 5 });")
sub("""'pages ' + p.navs + ' ' + p.errs.join()); await p.c.close(); };
  C.flychange""","""'pages ' + p.navs + ' ' + p.errs.join()); await p.c.close(); };
  C.flyask = async () => { for (const [name, permissions, starts] of [['refused', [], true], ['not asked yet', undefined, false]]) { const p = await open('?track=forest-race', { ctx: { permissions } }); const a = await p.evaluate(() => DeviceOrientationEvent.requestPermission().catch(e => e.name)); await tap(p, '#trk [data-t=canyon]'); await p.waitForTimeout(300); await tap(p, '#bStart'); await done(p); await p.waitForTimeout(2500); let s = await st(p); ok('tilting ' + name + ' (' + a + '): ' + (starts ? 'the race begins by itself' : 'Fly has to be tapped again'), (s.state !== 'menu') === starts && s.world === 'canyon-race', s.state + ' ' + s.fly); if (!starts) { await tap(p, '#bStart'); await p.waitForFunction(() => __FLIGHT.S.state !== 'menu', null, { timeout: 8000 }); ok('   and then it begins', true, p.errs.join()); } await p.c.close(); } };
  C.flychange""")
sub("[data-c=eyes]').catch(() => {});","[data-c=helmet]');"); sub("cam === '\"eyes\"'","cam === '\"helmet\"'"); sub("'#qual [data-q=fast]').catch(async () => { const q = await p.evaluate(() => [...document.querySelectorAll('#qual button')].map(b => b.dataset.q).join()); console.log('  qual buttons', q); });","'#qual [data-q=low]');")
sub(", gates: __FLIGHT.LAP_GATES }","}")
open(F,'w').write(H)
