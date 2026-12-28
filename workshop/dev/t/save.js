// old saved games: what becomes of them, and what the hideout shows   (node save.js)
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
 const up = { w: 1, h: 0, d: 0, l: 0 }, t = { e: 500, v: 3, z: 4, h: 5, c: [0, 1] }; const T = [
  ['1.107 in night 3', { ver: 2, n: 2, s: 1, e: 90, max: 2, blood: 100, up, t, c: [0, 1], rec: 1 }],
  ['1.107 in night 7 step 1', { ver: 2, n: 6, s: 1, e: 200, max: 6, blood: 300, up, t, c: [], rec: 2 }],
  ['1.107 at the start of the last night', { ver: 2, n: 7, s: 0, e: 200, max: 7, blood: 300, up, t, c: [], rec: 2, ilka: 'spared' }],
  ['1.107 in the last night, step 4', { ver: 2, n: 7, s: 4, e: 300, max: 7, blood: 300, up, t, c: [], rec: 2, ilka: 'spared' }],
  ['1.107 finished', { ver: 2, n: 8, s: 0, e: 0, max: 8, blood: 500, up, t, c: [], rec: 3, ilka: 'spared' }],
  ['1.107 finished, replaying night 2', { ver: 2, n: 1, s: 0, e: 0, max: 8, blood: 500, up, t, c: [], rec: 3 }],
  ['1.108 in night 8 step 5', { ver: 3, n: 7, s: 5, e: 300, max: 7, blood: 300, up, t: { ...t, b: 3, q: 4 }, c: [], rec: 2 }],
  ['1.108 finished', { ver: 3, n: 9, s: 0, e: 0, max: 9, h8: 1, blood: 500, up, t, c: [], rec: 3 }]];
 for (const [name, st] of T.filter((_, i) => !process.argv[2] || process.argv[2].split(',').includes('' + i))) { const page = await (await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' })).newPage(); page.on('pageerror', e => console.log('PAGEERR', e.message)); page.on('console', m => { if (m.type() === 'error' && !/404/.test(m.text())) console.log(m.text().slice(0, 300)); });
  await page.addInitScript(s => { if (!localStorage.getItem('vampire-story')) localStorage.setItem('vampire-story', s); }, JSON.stringify(st)); await page.goto('http://localhost:8768/vampire.html#test'); await page.waitForFunction(() => !document.getElementById('bStart').disabled, null, { timeout: 60000 });
  console.log('==', name, '->', await page.evaluate(() => { const V = __VAMP, S = V.ST; const a = `n ${S.n} s ${S.s} max ${S.max} ver ${S.ver} h8 ${S.h8} blood ${S.blood} t ${JSON.stringify(S.t)} t8 ${JSON.stringify(S.t8)}`; document.getElementById('bStory').click(); const vis = i => { const e = document.getElementById(i); return !!e && !e.closest('.hide') && e.offsetParent !== null; }; return a + '\n   hideout ' + vis('hGo') + ' | ' + document.getElementById('hGo').textContent + ' | ' + [...document.querySelectorAll('#hAgain button')].map(b => b.textContent).join(' ; ') + ' | mode ' + V.G.mode; })); await page.close(); }
 await b.close(); })();
