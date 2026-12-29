// how heavy is each wreck, and what is drawn along the course: ships.js PORT track
const {chromium}=require('playwright');const [,,port,track='dust-race',lv='1']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const c=await b.newContext({viewport:{width:480,height:240},serviceWorkers:'block'}),p=await c.newPage();p.on('pageerror',x=>console.log('ERR',x.message));
await p.addInitScript(l=>{localStorage.setItem('flight-gfxV','3');localStorage.setItem('flight-gfxLevel',l);localStorage.setItem('flight-gfx','"high"')},lv);
await p.goto('http://127.0.0.1:'+port+'/flight.html?track='+track,{waitUntil:'commit'});await p.waitForFunction(()=>window.__FLIGHT,null,{timeout:45000,polling:200});
console.log(track,JSON.stringify(await p.evaluate(async lv=>{const F=__FLIGHT,o={};for(const w of F.WRECKS){let n=0,k=0,f=0;w.g.traverse(m=>{if(m.isMesh){const c=m.geometry.attributes.position.count/3;n+=c;if(w.ink===m)k=c;}});w.fine.traverse(m=>{if(m.isMesh)f+=m.geometry.attributes.position.count/3});o[w.s.name]={tri:n|0,ink:k|0,fine:f|0}}
F.setLevel(+lv);F.renderer.setAnimationLoop(null);const L=[];F.start&&0;
for(let i=20;i<F.LOOP;i+=Math.floor(F.LOOP/24)){const x=F.PATH_X[i],z=F.PATH_Z[i],y=F.groundH(x,z);Object.assign(F.S,{x,z,y:y+2,idx:i,yaw:Math.atan2(F.PATH_TX[i],F.PATH_TZ[i]),v:30,state:'fly',air:false,deck:null,fy:null});F.snapCamera();F.visuals(1/60);F.renderer.info.autoReset=false;F.renderer.info.reset();F.render();const r=F.info();L.push([i,Math.round(r.triangles/1000),r.calls])}
return{ships:o,'at: thousand triangles, calls':L.map(l=>l.join(':')).join(' '),meanTri:Math.round(L.reduce((a,l)=>a+l[1],0)/L.length),maxTri:Math.max(...L.map(l=>l[1])),meanCalls:Math.round(L.reduce((a,l)=>a+l[2],0)/L.length)}},lv),null,1));await b.close()})().catch(x=>{console.log('FAIL',x.message.slice(0,700));process.exit(1)});
