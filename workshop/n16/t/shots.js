// shots.js track car:who ... : each ship fires; a picture from behind with its shots in the air (phone, sharp)
const {open}=require('/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/seq/common.js');const O='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n16/g/';const [,,track,...L]=process.argv;(async()=>{const {b,e,p}=await open('?track='+track,{viewport:{width:760,height:360},deviceScaleFactor:2,hasTouch:true,isMobile:true},`localStorage.setItem('flight-gfxLevel','1');localStorage.setItem('flight-gfx','"high"');localStorage.setItem('flight-bots','3');localStorage.setItem('flight-bots-flag','3')`);
await p.evaluate(()=>{window.requestAnimationFrame=()=>0});
for(const l of L){const [car,who]=l.split(':');await p.evaluate(([car,who])=>{const F=__FLIGHT;F.ME.car=car;F.ME.who=who;document.getElementById('bStart').click()},[car,who]);await p.waitForTimeout(500);
console.log(l,await p.evaluate(()=>{const F=__FLIGHT,S=F.S;S.state='fly';F.RACE.started=true;document.getElementById('msg').classList.remove('on');const i=260,yaw=Math.atan2(F.PATH_TX[i]||0,F.PATH_TZ[i]||1);const flag=F.MODE==='flag';if(!flag){S.x=F.PATH_X[i];S.z=F.PATH_Z[i];S.yaw=yaw;S.idx=i}S.y=F.groundH(S.x,S.z)+2;S.v=30;S.invuln=0;
for(const r of F.RACE.list)if(!r.me){r.x=r.dx=S.x+Math.sin(S.yaw)*400;r.z=r.dz=S.z+Math.cos(S.yaw)*400;r.crash=false;r.useT=99}
F.snapCamera();F.GUN.bolts.length=0;const now=performance.now();const me=F.RACE.list.find(r=>r.me);
for(let k=0;k<6;k++){F.shoot&&F.shoot(me);F.lasersStep&&F.lasersStep(.055)}
for(let k=0;k<4;k++)F.visuals(.03,now+k*30);F.racersDraw(0.0001,now);F.lasersDraw&&F.lasersDraw();F.render();return 'bolts '+F.GUN.bolts.length+' '+(F.GUN.bolts[0]||{}).ammo+' has '+['shoot','lasersStep','lasersDraw'].filter(k=>F[k]).join()}));
await p.waitForTimeout(80);await p.screenshot({path:O+track+'-'+car+'.png'})}
console.log('errors',e.slice(0,4));await b.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1)});
