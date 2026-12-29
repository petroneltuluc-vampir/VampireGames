// a sheet of cards of every game, large, to see what their corners show in a fan
const { S, browser, table, start, sleep, errs } = require('./lib.js');
const SETS = { oracle: ['S3', 'H12', 'D7', 'C10', 'W1', 'J1', 'X'], escoba: ['O1', 'C7', 'E10', 'B12', 'X'], septica: ['H7', 'D10', 'S14', 'C12', 'X'], schafkopf: null, poker: ['H2', 'D10', 'S14', 'C12', 'X'] };
(async () => { const b = await browser(); const g = process.argv[2]; const t = table(b, g), A = await t.page('Ana', { how: 'create', game: g, port: 8766, size: { width: 1000, height: 420 } }); await start(A, { oracle: 3, escoba: 1, septica: 1, schafkopf: 3, poker: 1 }[g]); await sleep(800);
  const hand = await A.evaluate(() => V.myHand); console.log(g, hand);
  await A.evaluate(cs => { const d = document.createElement('div'); d.id = 'sheet'; d.style.cssText = 'position:fixed;inset:0;z-index:999;background:#ddd;display:flex;gap:10px;padding:10px;flex-wrap:wrap'; for (const c of cs) { try { const e = cardEl(c); e.style.setProperty('--w', '150px'); d.append(e); } catch (e) { console.log(c, e.message); } } document.body.append(d); }, SETS[g] || hand);
  await sleep(400); await A.screenshot({ path: `${S}/n18/out/cards-${g}.png` }); console.log(errs); await b.close(); process.exit(0); })();
