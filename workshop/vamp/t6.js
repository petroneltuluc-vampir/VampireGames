const { chromium } = require('playwright'); const V=__dirname+'/';
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
  const page = await (await b.newContext({ viewport: { width: 1200, height: 560 }, deviceScaleFactor: 2, serviceWorkers:'block' })).newPage();
  page.on('pageerror', e => console.log('PAGEERR', e.message, (e.stack||'').split('\n')[1])); page.on('console', m => { if (m.type()=='error') console.log(m.type(), m.text().slice(0,1500)); });
  await page.goto('http://localhost:8766/vampire.html#test'); const t0=Date.now();
  await page.waitForFunction(() => !document.getElementById('bStart').disabled, null, { timeout: 40000 }); console.log('ready',Date.now()-t0);
  await page.evaluate(() => { const V=window.__VAMP; V.hold=1; V.setLevel(0); V.renderer.setPixelRatio(2); V.start(); document.getElementById('hud').style.display='none'; const G=V.G; G.z.length=G.h.length=G.v.length=0; G.me.p.x=-93; G.me.p.z=30;
    window.view=(x,y,z,tx,ty,tz,f)=>{ V.camera.position.set(x,y,z); V.camera.fov=f||60; V.camera.updateProjectionMatrix(); V.camera.lookAt(tx,ty,tz); V.show(.001); V.renderer.shadowMap.needsUpdate=true; V.render(); };
    window.put=(k,s,d,o)=>{ const m=G.me,p={x:m.p.x+s,z:m.p.z+d,y:0}; const e=V.being(k,p,{yaw:0,mem:5,run:0,d:5,see:true,held:0,sc:1,tint:[.5,.3,.3],...o}); G[k].push(e); return e; }; });
  const shot = async (n, f) => { const i=await page.evaluate(f); await page.screenshot({ path: V+n+'.png' }); console.log(n,i||''); };
  const L=(process.argv[2]||'abcd');
  if(L.includes('a')) await shot('d_a', () => { const m=__VAMP.G.me; m.yaw=0; put('v',1,0,{e:9,type:0,tint:[.25,.12,.3]}); put('v',2,0,{e:9,type:1,tint:[.12,.15,.35]}); [0.1,.3,.6,.9].forEach((s,i)=>put('h',3+i,0,{seed:s})); [0.1,.3,.6,.9].forEach((s,i)=>put('z',-1-i,0,{seed:s})); view(m.p.x+1.2,1.6,m.p.z+8.2,m.p.x+1.2,1,m.p.z,42); });
  if(L.includes('b')) await shot('d_b', () => { const G=__VAMP.G,m=G.me;G.z.length=G.h.length=G.v.length=0; m.yaw=0; m.run=1.2;m.cyc=.2; put('v',1.1,0,{e:9,type:0,run:1.1,tint:[.25,.12,.3]}); put('v',2.2,0,{e:9,type:1,run:1.1,tint:[.12,.15,.35]}); [0.1,.3,.6].forEach((s,i)=>put('h',3.3+i*1.1,0,{seed:s,run:.9})); [0.1,.3,.6,.9].forEach((s,i)=>put('z',-1.1-i*1.1,0,{seed:s,run:1.2})); view(m.p.x+1.2,1.6,m.p.z+8.2,m.p.x+1.2,1,m.p.z,42); });
  if(L.includes('c')) await shot('d_c', () => { const G=__VAMP.G,m=G.me;G.z.length=G.h.length=G.v.length=0; m.yaw=0; m.run=0; put('v',.85,0,{e:9,type:1,tint:[.12,.15,.35]}); put('z',-.85,0,{seed:.1}); put('z',-1.7,0,{seed:.6}); put('h',1.7,0,{seed:.3}); view(m.p.x,1.65,m.p.z+2.6,m.p.x,1.5,m.p.z,38); });
  if(L.includes('d')) await shot('d_d', () => { const G=__VAMP.G,m=G.me;G.z.length=G.h.length=G.v.length=0; m.yaw=Math.PI; m.run=1.2; m.cyc=.45; put('v',1.6,0,{e:9,type:0,run:0,act:.5,aw:1,tint:[.25,.12,.3]}); put('z',-1.4,0,{seed:.1,act:.5,aw:1}); put('z',-3,0,{seed:.3,wind:.1,aw:1}); put('h',3,0,{seed:.3,held:1}); const q=put('h',4.4,0,{seed:.1}); q.fall=1;q.dieT=.45; const r=put('z',-4.4,0,{seed:.9}); r.fall=1;r.dieT=2; view(m.p.x,1.9,m.p.z+7.5,m.p.x,.95,m.p.z,42); });
  await b.close();
})();
