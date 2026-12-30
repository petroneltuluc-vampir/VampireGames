import {makeRace,LOOP} from '/home/user/vampiregames/racing/canyon.js'; import fs from 'fs';
const C=makeRace(),o={LOOP,X:[...C.X],Z:[...C.Z],K:[...C.K],WL:[],WR:[],H:[],top:[],stepL:[],stepR:[],topL:[]};
for(let s=0;s<LOOP;s++){o.WL.push(C.wide(s,0));o.WR.push(C.wide(s,1));o.H.push(C.height(s));const a=C.look(s,0),b=C.look(s,1);o.stepL.push(a.step+(a.led-a.H)*a.lean*.5+(a.top-a.led)*a.lean+a.W);o.stepR.push(b.step+(b.led-b.H)*b.lean*.5+(b.top-b.led)*b.lean+b.W)}
fs.writeFileSync(process.argv[2],JSON.stringify(o));console.log(LOOP,Math.min(...o.X),Math.max(...o.X),Math.min(...o.Z),Math.max(...o.Z),'rim',Math.max(...o.stepL),Math.max(...o.stepR));
