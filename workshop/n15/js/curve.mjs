import {makeRace} from './canyon.js';
const C=makeRace();const N=C.X.length;
// tightest places: radius over 10 m, and the sagitta of the chord a computer player drives (30 m ahead)
const L=[];for(let i=0;i<N;i++){const a=(i+5)%N,b=(i-5+N)%N;let d=Math.atan2(C.TX[a],C.TZ[a])-Math.atan2(C.TX[b],C.TZ[b]);d=Math.atan2(Math.sin(d),Math.cos(d));L.push(Math.abs(d)/10)}
const top=[];for(let i=0;i<N;i++){if(L[i]===Math.max(...Array.from({length:61},(_,k)=>L[(i-30+k+N)%N])))top.push([i,1/L[i]])}
console.log('tightest curves (s radius):',top.sort((a,b)=>a[1]-b[1]).slice(0,16).map(([i,r])=>i+' '+r.toFixed(0)).join(' | '));
for(let s=1535;s<=1600;s+=5)console.log(s,'dir',(Math.atan2(C.TX[s],C.TZ[s])*57.3).toFixed(0),'R',(1/L[s]).toFixed(0));
