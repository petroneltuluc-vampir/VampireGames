// a fake 60 Hz clock is not needed: count the pictures really drawn, at the lowest load, with the switch off and on, in both games
const { chromium } = require('playwright'); (async()=>{const which=process.argv[2];const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,hasTouch:true,isMobile:true,serviceWorkers:'block'}),p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(()=>{ // draws are counted; the graphics work itself is skipped, so the clock can reach 60
 window.__d=0; const P=WebGL2RenderingContext.prototype; for(const k of ['drawElements','drawElementsInstanced','drawArrays','drawArraysInstanced']){P[k]=function(){}} const cl=P.clear; P.clear=function(){window.__d++} });
const url='http://localhost:8766/'+(which==='v'?'vampire.html#test':'flight.html?track=desert'), G=which==='v'?'__VAMP':'__FLIGHT';
const ready=async()=>{await p.waitForFunction(g=>window[g]&&!document.getElementById('bStart').disabled,G,{timeout:40000})};
const rate=async(ms=2500)=>{const f=()=>p.evaluate(g=>window[g].renderer.info.render.frame,G);const a=await f(),t=Date.now();await p.waitForTimeout(ms);return ((await f()-a)/((Date.now()-t)/1000)).toFixed(1)};
const seg=which==='v'?'#segC':'#cool';
await p.goto(url);await ready();for(const v of ['0','1','0']){ if(await p.evaluate(s=>document.querySelector(s+' .on').dataset.v,seg)!==v){await Promise.all([p.waitForNavigation(),p.click(seg+' [data-v="'+v+'"]')]);await ready();await p.waitForTimeout(500)}
 const on=await p.evaluate(s=>document.querySelector(s+' .on').textContent,seg);const menu=await rate(2000);if(v==='1')await p.screenshot({path:process.env.S+'/cool/'+which+'.png'});
 await p.evaluate(()=>document.getElementById('bStart').click());await p.waitForTimeout(which==='v'?1500:5000);const play=await rate();const st=await p.evaluate(g=>{const o=window[g];return (o.G?o.G.mode:o.S.state)},G);await p.evaluate(()=>document.getElementById('bPause').click());await p.waitForTimeout(200);console.log(which,on,'| render calls/s: menu',menu,'game',play,st,'pause',await rate(2000),'| saved levels',await p.evaluate(()=>JSON.stringify(Object.fromEntries(Object.entries(localStorage).filter(([k])=>/evel|cool/.test(k))))));await p.reload();await ready();}
await b.close()})().catch(e=>console.log('FAIL',e.message.slice(0,500)));
