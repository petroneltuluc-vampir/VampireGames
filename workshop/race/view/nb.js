// two players with their own characters and vehicles, one of them changes it in the room; a guest with an old version sends none
const {open}=require('../../seq/common.js');(async()=>{const {b,c,e,p,page}=await open('?track=mushroom-flag',{viewport:{width:640,height:360}},()=>{window.__WIZ_BROKERS=['ws://localhost:8888'];localStorage.setItem('flight-gfxLevel','4');localStorage.setItem('flight-bots-flag','2')});const q=await page('?track=mushroom-flag');
const look=(g,w,k)=>g.evaluate(([w,k])=>{__FLIGHT.ME.who=w;__FLIGHT.ME.car=k},[w,k]);await look(p,'capra','surf');await look(q,'capra','cube');
const enter=(pg,n,h)=>pg.evaluate(([n,h])=>{document.getElementById('bRoom').click();document.getElementById('rName').value=n;document.getElementById('rRoom').value='cars';document.getElementById(h?'rCreate':'rJoin').click()},[n,h]);
await enter(p,'Anna',true);await p.waitForTimeout(3200);await enter(q,'Ben',false);await p.waitForFunction(()=>__FLIGHT.NET.players.size===2,null,{timeout:15000});await p.waitForTimeout(500);const pl=()=>p.evaluate(()=>[...__FLIGHT.NET.players.values()].map(x=>x.name+' '+x.who+' '+x.car).join(', '));console.log(await pl());
await q.evaluate(()=>{document.getElementById('lLook').click();document.querySelector('#gCar [data-id="surf"]').click();document.querySelector('#gWho [data-id="ssar"]').click();document.getElementById('gDone').click()});await p.waitForTimeout(700);console.log(await pl());await p.screenshot({path:'lobby.png'});
await p.evaluate(()=>__FLIGHT.hostStartRace());for(const g of [p,q])await g.waitForFunction(()=>__FLIGHT.S.state==='fly',null,{timeout:25000});const st=g=>g.evaluate(()=>__FLIGHT.RACE.list.map(r=>r.name+(r.me?'*':'')+' '+r.who+'/'+r.car+' '+((r.me?__FLIGHT.bike:r.mesh).userData.car)).join(', '));const A=await st(p),B=await st(q);console.log(A+'\n'+B);

// the beam as the other player sees it
await p.evaluate(()=>__FLIGHT.GUN.hold.add('x'));
const seen=await q.evaluate(()=>new Promise(res=>{const F=__FLIGHT,a=F.RACE.list.find(r=>!r.me&&r.car==='surf');let on=0,off=0,max=0,started=0;const t0=performance.now();const f=()=>{const b=a&&a.beam,l=b&&b.t>0;if(l){started=1;on++;max=Math.max(max,b.len)}else if(started)off++;performance.now()-t0<8000?requestAnimationFrame(f):res({found:!!a,on,off,max:Math.round(max),bolts:F.GUN.bolts.filter(b=>b.ammo==='ray').length})};f()}));
console.log('Ben sees the beam',JSON.stringify(seen));await p.screenshot({path:'nb1.png'});await q.screenshot({path:'nb2.png'});await p.evaluate(()=>__FLIGHT.GUN.hold.clear());await q.waitForTimeout(1500);console.log('released, still on:',await q.evaluate(()=>{const b=__FLIGHT.RACE.list.find(r=>r.car==='surf'&&!r.me).beam;return !!b&&b.t>0}));
// hit across the network: Ben stands in front
const hp0=await q.evaluate(()=>{const S=__FLIGHT.S;return [S.hp,S.sh,S.deaths]});console.log('Ben before',hp0);
console.log('errors',e);await b.close();process.exit()})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1)});
