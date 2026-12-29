// Robot Oracle with many cards:  node hands.js OUT WxH "5,8,10" [players] [opts]
const { S, browser, table, start, sleep, until, errs } = require('./lib.js'), [out, wh, list, pl = '3', opts = ''] = process.argv.slice(2), [w, hh] = wh.split('x').map(Number), O = new Set(opts.split(','));
require('fs').mkdirSync(out, { recursive: true });
(async () => { const b = await browser(), t = table(b, 'oracle'), A = await t.page('Ana', { how: 'create', game: 'oracle', size: { width: w, height: hh }, theme: O.has('dark') ? 'dark' : 'light', mobile: O.has('mobile'), dpr: O.has('sharp') ? 2 : 1 });
  await start(A, +pl - 1); await until(A, () => land.on);
  for (const n of list.split(',').map(Number)) {
    // straight to the round with n cards
    await A.evaluate(n => { G.phase = 'roundEnd'; G.round = n - 1; act({ t: 'next' }); }, n); await until(A, n => V.round === n && V.phase !== 'roundEnd', n);
    for (let i = 0; i < 40 && await A.evaluate(() => V.phase !== 'play' || V.turn !== V.me); i++) { // bid when asked
      const ph = await A.evaluate(() => V.phase === 'bid' && V.turn === V.me ? 'bid' : V.phase === 'trump' && V.dealer === V.me ? 'trump' : '');
      if (ph === 'bid') { await sleep(400); await A.evaluate(() => { const l = [...document.querySelectorAll('.bids button:not(:disabled)')]; l[Math.min(2, l.length - 1)].click(); }); await A.screenshot({ path: `${out}/${String(n).padStart(2, '0')}-bid.png` }); await A.evaluate(() => document.querySelector('.accept').click()); }
      if (ph === 'trump') { await A.screenshot({ path: `${out}/${String(n).padStart(2, '0')}-atrump.png` }); await A.evaluate(() => document.querySelector('.suitpick button').click()); }
      await sleep(250);
    }
    await sleep(400); await A.evaluate(() => { const f = [...document.querySelectorAll('#lCards .fc:not(.no):not(.gone)')].sort((a, b) => a.style.zIndex - b.style.zIndex); f[Math.floor(f.length / 2)].click(); }); await sleep(350);
    await A.screenshot({ path: `${out}/${String(n).padStart(2, '0')}-play.png` });
    console.log(n, wh, await A.evaluate(() => { const c = document.querySelector('.fc'), f = document.querySelector('#lFan').getBoundingClientRect(); return `card ${c.offsetWidth} wide, fan ${f.width | 0}x${f.height | 0}`; }));
  }
  console.log(errs.length ? errs.slice(0, 6) : 'no errors'); await b.close(); process.exit(0); })();
