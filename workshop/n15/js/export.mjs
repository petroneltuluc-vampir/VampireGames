// all surfaces and crystals of the race for the light workshop
import {makeRace,SUN,LOOP} from '/home/user/wizard-repo/racing/canyon.js'; import fs from 'fs';
const C=makeRace(),L=C.sheets(),H=[],B=[];let o=0;const put=a=>{const b=Buffer.from(a.buffer,a.byteOffset,a.byteLength);B.push(b);const r=[o,a.length];o+=b.length;return r};
for(const q of L){const I=[];for(let i=0;i<q.n-1;i++){if(q.skip&&q.skip[i+1])continue;for(let j=0;j<q.m-1;j++){const a=i*q.m+j,b=a+q.m;I.push(q.flip?[a,b,a+1,b,b+1,a+1]:[a,a+1,b,b,a+1,b+1])}}H.push({name:q.name,n:q.n,m:q.m,kind:q.kind,P:put(q.P),L:put(q.L),C:put(new Float32Array(q.C)),I:put(new Int32Array(I.flat()))})}
fs.writeFileSync(process.argv[2]+'.bin',Buffer.concat(B));fs.writeFileSync(process.argv[2]+'.json',JSON.stringify({sheets:H,sun:SUN,crystals:C.crystals().map(q=>[q.x,q.y,q.z,q.size,q.yaw,q.tilt,q.hue])}));console.log('exported',L.length,'sheets',(o/1e6).toFixed(1),'MB');
