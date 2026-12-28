p='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n15/js/view.html'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("const mats={rock:new THREE.MeshLambertMaterial({map:tw,vertexColors:true,side:THREE.DoubleSide}),road:new THREE.MeshLambertMaterial({map:tr,vertexColors:true,side:THREE.DoubleSide})};","""const load=f=>new Promise(k=>{const i=new Image();i.crossOrigin='anonymous';i.onload=()=>k(i);i.src=f}),px=async f=>{const i=await load(f),c=document.createElement('canvas');c.width=i.width;c.height=i.height;const g=c.getContext('2d',{colorSpace:'srgb'});g.drawImage(i,0,0);return[g.getImageData(0,0,i.width,i.height).data,i.width,i.height]};
const [aa,lw,lh]=await px('http://localhost:8790/n15/bake/race-amb.png?'+Date.now()),[ss]=await px('http://localhost:8790/n15/bake/race-sun.png?'+Date.now()),mx=(await(await fetch('http://localhost:8790/n15/bake/race-lm.json?'+Date.now())).json()).max;for(let i=0;i<aa.length;i+=4)aa[i+3]=ss[i];const lm=new THREE.DataTexture(aa,lw,lh);lm.minFilter=THREE.LinearMipmapLinearFilter;lm.magFilter=THREE.LinearFilter;lm.generateMipmaps=true;lm.anisotropy=4;lm.wrapS=THREE.RepeatWrapping;lm.needsUpdate=true;
const U={uLm:{value:lm},uSunC:{value:new THREE.Color(1,.88,.68).multiplyScalar(2.0)},uAmb:{value:new THREE.Color(1,1,1).multiplyScalar(mx*1.9)},uDir:{value:new THREE.Vector3(...SUN)}};window.U=U;
const lit=(map,o)=>{const m=new THREE.MeshBasicMaterial({map,vertexColors:true});m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,U);sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nattribute vec2 lmUv; varying vec2 vLm; varying float vNL; uniform vec3 uDir;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvLm = lmUv; vNL = dot(normal, uDir);');
sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec2 vLm; varying float vNL; uniform sampler2D uLm; uniform vec3 uSunC, uAmb;').replace('#include <color_fragment>',`#include <color_fragment>
vec4 lm = texture2D(uLm, vLm); float e = max(fwidth(lm.a)*.75, .07); diffuseColor.rgb *= lm.rgb*lm.rgb*uAmb + uSunC*max(vNL, 0.)*smoothstep(.5 - e, .5 + e, lm.a);`)};return m};
const mats={rock:lit(tw),road:lit(tr)};""")
rep("g.setAttribute('uv',new THREE.BufferAttribute(q.T,2));","g.setAttribute('uv',new THREE.BufferAttribute(q.T,2));g.setAttribute('lmUv',new THREE.BufferAttribute(q.L,2));")
rep("I.push(a,b,a+1,b,b+1,a+1):I.push(a,a+1,b,b,a+1,b+1)","I.push(a,b,a+1,b,b+1,a+1):I.push(a,a+1,b,b,a+1,b+1)")
rep("m.castShadow=m.receiveShadow=true;","m.castShadow=m.receiveShadow=false;")
open(p,'w').write(s)
