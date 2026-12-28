const { chromium } = require('playwright'); const V=__dirname+'/';
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
  const [w,h]=process.argv[2].split('x').map(Number), tag=process.argv[2], sc=+(process.argv[4]||1);
  const page = await (await b.newContext({ viewport: { width: w, height: h }, serviceWorkers:'block', hasTouch:true, isMobile:true, deviceScaleFactor:sc })).newPage();
  page.on('pageerror', e => console.log('PAGEERR', e.message, (e.stack||'').split('\n')[1]));
  await page.goto('http://localhost:8766/vampire.html#test'); await page.waitForFunction(() => !document.getElementById('bStart').disabled, null, { timeout: 45000 });
  await page.evaluate(() => { const V=__VAMP,G=V.G; V.hold=1; V.setLevel(1); V.start(); G.told={mr:1,mf:1,steal:1,red:1,green:1,dry:1}; V.sim=(n,f)=>{ for(let i=0;i<n;i++){ G.life=100; f&&f(i); V.update(1/30); V.show(1/30); V.particles(1/30); V.cameraStep(1/30);} V.renderer.shadowMap.needsUpdate=true; V.render(); };
    V.clr=()=>{ for(const e of G.v) if(e.tag){e.tag.used=0;e.tag.s.visible=false;e.tag=null;} G.z.length=G.h.length=G.v.length=0; G.r.length=G.f.length=0; };
    V.near=(k,s,d,o)=>{ const m=G.me,f=[Math.sin(m.yaw),Math.cos(m.yaw)],p={x:m.p.x+f[0]*d+f[1]*s,z:m.p.z+f[1]*d-f[0]*s}; p.y=V.groundAt(p.x,p.z); const e=V.being(k,p,{yaw:m.yaw+3.1,mem:6,hp:8,off:0,hy:2.5,tilt:0,roll:0,vx:0,vy:0,vz:0,sc:1,st:'wait',led:[1,.36,.02],hack:0,mine:0,t:0,...o}); G[k].push(e); return e; }; });
  const shot = async (n,f)=>{ if(process.argv[3]&&!process.argv[3].includes(n[0])) return; const r=await page.evaluate(f); await page.screenshot({path:V+'s_'+tag+'_'+n+'.png'}); console.log(tag,n,JSON.stringify(r)||''); };
  await shot('hack', () => { const V=__VAMP,G=V.G; V.clr(); G.spawnT=9; V.sim(3); V.near('r',-.9,3.2,{yaw:G.me.yaw+2.2}); V.near('f',1.7,5.5); V.IN.use=1; V.sim(22,()=>{G.spawnT=9}); });
  await shot('guard', () => { const V=__VAMP,G=V.G; V.clr(); for(let i=0;i<4;i++) V.near('r',i-1.5,-2,{mine:1}); for(let i=0;i<4;i++) V.near('z',i*1.5-2,12,{tint:[1.2,1.1,1],hp:9}); const y=G.me.yaw; V.sim(52,()=>{G.spawnT=9; G.cam.yaw=y; G.cam.pitch=.3;}); });
  await shot('amb', () => { const V=__VAMP,G=V.G; V.clr(); const a=V.AMB.filter(a=>V.sees(a.bx,a.bz,a.bx-Math.sin(a.yaw)*9,a.bz-Math.cos(a.yaw)*9)&&V.free(V.nc(a.bx-Math.sin(a.yaw)*8),V.nc(a.bz-Math.cos(a.yaw)*8)))[2]; a.bags=6; const x=a.bx-Math.sin(a.yaw)*8, z=a.bz-Math.cos(a.yaw)*8; G.me.p={x,y:0,z}; G.me.yaw=G.cam.yaw=a.yaw; V.sim(3,()=>{G.spawnT=9}); const f=V.near('f',0,2,{mine:1,hy:0}); f.p.y=3; const v=V.near('v',2.6,8,{e:34,mem:0}); V.sim(80,()=>{G.spawnT=9;G.cam.yaw=a.yaw;}); return [f.st,f.bag,a.bags]; });
  await shot('roof', () => { const V=__VAMP,G=V.G; V.start(); G.told={mr:1,mf:1,fly:1,roof:1}; V.sim(2); const h=G.h.filter(h=>h.roof).sort((a,b)=>a.roof-b.roof)[0]; let q=0; for(let i=0;i<16;i++){ const a=i/16*6.283; let ok=1; for(let d=0;d<5;d+=.5) if(Math.abs(V.hAt(h.p.x+Math.sin(a)*d,h.p.z+Math.cos(a)*d)-h.roof)>.1) ok=0; if(ok) q=a; } G.me.p={x:h.p.x+Math.sin(q)*4.5,y:h.roof,z:h.p.z+Math.cos(q)*4.5}; G.me.yaw=G.cam.yaw=q+Math.PI; G.cam.y=h.roof; G.cam.pitch=.25; V.sim(14,()=>{G.cam.yaw=q+Math.PI;}); return [h.roof,G.h.filter(e=>e.roof).length]; });
  await b.close();
})();
