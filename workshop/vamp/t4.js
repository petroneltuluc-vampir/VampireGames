const { chromium } = require('playwright'); const V=__dirname+'/';
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
  const ctx=await b.newContext({ viewport: { width: 850, height: 390 }, serviceWorkers:'block', hasTouch:true, isMobile:true }); const page = await ctx.newPage(); const cdp=await ctx.newCDPSession(page);
  page.on('pageerror', e => console.log('PAGEERR', e.message, (e.stack||'').split('\n')[1])); page.on('console', m => { if (m.type()=='error') console.log(m.text()); });
  await page.goto('http://localhost:8766/vampire.html#test'); await page.waitForFunction(() => !document.getElementById('bStart').disabled, null, { timeout: 45000 });
  await page.waitForTimeout(300); await page.screenshot({path:V+'q_menu.png'}); console.log('scroll', await page.evaluate(()=>{const m=document.getElementById('menu');return m.scrollHeight+'/'+m.clientHeight}));
  await page.tap('#bStart'); await page.waitForTimeout(500); const pos=()=>page.evaluate(()=>{const G=__VAMP.G;return [G.mode,G.me.p.x.toFixed(1),G.me.p.y.toFixed(1),G.me.p.z.toFixed(1),G.cam.yaw.toFixed(2),!!G.me.bat,Math.floor(G.energy)].join(' ')}); console.log(await pos());
  const T=(type,pts)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:pts}); await T('touchStart',[{x:110,y:280,id:1}]); await T('touchMove',[{x:110,y:215,id:1}]); await page.waitForTimeout(1500); console.log('run', await pos());
  await T('touchStart',[{x:110,y:215,id:1},{x:600,y:150,id:2}]); await T('touchMove',[{x:110,y:215,id:1},{x:680,y:150,id:2}]); await page.waitForTimeout(200); console.log('look', await pos()); await T('touchEnd',[{x:110,y:215,id:1}]);
  const f=await page.locator('#bFly').boundingBox(); await T('touchStart',[{x:110,y:215,id:1},{x:f.x+40,y:f.y+40,id:3}]); await T('touchEnd',[{x:110,y:215,id:1}]); await page.waitForTimeout(1800); console.log('fly', await pos()); await page.screenshot({path:V+'q_fly.png'});
  await T('touchEnd',[]); await page.tap('#bFly'); await page.waitForTimeout(1500); console.log('land', await pos());
  await page.tap('#bHit'); await page.waitForTimeout(100); await page.evaluate(()=>{const V=__VAMP;V.hold=1;V.IN.hit=.2;V.G.me.cd=0;V.G.h.length=0;for(let i=0;i<4;i++){V.update(.03);V.show(.03);V.cameraStep(.03)}V.render()}); await page.screenshot({path:V+'q_claw.png'}); await page.evaluate(()=>{__VAMP.hold=0});
  await page.tap('#bPause'); console.log('pause', await pos()); await page.tap('#bGoOn'); await page.waitForTimeout(300); console.log('goon', await pos());
  await page.evaluate(()=>{__VAMP.G.life=.01;const V=__VAMP,m=V.G.me;m.safe=0;m.calm=0;for(let i=0;i<4;i++){const e=V.being('z',{x:m.p.x+.8,z:m.p.z+i*.2,y:m.p.y},{hp:5,mem:6,tint:[.6,.5,.4]});V.G.z.push(e);}}); await page.waitForTimeout(6500); console.log('dead', await pos()); await page.screenshot({path:V+'q_over.png'});
  await page.tap('#bAgain'); await page.waitForTimeout(300); console.log('again', await pos()); await b.close();
})();
