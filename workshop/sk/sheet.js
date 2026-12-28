const fs=require('fs');const {chromium}=require('playwright');
const f=eval("const suitOf=c=>c[0],rankOf=c=>+c.slice(1),RANKNAME={7:'7',8:'8',9:'9',10:'10',11:'U',12:'O',13:'K',14:'A'};"+fs.readFileSync(__dirname+'/art.js','utf8')+";cardSVG");
const grid=(ranks,w,h)=>['E','G','H','S'].map(s=>'<div>'+ranks.map(r=>`<img style="width:${w}px;height:${h}px;border-radius:${w*.09}px;margin:5px" src="data:image/svg+xml,${encodeURIComponent(f(s+r))}">`).join('')+'</div>').join('');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1110,height:1550},deviceScaleFactor:1.5});
await p.setContent('<body style="background:#2f7d62;margin:8px;width:1100px">'+grid([11,12,13,14],258,374));console.log(await p.evaluate(()=>[...document.images].filter(i=>!i.naturalWidth).length),'broken');await p.screenshot({path:__dirname+'/court.png'});
await p.setViewportSize({width:640,height:480});await p.setContent('<body style="background:#2f7d62;margin:8px">'+grid([7,8,9,10,11,12,13,14],66,96));await p.screenshot({path:__dirname+'/all.png'});await b.close()})();
