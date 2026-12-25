/* Vampire Games score boards, shared by all the games.
   Every finished game where at least two of the tracked players took part is kept as a small
   result record on each phone. Phones swap their records whenever they play together (so offline
   games count too), and online the records are also kept on the game server, so the Score Boards
   page can show results recorded on someone else's phone. Records are only ever added, never
   changed, so merging is simply putting the lists together. */
(() => {
  const KEY = 'vg-scores';
  const TRACK = ['petro', 'hannah', 'kathi', 'reini'];
  const NAMES = { petro: 'Petro', hannah: 'Hannah', kathi: 'Kathi', reini: 'Reini' };
  const GAMES = ['wizard', 'escoba', 'septica', 'schafkopf', 'poker', 'chess'];
  const TOPIC = 'vampiregames/scoreboards/v1/r7k2';
  // "Petro", "petro" and "Petro T." all count as Petro: the first word of the name decides.
  const norm = n => String(n || '').trim().toLowerCase().split(/\s+/)[0] || '';
  function all() { try { const l = JSON.parse(localStorage.getItem(KEY)); return Array.isArray(l) ? l : []; } catch { return []; } }
  function save(list) {
    list.sort((a, b) => a.at - b.at);
    if (list.length > 3000) list = list.slice(-3000);
    try { localStorage.setItem(KEY, JSON.stringify(list)); } catch {}
  }
  const valid = r => r && typeof r.id === 'string' && r.id.length >= 6 && r.id.length <= 40 && GAMES.includes(r.g) && Number.isFinite(r.at) &&
    Array.isArray(r.p) && r.p.length >= 2 && r.p.length <= 8 && r.p.every(x => Array.isArray(x) && typeof x[0] === 'string' && x[0].length <= 30 && Number.isInteger(x[1]) && x[1] >= 1 && x[1] <= 8);
  // Adds the records this phone did not have yet; returns how many were new.
  function merge(recs) {
    if (!Array.isArray(recs)) return 0;
    const list = all(), ids = new Set(list.map(r => r.id));
    let n = 0;
    for (const r of recs.slice(0, 5000)) {
      if (!valid(r) || ids.has(r.id)) continue;
      list.push({ id: r.id, g: r.g, at: r.at, p: r.p.map(x => [x[0], x[1], x[2] === 0 || x[2] === 1 ? x[2] : null]) });
      ids.add(r.id); n++;
    }
    if (n) { save(list); try { window.dispatchEvent(new Event('vgscores')); } catch {} }
    return n;
  }
  // players: [{ name, place, team }] for the people at the table (not computer players).
  // place 1 is the winner; equal places are a tie. team is 0 or 1 for partners in Escoba and Șeptică.
  function record(game, players) {
    const p = [], seen = new Set();
    for (const x of players) { p.push([String(x.name).slice(0, 30), x.place, x.team === 0 || x.team === 1 ? x.team : null]); }
    const tracked = p.map(x => norm(x[0])).filter(k => TRACK.includes(k) && !seen.has(k) && seen.add(k));
    if (tracked.length < 2) return null;
    const id = Array.from(crypto.getRandomValues(new Uint8Array(9)), b => b.toString(36).padStart(2, '0')).join('').slice(0, 16);
    const r = { id, g: game, at: Date.now(), p };
    merge([r]);
    return r;
  }
  // the tracked players in a record, each once, with their place and team
  function who(r) {
    const m = {};
    for (const [name, place, team] of r.p) { const k = norm(name); if (TRACK.includes(k) && !m[k]) m[k] = { place, team }; }
    return m;
  }
  function boards(list = all()) {
    const zero = () => ({ petro: 0, hannah: 0, draws: 0, n: 0 });
    const duel = { total: zero() };
    const four = { total: { n: 0, wins: { petro: 0, hannah: 0, kathi: 0, reini: 0 } } };
    for (const g of GAMES) { duel[g] = zero(); four[g] = { n: 0, wins: { petro: 0, hannah: 0, kathi: 0, reini: 0 } }; }
    const recent = [];
    for (const r of list) {
      const m = who(r);
      if (m.petro && m.hannah && !(m.petro.team !== null && m.petro.team === m.hannah.team)) { // partners don't count against each other
        for (const d of [duel[r.g], duel.total]) {
          d.n++;
          if (m.petro.place < m.hannah.place) d.petro++; else if (m.hannah.place < m.petro.place) d.hannah++; else d.draws++;
        }
      }
      if (TRACK.every(k => m[k])) {
        for (const f of [four[r.g], four.total]) { f.n++; for (const k of TRACK) if (m[k].place === 1) f.wins[k]++; }
      }
      recent.push(r);
    }
    return { duel, four, recent: recent.slice(-30).reverse() };
  }
  /* ---------- the copy kept on the game server (online only) ---------- */
  let syncing = null;
  function cloudSync(timeout = 7000) {
    if (syncing) return syncing;
    syncing = new Promise(resolve => {
      if (typeof mqtt === 'undefined') { syncing = null; return resolve({ ok: false, added: 0 }); }
      const urls = window.__WIZ_BROKERS || ['wss://broker.emqx.io:8084/mqtt', 'wss://broker.hivemq.com:8884/mqtt'];
      let added = 0, heard = false, done = 0;
      const clients = urls.map(url => {
        let c; try { c = mqtt.connect(url, { clientId: 'vgs_' + Math.random().toString(36).slice(2, 12), clean: true, connectTimeout: 6000, reconnectPeriod: 0 }); } catch { return null; }
        let got = false;
        const push = () => { const mine = all(); if (mine.length) try { c.publish(TOPIC, JSON.stringify({ v: 1, recs: mine }), { qos: 1, retain: true }); } catch {} };
        c.on('connect', () => {
          c.subscribe(TOPIC, { qos: 1 });
          setTimeout(() => { if (!got) push(); }, 2500); // nothing kept there yet
        });
        c.on('message', (t, payload) => {
          if (t !== TOPIC || got) return;
          got = true; heard = true;
          let data; try { data = JSON.parse(payload.toString()); } catch { data = null; }
          const theirs = data && Array.isArray(data.recs) ? data.recs : [];
          added += merge(theirs);
          const ids = new Set(theirs.map(r => r && r.id));
          if (all().some(r => !ids.has(r.id))) push(); // the server copy is missing some: send the full list
        });
        c.on('error', () => {});
        return c;
      }).filter(Boolean);
      setTimeout(() => {
        for (const c of clients) { try { c.end(false); } catch {} }
        syncing = null;
        resolve({ ok: heard, added });
      }, timeout);
    });
    return syncing;
  }
  window.VGScores = { all, merge, record, boards, norm, cloudSync, TRACK, NAMES, GAMES };
})();
