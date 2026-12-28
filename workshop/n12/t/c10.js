// where is clue i of night n, what stands around it, and does the way field lead there?  c10.js n i
const { chromium } = require('playwright'); const [,,n='3',i='10']=process.argv;
(async()=>{ const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}); const p=await (await b.newContext({viewport:{width:360,height:640},serviceWorkers:'block'})).newPage(); p.on('pageerror',e=>console.log('PAGEERR',e.message));
 await p.goto('http://localhost:8768/vampire.html#test'); await p.waitForFunction(()=>!document.getElementById('bStart').disabled,null,{timeout:45000});
 console.log(await p.evaluate(([n,i])=>{ const V=__VAMP; V.hold=1; V.ST.n=n; V.ST.max=n; V.ST.s=n===3?1:0; V.storyGo(); const l=V.clueSpots(), c=l[i]; const o=[]; l.forEach((c,k)=>{ const F=V.field(c.x,c.z); const h=V.places().home; o.push([k,c.x.toFixed(1),c.y.toFixed(1),c.z.toFixed(1),'hAt '+(V.hAt(c.x,c.z)?'roof':'street'),'free '+V.free(V.nc(c.x),V.nc(c.z)), 'floor '+V.floorAt?.(c.x,c.z,99)?.toFixed?.(2)].join(' ')); }); return o.join('\n'); },[+n,+i]));
 await b.close(); })();
