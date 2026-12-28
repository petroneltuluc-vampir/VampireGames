import {makeRace} from './canyon.js';
const C=makeRace();
for(let s=1530;s<=1590;s+=5){const l=[];for(const w of [-14,-12,-10,-8,-6,-4,-2,0,2,4,6,8,10,12,14])l.push(C.floor(s,w).toFixed(1));console.log(s,'wide',C.wide(s,0).toFixed(1),C.wide(s,1).toFixed(1),'floor',l.join(' '))}
console.log('boulders near',C.boulders().filter(b=>b[4]>1540&&b[4]<1600).map(b=>b.map(v=>+v.toFixed(1)).join('/')).join(' | '));
console.log('towers',C.towers.filter(t=>t.s>1500&&t.s<1640).map(t=>[t.s,t.w,t.r].map(v=>v.toFixed(1)).join('/')).join(' | '));
// the floor just before each cliff
for(const L of C.lips){const o=[];for(let s=L-12;s<L+6;s+=1)o.push(s+':'+C.floor(s,0).toFixed(2));console.log('lip',L,o.join(' '))}
