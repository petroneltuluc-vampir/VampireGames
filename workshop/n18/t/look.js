// pictures of a game at several moments:  node look.js GAME OUT [WxH] [bots] [opts: dark,mobile,app] [stop: number of own actions]
const { S, browser, table, start, sleep, until, errs } = require('./lib.js'), [game, out, wh = '760x360', bots = '3', opts = '', acts = '6'] = process.argv.slice(2), [w, hh] = wh.split('x').map(Number), O = new Set(opts.split(','));
require('fs').mkdirSync(out, { recursive: true });
(async () => { const b = await browser(), t = table(b, game), A = await t.page('Ana', { how: 'create', game, size: { width: w, height: hh }, theme: O.has('dark') ? 'dark' : 'light', mobile: O.has('mobile'), app: O.has('app'), dpr: O.has('sharp') ? 2 : 1 });
  await start(A, +bots); let k = 0; const shot = async n => { await sleep(320); await A.screenshot({ path: `${out}/${String(++k).padStart(2, '0')}-${n}.png` }); };
  await sleep(500); await shot('start');
  for (let i = 0; i < +acts; i++) {
    const m = await until(A, () => land.on && ((V.turn === V.me && !pending) || ['roundEnd', 'over'].includes(V.phase)), null, 15000); if (!m) { console.log('nobody asks me', await A.evaluate(() => JSON.stringify({ ph: V.phase, turn: V.turn }))); break; }
    await sleep(350); await shot(await A.evaluate(() => V.phase));
    const did = await A.evaluate(() => { const q = (s, r = document) => r.querySelector(s); if (V.phase === 'bid' && q('.bids')) { const l = [...document.querySelectorAll('.bids button:not(:disabled)')]; l[Math.min(1, l.length - 1)].click(); return 'bid'; } if (q('.suitpick')) { q('.suitpick button').click(); return 'suit'; } const f = [...document.querySelectorAll('#lCards .fc:not(.no):not(.gone)')]; if (V.phase === 'play' && f.length) { const c = f[Math.floor(f.length / 2)]; if (!c.classList.contains('sel')) c.click(); return 'card'; } return 'go'; });
    await shot('chosen-' + did); await A.evaluate(() => (document.querySelector('.accept:not(:disabled)') || document.querySelector('.lgo button:not(:disabled)'))?.click());
  }
  console.log(k, 'pictures', errs.length ? errs.slice(0, 6) : 'no errors'); await b.close(); process.exit(0); })();
