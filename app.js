// For Hungry Vampire and Vampire Racing, which are also Android apps of their own:
// an update button for this game alone, and in the app saved games can come over from the old common app.
(() => {
  const APK = document.currentScript.dataset.apk, prefix = APK === 'HungryVampire' ? 'vampire-' : 'flight-';
  const links = [...document.querySelectorAll('.home')], app = window.VGApp, local = location.protocol === 'http:' && /^808\d$/.test(location.port);
  const m = /^#take=(.+)$/.exec(location.hash);
  if (app && m) { // only after a yes, and only what belongs to this game
    try {
      const o = JSON.parse(decodeURIComponent(escape(atob(decodeURIComponent(m[1]))))), keys = Object.keys(o).filter(k => k.startsWith(prefix) && typeof o[k] === 'string'); history.replaceState(null, '', location.pathname);
      if (keys.length && confirm('Take over your saved games and settings from Vampire Cards? They replace what is saved here.')) { for (const k of keys) localStorage.setItem(k, o[k]); location.reload(); }
    } catch (e) {}
  }
  if (local) for (const a of links) a.hidden = true, a.style.display = 'none';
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
