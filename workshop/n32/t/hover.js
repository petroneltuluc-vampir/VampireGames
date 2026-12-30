// hover.js PORT track[,track] : hovering by tilting the phone, with the keys, with the mouse and with two fingers. Time is stepped by hand at 30, 60 and 90 steps a second
const { chromium } = require('playwright'), [port, tracks] = process.argv.slice(2);
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  for (const track of tracks.split(',')) for (const touch of [true, false]) {
    const c = await b.newContext({ viewport: { width: 760, height: 360 }, serviceWorkers: 'block', ...(touch ? { hasTouch: true, isMobile: true, permissions: ['accelerometer', 'gyroscope'] } : {}) }), p = await c.newPage(); p.on('pageerror', e => console.log('ERR', e.message));
    await p.addInitScript(() => { localStorage.setItem('flight-gfxV', '3'); localStorage.setItem('flight-gfxLevel', '4'); localStorage.setItem('flight-who', '"vlad"'); localStorage.setItem('flight-car', '"bike"'); localStorage.setItem('flight-bots', '0'); localStorage.setItem('flight-bots-flag', '0'); });
    await p.goto(`http://localhost:${port}/flight.html?track=${track}`); await p.waitForFunction(() => window.__FLIGHT && typeof MENU !== 'undefined', null, { timeout: 60000 }); await p.waitForTimeout(300); await p.evaluate(() => document.getElementById('bStart').click()); await p.waitForFunction(() => __FLIGHT.S.state === 'count' || __FLIGHT.S.state === 'fly', null, { timeout: 30000 }); await p.evaluate(() => { __FLIGHT.hold = true; });
    const R = await p.evaluate(touch => {
      const F = __FLIGHT, S = F.S, IN = F.IN, out = []; for (const k in F.sfx) F.sfx[k] = () => {}; navigator.vibrate = () => {};
      // the phone lies sideways in the hands: gamma is how far the top leans, beta the turn like a steering wheel
      const hold = (back, roll) => { const e = new Event('deviceorientation'); e.beta = roll; e.gamma = -45 + back; e.alpha = 0; dispatchEvent(e); };
      const run = (n, hz) => { for (let i = 0; i < n * hz; i++) { F.step(1 / hz); F.racersStep(1 / hz, performance.now()); } };
      for (const hz of [30, 60, 90]) {
        const way = touch ? ['tilt', 'fingers'] : ['keys', 'mouse'];
        for (const w of way) {
          const cv = document.getElementById('c'), P = (t, id, x) => cv.dispatchEvent(new PointerEvent(t, { pointerId: id, clientX: x, clientY: 100, pointerType: 'touch', bubbles: true }));
          const set = (speed, steer) => { // speed -1: all the way back
            if (w === 'tilt') { IN.mode = 'tilt'; hold(0, 0); if (!IN.neutral) { S.state = 'count'; } hold(speed * set.sign * 22, steer * 20); }
            if (w === 'keys') { IN.mode = 'mouse'; IN.useMouse = false; IN.keys = { arrowdown: speed < 0, arrowup: speed > 0, arrowleft: steer < 0, arrowright: steer > 0 }; }
            if (w === 'mouse') { IN.mode = 'mouse'; IN.keys = {}; IN.useMouse = true; IN.mx = steer * .7; IN.my = -speed * .7; }
            if (w === 'fingers') { IN.mode = 'touch'; P('pointerup', 1); P('pointerup', 2); if (speed < 0) { P('pointerdown', 1, steer > 0 ? 700 : 20); P('pointerdown', 2, steer < 0 ? 40 : 720); } else if (steer) P('pointerdown', 1, steer < 0 ? 20 : 700); } };
          set.sign = -1; S.state = 'fly'; S.invuln = 0; IN.steer = IN.speed = 0; S.freed = 0;
          if (w === 'tilt') { IN.neutral = null; hold(0, 0); F.step(1 / hz); hold(10, 0); F.step(1 / hz); set.sign = 1; const was = IN.speed; for (let i = 0; i < 20; i++) F.step(1 / hz); set.sign = IN.speed < 0 ? -1 : 1; }
          set(0, 0); run(2.5, hz); const v0 = S.v, r = { hz, w, before: +v0.toFixed(1) };
          set(-1, 0); let t = 0; const x0 = S.x, z0 = S.z; while (S.v > .01 && t < 6) { run(1 / hz, hz); t += 1 / hz; } r.stop = +t.toFixed(2); r.metres = +Math.hypot(S.x - x0, S.z - z0).toFixed(1); r.hov = S.hov;
          const x1 = S.x, z1 = S.z; let lo = 1e9, hi = -1e9; for (let i = 0; i < 6 * hz; i++) { run(1 / hz, hz); const h = S.y - F.floorY(S.x, S.z, S.y); if (i > hz) { lo = Math.min(lo, h); hi = Math.max(hi, h); } } r.moved = +Math.hypot(S.x - x1, S.z - z1).toFixed(2); r.freed = S.freed || 0; r.height = [+lo.toFixed(2), +hi.toFixed(2)];
          const y1 = S.yaw; set(-1, 1); run(1, hz); r.turned = +(S.yaw - y1).toFixed(2); r.vTurning = +S.v.toFixed(2); r.moved2 = +Math.hypot(S.x - x1, S.z - z1).toFixed(2); set(-1, 0); run(.6, hz); S.yaw = y1;
          set(0, 0); t = 0; while (S.v < 25 && t < 6) { run(1 / hz, hz); t += 1 / hz; } r.off = +t.toFixed(2); r.state = S.state; out.push(r);
          set(0, 0); if (S.state === 'crash') run(2, hz);
        } }
      return out; }, touch);
    for (const r of R) console.log(track, JSON.stringify(r)); await c.close(); }
  await b.close(); })().catch(x => { console.log('FAIL', x.message.slice(0, 900)); process.exit(1); });
