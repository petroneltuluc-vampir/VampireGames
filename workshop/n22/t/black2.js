// does a tree type look black in the very first picture in which it appears?
const {open}=require(process.env.S+'/seq/common.js');(async()=>{const {b,e,p}=await open('?track=forest-race',{viewport:{width:700,height:340},deviceScaleFactor:1},`localStorage.setItem('flight-gfxLevel','1');localStorage.setItem('flight-gfx','"high"');localStorage.setItem('flight-bots','0');localStorage.setItem('flight-car','"bike"');localStorage.setItem('flight-who','"vlad"')`);
await p.evaluate(()=>{window.requestAnimationFrame=()=>0;__FLIGHT.setLevel(1);document.getElementById('bStart').click()});await p.waitForTimeout(400);
for(const q of [465,1385,480,1400,230,1650,900,2000])console.log(q,await p.evaluate(q=>{const F=__FLIGHT,S=F.S;S.state='fly';const gl=F.renderer.getContext(),w=gl.drawingBufferWidth,h=gl.drawingBufferHeight,a=new Uint8Array(w*h*4);
const shot=()=>{F.render();gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,a);let n=0;for(let y=h>>1;y<h;y++)for(let x=0;x<w;x++){const k=(y*w+x)*4;if(a[k]<12&&a[k+1]<12&&a[k+2]<12)n++}return n};
const inst=()=>{const L=[];F.scene.traverse(o=>{if(o.isInstancedMesh)L.push([o.uuid,o.visible?o.count:0,o.material.type+' '+o.geometry.attributes.position.count])});return L};
window.USED||=new Set();const before=new Map(inst().map(([u,c])=>[u,c]));
S.x=F.PATH_X[q];S.z=F.PATH_Z[q];S.yaw=Math.atan2(F.PATH_TX[q],F.PATH_TZ[q]);S.idx=q;S.v=34;S.y=F.topY(S.x,S.z)+2;S.air=false;S.fy=null;F.snapCamera();const now=performance.now();for(let k=0;k<6;k++)F.visuals(.05,now+k*50);
const n1=shot(),fresh=inst().filter(([u,c])=>c>0&&!before.get(u)),never=fresh.filter(([u])=>!USED.has(u));for(const [u,c] of inst())if(c>0)USED.add(u);const n2=shot();
return 'black first '+n1+' second '+n2+' | fresh '+fresh.map(f=>f[1]+'x '+f[2]).join('; ')+' | never before '+never.length},q));
console.log('errors',e.slice(0,3));await b.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,900));process.exit(1)});
