// land.js PORT TRACK OUT.json : everything that stands in this world, as numbers for a map
const { open } = require(process.env.S + '/seq/common.js'); (async () => {
  const [port, track, out] = process.argv.slice(2); process.env.PORT = port;
  const { b, e, p } = await open('?track=' + track, { viewport: { width: 760, height: 360 } }, `localStorage.setItem('flight-car','"bike"');localStorage.setItem('flight-gfxLevel','4');`);
  const r = await p.evaluate(() => { const F = __FLIGHT, G = []; for (let x = -420; x <= 420; x += 10) { const L = []; for (let z = -420; z <= 420; z += 10) L.push(+F.groundH(x, z).toFixed(1)); G.push(L); }
    const N = F.LOOP; return { keys: Object.keys(F), LOOP: N, X: [...F.PATH_X.slice(0, N)].map(v => +v.toFixed(1)), Z: [...F.PATH_Z.slice(0, N)].map(v => +v.toFixed(1)), coll: F.COLL ? [...F.COLL.values()].flat().map(c => c.map(v => +(+v).toFixed(1))) : null, decks: (F.DECKS || []).map(D => ({ hw: D.hw, P: D.P.map(p => [p.x, p.z, p.y, p.ow || p.hw, p.u, p.lo].map(v => +v.toFixed(1))) })), cuts: F.CUTS.map(C => ({ a: C.a, b: C.b, P: C.P })), G }; });
  require('fs').writeFileSync(out, JSON.stringify(r)); console.log(r.keys.join(' ')); console.log('things', r.coll && r.coll.length, 'decks', r.decks.length, 'errors', e.length, e.slice(0, 3).join(' | ')); await b.close();
})().catch(x => { console.log('FAIL', x.message.slice(0, 600)); process.exit(1); });
