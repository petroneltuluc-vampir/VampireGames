import re,json
def rd(f): return open(f).read()
def wr(f,s): open(f,'w').write(s)
def must(s,a,b,n=1):
    assert a in s,a[:90]; return s.replace(a,b,n)
# ---------------- fleet
s=rd('fleet.js'); m=re.search(r"  capra: \{.*",s)[0]; print(m)
s=s.replace(m,re.sub(r"skin: '#\w+'","skin: '#7a4078'",re.sub(r"suit: '#\w+'","suit: '#5e1222'",m)))
s=must(s,"shoots: 'laser rays', text: 'For everyone who likes to stand.'","shoots: 'one long laser beam', text: 'For everyone who likes to stand. Hold the button and keep the beam on the target.'"); wr('fleet.js',s)
# ---------------- the beam
s=rd('flight.html')
s=must(s,"function shoot(r, spread = .008) {","""// The surfboard has no single shots but one long beam. It burns as long as the button is held, grows from the board, and ends at the first thing it meets.
// What it touches loses as much energy per second as from any other gun. The shooter's device decides, the others only see it.
const BEAM = { on: .34, speed: 360 };
function beamOn(r, target, err = 0) { const b = r.beam ||= { t: 0, len: 0, off: 0, wait: 0, x: 0, y: 0, z: 0, hit: null, spark: 0 }; if (b.t <= 0) { b.len = b.wait = 0; b.off = clamp(err, -.2, .2); } b.t = BEAM.on; b.err = err; b.target = target; }
const beamGun = p => [p.x + Math.sin(p.yaw) * 2, p.y + .1, p.z + Math.cos(p.yaw) * 2];
function beamStep(r, dt) {
  const b = r.beam; if (!b || b.t <= 0) return; b.t -= dt; b.wait -= dt; const o = r.me ? S : r;
  if (b.t <= 0 || r.gone || o.dead || (r.me ? S.state !== 'fly' : r.crash)) { b.t = 0; return; }
  const p = posOf(r), [x, y, z] = beamGun(p), own = ownBike(r), t = own ? laserTarget(r) : b.target != null ? racerById(b.target) : null, q = t && !t.gone && posOf(t);
  let want = b.err, dy = 0; if (q) { const d = Math.hypot(q.x - x, q.z - z); want += clamp(wrapA(Math.atan2(q.x - x, q.z - z) - p.yaw), -.42, .42); dy = clamp((q.y + .3 - y) / Math.max(4, d), -.5, .5); }
  const k = 1 - Math.exp(-dt * 16); b.off += (want - b.off) * k; b.dy = (b.dy || 0) + (dy - (b.dy || 0)) * k;
  const fx = Math.sin(p.yaw + b.off), fz = Math.cos(p.yaw + b.off), max = Math.min(LASER.range, b.len + BEAM.speed * dt); let len = max, hit = null, wall = false;
  for (const c of RACE.list) { if (c === r || c.gone || (c.me ? S : c).dead || (c.me && !['fly', 'crash'].includes(S.state)) || (CTF && c.team === r.team)) continue; const e = posOf(c), X = e.x - x, Z = e.z - z, a = X * fx + Z * fz; if (a > 0 && a < len && Math.abs(X * fz - Z * fx) < 1.8 && Math.abs(e.y - y - b.dy * a) < 3.2) { len = a; hit = c; } }
  for (let a = 1.5; a < len; a += 2) { const X = x + fx * a, Y = y + b.dy * a, Z = z + fz * a; if (Y < floorY(X, Z, Y) + .1 || wallAt(X, Z, Y)) { len = a; hit = null; wall = true; break; } }
  b.len = len; b.x = x + fx * len; b.y = y + b.dy * len; b.z = z + fz * len; b.hit = hit;
  if ((b.spark -= dt) <= 0 && (hit || wall)) { b.spark = .07; const sh = hit && (hit.me ? S : hit).sh > 0, col = sh ? shieldCol(hit) : r.col; sparks(b.x, b.y, b.z, col, 3, 9); flash(b.x, b.y, b.z, col, 2.6, .1); }
  if (hit && own && b.wait <= 0 && canHit(hit)) { b.wait = LASER.gap; boltHit(hit, r.id); }
  const d = Math.min(Math.hypot(x - S.x, z - S.z), Math.hypot(b.x - S.x, b.z - S.z)); sfx.beam(r.me ? 1 : .5 * (1 - d / 90));
}
function shoot(r, spread = .008) {""")
s=must(s,"  const x = p.x + fx * 2.1 - fz * .4 * o.gunSide","""  if (carOf(r.car).ammo === 'ray') { r.col ||= boltColor(r); const e = r.me ? 0 : (Math.random() - .5) * 2 * spread, [x, y, z] = beamGun(p); beamOn(r, null, e); if (NET.role && NET.mq && GUN.out.length < 40) GUN.out.push([r.id, t ? t.id : null, x, z, y, p.yaw + e, v].map(n => typeof n === 'number' ? Math.round(n * 100) / 100 : n)); return; }
  const x = p.x + fx * 2.1 - fz * .4 * o.gunSide""")
