const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
  const page = await (await b.newContext({ viewport: { width: 300, height: 200 }, serviceWorkers:'block' })).newPage();
  page.on('pageerror', e => console.log('PAGEERR', e.message, (e.stack||'').split('\n')[1]));
  await page.goto('http://localhost:8766/vampire.html#test'); await page.waitForFunction(() => !document.getElementById('bStart').disabled, null, { timeout: 45000 });
  const r = await page.evaluate(async ([diff,runs,process_argv,lazy]) => { const V=__VAMP,G=V.G,NW=V.NW; V.hold=1; G.diff=diff; const out=[]; const W=NW*NW, prev=new Int32Array(W);
    const path=(p,q)=>{ const s=V.nc(p.z)*NW+V.nc(p.x), t=V.nc(q.z)*NW+V.nc(q.x); prev.fill(-1); const Q=[t]; prev[t]=t; for(let a=0;a<Q.length&&a<20000;a++){ const k=Q[a]; if(k===s) break; for(const d of [1,-1,NW,-NW]) if(V.FREE[k+d]&&prev[k+d]<0){ prev[k+d]=k; Q.push(k+d);} } let k=s; if(prev[k]<0) return null; for(let i=0;i<3;i++) k=prev[k]; return {x:(k%NW+.5)*1.5-V.edge,z:(Math.floor(k/NW)+.5)*1.5-V.edge}; };
    for(let n=0;n<runs;n++){ V.start(); const m=G.me; let nan=0,stuck=0,last={x:m.p.x,z:m.p.z},maxZ=0,wp=null,T0=performance.now(),inwall=0,badN=0; const curve=[];
      for(let i=0;i<30*600&&G.mode==='play'&&performance.now()-T0<(+process_argv);i++){ const E=Math.floor(G.energy); 
        const prey=[...G.h.filter(h=>!h.roof),...G.v.filter(e=>e.e<E)].sort((a,b)=>V.dist(a.p,m.p)-V.dist(b.p,m.p))[0]; const threat=[...G.z.filter(e=>e.mem>0),...G.v.filter(e=>e.e>=E&&e.mem>0)].filter(e=>e.d<7);
        if(i%6===0&&prey) wp=path(m.p,prey.p)||prey.p; G.cam.yaw=0; let q=wp; if(prey&&V.dist(prey.p,m.p)<4) q=prey.p; if(q){ const dx=q.x-m.p.x,dz=q.z-m.p.z,l=Math.hypot(dx,dz)||1; V.IN.x=-dx/l; V.IN.y=dz/l; }
        if(prey&&V.dist(prey.p,m.p)<4.5&&!m.bite) V.IN.hit=.1; else if(!lazy&&threat.some(e=>e.d<2.6)) V.IN.hit=.1;
        if(!m.bat&&(!lazy&&(G.life<45&&threat.length||threat.length>3))&&G.energy>35) V.IN.fly=1; else if(m.bat&&!G.z.some(e=>e.d<14&&e.mem>0)&&(m.ft=(m.ft||0)+1)>60){ V.IN.fly=1; m.ft=0; }
        if(!m.bite&&!V.use()){ const u=V.pickUse(); if(u) V.IN.use=1; } V.update(1/30); if(!(m.p.x===m.p.x&&G.energy===G.energy)) nan++; if(i%60===0){ if(!m.bat&&V.dist(m.p,last)<.5) stuck++; last={x:m.p.x,z:m.p.z}; for(const e of [...G.z,...G.h,...G.v,...G.r]){ badN++; if(V.hAt(e.p.x,e.p.z)>e.p.y+1) inwall++; } maxZ=Math.max(maxZ,G.z.length);} if(i%900===0) curve.push(E); }
      out.push({px:m.p.x.toFixed(1),py:m.p.y.toFixed(1),pz:m.p.z.toFixed(1),fr:V.FREE[V.nc(m.p.z)*NW+V.nc(m.p.x)],pr:stuck>20&&(()=>{const e=[...G.h,...G.v.filter(e=>e.e<G.energy)].sort((a,b)=>a.d-b.d)[0];return e&&[e.k,e.p.x.toFixed(1),e.p.y.toFixed(1),e.p.z.toFixed(1),e.held,e.d.toFixed(1),!!path(m.p,e.p)]})(),t:Math.round(G.t),mode:G.mode,top:Math.floor(G.top),life:Math.round(G.life),...G.stats,flyT:Math.round(G.stats.flyT),nan,stuck,inwall,badN,maxZ,curve:curve.join(',')}); if(G.mode==='play') G.mode='menu'; }
    return out; }, [process.argv[2]||'normal', +(process.argv[3]||5),process.argv[4]||6000,!!process.argv[5]]);
  r.forEach(x=>console.log(process.argv[2], JSON.stringify(x))); await b.close();
})();
