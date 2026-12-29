// the round shield in motion: move.js track -> one line per rule, ok or WRONG
const {open}=require(process.env.S+'/seq/common.js');const track=process.argv[2]||'forest-race';
(async()=>{const {b,e,p}=await open('?track='+track,{viewport:{width:760,height:360},deviceScaleFactor:1},`localStorage.setItem('flight-gfxLevel','2');localStorage.setItem('flight-gfx','"high"');localStorage.setItem('flight-bots','2');localStorage.setItem('flight-car','"bike"');localStorage.setItem('flight-who','"vlad"')`);
await p.evaluate(()=>{window.requestAnimationFrame=()=>0;__FLIGHT.setLevel(2);document.getElementById('bStart').click()});await p.waitForTimeout(400);
const out=await p.evaluate(()=>{const F=__FLIGHT,S=F.S,R=F.RACE,out=[],T=1/60;let now=performance.now();const ok=(t,v,x='')=>out.push((v?'ok    ':'WRONG ')+t+(x!==''?'  ['+x+']':''));
S.state='fly';R.started=true;const [A,B]=R.list.filter(r=>!r.me);for(const q of [A,B]){q.bot=false;q.owner=undefined}
const own=[A,B].map(q=>[q.bot]);
const put=(o,i,lat=0,h=2)=>{const x=F.PATH_X[i]-F.PATH_TZ[i]*lat,z=F.PATH_Z[i]+F.PATH_TX[i]*lat;Object.assign(o,{x,z,yaw:Math.atan2(F.PATH_TX[i],F.PATH_TZ[i]),idx:i,v:45,air:false,wx:null,wz:null,ix:null,iz:null});o.y=F.floorY(x,z,F.groundH(x,z)+4)+h;return o};
const far=o=>{o.x=9e3;o.z=9e3;o.wx=o.wz=null};
const fly=(r,i,n,lat=0,h=2)=>{const o=r.me?S:r;put(o,i,lat,h);for(let k=0;k<n;k++){const j=i+k*.75,a=Math.floor(j),f=j-a,x=F.PATH_X[a]*(1-f)+F.PATH_X[a+1]*f,z=F.PATH_Z[a]*(1-f)+F.PATH_Z[a+1]*f;o.x=x-F.PATH_TZ[a]*lat;o.z=z+F.PATH_TX[a]*lat;o.yaw=Math.atan2(F.PATH_TX[a],F.PATH_TZ[a]);o.y=F.floorY(o.x,o.z,F.groundH(o.x,o.z)+4)+h;F.wallsStep(T);if(r.me?S.state==='crash':r.crash)return a}return -1};
const alive=r=>{const o=r.me?S:r;o.dead=false;o.crash=false;if(r.me)S.state='fly';o.hp=100;o.sh=0;o.invuln=0;r.crash=false};
// computer players belong to this device
A.bot=B.bot=true;const I=700,me=R.list.find(r=>r.me);far(A);far(B);
S.walls=2;put(S,I);F.useWall();let w=F.WALLS[0];ok('the button puts a shield on the road',F.WALLS.length===1&&S.walls===1,'left '+S.walls);
const d=Math.hypot(w.x-S.x,w.z-S.z),behind=(w.x-S.x)*Math.sin(S.yaw)+(w.z-S.z)*Math.cos(S.yaw);ok('it stays behind the vehicle',behind<-4&&d<8,behind.toFixed(1)+' m');
const mid=F.nearestIdx(w.x,w.z,I),off=Math.hypot(w.x-F.PATH_X[mid],w.z-F.PATH_Z[mid]);ok('it stands in the middle of the road',off<.8,off.toFixed(2)+' m off, R '+w.R.toFixed(1)+' cut '+w.k.toFixed(2));
{const h=2-(w.y-w.foot)+0,half=Math.sqrt(w.R*w.R-(w.y-(w.foot+2.4))**2);ok('as wide as the road where the vehicles fly',half>7&&half<14,half.toFixed(1)+' m to each side')}
for(let k=0;k<30;k++)F.wallsStep(T);
alive(A);A.sh=100;let at=fly(A,I-60,120);ok('a vehicle with a full shield blows up',at>0&&A.crash&&F.WALLS.length===0,'at '+at+', shield at '+mid+', walls left '+F.WALLS.length);ok('the one who set it gets the point',S.hits>=1,S.hits);
alive(B);B.sh=0;at=fly(B,I-60,120);ok('the next one gets through',at<0&&!B.crash);far(A);far(B);
S.walls=1;put(S,I);F.useWall();w=F.WALLS[0];S.sh=100;const dead0=S.deaths;S.state='fly';at=fly(me,I-20,40);ok('safe from the own shield for 1.5 seconds',at<0&&F.WALLS.length===1);
for(let k=0;k<100;k++)F.wallsStep(T);far(S);S.wx=S.wz=null;at=fly(me,I-60,120);ok('after that it also hits the owner, no point for that',at>0&&S.state==='crash'&&S.deaths===dead0+1&&F.WALLS.length===0&&S.hits===1,'deaths '+S.deaths+' points '+S.hits);alive(me);
S.walls=1;put(S,I);F.useWall();for(let k=0;k<100;k++)F.wallsStep(T);far(S);alive(A);A.invuln=2;at=fly(A,I-60,120);ok('a vehicle that has just restarted passes, the shield stays',at<0&&F.WALLS.length===1);A.invuln=0;
w=F.WALLS[0];const hw=8.9;alive(A);at=fly(A,I-60,120,w.R+2);ok('beside it there is a way round',at<0&&F.WALLS.length===1);at=fly(A,I-60,120,-(w.R+2));ok('on the other side too',at<0&&F.WALLS.length===1);at=fly(A,I-60,120,0,w.R*2+2);ok('high over it nothing happens',at<0&&F.WALLS.length===1);
alive(A);at=fly(A,I-60,120,7.4);ok('at the edge of the road it hits (right)',at>0,at);S.walls=1;put(S,I);S.state='fly';F.useWall();for(let k=0;k<100;k++)F.wallsStep(T);far(S);alive(A);at=fly(A,I-60,120,-7.4);ok('at the edge of the road it hits (left)',at>0,at);
// shots
S.walls=1;put(S,I);F.useWall();for(let k=0;k<100;k++)F.wallsStep(T);w=F.WALLS[0];put(S,I-40);S.state='fly';alive(A);put(A,I+14);A.v=0;const hp=A.hp;S.gunT=0;S.tgT=null;S.lockT=9;for(let k=0;k<90;k++){F.GUN.tap=true;F.lasersStep(T)}ok('no shot gets through the shield',A.hp===hp,'energy '+A.hp);
F.burstWall(w);S.tgT=null;for(let k=0;k<120;k++){F.GUN.tap=true;F.lasersStep(T)}ok('without the shield the shots arrive',A.hp<hp||A.sh<0||A.crash,'energy '+A.hp);alive(A);far(A);far(B);
// the thing to collect
const L=F.ITEMS.list.filter(i=>i.kind===2),it=L[0];S.walls=0;S.sh=100;S.state='fly';S.x=it.x;S.z=it.z;S.y=it.y+.5;S.ix=S.iz=null;F.itemsStep(T);ok('collected with a full shield too',S.walls===1&&!it.mesh.visible,'number '+S.walls);
S.x+=60;S.ix=S.iz=null;let tt=0;while(it.wait>0&&tt<100){F.itemsStep(.25);tt+=.25}F.snapCamera();for(let k=0;k<4;k++)F.visuals(.05,performance.now());F.racersDraw(.05,performance.now());ok('it comes back after 45 seconds',tt>44&&tt<46.5&&it.mesh.visible,tt+' s, visible '+it.mesh.visible);
S.walls=9;S.x=it.x;S.z=it.z;S.y=it.y+.5;S.ix=S.iz=null;F.itemsStep(T);ok('nobody carries more than nine',S.walls===9&&!(it.wait>0));
S.walls=0;const n0=F.WALLS.length;F.useWall();ok('nothing happens without one',F.WALLS.length===n0&&S.walls===0);
out.push('items: '+L.length+' shields of '+F.ITEMS.list.length+' things on '+F.LOOP+' m');return out});
console.log(out.join('\n'));
// the number on the button
for(const n of [0,1,3]){const t=await p.evaluate(n=>{const F=__FLIGHT;F.S.walls=n;F.S.state='fly';F.visuals(.05,performance.now());const b=document.getElementById('bNut'),c=document.getElementById('nWall'),s=getComputedStyle(b);return n+' -> "'+c.textContent+'" class "'+b.className+'" opacity '+s.opacity+' colour '+s.backgroundColor},n);console.log('button '+t)}
console.log('errors',e.slice(0,3));await b.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,1200));process.exit(1)});
