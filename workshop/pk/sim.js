const fs=require('fs');eval(fs.readFileSync(__dirname+'/head.js','utf8')+fs.readFileSync(__dirname+'/rules.js','utf8')+`
const mode=process.argv[2],secs=+process.argv[3]||35,assert=(c,m,g)=>{if(!c){console.log('FAIL',m,JSON.stringify({...g,history:0}).slice(0,1500));process.exit(1)}};
const games=[...Object.keys(KINDS),'horse','dealer'],st={},t0=Date.now();let hands=0,matches=0,side=0,split=0,lo=0,maxT=0,runs=0,folds=0,refused=0;const wins={bot:0,rand:0};let botMs=0,botN=0,botMax=0;
while(Date.now()-t0<secs*1000){const n=2+rnd(5),g={seats:Array.from({length:n},(_,i)=>({name:'p'+i})),game:games[matches%games.length],bets:['usual','usual','nl','pl','fl'][rnd(5)],length:[0,10,20][rnd(3)],round:1,dealer:rnd(n),history:[],out:Array(n).fill(0),chips:Array(n).fill(START_CHIPS)};
 const isBot=i=>mode==='bots'?i%2===0:false;startHand(g);matches++;let guard=0;
 for(;;){assert(++guard<200000,'endless',g);
  if(g.phase==='choose'){g.cur=null;dealHand(g,Object.keys(KINDS)[rnd(15)]);continue}
  if(g.phase==='play'){assert(sum(g.chips)+sum(g.total)===n*START_CHIPS,'chips',g);assert(g.chips.every(c=>c>=0&&Number.isInteger(c)),'neg',g);
   const live=liveSeats(g),cards=[...live.flatMap(i=>g.hands[i]),...g.board,...g.deck];assert(new Set(cards).size===cards.length&&!cards.includes(undefined),'dup',g);
   if(g.run){runs++;goOn(g);continue}
   const i=g.turn;assert(i>=0&&inHand(g,i),'turn',g);let a;
   if(isBot(i)){const t=performance.now();a=botMove(g,i);const d=performance.now()-t;botMs+=d;botN++;botMax=Math.max(botMax,d)}
   else if(g.step==='bet'){const o=options(g);assert(g.chips[i]>0,'allin turn',g);assert(o.call>=0,'call',g);const r=Math.random();a=o.raise&&r<.3?{t:'bet',to:o.min+Math.floor(Math.random()**3*(o.max-o.min+1))}:o.call&&r<.45?{t:'fold'}:{t:'call'};if(o.raise)assert(o.min<=o.max&&o.max<=g.put[i]+g.chips[i]&&o.min>g.bet,'range '+JSON.stringify(o),g);if(o.max+1&&betAct(g,{t:'bet',to:o.max+1}))assert(0,'too much',g)}
   else a={t:'draw',cards:shuffle([...g.hands[i]]).slice(0,g.step==='toss'?1:rnd(6))};
   const ok=g.step==='bet'?betAct(g,a):drawAct(g,a.cards);assert(ok,'refused '+JSON.stringify(a)+JSON.stringify(options(g)),g);continue}
  hands++;const h=g.history[g.history.length-1];st[h.cur]=(st[h.cur]||0)+1;assert(sum(h.d)===0,'delta',g);assert(sum(g.chips)===n*START_CHIPS,'end chips',g);
  if(g.result.fold)folds++;if(g.result.pots.length>1)side++;if(g.result.pots.some(p=>p.hi.length>1))split++;if(g.result.pots.some(p=>p.lo))lo++;
  for(const p of g.result.pots)assert(p.hi.length&&p.amt>0,'pot',g);
  if(g.phase==='over'){const pl=g.seats.map((_,i)=>placeOf(g,i));assert(pl.includes(1),'places',g);if(mode==='bots')pl.forEach((p,i)=>{if(p===1)wins[isBot(i)?'bot':'rand']++});break}
  assert(g.phase==='roundEnd','phase '+g.phase,g);g.round++;g.dealer=nextSeat(g,g.dealer,i=>g.chips[i]>0);startHand(g)}}
console.log(mode,JSON.stringify({matches,hands,folds,side,split,lo,runs,wins,bot:botN&&[(botMs/botN).toFixed(1),botMax.toFixed(0)],st}));`);
