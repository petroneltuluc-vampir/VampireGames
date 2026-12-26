// For Hungry Vampire and Vampire Racing, which are also Android apps of their own:
// in the app the link to the other games becomes an update button, and saved games come over from the old common app.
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
  const foot = links[0]; if (!foot) return;
  if (app) {
    const b = document.createElement('a'), say = t => { b.textContent = t; }; b.className = foot.className; b.href = '#'; let force = false; const first = 'Look for an update'; say(first); foot.after(b);
    window.VGUpdate = { on(o) { if (o.state === 'checking') say('Looking for a newer version\u2026'); else if (o.state === 'latest') { say('You have the newest version (' + o.version + '). Tap to reinstall it.'); force = true; } else if (o.state === 'opened') say('The download opened in your browser. Tap the file when it has finished.'); else if (o.state === 'error') say(o.msg || 'The update did not work.'); } };
    b.addEventListener('click', e => { e.preventDefault(); e.stopPropagation(); try { app.update(force); } catch (x) { say('The update did not work.'); } });
  } else if (!local && /Android/.test(navigator.userAgent)) { const b = document.createElement('a'); b.className = 'back'; b.style.marginLeft = '14px'; b.href = 'https://github.com/petroneltuluc-vampir/VampireGames/releases/download/android/' + APK + '.apk'; b.textContent = 'Android app'; foot.after(b); }
})();
