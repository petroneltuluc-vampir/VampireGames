// Keeps the games on this phone, so that they open quickly and without the internet. sw.js does the work.
// Every page names the lists of files.json that it needs. The Android apps have all their files inside and need none of this.
(() => {
  const sw = navigator.serviceWorker, can = !!sw && !window.VGApp && (location.protocol === 'https:' || location.hostname === 'localhost');
  if (sw && window.VGApp) { // earlier versions of the app kept a second copy
    sw.getRegistrations().then(l => l.forEach(r => r.unregister())).catch(() => {});
    if (window.caches) caches.keys().then(l => l.forEach(n => { if (/^vg-/.test(n)) caches.delete(n); })).catch(() => {});
  }
  // The worker of an earlier version is still in charge: it does not understand a message, and one would hold it up for minutes. The new one brings everything along by itself.
  const older = async () => (await caches.keys()).some(n => /^vg-/.test(n) && n !== 'vg-files');
  window.VGStore = {
    // what is missing is loaded in the background, a little after the page itself is there
    keep(...lists) {
      if (!can) return;
      const go = () => setTimeout(() => sw.register('sw.js').then(() => sw.ready).then(async r => { if (!await older()) r.active.postMessage({ keep: lists }); }).catch(() => {}), 2500);
      if (document.readyState === 'complete') go(); else addEventListener('load', go);
    },
    // the Update button: the newest version of everything that this game needs. The other games are not touched.
    async refresh(...lists) {
      const reg = can && await sw.getRegistration(); if (!reg) return;
      await reg.update().catch(() => {});
      const w = reg.installing || reg.waiting; if (w) await new Promise(ok => { const f = () => { if (/activated|redundant/.test(w.state)) ok(); }; w.addEventListener('statechange', f); f(); });
      if (reg.active && !await older()) await new Promise(ok => { const c = new MessageChannel(); c.port1.onmessage = ok; reg.active.postMessage({ keep: lists, look: true }, [c.port2]); setTimeout(ok, 90000); });
    }
  };
})();
