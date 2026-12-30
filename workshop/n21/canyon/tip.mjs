import {makeRace} from '/home/user/vampiregames/racing/canyon.js';
const C=makeRace(),L=C.sheets().filter(q=>q.name==='tower'&&q.m===25);
for(const q of L){console.log('columns',q.n);for(const j of[0,8,18]){const r=[];for(const i of[q.n-5,q.n-4,q.n-3,q.n-2,q.n-1,0,1,2,3,4]){const k=(i*q.m+j)*3,o=C.loc(q.P[k],q.P[k+2]);r.push(i+': s '+o.s.toFixed(1)+' w '+o.w.toFixed(2))}console.log(' row',j,r.join(' | '))}}
