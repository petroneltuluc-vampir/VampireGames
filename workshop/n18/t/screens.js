// the other screens: score board, open chat, sizes.  node screens.js GAME OUT WxH bots opts(dark,mobile)
const { S, browser, table, start, sleep, until, errs } = require('./lib.js'), [game, out, wh, bots = '3', opts = '', n = '7'] = process.argv.slice(2), [w, hh] = wh.split('x').map(Number), O = new Set(opts.split(','));
require('fs').mkdirSync(out, { recursive: true });
(async () => { const b = await browser(), t = table(b, game), o = { game, size: { width: w, height: hh }, theme: O.has('dark') ? 'dark' : 'light', mobile: O.has('mobile') }, A = await t.page('Ana', { how: 'create', ...o }), B = await t.page('Bea', { ...o, size: { width: 760, height: 360 } }); const id = `${out}/${wh}${O.has('dark') ? 'd' : ''}`;
  await start(A, +bots); await until(A, () => land.on);
  if (game === 'oracle') { await A.evaluate(n => { G.phase = 'roundEnd'; G.round = n - 1; for (let r = 1; r < 6; r++) G.history.push({ round: r, bids: G.seats.map(() => 1), won: G.seats.map((_, i) => i % 2), deltas: G.seats.map((_, i) => i % 2 ? 30 : -10) }); act({ t: 'next' }); }, +n); }
  await sleep(900); await A.screenshot({ path: id + '-1table.png' });
  await A.click('#lScores'); await sleep(700); await A.screenshot({ path: id + '-2scores.png' }); await A.click('#lBack'); await sleep(600);
  await B.click('#chatLine'); await B.fill('#chatText', 'Good luck everybody! 😈'); await B.click('#chatForm button'); await until(A, () => document.querySelector('#chatLine b')); await sleep(200); await A.screenshot({ path: id + '-3message.png' });
  await A.click('#chatLine'); await sleep(300); await A.fill('#chatText', 'Thanks, you too'); await A.press('#chatText', 'Enter'); await sleep(500); await A.screenshot({ path: id + '-4chat.png' });
  console.log(wh, errs.length ? errs.slice(0, 6) : 'no errors'); await b.close(); process.exit(0); })();
