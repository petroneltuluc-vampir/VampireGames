import {makeRace} from './canyon.js';
const C=makeRace(),N=C.X.length,W=[130,262,480,582,690,836,990,1160,1352,1452,1552,1650,1840,1935],arches=[66,612,762,1206,1318,1478,1866];
const dir=i=>Math.atan2(C.TX[(i+N)%N],C.TZ[(i+N)%N]),turn=(a,b)=>{let d=dir(b)-dir(a);return Math.abs(Math.atan2(Math.sin(d),Math.cos(d)))};
let last=60;const out=[];for(const w of W){let best=null;for(let s=Math.max(last+70,w-34);s<=w+34;s++){if(s>N-28)break;if(arches.some(a=>Math.abs(a-s)<9))continue;if(C.lips.some(l=>s>l-26&&s<l+104))continue;const q=turn(s-22,s)*1.3+turn(s,s+10)+Math.abs(s-w)*.002;if(!best||q<best[1])best=[s,q]}if(!best){console.log('none for',w);continue}out.push(best[0]);last=best[0];console.log(w,'->',best[0],'turn before',(turn(best[0]-22,best[0])*57.3).toFixed(0),'after',(turn(best[0],best[0]+10)*57.3).toFixed(0))}
console.log(JSON.stringify(out));
