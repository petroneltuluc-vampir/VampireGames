// pictures along a track: laps.js TRACK steps... (30 per second); full look
const {open}=require('./common.js');const [,,t,...ks]=process.argv;(async()=>{const {b,e,p}=await open('?track='+t,{viewport:{width:844,height:390},deviceScaleFactor:1.6},()=>{localStorage.setItem('flight-gfxLevel','1');localStorage.setItem('flight-gfx','"high"');localStorage.setItem('flight-cam','"high"');localStorage.setItem('flight-bots','2');localStorage.setItem('flight-laps','1')});
await p.evaluate(()=>{window.requestAnimationFrame=()=>0;document.getElementById('bStart').click()});await p.waitForTimeout(300);
await p.evaluate(()=>{window.__k=0;__FLIGHT.S.count=.01});
for(const k of ks.map(Number)){await p.evaluate(k=>{const F=__FLIGHT,S=F.S;F.setLevel(1);for(;window.__k<k;window.__k++){const j=window.__k;if(S.state==='fly'&&j%3===0&&F.PATH_X&&!location.search.includes('open')){let i=S.idx+22;const a=Math.atan2(F.PATH_X[i]-S.x,F.PATH_Z[i]-S.z)-S.yaw;S.yaw+=Math.atan2(Math.sin(a),Math.cos(a))*.35}S.invuln=1;F.step(1/30);F.racersStep(1/30,j*33)}
for(let q=0;q<6;q++){F.visuals(.05,k*33);F.racersDraw(.05,k*33)}F.render()},k).catch(x=>console.log(x.message.slice(0,300)));
await p.evaluate(()=>{const F=__FLIGHT;F.render();window.__u=document.getElementById('c').toDataURL('image/png')});require('fs').writeFileSync(`h-${t}-${k}.png`,Buffer.from((await p.evaluate(()=>window.__u)).split(',')[1],'base64'))}
console.log(t,e.slice(0,3));await b.close()})().catch(e=>console.log('FAIL',e.message.slice(0,600)));
