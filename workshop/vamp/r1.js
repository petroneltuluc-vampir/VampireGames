// close pictures of the machines
const { chromium } = require('playwright'); const V=__dirname+'/';
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
  const page = await (await b.newContext({ viewport: { width: 1100, height: 620 }, deviceScaleFactor: 1, serviceWorkers:'block' })).newPage();
  page.on('pageerror', e => console.log('PAGEERR', e.message, (e.stack||'').split('\n')[1])); page.on('console', m => { if (m.type()=='error') console.log(m.text().slice(0,1500)); });
  await page.goto('http://localhost:8766/vampire.html#test');
  await page.waitForFunction(() => !document.getElementById('bStart').disabled, null, { timeout: 60000 });
  console.log(await page.evaluate(() => { const V=__VAMP; V.hold=1; V.setLevel(0); V.start(); document.getElementById('hud').style.display='none'; const G=V.G; G.z.length=G.h.length=G.v.length=0; for(const t of G.v) t.tag=null; G.me.p.x=-93; G.me.p.z=30; const m=G.me; G.r.length=G.f.length=0;
    window.view=(x,y,z,tx,ty,tz,f)=>{ V.camera.position.set(x,y,z); V.camera.fov=f; V.camera.updateProjectionMatrix(); V.camera.lookAt(tx,ty,tz); V.show(.001); V.renderer.shadowMap.needsUpdate=true; V.render(); };
    window.D=(x,z,o)=>{ const e=V.being('r',{x:m.p.x+x,y:0,z:m.p.z+z},{mine:1,led:[.02,.72,1],off:0,d:5,yaw:0,run:0,sc:1,seed:.3,...o}); G.r.push(e); return e; };
    window.F=(x,y,z,o)=>{ const e=V.being('f',{x:m.p.x+x,y,z:m.p.z+z},{mine:1,led:[.02,.72,1],d:5,hy:0,tilt:0,yaw:0,seed:.3,...o}); G.f.push(e); return e; };
    return Object.entries(V.KINDS).map(([k,v])=>k+' '+v.g.index.count/3).join(', ')+' | ambulances '+V.AMB.length+' near '+V.AMB.filter(a=>a.d<110).length; }));
  const shot = async (n, f) => { await page.evaluate(f); await page.screenshot({ path: V+n+'.png' }); };
  await shot('q_dog', () => { D(-.9,2,{yaw:.7}); D(.9,2.2,{yaw:-.9,run:1,ph:1,led:[1,.36,.02]}); view(__VAMP.G.me.p.x,1.15,__VAMP.G.me.p.z+5.2,__VAMP.G.me.p.x,.6,__VAMP.G.me.p.z+2,40); });
  await shot('q_drone', () => { __VAMP.G.r.length=0; F(-.8,1.7,2.4,{yaw:.5,bag:1}); F(.9,1.9,2.2,{yaw:-.6,tilt:.35,led:[1,.36,.02]}); view(__VAMP.G.me.p.x,2.1,__VAMP.G.me.p.z+5.2,__VAMP.G.me.p.x,1.6,__VAMP.G.me.p.z+2,40); });
  await shot('q_side', () => { const G=__VAMP.G; G.f.length=0; D(0,2,{yaw:1.57,run:.8,ph:2}); D(2,2.6,{yaw:1.2,fall:1,off:3}); view(G.me.p.x+.8,1,G.me.p.z+6,G.me.p.x+.8,.5,G.me.p.z+2,40); });
  await b.close();
})();
