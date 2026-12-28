const fs=require('fs');eval(fs.readFileSync(__dirname+'/head.js','utf8')+fs.readFileSync(__dirname+'/rules.js','utf8')+`
const mode=process.argv[2];const d=newDeck(mode==='short'?{short:1}:null),N=d.length,c={};const f=mode==='wild'?wildScore:mode==='low'?x=>-lowScore(x):x=>highScore(x,mode==='short'?{short:1}:mode==='27'?{low:'27'}:null);
for(let a=0;a<N;a++)for(let b=a+1;b<N;b++)for(let e=b+1;e<N;e++)for(let g=e+1;g<N;g++)for(let h=g+1;h<N;h++){const s=Math.floor(f([d[a],d[b],d[e],d[g],d[h]])/P5);c[s]=(c[s]||0)+1}console.log(mode,JSON.stringify(c));`);
