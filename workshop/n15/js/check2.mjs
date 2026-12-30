import {makeRace,LOOP} from '/home/user/vampiregames/racing/canyon.js';
const C=makeRace(); let t=performance.now(); const st=C.stones(),bo=C.boulders(),sh=C.shrubs(); console.log('stones',st.length,'boulders',bo.length,'shrubs',sh.length,(performance.now()-t).toFixed(1),'ms');
console.log('high',C.high.map(q=>q.map(v=>v.toFixed(1)).join(' at ')).join(' | '), 'ground there',C.high.map(q=>C.floor(q[0],0).toFixed(1)).join(' '));
// room beside every boulder, on both sides
let worst=99; for(const b of bo){const L=-C.wallAt(b[4],0,C.floor(b[4],0)+2), Rr=C.wallAt(b[4],1,C.floor(b[4],0)+2); const l=b[5]-b[2]-L, r=Rr-b[5]-b[2]; worst=Math.min(worst,Math.max(l,r));} console.log('narrowest way beside a boulder',worst.toFixed(1),'m');
// wall(): from the middle outwards at many places: the push leads back inside
let bad=0,n=0,maxk=0; for(let s=0;s<LOOP;s+=2.3)for(const e of[-1,1]){const y=C.floor(s,0)+2,W=C.wallAt(s,e<0?0:1,y); const [x,z]=C.point(s,e*(W-1)); const h=C.wall(x,z,y,1.6); n++; if(!h){bad++;continue} maxk=Math.max(maxk,h.k); const x2=x+h.nx*(h.k+.05),z2=z+h.nz*(h.k+.05),g=C.wall(x2,z2,y,1.6); if(g&&g.k>.35)bad++}
console.log('wall pushes',n,'not solved',bad,'largest',maxk.toFixed(2));
t=performance.now(); let a=0; for(let i=0;i<200000;i++){const s=i*7.7%LOOP;a+=C.ground(C.X[s|0]+3,C.Z[s|0]+2)} console.log('ground()',((performance.now()-t)/200).toFixed(2),'us');
