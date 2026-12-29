// a map of the course, drawn from the game itself: sky.js PORT OUT.png track [track ...]   (road, shortcuts, gates, decks, solid things, items)
const {chromium}=require('playwright'),fs=require('fs');const [,,port,out,...T]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const U=[];
for(const track of T){const c=await b.newContext({viewport:{width:320,height:200},serviceWorkers:'block'}),p=await c.newPage();await p.addInitScript(()=>{localStorage.setItem('flight-gfxV','3');localStorage.setItem('flight-gfxLevel','3');localStorage.setItem('flight-gfx','"high"')});
await p.goto('http://127.0.0.1:'+port+'/flight.html?track='+track,{waitUntil:'commit'});await p.waitForFunction(()=>window.__FLIGHT,null,{timeout:60000,polling:200});
U.push(await p.evaluate(t=>{const F=__FLIGHT,W=900,k=W/980,cv=document.createElement('canvas');cv.width=cv.height=W;const g=cv.getContext('2d'),P=(x,z)=>[W/2+x*k,W/2+z*k];g.fillStyle='#141a24';g.fillRect(0,0,W,W);
for(let x=-486;x<486;x+=3)for(let z=-486;z<486;z+=3){const d=F.trailDist(x,z);if(d<7.5){g.fillStyle=F.inCut&&F.inCut(x,z)?'#4a86d8':'#6b5a48';g.fillRect(...P(x,z),3*k+.6,3*k+.6)}}
g.fillStyle='rgba(120,210,140,.75)';if(F.COLL)for(const L of F.COLL.values())for(const [x,z,r] of L){g.beginPath();g.arc(...P(x,z),Math.max(.8,r*k),0,7);g.fill()}
for(const D of F.DECKS){g.strokeStyle='#ffa030';g.lineWidth=D.hw*2*k;g.beginPath();for(const q of D.P)g.lineTo(...P(q.x,q.z));g.stroke()}
g.fillStyle='#fff';g.font='11px sans-serif';for(const G of F.LAP_GATES){const x=F.PATH_X[G.i],z=F.PATH_Z[G.i],nx=-F.PATH_TZ[G.i],nz=F.PATH_TX[G.i];g.strokeStyle='#fff';g.lineWidth=2;g.beginPath();g.moveTo(...P(x+nx*8,z+nz*8));g.lineTo(...P(x-nx*8,z-nz*8));g.stroke();const q=P(x+nx*15,z+nz*15);g.fillText(G.i,q[0]-8,q[1]+4)}
g.fillStyle='#ffe95a';for(const h of F.HIGH){const q=P(h.at[0],h.at[2]);g.beginPath();g.arc(q[0],q[1],4,0,7);g.fill()}
for(const s of F.STATUES||[]){g.fillStyle='#d080ff';const q=P(s.x,s.z);g.fillText(s.name,q[0]-16,q[1])}
g.fillStyle='#fff';g.font='18px sans-serif';g.fillText(t+'  '+F.LOOP+' m',12,24);return cv.toDataURL('image/png')},track));await c.close()}
const p=await b.newPage();const n=U.length,w=n>1?2:1;await p.setViewportSize({width:900*w,height:900*Math.ceil(n/w)});await p.setContent('<body style="margin:0;display:grid;grid-template-columns:repeat('+w+',900px)">'+U.map(u=>'<img src="'+u+'">').join(''));await p.waitForTimeout(200);await p.screenshot({path:out});await b.close()})().catch(x=>{console.log('FAIL',x.message.slice(0,900));process.exit(1)});