s=must(s,"return; r.col ||= boltColor(r);\n  GUN.bolts.push","return; r.col ||= boltColor(r); if (carOf(r.car).ammo === 'ray') return beamOn(r, target, target == null ? 0 : wrapA(yaw - posOf(r).yaw) * 0);\n  GUN.bolts.push").replace("target == null ? 0 : wrapA(yaw - posOf(r).yaw) * 0","0")
s=must(s,"  for (let i = GUN.bolts.length - 1; i >= 0; i--) {\n","  for (const r of RACE.list) beamStep(r, dt);\n  for (let i = GUN.bolts.length - 1; i >= 0; i--) {\n")
s=must(s,"GUN.out.length = 0; GUN.tap = false; lasersDraw();","GUN.out.length = 0; for (const r of RACE.list) r.beam = null; GUN.tap = false; lasersDraw();")
s=must(s,"const gM = new THREE.Matrix4(), gQ","""// the beam: a cone that gets a little wider far away, so that it stays visible there
const BEAM_MESH = [[.3, .26, 6], [.13, .85, 7], [.055, 1, 8]].map(([r, op, order]) => { const g = new THREE.CylinderGeometry(r * 2.6, r, 1, 10, 1, true).rotateX(Math.PI / 2).translate(0, 0, .5), o = new THREE.InstancedMesh(g, new THREE.MeshBasicMaterial({ transparent: true, opacity: op, depthWrite: false, toneMapped: false, fog: false, ...(order === 6 ? { blending: THREE.AdditiveBlending } : {}) }), 8); o.setColorAt(0, WHITE); o.count = 0; o.visible = false; o.frustumCulled = false; o.renderOrder = order; scene.add(o); return o; });
const gM = new THREE.Matrix4(), gQ""")
s=must(s,"rod = b.ammo === 'pulse' ? 4.2 : b.ammo === 'ray' ? 13 : 0;","rod = b.ammo === 'pulse' ? 4.2 : 0;"); s=must(s,"const k = b.ammo === 'ray' ? w * .62 : w, l =","const k = w, l =")
s=must(s,"  for (const m of [glow, body, core]) { m.count = nr;","""  let nb = 0; for (const r of RACE.list) { const b = r.beam; if (!b || b.t <= 0 || b.len < .5 || nb >= 8) continue; const [x, y, z] = beamGun(posOf(r)), X = b.x - x, Y = b.y - y, Z = b.z - z, h = Math.hypot(X, Z), l = Math.hypot(h, Y), q = 1 + .14 * Math.sin(t * 47) + .08 * Math.sin(t * 83); gP.set(x, y, z); gQ.setFromEuler(gE.set(-Math.atan2(Y, h), Math.atan2(X, Z), 0, 'YXZ')); BEAM_MESH.forEach((m, i) => { const w = i ? 1 + (q - 1) * .5 : q; gM.compose(gP, gQ, gS.set(w, w, l)); m.setMatrixAt(nb, gM); m.setColorAt(nb, i === 2 ? WHITE : r.col); }); nb++; }
  for (const m of BEAM_MESH) { m.count = nb; m.visible = nb > 0; if (nb) m.instanceMatrix.needsUpdate = m.instanceColor.needsUpdate = true; }
  for (const m of [glow, body, core]) { m.count = nr;""")
