// how long is each course, how big is each world, how long does it take to load: size.js PORT track [track ...]
const {chromium}=require('playwright');const [,,port,...T]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--js-flags=--expose-gc','--enable-precise-memory-info']});
for(const t of T){const c=await b.newContext({viewport:{width:480,height:240},serviceWorkers:'block'}),p=await c.newPage(),e=[];p.on('pageerror',x=>e.push(x.message));
await p.addInitScript(()=>{localStorage.setItem('flight-gfxV','3');localStorage.setItem('flight-gfxLevel','3');localStorage.setItem('flight-gfx','"high"')});
const t0=Date.now();await p.goto('http://127.0.0.1:'+port+'/flight.html?track='+t,{waitUntil:'commit'});await p.waitForFunction(()=>window.__FLIGHT,null,{timeout:45000,polling:200});const ms=Date.now()-t0;
console.log(t.padEnd(16),JSON.stringify(await p.evaluate(()=>{const F=__FLIGHT;window.gc&&gc();let maxR=0,minR=1e9,x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;for(let i=0;i<F.LOOP;i++){const x=F.PATH_X[i],z=F.PATH_Z[i],r=Math.hypot(x,z);maxR=Math.max(maxR,r);minR=Math.min(minR,r);x0=Math.min(x0,x);x1=Math.max(x1,x);z0=Math.min(z0,z);z1=Math.max(z1,z)}
// how hard the bends are: turn over 20 m, in degrees
const turn=[];for(let i=0;i<F.LOOP;i+=5){const j=(i+20)%F.LOOP,a=Math.atan2(F.PATH_TX[j],F.PATH_TZ[j])-Math.atan2(F.PATH_TX[i],F.PATH_TZ[i]);turn.push(Math.abs(Math.atan2(Math.sin(a),Math.cos(a)))*57.3)}turn.sort((a,b)=>a-b);
let tri=0,verts=0;F.scene.traverse(o=>{if(o.geometry){const n=o.geometry.attributes.position?.count||0;verts+=n}});
return{loop:F.LOOP,gates:F.LAP_GATES.length,decks:F.DECKS.length,high:F.HIGH.length,caps:F.CAPS.length,r:[minR,maxR].map(Math.round),box:[x0,x1,z0,z1].map(Math.round),turn20:{half:+turn[turn.length>>1].toFixed(1),p90:+turn[turn.length*.9|0].toFixed(1),max:+turn[turn.length-1].toFixed(1)},heapMB:Math.round(performance.memory.usedJSHeapSize/1e6),verts:Math.round(verts/1000)+'k',textures:F.renderer.info.memory.textures,geos:F.renderer.info.memory.geometries}})),'load',ms,'ms',e.slice(0,2).join(' | '));await c.close()}
await b.close()})().catch(x=>{console.log('FAIL',x.message.slice(0,600));process.exit(1)});
