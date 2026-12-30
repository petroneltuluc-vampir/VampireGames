// see.js PORT OUTDIR place… : pictures of the flag canyon. place = name:s:w:dir[:v]  dir 1 or -1, as the player sees it
const { open } = require(process.env.S + '/seq/common.js'); (async () => {
  const [port, out, ...P] = process.argv.slice(2); process.env.PORT = port; require('fs').mkdirSync(out, { recursive: true });
  const { b, e, p } = await open('?track=canyon-flag', { viewport: { width: 760, height: 360 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }, `localStorage.setItem('flight-car','"bike"');localStorage.setItem('flight-who','"vlad"');localStorage.setItem('flight-gfx','"high"');localStorage.setItem('flight-gfxLevel','1');localStorage.setItem('flight-gfxV','3');localStorage.setItem('flight-bots-flag','5');`);
  await p.waitForFunction(() => window.__FLIGHT, null, { timeout: 90000 }); await p.evaluate(() => { __FLIGHT.start(); }); await p.waitForFunction(() => __FLIGHT.S.state === 'count' || __FLIGHT.S.state === 'fly', null, { timeout: 60000 }); await p.waitForTimeout(1500);
  for (const q of P) { const [name, s, w, dir, extra] = q.split(':');
    const r = await p.evaluate(([s, w, dir, extra]) => { const F = __FLIGHT, S = F.S, C = F.CY; F.hold = true; S.state = 'fly'; const [x, z] = C.point(s, w), i = Math.round(s) % F.LOOP; S.x = x; S.z = z; S.yaw = Math.atan2(F.PATH_TX[i] * dir, F.PATH_TZ[i] * dir) + (+extra || 0); S.v = 0; S.hov = true; S.air = false; S.y = F.groundH(x, z) + 2; S.idx = i; F.snapCamera(); for (let k = 0; k < 3; k++) F.visuals(1 / 60, performance.now() + k * 70); F.racersDraw(1 / 60, performance.now()); const t0 = performance.now(); F.render(); return [F.renderer.info.render.calls, F.renderer.info.render.triangles]; }, [+s, +w, +dir, extra]);
    await p.waitForTimeout(250); await p.screenshot({ path: out + '/' + name + '.png' }); console.log(name, r.join(' '));
  }
  console.log('errors', e.length, e.slice(0, 5).join(' | ')); await b.close();
})().catch(x => { console.log('FAIL', x.message.slice(0, 600)); process.exit(1); });