s=must(s,"  hitmark() {","""  beam(k) { // hums as long as it is called again and again
    if (!AU.ctx || k <= .02) return; const C = AU.ctx, t = C.currentTime; let B = AU.beam;
    if (!B || B.ctx !== C) { const g = C.createGain(); g.gain.value = 0; g.connect(AU.master); for (const [type, f, a] of [['sawtooth', 880, .22], ['sawtooth', 887, .22], ['sine', 1760, .4], ['sine', 220, .5]]) { const o = C.createOscillator(), h = C.createGain(); o.type = type; o.frequency.value = f; h.gain.value = a; o.connect(h); h.connect(g); o.start(); } B = AU.beam = { ctx: C, g, k: 0, at: 0 }; }
    if (t - B.at > .02 || k > B.k) { B.k = k; B.at = t; B.g.gain.cancelScheduledValues(t); B.g.gain.setTargetAtTime(.075 * k, t, .025); B.g.gain.setTargetAtTime(0, t + .12, .05); }
  },
  hitmark() {""")
s=must(s,"all are equally fast and equally strong. Hold","all are equally strong. Hold"); s=s.replace("all are equally fast and equally strong. Hold","all are equally strong. Hold")
s=must(s," Counts for Hungry Vampire too.",""); s=must(s,'// "Cool phone": 30 pictures a second and a simpler picture. One switch for both 3D games, because it belongs to the phone.','// "Cool phone": 30 pictures a second and a simpler picture. (vg-cool: from the time when two games shared the switch.)')
s=must(s,"localStorage.getItem('vg-cool') === '1'","(localStorage.getItem('flight-cool') ?? localStorage.getItem('vg-cool')) === '1'"); s=must(s,"setItem('vg-cool'","setItem('flight-cool'")
s=must(s,"APP_VERSION = '41'","APP_VERSION = '42'")
s=must(s,"GUN, LASER,","GUN, LASER, BEAM, BEAM_MESH, lasersStep, lasersDraw,"); wr('flight.html',s)
s=rd('vampire.html'); s=must(s," Counts for Vampire Racing too.",""); s=must(s,"One switch for both 3D games, because it belongs to the phone.","(vg-cool: from the time when two games shared the switch.)")
s=must(s,"localStorage.getItem('vg-cool') === '1'","(localStorage.getItem('vampire-cool') ?? localStorage.getItem('vg-cool')) === '1'"); s=must(s,"setItem('vg-cool'","setItem('vampire-cool'"); s=must(s,"APP_VERSION = '20'","APP_VERSION = '21'"); wr('vampire.html',s)
# ---------------- service worker: one store for each game
s=rd('sw.js'); L=re.findall(r"'(\./[^']*)'",re.search(r"const SHELL = \[(.*?)\];",s,re.S)[1]); G={'shared':[],'cards':[],'racing':[],'hungry':[]}
for f in L:
    b=f[2:]
    g='racing' if b.startswith('racing/') or b in('flight.html','fleet.js','megaliths.bin','darkmegaliths.bin') or 'flight' in b else 'hungry' if 'vampire' in b else 'cards' if re.search(r'cards|oracle|escoba|septica|schafkopf|poker|chess|scores|chat\.js',b) else 'shared'
    G[g].append(f)
