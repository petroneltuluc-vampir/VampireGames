const { chromium } = require('playwright'); const V=__dirname+'/';
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
  const [w,h]=process.argv[2].split('x').map(Number), tag=process.argv[2];
  const page = await (await b.newContext({ viewport: { width: w, height: h }, serviceWorkers:'block', hasTouch:true, isMobile:true, deviceScaleFactor:1.3 })).newPage();
  page.on('pageerror', e => console.log('PAGEERR', e.message, (e.stack||'').split('\n')[1]));
  await page.goto('http://localhost:8766/vampire.html#test');
  await page.waitForFunction(() => !document.getElementById('bStart').disabled, null, { timeout: 45000 });
  await page.evaluate(()=>{ __VAMP.setLevel(1); }); await page.waitForTimeout(600); await page.evaluate(()=>{ __VAMP.hold=1; }); await page.screenshot({path:V+'p_'+tag+'_menu.png'});
  await page.evaluate(() => { const V=__VAMP; V.start(); V.sim=(n,f)=>{ for(let i=0;i<n;i++){ f&&f(i); V.update(1/30); V.show(1/30); V.particles(1/30); V.cameraStep(1/30);} V.renderer.shadowMap.needsUpdate=true; V.render(); };
    V.near=(k,s,d,o)=>{ const m=V.G.me,f=[Math.sin(m.yaw),Math.cos(m.yaw)],p={x:m.p.x+f[0]*d+f[1]*s,z:m.p.z+f[1]*d-f[0]*s}; p.y=V.groundAt(p.x,p.z); const e=V.being(k,p,{yaw:m.yaw+3.1,mem:6,...o}); V.G[k].push(e); return e; }; V.sim(20,()=>V.IN.y=1); });
  const shot = async (n,f)=>{ const r=await page.evaluate(f); await page.screenshot({path:V+'p_'+tag+'_'+n+'.png'}); console.log(tag,n,r||''); };
  await shot('fight', ()=>{ const V=__VAMP,t=c=>{c=new V.THREE.Color(c);return[c.r,c.g,c.b]}; V.IN.y=.0; V.G.v.forEach(e=>e.d=200); for(const [s,d,ty] of [[-1.6,5,0],[.4,6.5,1],[2,7,0],[-3,8,1],[1.2,10,0]]) V.near('z',s,d,{type:ty,hp:2,tint:t(['#e0c8a8','#a8b8c0'][ty])}); V.sim(9); });
  await shot('claw', ()=>{ const V=__VAMP; V.IN.hit=.2; V.sim(5); });
  await shot('vamp', ()=>{ const V=__VAMP,G=V.G,t=c=>{c=new V.THREE.Color(c);return[c.r,c.g,c.b]}; G.z.length=0; const src=G.v.slice(0,2); src.forEach((e,i)=>{ const f=[Math.sin(G.me.yaw),Math.cos(G.me.yaw)], s=i?2.4:-2.2,d=i?8:6; e.p.x=G.me.p.x+f[0]*d+f[1]*s; e.p.z=G.me.p.z+f[1]*d-f[0]*s; e.p.y=0; e.e=i?96:27; e.yaw=i?G.me.yaw+3.1:G.me.yaw; e.see=true; e.look=9; e.mem=5; }); V.near('h',.3,8,{type:1,tint:t('#e07a3a')}); V.sim(8); });
  await shot('bite', ()=>{ const V=__VAMP,G=V.G; G.v.length>1&&(G.v[1].p.x+=200); V.near('h',.2,3,{type:0,tint:[.6,.1,.1]}); V.IN.hit=.2; V.sim(14); return G.me.bite?'biting':'no'; });
  await shot('fly', ()=>{ const V=__VAMP,G=V.G; G.energy=90; V.sim(20); V.IN.fly=1; V.IN.y=1; V.sim(75,()=>{V.IN.y=1}); });
  await b.close();
})();
