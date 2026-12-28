// what lies where in the three storeys of the house
const { chromium } = require('playwright'); (async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 400, height: 300 } }); p.on('pageerror', e => console.log('ERR', e.message.slice(0, 300)));
  await p.goto('http://127.0.0.1:8768/vampire.html#test'); await p.waitForFunction(() => window.__VAMP && !document.getElementById('bStory').disabled, null, { timeout: 60000 });
  for (const n of [1, 2, 3]) { const r = await p.evaluate(async n => { const V = window.__VAMP, W = await V.houseOpen(n), J = W.J; return { keys: Object.keys(J), items: J.items, rooms: J.rooms || null, gates: (J.gates || []).length }; }, n); console.log('STOREY', n, JSON.stringify(r).slice(0, 5200)); }
  await b.close(); })();
