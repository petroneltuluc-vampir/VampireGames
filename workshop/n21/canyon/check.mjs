import {makeRace,LOOP} from '/home/user/vampiregames/racing/canyon.js';
let t=performance.now();const C=makeRace();const t1=performance.now()-t;t=performance.now();const L=C.sheets();const t2=performance.now()-t;
console.log('makeRace',t1.toFixed(0),'ms sheets',t2.toFixed(0),'ms',L.length,'sheets, vertices',L.reduce((a,q)=>a+q.n*q.m,0),'bad',L.filter(q=>q.P.some(v=>!isFinite(v))||q.L.some(v=>!(v>=0&&v<=1))).map(q=>q.name).join());
console.log('steps',(()=>{let a=9,b=0;for(let i=0;i<LOOP;i++){const j=(i+1)%LOOP,d=Math.hypot(C.X[i]-C.X[j],C.Z[i]-C.Z[j]);a=Math.min(a,d);b=Math.max(b,d)}return[a.toFixed(4),b.toFixed(4)]})(),'tightest',(1/Math.max(...C.K.map(Math.abs))).toFixed(1),'start',C.X[0],C.Z[0]);
let e=0;for(let s=0;s<LOOP;s+=7.3)for(const w of[-10,-4,0,5,9]){const p=C.point(s,w),q=C.loc(p[0],p[1]);const ds=Math.abs(((q.s-s+LOOP*1.5)%LOOP)-LOOP/2);if(ds>.25||Math.abs(q.w-w)>.2){e++;if(e<6)console.log('loc wrong at',s,w,q.s,q.w)}}
for(const F of C.forks){for(let s=F.s[0]+1;s<F.s[3];s+=3)for(const o of[-4,0,4]){const w=F.g*(C.side(F,s)+o),p=C.point(s,w),q=C.loc(p[0],p[1]);if(Math.abs(q.s-s)>.3||Math.abs(q.w-w)>.2){e++;console.log('loc wrong in the fork',s,w,q.s,q.w)}}console.log('island',F.a.toFixed(1),F.b.toFixed(1))}console.log('loc errors',e);
for(const c of C.cuts){console.log('cut',c.a,c.b,'metres',c.n,'saves',c.b-c.a-c.n);let m=9;for(const p of c.P)m=Math.min(m,C.free(...p));console.log('  smallest free space on it',m.toFixed(1))}
let m=99,at=0;for(let s=0;s<LOOP;s++){const f=C.free(C.X[s],C.Z[s]);if(f<m){m=f;at=s}}console.log('smallest free space on the course',m.toFixed(1),'at',at);
console.log('high',C.high.map(q=>q.map(v=>v.toFixed(1)).join(':')).join(' '),'crystals',C.crystals().length,'stones',C.stones().length,'boulders',C.boulders().length,'shrubs',C.shrubs().length);
const h=[];for(let s=0;s<LOOP;s+=30)h.push(s+':'+C.height(s).toFixed(1));console.log(h.join(' '));
