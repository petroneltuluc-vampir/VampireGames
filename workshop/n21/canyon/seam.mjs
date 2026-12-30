import {makeRace} from '/home/user/vampiregames/racing/canyon.js';
const C=makeRace(),L=C.sheets().filter(q=>q.name==='tower'&&q.m===25);
for(const q of L){let mx=0,at=0;for(let j=0;j<q.m;j++)for(let c=0;c<3;c++){const d=Math.abs(q.P[j*3+c]-q.P[((q.n-1)*q.m+j)*3+c]);if(d>mx){mx=d;at=j}}console.log('n',q.n,'largest gap of the seam',mx,'row',at, 'x', q.P[at*3], q.P[((q.n-1)*q.m+at)*3]);}
