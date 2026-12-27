// Saves battery at the card tables. Every card game loads this before its own code.
//  Screen: it stays on for some minutes after the last touch or move. Then the phone may turn it off as usual.
//  Beat: every 30 seconds, at the same moment on every phone. What a table has to send without a move goes out then,
//        all together, so the radio of the phones can sleep in between.
//  Seats: the tabs of one browser ask each other who uses a seat, instead of writing it down all the time.
window.VGTable = (() => {
  const app = window.VGApp, BEAT = 30000;
  let want = false, lock = null, minutes = 0, last = Date.now(), timer = 0;
  async function hold(on) {
    if (on !== want) { want = on; try { app?.screen?.(on); } catch {} } else if (!on || lock) return;
    if (!on) { lock?.release().catch(() => {}); lock = null; return; }
    if (app?.screen || !navigator.wakeLock || document.hidden) return;
    try { const l = await navigator.wakeLock.request('screen'); if (!want || lock) { l.release(); return; } lock = l; l.addEventListener('release', () => { if (lock === l) lock = null; }); } catch {}
  }
  function check() { clearTimeout(timer); const left = last + minutes * 60000 - Date.now(); hold(left > 0); if (left > 0) timer = setTimeout(check, left + 50); }
  function used() { last = Date.now(); if (minutes) check(); }
  for (const n of ['pointerdown', 'keydown']) addEventListener(n, used, { capture: true, passive: true });
  document.addEventListener('visibilitychange', () => { if (!document.hidden) used(); });
  if (app?.screen) addEventListener('load', () => { if (want) app.screen(true); }); // the app lets go of the screen when a page begins
  function beat(fn) { // calls fn at every beat; returns what stops it
    let t = 0; const next = () => { t = setTimeout(() => { next(); fn(); }, wait()); }; next(); return () => clearTimeout(t);
  }
  const wait = () => BEAT - Date.now() % BEAT + 40; // until the next beat
  const tabs = 'BroadcastChannel' in window ? new BroadcastChannel('vg-seats') : null; let mine = null, hear = null;
  if (tabs) tabs.onmessage = e => { const d = e.data || {}; if (d.ask && d.ask === mine) tabs.postMessage({ here: mine }); else if (d.here && hear) hear(d.here); };
  const taken = seat => new Promise(ok => { // does another tab of this browser use this seat right now?
    if (!tabs) return ok(false);
    const t = setTimeout(() => { hear = null; ok(false); }, 200); hear = x => { if (x === seat) { clearTimeout(t); hear = null; ok(true); } }; tabs.postMessage({ ask: seat });
  });
  return { BEAT, wait, beat, used, screen(m) { minutes = m; check(); }, seat(s) { mine = s; }, taken };
})();
