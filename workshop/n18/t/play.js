// one step of a game: like a person on the new table (real clicks), or as a message from any version (the host's computer player picks the move)
const { sleep, until } = require('./lib.js');
// what would the computer play for seat i? (asked on the host's page)
const choose = (host, i) => host.evaluate(i => { const g = G; if (!g) return null; const game = document.documentElement.dataset.game;
  if (game === 'chess') { if (g.phase !== 'play' || seatOfColor(g, g.pos.side) !== i) return null; const m = botChoose(g.pos, 'normal', g.seen); return m && { t: 'move', f: m.f, to: m.t, p: m.p }; }
  if (g.turn !== i) return null;
  if (game === 'oracle') return g.phase === 'bid' ? { t: 'bid', b: botBid(g, i) } : g.phase === 'play' ? { t: 'play', c: botPlay(g, i) } : g.phase === 'trump' ? { t: 'trump', s: botTrump(g, i) } : null;
  if (game === 'escoba') { if (g.phase !== 'play') return null; const m = botMove(g, i); return { t: 'play', c: m.c, take: m.take }; }
  if (game === 'septica') { if (g.phase !== 'play') return null; const c = botMove(g, i); return c ? { t: 'play', c } : { t: 'stop' }; }
  if (game === 'schafkopf') { if (g.phase === 'bid') { const b = botBid(g, i); return b ? { t: 'bid', type: b.type, suit: b.suit } : { t: 'pass' }; } return g.phase === 'play' ? { t: 'play', c: botCard(g, i) } : null; }
  if (game === 'poker') return ['play', 'choose'].includes(g.phase) && !g.run ? botMove(g, i) : null; return null; }, i);
async function hit(A, sel, i = 0, again) {
  const p = await A.evaluate(([sel, i]) => { const e = document.querySelectorAll(sel)[i]; if (!e) return null; const r = e.getBoundingClientRect(); let x = r.left + r.width / 2, y = r.top + r.height / 2; const top = document.elementFromPoint(x, y); if (!(top && (top === e || e.contains(top)))) { for (let k = 0; k < 400; k++) { const px = r.left + r.width * ((k * 7 % 20) + .5) / 20, py = r.top + r.height * (Math.floor(k / 20) + .5) / 20, el = document.elementFromPoint(px, py); if (el && (el === e || e.contains(el))) return { x: px, y: py }; } return { x, y, hidden: true, by: top && (top.id || top.className) }; } return { x, y }; }, [sel, i]);
  if (!p) return false; if (p.hidden && !again) { await sleep(280); return hit(A, sel, i, true); } if (p.hidden) { (A.bad = A.bad || []).push(sel + ' covered by ' + p.by); return false; } await A.mouse.click(p.x, p.y); return true;
}
// a person on the new table: true when something was tapped
async function person(A, game) {
  const st = await A.evaluate(() => ({ on: !!(land && land.on), pending: !!pending, lost: !!lostHost, ph: V.phase, mine: V.turn === V.me, chess: !!V.pos && (V.phase === 'play' && V.pos.side === (V.me === V.white ? 'w' : 'b')) })); if (!st.on || st.pending || st.lost) return false;
  if (game === 'chess') {
    if (st.ph === 'over') return hit(A, '.lgo button.primary:not(:disabled)'); if (!st.chess) return false;
    const m = await A.evaluate(() => { const l = legalMoves(V.pos), c = l.filter(m => m.c); const m = c.length && Math.random() < .8 ? c[Math.floor(Math.random() * c.length)] : l[Math.floor(Math.random() * l.length)]; return { ...m, sel, aim }; });
    if (m.sel === null || m.aim === null) { if (m.sel !== null) await hit(A, `.sq[data-sq="${m.sel}"]`); await hit(A, `.sq[data-sq="${m.f}"]`); await sleep(20); await hit(A, `.sq[data-sq="${m.t}"]`); await sleep(20); } return hit(A, '.lgo button.primary:not(:disabled)');
  }
  if (!st.mine && ['play', 'bid', 'trump', 'choose'].includes(st.ph)) return false;
  if (await A.evaluate(() => !!document.querySelector('#lMid .pkinds button'))) return hit(A, '#lMid .pkinds button', Math.floor(Math.random() * 14));
  if (await A.evaluate(() => !!document.querySelector('#lBid button:not(:disabled)'))) { const n = await A.evaluate(() => document.querySelectorAll('#lBid button:not(:disabled)').length); await hit(A, '#lBid button:not(:disabled)', Math.floor(Math.random() * Math.min(n, 5))); await sleep(30); if (await A.evaluate(() => !!document.querySelector('.accept:not(:disabled)'))) await hit(A, '.accept'); await sleep(30); if (st.ph !== 'play') return true; }
  const f = await A.evaluate(() => { const l = [...document.querySelectorAll('#lCards .fc:not(.no):not(.gone):not(.still)')]; if (V.phase !== 'play' || V.turn !== V.me || !l.length) return null; const e = l[Math.floor(Math.random() * l.length)]; return { c: e.dataset.c, sel: e.classList.contains('sel') }; });
  if (f && !f.sel) { await until(A, () => !document.getAnimations().some(a => a.effect?.target?.closest?.('#lCards')), null, 1500); await hit(A, `#lCards .fc[data-c="${f.c}"]:not(.gone)`); await sleep(20); const got = await A.evaluate(() => [land.picked()].flat()); if (!got.includes(f.c)) (A.bad = A.bad || []).push(`tapped ${f.c}, got ${got}`); }
  if (game === 'escoba' && f) for (let i = 0; i < 8 && await A.evaluate(() => !!document.querySelector('.lgo button.primary:disabled') && V.turn === V.me && !!document.querySelector('#lLeft .card.can')); i++) { await hit(A, '#lLeft .card.can'); await sleep(20); }
  return hit(A, '.lgo button:not(:disabled)');
}
// one move at a table: seats = [{ p: page, old: true|false }], the first is the host. Returns true when somebody did something.
async function step(seats, game) {
  let did = false;
  for (let i = 0; i < seats.length; i++) { const s = seats[i];
    if (!s.old) { if (await person(s.p, game)) did = true; continue; }
    const st = await s.p.evaluate(() => ({ ph: V.phase, pending: !!pending, lost: !!lostHost, host: role === 'host' })); if (st.pending || st.lost) continue;
    if (st.host && st.ph === 'roundEnd') { await s.p.evaluate(() => act({ t: 'next' })); did = true; continue; }
    const a = await choose(seats[0].p, i); if (a) { await s.p.evaluate(a => act(a), a); did = true; }
  }
  return did;
}
module.exports = { choose, hit, person, step };
