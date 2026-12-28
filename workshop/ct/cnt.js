// what the city is made of: cnt.js <port> <level>
const { chromium } = require('playwright'); const [, , port = 8767, lv = '0'] = process.argv;
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await (await b.newContext({ viewport: { width: 844, height: 390 }, serviceWorkers: 'block' })).newPage(); p.on('pageerror', e => console.log('PAGEERR', e.message));
  await p.addInitScript(lv => { localStorage.setItem('vampire-gfxLevel', lv); }, lv);
  await p.goto(`http://localhost:${port}/vampire.html#test`); await p.waitForFunction(() => window.__VAMP && !document.getElementById('bStart').disabled, null, { timeout: 90000 }); await p.waitForTimeout(1500);
  console.log(await p.evaluate(() => { const V = __VAMP, out = {}; const T = o => { const g = o.geometry; if (!g) return 0; const n = (g.index ? g.index.count : g.attributes.position.count) / 3; return n; };
    out.cars = Object.fromEntries(Object.entries(V.CARPARK).map(([k, l]) => [k, l.length + ' burnt ' + l.filter(e => e[7] > 9).length])); out.lights = V.LIGHTS.length; out.fires = V.FIRES.length; out.glows = V.GLOWS.length; out.amb = V.AMB.length;
    const L = []; V.scene.traverse(o => { if (o.isMesh) { const n = T(o); L.push([Math.round(n), o.geometry.attributes.position.count, o.material.type || '', o.material.customProgramCacheKey ? o.material.customProgramCacheKey().slice(0, 12) : '', !!o.geometry.isInstancedBufferGeometry]); } });
    const g = {}; for (const [n, v, t, k, i] of L) { const q = t + ':' + k + (i ? ':inst' : ''); g[q] = g[q] || { n: 0, tri: 0, vert: 0, max: 0 }; g[q].n++; g[q].tri += n; g[q].vert += v; g[q].max = Math.max(g[q].max, n); } out.g = g; return JSON.stringify(out, null, 1); }));
  await b.close(); })().catch(e => { console.log('FAIL', e.message.slice(0, 600)); process.exit(1); });
