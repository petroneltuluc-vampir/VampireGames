const { chromium } = require('playwright'); const V=__dirname+'/';
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
  const page = await (await b.newContext({ viewport: { width: 1200, height: 560 }, deviceScaleFactor: 1, serviceWorkers:'block' })).newPage();
  page.on('pageerror', e => console.log('PAGEERR', e.message, (e.stack||'').split('\n')[1])); page.on('console', m => { if (m.type()=='error') console.log(m.type(), m.text().slice(0,1500)); });
  await page.addInitScript(()=>{localStorage.setItem('vampire-gfx','"low"');localStorage.setItem('vampire-gfxLevel','4')});await page.goto('http://localhost:8766/vampire.html#test'); const t0=Date.now();
  await page.waitForFunction(() => !document.getElementById('bStart').disabled, null, { timeout: 40000 }); console.log('ready',Date.now()-t0);
  await page.evaluate(() => { const V=window.__VAMP; V.hold=1; V.setLevel(4); V.renderer.setPixelRatio(1); V.start(); document.getElementById('hud').style.display='none'; const G=V.G; G.z.length=G.h.length=G.v.length=0; G.me.p.x=-93; G.me.p.z=30;
    window.view=(x,y,z,tx,ty,tz,f)=>{ V.camera.position.set(x,y,z); V.camera.fov=f||60; V.camera.updateProjectionMatrix(); V.camera.lookAt(tx,ty,tz); V.show(.001); V.renderer.shadowMap.needsUpdate=true; V.render(); };
    window.put=(k,s,d,o)=>{ const m=G.me,p={x:m.p.x+s,z:m.p.z+d,y:0}; const e=V.being(k,p,{yaw:0,mem:5,run:0,d:5,see:true,held:0,sc:1,tint:[.5,.3,.3],...o}); G[k].push(e); return e; }; });
  const shot = async (n, f) => { const i=await page.evaluate(f); await page.screenshot({ path: V+n+'.png' }); console.log(n,i||''); };
  const L=(process.argv[2]||'abcd');
  if(L.includes('f')) await shot('e_f', () => { const m=__VAMP.G.me; m.yaw=0; m.run=0; view(m.p.x+.18,1.66,m.p.z+.95,m.p.x,1.63,m.p.z,30); });
  if(L.includes('g')) await shot('e_g', () => { const m=__VAMP.G.me; m.yaw=0; m.run=0; view(m.p.x+.75,1.62,m.p.z+.6,m.p.x,1.62,m.p.z,30); });
  if(L.includes('c')) { for (const k of ['hatchback','pickup','ambulance','bus']) await shot('e_'+k, 0||((k)=>`(()=>{const V=__VAMP,c=V.CARPARK['${k}'].filter(e=>e[7]<9&&Math.abs(e[0])<200&&Math.abs(e[2])<200)[2]||V.CARPARK['${k}'][0]; const D={hatchback:5,pickup:6.5,ambulance:9,bus:13}['${k}'],a=c[3]+.6; let best=0; for(const q of [.6,-.6,2.5,-2.5]){const x=c[0]+Math.sin(c[3]+q)*D,z=c[2]+Math.cos(c[3]+q)*D; if(!V.hAt(x,z)){best=q;break;}} view(c[0]+Math.sin(c[3]+best)*D,2.1,c[2]+Math.cos(c[3]+best)*D,c[0],1,c[2],50); return V.CARPARK['${k}'].length})()`)(k)); }
  if(L.includes('s')) { await shot('l_s1', () => { const m=__VAMP.G.me.p; view(m.x,2.4,m.z+4,m.x,3.2,m.z-20,66); }); await shot('l_s2', () => { const m=__VAMP.G.me.p; view(m.x-1,1.8,m.z,m.x+30,5,m.z-14,60); }); await shot('l_s3', () => { const m=__VAMP.G.me.p; view(m.x,17,m.z+10,m.x+10,8,m.z-40,66); }); await shot('l_s4', () => { const m=__VAMP.G.me.p; view(m.x+3,1.7,m.z-18,m.x+12,2.6,m.z-25,60); }); }
  await b.close();
})();
