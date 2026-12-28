const {open}=require('./common.js');const [,,bots,laps,mins,park]=process.argv;(async()=>{const {b,e,p}=await open('?track=forest',{viewport:{width:500,height:300}},()=>{localStorage.setItem('flight-gfxLevel','4');localStorage.setItem('flight-gfx','"low"')});
await p.evaluate(([bots,laps])=>{localStorage.setItem('flight-bots-flag',bots);localStorage.setItem('flight-flags',laps);window.requestAnimationFrame=()=>0;document.getElementById('bStart').click()},[bots,laps]);await p.waitForTimeout(400);
let done=0;for(let m=0;m<+mins*2&&!done;m++){const r=await p.evaluate(([park])=>{const F=__FLIGHT,S=F.S,log=[];let now=window.__n||1000;const msg=document.getElementById('msg');window.__m=window.__m||'';
for(let k=0;k<30*30;k++){now+=33;if(park){S.x=0;S.z=360;S.v=0;S.invuln=9;if(S.state==='count'){S.count=0}}
else{const a=+(document.getElementById('arrow').style.transform.match(/-?[\d.]+(?=deg)/)||[0])[0]*Math.PI/180;const w=Math.atan2(Math.sin(a),Math.cos(a));let best=0,bs=-1e9;for(const o of [0,.2,-.2,.45,-.45,.8,-.8,1.2,-1.2]){let cl=0;for(let d=4;d<=44;d+=4){const y=S.yaw-o;if(F.collide(S.x+Math.sin(y)*d,S.z+Math.cos(y)*d,2)<0)break;cl=d}const s=cl*2-Math.abs(o-w)*22;if(s>bs){bs=s;best=o}}
F.IN.keys={d:best>.1,a:best<-.1,arrowdown:Math.abs(w)>1,arrowup:Math.abs(w)<.3&&best===0};if(k%40===0&&F.ITEMS.have[0])F.fire(0)}
F.step(1/30);F.racersStep(1/30,now);if(k%4===0){F.visuals(.13,now);F.racersDraw(.13,now)}
const t=msg.firstChild&&msg.classList.contains('on')?msg.textContent:'';if(t!==window.__m){window.__m=t;if(/flag/i.test(t))log.push(Math.round(S.t)+' '+t)}if(S.state==='done'){break}}window.__n=now;return {log,sc:F.CT.score,st:JSON.stringify(F.CT.st),t:Math.round(S.t),done:S.state==='done',cr:[S.crashes,...F.RACE.list.filter(r=>!r.me).map(r=>r.name+r.team+':'+r.crashes+'/'+r.hits)].join(' ')}},[+park||0]);
console.log(r.t,r.sc.join(':'),r.st,r.cr);if(!park||m<2)console.log('  '+r.log.join('\n  '));done=r.done}
if(done){await p.waitForTimeout(1800);console.log(await p.evaluate(()=>document.getElementById('done').innerText))}
console.log(e.slice(0,4));await b.close()})().catch(e=>console.log('FAIL',e.message.slice(0,600)));
