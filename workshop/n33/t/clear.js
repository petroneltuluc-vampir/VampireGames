// clear.js PORT TRACK OUT.json : how much free room there is around every place, 4 m grid
const { open } = require(process.env.S + '/seq/common.js'); (async () => {
  const [port, track, out] = process.argv.slice(2); process.env.PORT = port;
  const { b, e, p } = await open('?track=' + track, { viewport: { width: 480, height: 240 } }, `localStorage.setItem('flight-gfxLevel','4');`);
  const r = await p.evaluate(() => { const F = __FLIGHT, L = []; for (let x = -384; x <= 384; x += 4) for (let z = -384; z <= 384; z += 4) L.push(Math.round(Math.max(-9, Math.min(20, F.collide(x, z, 0))) * 10) / 10); return L; });
  require('fs').writeFileSync(out, JSON.stringify(r)); console.log(r.length, e.length); await b.close();
})().catch(x => { console.log('FAIL', x.message.slice(0, 600)); process.exit(1); });
