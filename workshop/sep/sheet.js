const fs=require('fs');const {chromium}=require('playwright');
const src="const suitOf=c=>c[0],rankOf=c=>+c.slice(1),RANKNAME={7:'7',8:'8',9:'9',10:'10',11:'J',12:'Q',13:'K',14:'A'};"+fs.readFileSync(__dirname+'/art.js','utf8')+";cardSVG";
const f=eval(src);const wide=(ranks,w)=>['H','D','S','C'].map(s=>'<div>'+ranks.map(r=>`<img style="width:${w}px;border-radius:${w*.1}px;border:1px solid #cdbf9f;margin:5px" src="data:image/svg+xml,${encodeURIComponent(f(s+r))}">`).join('')+'</div>').join('');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1130,height:1660},deviceScaleFactor:1.5});
await p.setContent('<body style="background:#2f7d62;margin:8px;width:1110px">'+['H','D','S','C'].map(s=>'<div>'+[11,12,13,14].map(r=>`<img style="width:255px;height:370px;border-radius:24px;margin:6px" src="data:image/svg+xml,${encodeURIComponent(f(s+r))}">`).join('')+'</div>').join(''));await p.screenshot({path:__dirname+'/court.png'});
await p.setContent('<body style="background:#2f7d62;margin:8px">'+wide([7,8,9,10,11,12,13,14],92));await p.screenshot({path:__dirname+'/all.png',clip:{x:0,y:0,width:850,height:600}});await b.close()})();