G['shared'].append('./qrcode.js') if './qrcode.js' not in L else None
for g in G: print(g,G[g])
a=s.index('// Keeps'); b=s.index("self.addEventListener('install'"); c=s.index("self.addEventListener('fetch'")
s='''// Keeps the games' files on the phone so they open quickly and work offline.
// The page itself is always fetched fresh when online, so updates arrive straight away.
// Every game has its own store with its own number. When one game changes, only its number goes up, and the others are left alone.
const STORES = {
'''+',\n'.join("  %s: ['vg-%s-1', [%s]]"%(g,g,', '.join("'%s'"%f for f in G[g])) for g in G)+'''
};
const NAMES = Object.values(STORES).map(s => s[0]), full = f => new URL(f, self.registration.scope).href;
const storeOf = url => { const u = url.split(/[?#]/)[0]; return (Object.values(STORES).find(([, L]) => L.some(f => full(f) === u)) || STORES.shared)[0]; };

self.addEventListener('install', e => {
  e.waitUntil((async () => {
    const have = await caches.keys();
    for (const [name, L] of Object.values(STORES)) {
      if (have.includes(name)) { const c = await caches.open(name), k = new Set((await c.keys()).map(r => r.url)); if (L.every(f => k.has(full(f)))) continue; } // this game has not changed
      await (await caches.open(name)).addAll(L.map(f => new Request(f, { cache: 'no-cache' })));
    }
    await self.skipWaiting();
  })());
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => !NAMES.includes(k)).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
'''+s[c:].replace("caches.open(CACHE).then(c => c.put(page, copy))","caches.open(storeOf(page)).then(c => c.put(page, copy))").replace("caches.open(CACHE).then(c => c.put(req, copy))","caches.open(storeOf(req.url)).then(c => c.put(req, copy))")
assert 'CACHE)' not in s; wr('sw.js',s)
# ---------------- app.js: update button
s=rd('app.js'); a=s.index("  if (local) for"); 
s=s[:a]+r'''  if (local) for (const a of links) a.hidden = true, a.style.display = 'none';
  // On the website: load the newest files of this game, and of what all games share. The other games are not touched.
  window.VGRefresh = async store => {
    const reg = navigator.serviceWorker && await navigator.serviceWorker.getRegistration(); if (reg) await reg.update().catch(() => {});
    for (const name of await caches.keys()) if (name.startsWith('vg-' + store + '-') || name.startsWith('vg-shared-')) { const c = await caches.open(name); await Promise.all((await c.keys()).map(async k => { try { const r = await fetch(k.url, { cache: 'reload' }); if (r.ok) await c.put(k.url, r); } catch (e) {} })); }
  };
  const foot = links[0]; if (!foot || (local && !app)) return; // friends on the hotspot get the game from the host
  const NAME = APK === 'HungryVampire' ? 'Hungry Vampire' : 'Vampire Racing', PAGE = APK === 'HungryVampire' ? 'vampire.html' : 'flight.html', STORE = APK === 'HungryVampire' ? 'hungry' : 'racing';
  const b = document.createElement('button'), p = document.createElement('p'), say = t => { p.textContent = t; p.hidden = !t; }; b.className = 'go alt'; b.id = 'bUpdate'; b.type = 'button'; b.textContent = 'Update ' + NAME; p.setAttribute('role', 'status'); p.style.cssText = 'margin:0 0 10px;font-size:.88rem'; say(''); foot.parentElement.before(b, p);
  if (app) {
    let force = false, v = ''; try { v = app.version(); } catch (e) {}
    window.VGUpdate = { on(o) { b.disabled = o.state === 'checking'; if (o.state === 'checking') say('Looking for a newer version…'); else if (o.state === 'latest') { say('You already have the newest version (' + o.version + ').'); b.textContent = 'Reinstall ' + NAME; force = true; } else if (o.state === 'opened') say('The download' + (o.version ? ' of version ' + o.version : '') + ' opened in your browser. When it has finished, tap the file and then "Update".'); else if (o.state === 'error') say(o.msg || 'The update did not work.'); } };
    b.addEventListener('click', () => { say('Looking for a newer version…'); b.disabled = true; try { app.update(force); } catch (e) { b.disabled = false; say('The update did not work.'); } });
    const w = document.getElementById('ver'); if (w && v) w.textContent += ' · app ' + v;
    return;
  }
  b.addEventListener('click', async () => {
    b.disabled = true; say('Checking…'); const mine = (document.getElementById('ver')?.textContent.match(/\d+/) || [''])[0];
    try {
      const r = await fetch(PAGE + '?fresh=' + Date.now(), { cache: 'no-store' }); if (!r.ok) throw 0; const n = ((await r.text()).match(/APP_VERSION = '(\d+)'/) || [])[1];
      say(n && n !== mine ? 'Loading version ' + n + '…' : 'You already have the newest version (' + mine + '). Loading its files again…');
    } catch (e) { b.disabled = false; say('No internet connection. Connect to the internet and try again.'); return; }
    if ('caches' in window) try { await VGRefresh(STORE); } catch (e) {}
    setTimeout(() => location.reload(), 900);
  });
  if (/Android/.test(navigator.userAgent)) { const a = document.createElement('a'); a.className = 'back'; a.style.marginLeft = '14px'; a.href = 'https://github.com/petroneltuluc-vampir/VampireGames/releases/download/android/' + APK + '.apk'; a.textContent = 'Android app'; foot.after(a); }
})();
'''
s=must(s,"in the app the link to the other games becomes an update button, and saved games come over from the old common app.","an update button for this game alone, and in the app saved games can come over from the old common app.")
wr('app.js',s)
# ---------------- Vampire Cards and the start page
s=rd('cards.html'); s=must(s,'<h2>Update</h2>','<h2>Update Vampire Cards</h2>'); s=must(s,'This loads the newest version of all the games.','This loads the newest version of the card games and chess.')
s=must(s,"""        const reg = navigator.serviceWorker && await navigator.serviceWorker.getRegistration();
        if (reg) await reg.update().catch(() => {});
        for (const k of await caches.keys()) await caches.delete(k);
""","        await VGRefresh('cards');\n"); i=s.rindex('<script>'); s=s[:i]+'<script src="app.js" data-apk="VampireCards"></script>\n'+s[i:]; wr('cards.html',s)
s=rd('index.html'); a=s.index('  <section class="panel" id="update"'); b=s.index('</section>',a)+len('</section>\n'); s=s[:a]+s[b:].lstrip('\n').join(['','']) if 0 else s[:a]+s[b:].lstrip('\n')
a=s.index('  // ---- Update button'); b=s.index('})();',a); s=s[:a]+s[b:]; wr('index.html',s)
# ---------------- Android: each app looks for its own release
p='android/app/src/main/java/com/wizardtable/app/Updater.java'; s=rd(p)
s=must(s,'releases/tags/android";','releases/tags/" + BuildConfig.APK;'); s=must(s,'releases/download/android/" + BuildConfig.APK + ".apk"','releases/download/" + BuildConfig.APK + "/" + BuildConfig.APK + ".apk"')
s=must(s,'The release title ends with the version ("Vampire Games for Android 1.57").','Every app has its own release, which only changes when that app changes. Its title ends with the version ("Vampire Racing for Android 1.57").'); wr(p,s)
p='.github/workflows/android.yml'; s=rd(p); s=must(s,'app cards cards.html ','app cards cards.html app.js ')
a=s.index('          for x in cards:VampireCards'); b=s.index('          cp VampireCards.apk VampireGames.apk')
s=s[:a]+'''          # Every app has its own release and its own version. An app whose files are the same as last time keeps its release.
          publish() { # folder, name of the file and the release, title
            cp android/app/build/outputs/apk/$1/release/app-$1-release.apk $2.apk
            H=$(find android/app/src/$1 android/app/src/main android/app/build.gradle -type f | LC_ALL=C sort | xargs sha256sum | sha256sum | cut -c1-20)
            if gh release view $2 --json body --jq .body 2>/dev/null | grep -q "$H"; then echo "$3 has not changed"; gh release download $2 -p $2.apk --clobber; return; fi
            gh release delete $2 --yes --cleanup-tag || true
            gh release create $2 $2.apk --target "$GITHUB_SHA" --latest=false --title "$3 for Android 1.${GITHUB_RUN_NUMBER}" --notes "$3 for Android. Files: $H"
          }
          publish cards VampireCards "Vampire Cards"
          publish hungry HungryVampire "Hungry Vampire"
          publish racing VampireRacing "Vampire Racing"
          # all three together: for the links on the website, and for older versions of the apps, which look here for updates
'''+s[b:]
wr(p,s)
