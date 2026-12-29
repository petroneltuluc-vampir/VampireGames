const {open}=require(process.env.S+'/seq/common.js');(async()=>{const {b,e,p}=await open('?track=forest-race',{viewport:{width:500,height:240},deviceScaleFactor:1},`localStorage.setItem('flight-gfxLevel','1');localStorage.setItem('flight-gfx','"high"');localStorage.setItem('flight-bots','0');localStorage.setItem('flight-car','"bike"');localStorage.setItem('flight-who','"vlad"')`);
await p.evaluate(()=>{window.requestAnimationFrame=()=>0;__FLIGHT.setLevel(1);document.getElementById('bStart').click()});await p.waitForTimeout(400);
console.log(await p.evaluate(()=>{const F=__FLIGHT,S=F.S,out=[],T0=performance.now();S.state='fly';const gl=F.renderer.getContext(),w=gl.drawingBufferWidth,h=gl.drawingBufferHeight,a=new Uint8Array(w*h*4);
const shot=()=>{F.render();gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,a);let n=0;for(let y=h>>1;y<h;y++)for(let x=0;x<w;x++){const k=(y*w+x)*4;if(a[k]<12&&a[k+1]<12&&a[k+2]<12)n++}return n};
const place=q=>{S.x=F.PATH_X[q];S.z=F.PATH_Z[q];S.yaw=Math.atan2(F.PATH_TX[q],F.PATH_TZ[q]);S.idx=q;S.v=34;S.y=F.topY(S.x,S.z)+2;S.air=false;S.fy=null;F.snapCamera();F.visuals(.05,performance.now())};
place(480);shot();shot();place(1400);out.push('plain: '+shot()+' then '+shot());
place(480);shot();shot();place(1400);F.renderer.shadowMap.needsUpdate=false;out.push('again: '+shot()+' then '+shot());
const I=[];F.scene.traverse(o=>{if(o.isInstancedMesh&&o.visible&&o.count>0)I.push(o)});
for(const o of I){if(performance.now()-T0>45000){out.push('time is up');break}place(480);shot();shot();place(1400);o.visible=false;const n=shot();o.visible=true;if(n<200)out.push('hidden '+o.material.type+' '+o.geometry.attributes.position.count+' count '+o.count+' ink '+(o.material.customProgramCacheKey?.()||'').slice(0,30)+' -> '+n)}
return out.join('\n')}));
console.log('errors',e.slice(0,3));await b.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,900));process.exit(1)});
