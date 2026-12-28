const fs=require('fs');const code="const CODE_CHARS='ABCDEFGH234';let role=null,G=null;function applyAction(){};"+fs.readFileSync(__dirname+'/rules.js','utf8')+";({startHand,afterCard,endTrick,botMove,cuts,winIndex,sideOf,newDeck,pointsIn})";
const R=eval(code);let bad=0;const ok=(c,m)=>{if(!c&&bad++<5)console.log('BAD',m)};
for(const n of [2,3,4]){let draws=0,dec=0,go=0,botW=0,N=4000,maxT=0;for(let q=0;q<N;q++){
 const g={seats:Array.from({length:n},()=>({})),teams:n===4,dealer:q%n,target:99,round:1,history:[],scores:Array(n===4?2:n).fill(0)};R.startHand(g);
 ok(g.hands.every(h=>h.length===4),'deal');ok(R.newDeck(n).length===(n===3?30:32),'deck');let steps=0;
 while(g.phase==='play'&&steps++<200){const me=g.turn,smart=n===2?me===0:true;let c;
  if(smart)c=R.botMove(g,me);else{const L=g.decide?g.hands[me].filter(x=>R.cuts(x,g.trick[0].c,n)):g.hands[me];c=g.decide&&Math.random()<.5?null:L[Math.floor(Math.random()*L.length)]}
  if(g.decide){dec++;const w=g.trick[R.winIndex(g.trick,n)].p;ok(me===g.leader&&R.sideOf(g,w)!==R.sideOf(g,me),'decide');if(c)go++}
  if(!c){ok(g.decide,'null move');R.endTrick(g);continue}
  ok(g.hands[me].includes(c)&&(!g.decide||R.cuts(c,g.trick[0].c,n)),'legal');g.hands[me]=g.hands[me].filter(x=>x!==c);g.trick.push({p:me,c});maxT=Math.max(maxT,g.trick.length);R.afterCard(g);
  if(g.phase==='play'&&!g.trick.length)ok(new Set(g.hands.map(h=>h.length)).size===1&&(g.deck.length?g.hands[0].length===4:1),'refill')}
 ok(g.phase==='roundEnd','end');const h=g.history[0];ok(h.pts.reduce((a,b)=>a+b)===8,'8 points');ok(g.captured.flat().length===R.newDeck(n).length&&new Set(g.captured.flat()).size===g.captured.flat().length,'all cards');if(h.win<0)draws++;if(h.win===0)botW++}
 console.log(n+' players:',N,'games, draws',draws,'| leader could go on',dec,'went on',go,'| longest trick',maxT,n===2?'| computer beats random player '+(botW/(N-draws)*100|0)+'%':'| side 1 wins '+(botW/(N-draws)*100|0)+'%')}
console.log('problems',bad);
// fixed cases
const w=(t,n)=>R.winIndex(t.map((c,i)=>({p:i%n,c})),n);
console.log('cases',w(['H9','S9'],2)===1,w(['H9','S7'],2)===1,w(['H9','S8'],2)===0,w(['H9','D8','S13'],3)===1,w(['H9','D8','S13','C9'],4)===3,w(['H7','D8'],2)===0,w(['H10','D7','C10','S7'],2)===3);
