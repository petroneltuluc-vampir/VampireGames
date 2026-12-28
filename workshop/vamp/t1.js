const { chromium } = require('playwright'); const V=__dirname+'/';
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
  const page = await (await b.newContext({ viewport: { width: 1100, height: 520 }, serviceWorkers:'block' })).newPage();
  page.on('pageerror', e => console.log('PAGEERR', e.message, (e.stack||'').split('\n')[1])); page.on('console', m => { if (['error','warning'].includes(m.type())) console.log(m.type(), m.text().slice(0,900)); });
  const t0=Date.now(); await page.goto('http://localhost:8766/vampire.html#test');
  await page.waitForFunction(() => !document.getElementById('bStart').disabled, null, { timeout: 45000 }); console.log('ready', Date.now()-t0);
  await page.evaluate(() => { const V=window.__VAMP; V.hold=1; V.setLevel(0); V.renderer.setPixelRatio(1); let tr=0; V.scene.traverse(o=>{ if(o.geometry&&o.isMesh&&o.geometry.index) tr+=o.geometry.index.count/3; }); console.log; window.TR=tr; });
  console.log('tris total', await page.evaluate(()=>[TR, __VAMP.LIGHTS.length, __VAMP.FIRES.length, __VAMP.GLOWS.length, __VAMP.FREE.reduce((a,b)=>a+b)/__VAMP.FREE.length].join(' ')));
  const shot = async (n, f, a) => { const info = await page.evaluate(f, a); await page.screenshot({ path: V+n+'.png' }); console.log(n, info||''); };
  await shot('s0', () => { const V=__VAMP; V.update(1); V.show(.016); V.cameraStep(.1); V.renderer.shadowMap.needsUpdate=true; V.render(); return JSON.stringify(V.renderer.info.render); });
  await shot('s1', () => { const V=__VAMP; V.start(); for(let i=0;i<30;i++){ V.IN.y=1; V.update(.033); V.show(.033); V.particles(.033); V.cameraStep(.033);} V.render(); return JSON.stringify(V.renderer.info.render)+' '+V.G.z.length+' '+V.G.h.length+' '+V.G.v.length; });
  // line-up
  await shot('s2', () => { const V=__VAMP,G=V.G,m=G.me; for(const e of G.v) if(e.tag) e.tag.s.visible=false; G.z.length=G.h.length=G.v.length=0; const f=[Math.sin(m.yaw),Math.cos(m.yaw)], r=[f[1],-f[0]]; const put=(k,s,d,o)=>{ const p={x:m.p.x+f[0]*d+r[0]*s,z:m.p.z+f[1]*d+r[1]*s}; p.y=V.groundAt(p.x,p.z); const e=V.being(k,p,{yaw:m.yaw+Math.PI+s*.1,mem:k=='z'?5:0,run:.7,d:5,see:true,held:0,...o}); G[k].push(e); return e; };
    put('z',-2.6,3,{type:0,tint:[.5,.4,.3],ph:1}); put('z',-1.4,3.4,{type:1,tint:[.3,.4,.5],ph:3}); put('h',1.2,3,{type:0,tint:[.6,.1,.08],ph:1}); put('h',2.4,3.2,{type:1,tint:[.1,.35,.6],ph:2}); put('v',3.6,3,{e:35,tint:[.35,.1,.3],ph:1}); G.cam.yaw=m.yaw+.0; V.show(.016); V.cameraStep(.016); V.render(); });
  await b.close();
})();
