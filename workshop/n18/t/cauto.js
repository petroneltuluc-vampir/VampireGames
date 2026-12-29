// plays chess like a person, with real taps: piece, square, Play. Checks that nothing is played before Play.
//   node cauto.js OUT WxH opts(dark,mobile,sharp,robots) seconds minutes(clock) maxpictures level
const { S, browser, table, sleep, until, errs } = require('./lib.js'), [out, wh = '760x360', opts = '', secs = '40', min = '0', max = '20', level = 'easy'] = process.argv.slice(2), [w, hh] = wh.split('x').map(Number), O = new Set(opts.split(','));
require('fs').mkdirSync(out, { recursive: true });
(async () => { const b = await browser(), t = table(b, 'chess'), A = await t.page('Ana', { how: 'create', game: 'chess', size: { width: w, height: hh }, theme: O.has('dark') ? 'dark' : 'light', mobile: O.has('mobile'), dpr: O.has('sharp') ? 2 : 1, fast: 5 });
  for (const a of [{ t: 'settings', level, minutes: +min, pieces: O.has('robots') ? 'robots' : 'classic' }]) await A.evaluate(a => act(a), a);
  await A.click('text=Play against the computer'); await sleep(150); await A.click('text=Start game'); await until(A, () => V.phase !== 'lobby');
  let k = 0, taps = 0, moves = 0, early = 0; const bad = [], seen = new Set(), end = Date.now() + secs * 1000;
  const shot = async name => { if (seen.has(name) || k >= +max) return; seen.add(name); await sleep(200); await A.screenshot({ path: `${out}/${String(++k).padStart(2, '0')}-${name}.png` }); };
  const hit = async sel => { const p = await A.evaluate(s => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2, u = document.elementFromPoint(x, y); return { x, y, ok: u === e || e.contains(u), by: u && (u.id || u.className) }; }, sel); if (!p) { bad.push('no ' + sel); return false; } if (!p.ok) { bad.push(sel + ' covered by ' + p.by); return false; } await A.mouse.click(p.x, p.y); taps++; return true; };
  await shot('start');
  while (Date.now() < end) {
    const m = await until(A, () => !pending && (V.phase === 'over' || (V.pos.side === (V.me === V.white ? 'w' : 'b'))), null, 9000); if (!m) { bad.push('not my turn for long'); break; }
    if (await A.evaluate(() => V.phase === 'over')) { await shot('over'); await A.evaluate(() => document.querySelector('#lScores').click()); await sleep(600); await shot('scores'); break; }
    if (moves === 1) await shot('mymove');
    const mv = await A.evaluate(() => { const l = legalMoves(V.pos), pr = l.find(m => m.p), ca = l.find(m => m.castle), cp = l.filter(m => m.c).sort((a, b) => 'pnbrq'.indexOf(b.c.toLowerCase()) - 'pnbrq'.indexOf(a.c.toLowerCase()))[0]; const m = pr || ca || (cp && Math.random() < .8 ? cp : null) || l.filter(m => 'pP'.includes(V.pos.b[m.f]) && Math.random() < .5)[0] || l[Math.floor(Math.random() * l.length)]; return { ...m, n: V.moves.length, kind: pr ? 'promotion' : ca ? 'castle' : m.c ? 'take' : 'move', check: /[+#]$/.test(V.moves[V.moves.length - 1] || '') }; });
    if (mv.check) await shot('check');
    if (!await hit(`.sq[data-sq="${mv.f}"]`)) break; await sleep(40); if (await A.evaluate(() => sel) !== mv.f) bad.push('piece not chosen'); await shot('chosen');
    if (!await hit(`.sq[data-sq="${mv.t}"]`)) break; await sleep(60); await shot(mv.kind); if (await A.evaluate(n => V.moves.length !== n, mv.n)) early++;
    if (mv.kind === 'promotion') { await hit('.become button:nth-child(4)'); await sleep(60); await shot('knight'); await hit('.become button:nth-child(1)'); await sleep(40); }
    if (moves === 3) { await hit(`.sq[data-sq="${mv.t}"]`); await sleep(40); if (await A.evaluate(() => aim) !== null) bad.push('second tap did not take the piece back'); await hit(`.sq[data-sq="${mv.t}"]`); await sleep(40); }
    if (moves === 5) { await hit('.lsort.right'); await sleep(60); await shot('resign'); await hit('.lgo .lsecond'); await sleep(40); if (await A.evaluate(() => sel) === null) { await hit(`.sq[data-sq="${mv.f}"]`); await sleep(30); await hit(`.sq[data-sq="${mv.t}"]`); await sleep(40); } }
    if (moves === 6) { await hit('.lsort:not(.right)'); await sleep(200); await shot('draw'); if (await A.evaluate(() => V.phase) === 'over') continue; if (await A.evaluate(() => aim) === null) { await hit(`.sq[data-sq="${mv.f}"]`); await sleep(30); await hit(`.sq[data-sq="${mv.t}"]`); await sleep(40); } }
    if (!await hit('.lgo button.primary:not(:disabled)')) break; moves++; const ok = await until(A, n => V.moves.length > n || V.phase === 'over', mv.n, 4000); if (!ok) { bad.push('Play did nothing'); break; }
    if (mv.kind === 'promotion' && !await A.evaluate(n => /=Q/.test(V.moves[n]), mv.n)) bad.push('not a queen'); if (moves === 12) await shot('later');
  }
  console.log('chess', wh, opts, 'moves', moves, 'taps', taps, 'played without Play', early, 'phase', await A.evaluate(() => V.phase + ' ' + (V.result ? V.result.reason : '')), 'pictures', k, [...new Set(bad)].join('; '), errs.length ? errs.slice(0, 5) : 'no errors'); await b.close(); process.exit(0); })();
