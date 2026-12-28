const fs=require('fs');const R=eval("const CODE_CHARS='ABCDEFGH234';let role=null,G=null;function applyAction(){};"+fs.readFileSync(__dirname+'/rules.js','utf8')+";({startHand,makeBid,bidOk,playCardAt,legal,botCard,botBid,quickPick,winIndex,orderOf,runners,scoreHand,DECK,callable})");
let bad=0;const ok=(c,m)=>{if(!c&&bad++<8)console.log('BAD',m)};const seed=+process.argv[2]||0,T=+process.argv[3]||40;const t0=Date.now();
const st={n:0,pass:0,ruf:[0,0],wenz:[0,0],geier:[0,0],solo:[0,0],ramsch:0},smart=[0,0];let tb=0,nb=0,tc=0,nc=0,mx=0,searchPlays=0;
while(Date.now()-t0<T*1000){const g={seats:[],dealer:st.n%4,target:99,round:1,history:[],scores:[0,0,0,0],geier:st.n%2===0,ramsch:st.n%3===0};R.startHand(g);
 while(g.phase==='bid'){const p0=g.passes||0,a=Date.now();const b=R.botBid(g,g.turn);const d=Date.now()-a;tb+=d;nb++;mx=Math.max(mx,d);ok(!b||R.bidOk(g,g.turn,b),'bid');R.makeBid(g,g.turn,b);if((g.passes||0)>p0)st.pass++}
 let steps=0;const start=g.start.map(x=>x.slice());while(g.phase==='play'){steps++;const i=g.turn,L=R.legal(g.hands[i],g.trick,g.ctr,g.searched);ok(L.length>0&&L.every(c=>g.hands[i].includes(c)),'legal '+JSON.stringify(g.ctr));
  const isSmart=(i%2===0)===(st.n%2===0);let c;if(process.argv[4]!=='duel'||isSmart){const a=Date.now();c=R.botCard(g,i);const d=Date.now()-a;tc+=d;nc++;mx=Math.max(mx,d)}else c=R.quickPick({hands:g.hands,trick:g.trick,ctr:g.ctr,searched:g.searched,partner:g.partner},i);
  ok(L.includes(c),'card');R.playCardAt(g,i,c)}
 ok(steps===32,'32');const h=g.history[0];ok(h.all.reduce((a,b)=>a+b)===120,'120');ok(h.delta.reduce((a,b)=>a+b)===0,'zero sum');st.n++;if(h.type==='ramsch')st.ramsch++;else{st[h.type][0]++;if(h.win)st[h.type][1]++}
 h.delta.forEach((d,i)=>{smart[(i%2===0)===((st.n-1)%2===0)?0:1]+=d})}
console.log(JSON.stringify(st),'problems',bad,'| ms per bid',(tb/nb).toFixed(0),'per card',(tc/nc).toFixed(0),'max',mx,process.argv[4]==='duel'?'| thinking vs quick '+smart:'');
