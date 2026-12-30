// view.js PORT TRACK OUTDIR W H SCALE place… : place = name:x:z:yaw[:up[:pitch]]  as the player sees it, or with up: a free camera that high above the ground
const { open } = require(process.env.S + '/seq/common.js'); (async () => {
  const [port, track, out, W, H, sc, ...P] = process.argv.slice(2); process.env.PORT = port; require('fs').mkdirSync(out, { recursive: true });
  const { b, e, p } = await open('?track=' + track, { viewport: { width: +W, height: +H }, deviceScaleFactor: +sc, isMobile: true, hasTouch: true }, `localStorage.setItem('flight-car',JSON.stringify(${JSON.stringify(process.env.CAR || 'bike')}));localStorage.setItem('flight-who','"vlad"');localStorage.setItem('flight-gfx','"high"');localStorage.setItem('flight-gfxLevel','${process.env.LEVEL || 1}');localStorage.setItem('flight-gfxV','3');localStorage.setItem('flight-bots-flag','5');localStorage.setItem('flight-cam','${process.env.CAM || '"low"'}');`);
  await p.evaluate(() => { __FLIGHT.start(); }); await p.waitForFunction(() => __FLIGHT.S.state === 'count' || __FLIGHT.S.state === 'fly', null, { timeout: 60000 }); await p.waitForTimeout(1200);
  for (const q of P) { const [name, x, z, yaw, up, pitch] = q.split(':');
    const r = await p.evaluate(([x, z, yaw, up, pitch]) => { const F = __FLIGHT, S = F.S; F.hold = true; S.state = 'fly'; S.x = x; S.z = z; S.yaw = yaw; S.v = 0; S.hov = true; S.air = false; S.y = F.groundH(x, z) + 2; S.idx = 0; F.snapCamera(); for (let k = 0; k < 3; k++) F.visuals(1 / 60, performance.now() + k * 70); F.racersDraw(1 / 60, performance.now());
      if (up != null) { const c = F.camera; c.position.set(x, F.groundH(x, z) + up, z); c.rotation.set(0, 0, 0, 'YXZ'); c.rotation.order = 'YXZ'; c.rotation.y = yaw + Math.PI; c.rotation.x = pitch || 0; c.updateMatrixWorld(); } F.render(); return [F.renderer.info.render.calls, F.renderer.info.render.triangles]; }, [+x, +z, +yaw, up == null ? null : +up, +(pitch || 0)]);
    await p.waitForTimeout(200); await p.screenshot({ path: out + '/' + name + '.png' }); console.log(name, r.join(' '));
  }
  console.log('errors', e.length, e.slice(0, 5).join(' | ')); await b.close();
})().catch(x => { console.log('FAIL', x.message.slice(0, 600)); process.exit(1); });
