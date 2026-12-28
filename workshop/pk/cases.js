const fs=require('fs');eval(fs.readFileSync(__dirname+'/head.js','utf8')+fs.readFileSync(__dirname+'/rules.js','utf8')+`
let bad=0;const eq=(n,a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b)){bad++;console.log('BAD',n,a,'expected',b)}};const c=s=>s.split(' ').filter(Boolean).map(x=>({s:'S',h:'H',d:'D',c:'C'})[x.at(-1)]+({A:14,K:13,Q:12,J:11,T:10}[x[0]]||x[0]));
const T=(k,h,b='')=>{const r=best(KINDS[k],c(h),c(b));return[describe(KINDS[k],r.hi[0]),r.lo&&describe(KINDS[k],r.lo[0],true)]};
eq('royal',T('holdem','As Ks','Qs Js Ts 2h 3d'),['a royal flush',null]);eq('board plays',T('holdem','2c 3d','Ah Kh Qh Jh Th'),['a royal flush',null]);
eq('omaha needs two',T('omaha','As 2c 3d 4h','Ks Qs Js 9s 9d'),['a pair of nines',null]);eq('omaha trips on board',T('omaha','Ac Ad 7h 6s','9c 9d 9h 2s 3s'),['a full house, nines over aces',null]);
eq('omaha8',T('omaha8','As 2s Kd Kc','3h 5c 8d Kh Qs'),['three kings','8-5-3-2-A low']);eq('omaha8 no low',T('omaha8','As 2s Kd Kc','3h 5c 9d Kh Qs'),['three kings',null]);eq('wheel both',T('omaha8','As 2s Kd Kc','3h 5c 4d Kh Qs'),['a straight to the 5','5-4-3-2-A low']);eq('counterfeit',T('omaha8','As 2s Kd Kc','2h 5c 8d 7h Qs'),['a pair of kings','8-7-5-2-A low']);
eq('short',T('short','As 6d','7h 8c 9d Kh Kd'),['a straight to the 9',null]);eq('short flush',T('short','As 6s','7s Ts Ks Kh Kd'),['a flush, ace high',null]);
eq('wild five',T('wild2','2s 2d 2c 9h 9d'),['five nines',null]);eq('wild flush',T('wild2','2s Kh 9h 5h 3h'),['a flush, ace high',null]);eq('wild str',T('wild2','2s 2d 5c 7h 8h'),['a straight to the 9',null]);
eq('td',T('td27','7s 5d 4c 3h 2h'),['7-5-4-3-2 low',null]);eq('td ace',T('td27','As 5d 4c 3h 2h'),['A-5-4-3-2 low',null]);eq('td str',T('td27','6s 5d 4c 3h 2h'),['a straight to the 6',null]);
eq('badugi',T('badugi','As 2d 3c 4h'),['a badugi, 4-3-2-A',null]);eq('bad3',T('badugi','As 2s 3c Kh'),['3 good cards, K-3-A',null]);eq('bad1',T('badugi','As Ks Qs 9s'),['1 good card, A',null]);
eq('razz',T('razz','As Ad 2c 3h 4d 5s Kd'),['5-4-3-2-A low',null]);eq('razz pair',T('razz','As Ad Ac 3h 3d 5s Kd'),['a pair of aces',null]);eq('stud8',T('stud8','8s 7s 6d 5c 4h Kd Kc'),['a straight to the 8','8-7-6-5-4 low']);
const order=(k,...h)=>{for(let i=1;i<h.length;i++){const a=best(KINDS[k],c(h[i-1])).hi[0],b=best(KINDS[k],c(h[i])).hi[0];if(!(a>b)){bad++;console.log('ORDER',k,h[i-1],h[i])}}};
order('td27','7s 5d 4c 3h 2h','7s 6d 4c 3h 2h','8s 5d 4c 3h 2h','As 5d 4c 3h 2h','2s 2d 3c 4h 5h','6s 5d 4c 3h 2h');order('badugi','As 2d 3c 4h','As 2d 3c 5h','Ks Qd Jc Th','As 2d 3c 3h','2s 3d 4c 4h');order('low5','As 2d 3c 4h 5h','As 2d 3c 4h 6h','8s 7d 6c 5h 4h','As Ad 2c 3h 4h');order('holdem','As Ad Kc','As Ad Qc','Ks Kd Ac','As Kd Qc');
// side pots, odd chips, returned bets
const G=(cur,total,hands,board,x={})=>{const n=total.length,g={seats:total.map(()=>({})),cur,round:1,length:10,dealer:0,history:[],out:Array(n).fill(0),chips:Array(n).fill(0)};blankHand(g);g.dealt.fill(true);g.total=[...total];g.before=[...total];g.hands=hands.map(c);g.board=c(board);g.phase='play';Object.assign(g,x);showdown(g);return g};
let g=G('holdem',[100,300,500],['As Ad','Ks Kd','Qs Qd'],'2c 3d 7h 8s 9c');eq('side',g.chips,[300,400,200]);eq('out',g.out.map(x=>x>0),[false,false,false]);
g=G('holdem',[100,300,300],['3s 4d','Ks Kd','Kc Kh'],'2c 9d 7h 8s Jc');eq('split',g.chips,[0,350,350]);eq('out1',g.out[0]>0,true);
g=G('holdem',[50,100,100,25],['As Ad','Ks Kd','Qs Qd','2s 3s'],'2c 3d 7h 8s 9c',{folded:[false,false,false,true]});eq('dead money',g.chips,[175,100,0,0]);
g=G('omaha8',[101,101,101],['As 2s Kd Kc','Ah 2h Jd Tc','Qs Qd 9h 9c'],'3h 5c 8d Kh Qc');eq('quartered',g.chips,[227,76,0]);
g=G('holdem',[7,7,7,5],['As Kd','Ad Kc','Ah Ks','2s 2d'],'3c 4d 9h Ts Jc',{folded:[false,false,true,true]});eq('odd chip',g.chips,[13,13,0,0]);
g=G('holdem',[60,20],['As Kd','Ad Kc'],'',{folded:[false,true]});eq('fold',g.chips,[80,0]);eq('fold pot',g.result.pots[0].amt,40);
console.log('cases',bad?'BAD '+bad:'all right');`);
