// look.js TAG LEVEL views…   view = ship,along,across,up,lookAlong,lookAcross,lookUp  or p,idx (as the player sees it)
const {open}=require(process.env.S+'/seq/common.js');const [,,tag,lv,...V]=process.argv;(async()=>{const {b,e,p}=await open('?track=dust',{viewport:{width:800,height:420},deviceScaleFactor:+(process.env.D||1)},new Function(`localStorage.setItem('flight-gfxLevel','${lv}');localStorage.setItem('flight-cam','"${process.env.C||'low'}"');localStorage.setItem('flight-gfx','"${+lv<2?'high':'low'}"')`));
p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,1500))});
await p.evaluate(()=>{window.requestAnimationFrame=()=>0;document.getElementById('bStart').click()});await p.waitForTimeout(200);let n=0;
for(const v of V){const r=await p.evaluate(([v,lv])=>{const F=__FLIGHT,S=F.S,q=v.split(',');F.setLevel(lv);document.getElementById('hud').style.display='none';let i;const C=F.camera;
 if(q[0]==='p')i=+q[1];else{const s=F.SHIPS[+q[0]];let bd=1e9;for(let k=0;k<F.LOOP;k++){const d=Math.hypot(F.PATH_X[k]-s.x-s.tx*(+q[1]+14),F.PATH_Z[k]-s.z-s.tz*(+q[1]+14));if(d<bd){bd=d;i=k}}}
 S.state='fly';S.count=0;S.v=31;S.idx=i;const yaw=Math.atan2(F.PATH_TX[i],F.PATH_TZ[i]);for(let k=0;k<25;k++){S.x=F.PATH_X[i];S.z=F.PATH_Z[i];S.yaw=yaw;S.invuln=9;F.step(1/60)}S.x=F.PATH_X[i];S.z=F.PATH_Z[i];S.yaw=yaw;S.invuln=0;S.bank=0;F.snapCamera();for(let k=0;k<20;k++)F.visuals(.05,1000);
 if(q[0]!=='p'){const s=F.SHIPS[+q[0]],P=(u,w,y)=>[s.x+s.tx*u-s.tz*w,s.y+y,s.z+s.tz*u+s.tx*w];C.position.set(...P(+q[1],+q[2],+q[3]));C.up.set(0,1,0);C.lookAt(...P(+q[4],+q[5],+q[6]));C.updateMatrixWorld();for(const w of F.WRECKS){w.g.visible=w.ink.visible=true}}
 F.renderer.shadowMap.needsUpdate=true;F.render();const n=F.info();window.__u=document.getElementById('c').toDataURL('image/png');return 'LOOP '+F.LOOP+' tris '+n.triangles+' calls '+n.calls},[v,+lv]);console.log(v,r);
 require('fs').writeFileSync(`dust/${tag}-${n++}.png`,Buffer.from((await p.evaluate(()=>window.__u)).split(',')[1],'base64'))}
console.log(e.slice(0,3));await b.close()})().catch(e=>console.log('FAIL',e.message.slice(0,900)));
