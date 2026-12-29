const { chromium } = require('playwright');
exports.open=async(q,o={},init)=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const c=await b.newContext({viewport:{width:900,height:500},serviceWorkers:'block',...o});const e=[];
const page=async(q)=>{const p=await c.newPage();p.on('pageerror',x=>e.push(x.message+(x.stack||'').split('\n')[1]));p.on('console',m=>{if(m.type()==='error')e.push(m.text())});await p.addInitScript(()=>{localStorage.setItem('flight-gfxV','3');if(!localStorage.getItem('flight-who'))localStorage.setItem('flight-who','"vlad"')});if(init)await p.addInitScript(init);await p.goto('http://localhost:'+(process.env.PORT||8766)+'/flight.html'+q,{waitUntil:'commit'});await p.waitForFunction(()=>window.__FLIGHT,null,{timeout:45000});return p};
return {b,c,e,page,p:await page(q)}};
