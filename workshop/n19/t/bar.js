// pictures of the second page and of the lobby in several sizes: node bar.js OUT [port]
const { browser, table, sleep, until, errs } = require(process.env.S + '/n18/t/lib.js'), [out, port = '8766'] = process.argv.slice(2); require('fs').mkdirSync(out, { recursive: true });
const SZ = [[760, 360], [760, 280], [640, 360], [568, 320], [712, 336], [915, 412], [1366, 768], [360, 660], [320, 568]];
(async () => { const b = await browser(), t = table(b, 'bar'), A = await t.page('Ana', { port: +port, how: 'create', game: 'oracle', size: { width: 760, height: 360 }, mobile: true, fast: 3 }), B = await t.page('Bea', { port: +port, game: 'oracle', size: { width: 760, height: 360 }, mobile: true, fast: 3 });
  for (const p of [A, B]) await p.evaluate(() => { Element.prototype.requestFullscreen = null; });
  for (const [w, h] of [[360, 660], [760, 360]]) { await A.setViewportSize({ width: w, height: h }); await sleep(250); await A.screenshot({ path: `${out}/lobby-${w}x${h}.png` }); }
  await A.evaluate(() => act({ t: 'addbot' })); await sleep(60); await A.evaluate(() => act({ t: 'start' })); await until(A, () => land.on); await until(A, () => V.turn === V.me, null, 9000); await A.evaluate(() => document.querySelector('#lScores').click()); await sleep(600);
  const info = [];
  for (const [w, h] of SZ) { await A.setViewportSize({ width: w, height: h }); await sleep(350); await A.screenshot({ path: `${out}/${w}x${h}-turn.png` }); await A.evaluate(() => { document.getElementById('lYour').hidden = true; }); await A.screenshot({ path: `${out}/${w}x${h}-wait.png` }); await A.evaluate(() => { document.getElementById('lYour').hidden = false; });
    info.push(`${w}x${h} ` + await A.evaluate(() => [...document.querySelectorAll('#lBar>*, #lSet>*')].filter(e => e.offsetWidth).map(e => { const r = e.getBoundingClientRect(); return (e.id || e.tagName) + ' ' + Math.round(r.left) + '-' + Math.round(r.right) + '@' + Math.round(r.top); }).join('  '))); }
  console.log(info.join('\n')); console.log(errs.length ? errs.slice(0, 4) : 'no page errors'); await b.close(); process.exit(0); })();
