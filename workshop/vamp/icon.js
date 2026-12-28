const { chromium } = require('playwright'); const V=__dirname+'/';
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
  const page = await (await b.newContext({ viewport: { width: 1024, height: 1024 }, serviceWorkers:'block' })).newPage(); page.on('pageerror', e => console.log('PAGEERR', e.message));
  await page.goto('http://localhost:8766/vampire.html#test'); await page.waitForFunction(() => !document.getElementById('bStart').disabled, null, { timeout: 45000 });
  await page.evaluate(()=>{ const V=__VAMP,G=V.G; V.hold=1; V.setLevel(0); V.renderer.setPixelRatio(1); V.start(); document.getElementById('hud').style.display='none'; const m=G.me; G.z.length=G.h.length=G.v.length=0;
    // on a roof edge, the moon behind
    let bx=-15,bz=62-15; m.p.x=0; m.p.z=62-279+4*62-60; let best=null; for(let x=-200;x<200&&!best;x+=1.5) for(let z=-200;z<200;z+=1.5){ const h=V.hAt(x,z); if(h>12&&h<20&&V.hAt(x+3,z+3)<1&&V.hAt(x-9,z-12)<h&&V.hAt(x-20,z-28)<h){ best=[x,z,h]; break; } }
    const [x,z,h]=best; m.p.x=x;m.p.z=z;m.p.y=h+.55; m.yaw=.62+.35; m.run=0; V.show(.016); V.camera.fov=30; V.camera.updateProjectionMatrix(); const d=4.9; V.camera.position.set(x+.52*d*.92,h+.55-.35,z+.69*d*.92); V.camera.lookAt(x-.05,h+1.72,z); V.renderer.shadowMap.needsUpdate=true; V.render(); });
  await page.screenshot({path:V+'icon.png'}); await b.close(); })();
