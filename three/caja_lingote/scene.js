import * as T from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
const W=window.RW||1080,H=W*16/9;
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H);document.body.appendChild(R.domElement);
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.05;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
const S=new T.Scene();const C=new T.PerspectiveCamera(30,W/H,1,2000);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},lp=(a,b,k)=>a+(b-a)*k,out=x=>1-Math.pow(1-cl(x),3);
let FK=1;let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c};
const tex=(c,srgb=true)=>{const t=new T.CanvasTexture(c);if(srgb)t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t};
// ---- entorno para reflejos (paneles de luz de estudio)
function envOf(tint,base){const e=new T.Scene();e.background=new T.Color(base);const p=(x,y,z,w,h,i,c=tint)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);e.add(m)};
 p(0,9,2,9,3,9);p(-8,3,4,2,8,6);p(8,4,-3,1.5,9,7);p(3,2,9,6,1.2,3);p(-3,5,-8,7,1.5,4);p(0,-8,0,16,16,.55);p(9,-1,5,4,5,.8);p(6,7,6,1.5,1.5,12);
 const g=new T.PMREMGenerator(R),t=g.fromScene(e,.01).texture;return t}
const ENV={air:envOf('#fff1dc','#23303f'),mine:envOf('#ffc98a','#1c120b'),dark:envOf('#ffe2b0','#07080c')};
// ---- fondos desenfocados
const BW=540,BH=960;
function soft(c,b){return cv(BW,BH,(g)=>{g.filter=`blur(${b}px)`;g.drawImage(c,-b*2,-b*2,BW+b*4,BH+b*4)})}
const bok=(g,n,y0,y1,cols,r0,r1,a)=>{for(let i=0;i<n;i++){const x=rnd()*BW,y=lp(y0,y1,rnd()),r=lp(r0,r1,rnd());g.globalAlpha=a*(.4+.6*rnd());g.fillStyle=cols[Math.floor(rnd()*cols.length)];g.beginPath();g.arc(x,y,r,0,7);g.fill()}g.globalAlpha=1};
const airC=(()=>{const a=cv(BW,BH,(g)=>{let q=g.createLinearGradient(0,0,0,620);q.addColorStop(0,'#16273f');q.addColorStop(.55,'#3f6c96');q.addColorStop(1,'#f0b27a');g.fillStyle=q;g.fillRect(0,0,BW,BH);
 g.fillStyle='#22303d';for(let i=0;i<7;i++){const x=i*95-15;g.save();g.translate(x,0);g.transform(1,0,.12,1,0,0);g.fillRect(0,0,13,620);g.restore()}g.fillRect(0,250,BW,9);g.fillRect(0,600,BW,26);
 g.save();g.translate(330,540);g.scale(1.25,1.25);g.fillStyle='#f3f4f6';g.beginPath();g.ellipse(0,0,150,19,0,0,7);g.fill();g.beginPath();g.moveTo(112,-8);g.lineTo(150,-72);g.lineTo(168,-72);g.lineTo(146,0);g.fill();g.fillStyle='#c9d2da';g.beginPath();g.moveTo(-10,4);g.lineTo(70,34);g.lineTo(40,4);g.fill();g.restore();
 q=g.createLinearGradient(0,620,0,BH);q.addColorStop(0,'#c99c72');q.addColorStop(.3,'#57616c');q.addColorStop(1,'#1b222b');g.fillStyle=q;g.fillRect(0,622,BW,BH);
 q=g.createLinearGradient(0,0,0,210);q.addColorStop(0,'#0c131c');q.addColorStop(1,'#1c2835');g.fillStyle=q;g.fillRect(0,0,BW,170);for(let i=0;i<9;i++){g.fillStyle='#fff3d8';g.fillRect(30+i*58,60+(i%2)*40,34,7)}
 g.fillStyle='#0a0f16';g.fillRect(40,190,190,96);g.fillStyle='#ffc23c';for(let r=0;r<5;r++)for(let k=0;k<3;k++)g.fillRect(52+k*60,202+r*16,k==1?44:30,6)});
 const b=soft(a,7);const g=b.getContext('2d');g.globalCompositeOperation='screen';bok(g,26,80,640,['#ffd9a0','#9fd0ff','#fff'],8,24,.22);return b})();
const hallC=airC;
const mineC=(()=>{const a=cv(BW,BH,(g)=>{g.fillStyle='#120b07';g.fillRect(0,0,BW,BH);for(let i=0;i<900;i++){const x=rnd()*BW,y=rnd()*BH,d=Math.hypot(x-270,(y-470)*.7)/480,r=10+rnd()*46;const v=18+rnd()*46*d+18;g.fillStyle=`rgba(${v*1.5},${v*1.02},${v*.68},.35)`;g.beginPath();for(let k=0;k<6;k++){const an=k*1.05+rnd()*.6;g.lineTo(x+Math.cos(an)*r*(.6+rnd()*.5),y+Math.sin(an)*r*(.6+rnd()*.5))}g.fill()}
 let q=g.createRadialGradient(270,500,20,270,500,260);q.addColorStop(0,'rgba(255,176,84,.95)');q.addColorStop(.35,'rgba(190,100,36,.55)');q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(0,0,BW,BH);
 for(const [s,c] of [[1,'#2a180c'],[.66,'#4a2b15'],[.42,'#7a4a24']]){const w=250*s,t=500-330*s,bt=500+230*s,k=34*s;g.fillStyle=c;g.fillRect(270-w,t,k,bt-t);g.fillRect(270+w-k,t,k,bt-t);g.fillRect(270-w-16*s,t-k,2*w+32*s,k)}
 for(const [x,y,r] of [[70,330,26],[470,330,26],[140,400,15],[400,400,15]]){q=g.createRadialGradient(x,y,1,x,y,r*5);q.addColorStop(0,'rgba(255,226,160,1)');q.addColorStop(.18,'rgba(255,180,80,.75)');q.addColorStop(1,'rgba(255,140,40,0)');g.fillStyle=q;g.fillRect(0,0,BW,BH)}});return soft(a,5)})();
const darkC=cv(BW,BH,(g)=>{g.fillStyle='#07090e';g.fillRect(0,0,BW,BH);let q=g.createRadialGradient(270,430,10,270,430,520);q.addColorStop(0,'#3b2c14');q.addColorStop(.5,'#15120f');q.addColorStop(1,'#05060a');g.fillStyle=q;g.fillRect(0,0,BW,BH)});
const BG={air:tex(airC),mine:tex(mineC),dark:tex(darkC)};
const bgM=new T.MeshBasicMaterial({map:BG.dark,depthWrite:false,depthTest:false,toneMapped:false});const bgP=new T.Mesh(new T.PlaneGeometry(1,1),bgM);bgP.renderOrder=-10;bgP.frustumCulled=false;C.add(bgP);S.add(C);
function bg(k,dim=1,px=0){S.environment=ENV[k];bgM.map=BG[k];bgM.color.setScalar(dim);bgPX=px}
let bgPX=0;function bgFit(){const d=900,h=2*d*Math.tan(C.fov*Math.PI/360)*1.18;bgP.position.set(bgPX*h*.03,0,-d);bgP.scale.set(h*C.aspect,h,1)}
// ---- luces
const key=new T.SpotLight('#fff0d8',60000,400,.5,.6,2);key.position.set(40,110,60);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.camera.near=40;key.shadow.camera.far=260;key.shadow.bias=-.0006;key.shadow.radius=5;S.add(key,key.target);
const rim=new T.PointLight('#ffb25a',9000,300,2);rim.position.set(-50,40,-50);S.add(rim);
// ---- materiales
const noiseC=(n,f)=>cv(n,n,(g)=>{const d=g.createImageData(n,n);for(let i=0;i<n*n;i++){const v=f(i%n,i/n|0);d.data.set([v,v,v,255],i*4)}g.putImageData(d,0,0)});
const blot=(()=>{const a=cv(512,512,(g)=>{g.fillStyle='#808080';g.fillRect(0,0,512,512);for(let i=0;i<1500;i++){const r=3+rnd()*22,v=rnd()<.5?255:0;g.globalAlpha=.06;g.fillStyle=`rgb(${v},${v},${v})`;g.beginPath();g.arc(rnd()*512,rnd()*512,r,0,7);g.fill()}});return cv(512,512,(g)=>{g.filter='blur(3px)';g.drawImage(a,0,0)})})();
const blotT=tex(blot,false);blotT.wrapS=blotT.wrapT=T.RepeatWrapping;
const gold=new T.MeshPhysicalMaterial({color:'#ffb92e',metalness:1,roughness:.2,bumpMap:blotT,bumpScale:.14,envMapIntensity:1.25});
const goldTop=gold.clone();goldTop.bumpMap=tex(cv(1024,256,(g)=>{g.fillStyle='#bbb';g.fillRect(0,0,1024,256);g.fillStyle='rgba(0,0,0,.85)';g.textAlign='center';g.textBaseline='middle';g.font='900 92px Inter';g.fillText('ORO',230,92);g.font='900 54px Inter';g.fillText('999,9',230,178);g.font='900 84px Inter';g.fillText('12,5 KG',700,92);g.font='700 44px Inter';g.fillText('Nº 000 508',700,178);g.lineWidth=7;g.strokeStyle='rgba(0,0,0,.7)';g.strokeRect(60,28,904,200)}),false);goldTop.bumpScale=3;goldTop.roughness=.24;goldTop.map=tex(cv(1024,256,(g)=>{g.fillStyle='#ffb92e';g.fillRect(0,0,1024,256);g.fillStyle='#6b3d08';g.textAlign='center';g.textBaseline='middle';g.font='900 92px Inter';g.fillText('ORO',230,92);g.font='900 54px Inter';g.fillText('999,9',230,178);g.font='900 84px Inter';g.fillText('12,5 KG',700,92);g.font='700 44px Inter';g.fillText('Nº 000 508',700,178);g.lineWidth=7;g.strokeStyle='#6b3d08';g.strokeRect(60,28,904,200)}));goldTop.color.set('#fff');
// lingote 30 x 3 x 7.5 (troncopiramidal con cantos redondeados)
function barGeo(){const g=new RoundedBoxGeometry(30,3,7.5,8,.42);const p=g.attributes.position;for(let i=0;i<p.count;i++){const k=(p.getY(i)+1.5)/3;p.setX(i,p.getX(i)*(1-.035*k));p.setZ(i,p.getZ(i)*(1-.13*k))}g.computeVertexNormals();return g}
const bar=new T.Group();{const m=new T.Mesh(barGeo(),gold);m.castShadow=m.receiveShadow=true;bar.add(m);const t=new T.Mesh(new T.PlaneGeometry(26.6,5.3),goldTop);t.rotation.x=-Math.PI/2;t.position.y=1.508;t.receiveShadow=true;bar.add(t)}
S.add(bar);
// ---- caja
const HX=22,HY=10.7,HR=4.3;const box=new T.Group();S.add(box);
const glass=new T.MeshPhysicalMaterial({color:'#000',metalness:0,roughness:.02,envMapIntensity:.42,blending:T.AdditiveBlending,transparent:true,depthWrite:false,side:2,ior:1.5});
const edge=new T.MeshPhysicalMaterial({color:'#d8f3ff',transparent:true,opacity:.34,roughness:.08,metalness:0,envMapIntensity:2,depthWrite:false});
{const P=(w,h,d,x,y,z)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),glass);m.position.set(x,y,z);m.renderOrder=5;box.add(m)};
 const X=22,Y=24,Z=13;P(44,.05,26,0,Y,0);P(44,24,.05,0,12,Z);P(44,24,.05,0,12,-Z);P(.05,24,26,-X,12,0);
 const s=new T.Shape();s.moveTo(-13,0);s.lineTo(13,0);s.lineTo(13,24);s.lineTo(-13,24);s.lineTo(-13,0);const h=new T.Path();h.absarc(0,HY,HR,0,Math.PI*2,true);s.holes.push(h);const f=new T.Mesh(new T.ExtrudeGeometry(s,{depth:.8,bevelEnabled:false,curveSegments:64}),glass);f.rotation.y=Math.PI/2;f.position.x=X-.4;f.renderOrder=6;box.add(f);
 const r=new T.Mesh(new T.CylinderGeometry(HR,HR,.9,80,1,true),new T.MeshPhysicalMaterial({color:'#e6f7ff',transparent:true,opacity:.5,roughness:.05,side:2,envMapIntensity:3,depthWrite:false}));r.rotation.z=Math.PI/2;r.position.set(X,HY,0);r.renderOrder=7;box.add(r);
 for(const o of[-.45,.45]){const t=new T.Mesh(new T.TorusGeometry(HR,.1,10,90),new T.MeshStandardMaterial({color:'#fff',roughness:.1,emissive:'#bfe9ff',emissiveIntensity:.5}));t.rotation.y=Math.PI/2;t.position.set(X+o,HY,0);box.add(t);box.userData.ring=(box.userData.ring||[]).concat(t)}
 const E=(w,h,d,x,y,z)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),edge);m.position.set(x,y,z);m.renderOrder=8;box.add(m)};const e=.5;
 for(const x of[-X,X])for(const z of[-Z,Z])E(e,24,e,x,12,z);for(const z of[-Z,Z])E(44,e,e,0,Y,z);for(const x of[-X,X])E(e,e,26,x,Y,0);
 const mt=new T.MeshStandardMaterial({color:'#15171c',roughness:.35,metalness:.6,envMapIntensity:.7});const b=new T.Mesh(new RoundedBoxGeometry(50,4,32,4,.5),mt);b.position.y=-2.08;b.receiveShadow=true;box.add(b);
 const tr=new T.Mesh(new T.BoxGeometry(50.1,.35,32.1),new T.MeshStandardMaterial({color:'#ffc23c',metalness:1,roughness:.25}));tr.position.y=-1.2;box.add(tr);
 const ped=new T.Mesh(new T.BoxGeometry(44,90,27),new T.MeshStandardMaterial({color:'#0e1014',roughness:.5,metalness:.3}));ped.position.y=-49;box.add(ped);
 const vel=new T.MeshPhysicalMaterial({color:'#2b0509',roughness:1,sheen:.5,sheenColor:new T.Color('#8a1c28'),sheenRoughness:.6,envMapIntensity:.25});
 const fl=new T.Mesh(new T.BoxGeometry(43,.5,25),vel);fl.position.y=.25;fl.receiveShadow=true;box.add(fl);
 for(const x of[-13,-2]){const q=new T.Mesh(new RoundedBoxGeometry(3.4,8.4,9,4,.5),vel);q.position.set(x,4.7,0);q.castShadow=q.receiveShadow=true;box.add(q)}}
const BY=10.4; // altura del centro del lingote en reposo
// ---- mano
const HJ=await(await fetch('hand.json')).json(),HB=await(await fetch('hand.bin')).arrayBuffer();
const skin=new T.MeshPhysicalMaterial({color:'#fff',roughness:.52,metalness:0,sheen:.35,sheenRoughness:.5,sheenColor:new T.Color('#ff9a78'),envMapIntensity:.55,clearcoat:.08,clearcoatRoughness:.5});
skin.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vO;').replace('#include <begin_vertex>','#include <begin_vertex>\nvO=position;');
 s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
 varying vec3 vO;float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
 float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}`)
 .replace('#include <color_fragment>',`float m=n3(vO*1.3)*.6+n3(vO*3.7)*.4;float tip=smoothstep(-9.,-13.,vO.x)+.55*exp(-pow((vO.x+4.8)/1.,2.))+.3*exp(-pow((vO.x+9.2)/.7,2.));float palm=smoothstep(.0,-1.2,vO.y);
 vec3 c=mix(vec3(.56,.30,.19),vec3(.66,.37,.25),m);c=mix(c,vec3(.72,.30,.22),clamp(tip*.45,0.,1.));c=mix(c,vec3(.76,.44,.33),palm*.45);c*=.93+.14*n3(vO*9.);diffuseColor.rgb=c;`)
 .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
 {float e=.05;vec3 q=vO*7.5;vec3 q2=vec3(vO.x*3.,vO.y*9.,vO.z*9.);float b=n3(q)+.6*n3(q*2.3)+.5*n3(q2);vec3 g=vec3(n3(q+vec3(e*7.,0,0))+.6*n3((q+vec3(e*7.,0,0))*2.3),n3(q+vec3(0,e*7.,0))+.6*n3((q+vec3(0,e*7.,0))*2.3),n3(q+vec3(0,0,e*7.))+.6*n3((q+vec3(0,0,e*7.))*2.3))-(n3(q)+.6*n3(q*2.3));normal=normalize(normal-.16*(mat3(viewMatrix)*g));}`)};
const hand=new T.Group(),hIn=new T.Group();hIn.rotation.x=Math.PI;hand.add(hIn);S.add(hand);const HG=[];const nailM=new T.MeshPhysicalMaterial({color:'#b06a58',roughness:.35,clearcoat:.5,clearcoatRoughness:.25,envMapIntensity:.7});
for(let k=0;k<HJ.K;k++){const o=HJ['h'+k],g=new T.BufferGeometry(),A=(x,Q)=>new Q(HB,x[0],x[1]);g.setAttribute('position',new T.BufferAttribute(A(o.p,Float32Array),3));g.setAttribute('normal',new T.BufferAttribute(A(o.n,Float32Array),3));g.setIndex(new T.BufferAttribute(A(o.i,Uint32Array),1));
 const G=new T.Group(),m=new T.Mesh(g,skin);m.castShadow=m.receiveShadow=true;G.add(m);for(const [p,d,n,r] of o.nails){const q=new T.Mesh(new T.SphereGeometry(1,20,14),nailM);q.scale.set(.62,.16,r*.82);const X=new T.Vector3(...d).negate(),Y=new T.Vector3(...n).normalize(),Z=new T.Vector3().crossVectors(X,Y).normalize();X.crossVectors(Y,Z);q.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(X,Y,Z));q.position.set(...p);G.add(q)}
 hIn.add(G);HG.push(G)}
const grip=g=>{const i=Math.round(cl(g)*(HJ.K-1));HG.forEach((h,j)=>h.visible=j==i)};
{const g=new T.CylinderGeometry(1,1,36,64,120,true);g.rotateZ(Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i)+18,y=p.getY(i),z=p.getZ(i),a=Math.atan2(y,z);let r=4.15+x*.035+.16*Math.sin(x*1.7+Math.sin(a*2+x*.4)*1.3)*Math.min(1,x/3)+.1*Math.sin(x*3.1+a*3);if(x<2.4)r+=.16;if(x<.35)r-=.25;p.setXYZ(i,x+13.5,y*r*.84+.2,z*r)}g.computeVertexNormals();
 const k=tex(cv(256,256,(c)=>{c.fillStyle='#777';c.fillRect(0,0,256,256);for(let i=0;i<256;i+=4){c.fillStyle=i%8?'#999':'#555';c.fillRect(i,0,2,256);c.fillRect(0,i,256,1)}}),false);k.wrapS=k.wrapT=T.RepeatWrapping;k.repeat.set(5,6);
 const m=new T.Mesh(g,new T.MeshPhysicalMaterial({color:'#1d3557',roughness:.9,sheen:.6,sheenColor:new T.Color('#5f86b8'),bumpMap:k,bumpScale:1.2,side:2,envMapIntensity:.5}));m.castShadow=true;hIn.add(m)}
// ---- mapa de Japón
const map=new T.Group();S.add(map);{const J=await(await fetch('map.json')).json(),k=Math.cos(38*Math.PI/180),pr=c=>new T.Vector2((c[0]-138.4)*k*10,(c[1]-38)*10);
 for(const n in J)for(const r of J[n]){const sh=new T.Shape(r.map(pr)),jp=n=='Japan';const isS=jp&&r.length<400&&r.some(c=>c[0]>138.15&&c[0]<138.6&&c[1]>37.78&&c[1]<38.36)&&r.every(c=>c[0]>138&&c[0]<138.8);
  const m=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:jp?(isS?2.2:1.5):.5,bevelEnabled:jp,bevelSize:.06,bevelThickness:.12,bevelSegments:2}),new T.MeshPhysicalMaterial(isS?{color:'#ffb92e',metalness:1,roughness:.25}:jp?{color:'#b9a27a',metalness:.35,roughness:.55}:{color:'#26384c',roughness:.8}));m.castShadow=m.receiveShadow=true;map.add(m);if(isS)map.userData.sado=m}
 const sea=new T.Mesh(new T.PlaneGeometry(900,900),new T.MeshPhysicalMaterial({color:'#0b2238',roughness:.32,metalness:.3,bumpMap:blotT,bumpScale:2}));sea.receiveShadow=true;blotT.repeat.set(1,1);map.add(sea);
 const pin=new T.Group();const a=new T.Mesh(new T.SphereGeometry(1.5,40,30),new T.MeshPhysicalMaterial({color:'#e8202e',roughness:.2,clearcoat:1})),b=new T.Mesh(new T.ConeGeometry(.55,4.6,30),new T.MeshStandardMaterial({color:'#eee',metalness:1,roughness:.2}));a.position.z=5.4;b.rotation.x=-Math.PI/2;b.position.z=2.3;a.castShadow=b.castShadow=true;pin.add(a,b);pin.position.set(0,0,2.2);map.add(pin);map.userData.pin=pin;map.rotation.x=-Math.PI/2}
// ---- 600 personas
const ppl=new T.Group();S.add(ppl);const NP=600,NC=20;{const cap=(x0,y0,x1,y1,r)=>{const L=Math.hypot(x1-x0,y1-y0),g=new T.CapsuleGeometry(r,L,8,16);g.rotateZ(Math.atan2(x1-x0,-(y1-y0))+Math.PI);g.translate((x0+x1)/2,(y0+y1)/2,0);return g};
 const tor=new T.LatheGeometry(new T.SplineCurve([[.02,2.7],[.62,2.75],[.66,3.4],[.72,4.2],[.92,5.1],[.8,5.55],[.3,5.75],[.26,6.1],[.02,6.15]].map(p=>new T.Vector2(...p))).getPoints(40),28);tor.scale(1,1,.72);
 const bg=mergeGeometries([cap(-.36,.35,-.34,2.9,.32),cap(.36,.35,.34,2.9,.32),cap(-.95,5.2,-1.2,3.2,.23),cap(.95,5.2,1.2,3.2,.23),tor].map(g=>{g=g.index?g.toNonIndexed():g;return g})),hg=new T.SphereGeometry(.68,24,18);
 const pm=new T.MeshPhysicalMaterial({color:'#fff',metalness:.85,roughness:.3});const B=new T.InstancedMesh(bg,pm,NP),Q=new T.InstancedMesh(hg,pm,NP);B.castShadow=Q.castShadow=true;B.receiveShadow=true;ppl.add(B,Q);ppl.userData={B,Q};
 const f=new T.Mesh(new T.PlaneGeometry(900,900),new T.MeshPhysicalMaterial({color:'#0c0d11',roughness:.45,metalness:.2,envMapIntensity:.35}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;ppl.add(f);
 const girl=new T.Group(),dm=new T.MeshPhysicalMaterial({color:'#ffb92e',metalness:1,roughness:.2});const ds=new T.LatheGeometry(new T.SplineCurve([[.02,1.2],[1.15,1.2],[1.1,1.35],[.72,2.4],[.52,3.1],[.58,3.6],[.24,3.95],[.2,4.2],[.02,4.2]].map(p=>new T.Vector2(...p))).getPoints(40),28);ds.scale(1,1,.8);
 girl.add(new T.Mesh(mergeGeometries([cap(-.3,.25,-.28,1.5,.2),cap(.3,.25,.28,1.5,.2),cap(-.55,3.65,-1.05,4.7,.16),cap(.55,3.65,1.05,4.7,.16),cap(-1.05,4.7,-.95,5.75,.15),cap(1.05,4.7,.95,5.75,.15),ds].map(g=>g.index?g.toNonIndexed():g)),dm));
 const gh=new T.Mesh(hg,dm);gh.position.y=4.72;girl.add(gh);for(const s of[-1,1]){const t=new T.Mesh(new T.SphereGeometry(.3,16,12),dm);t.scale.set(.8,1.5,.8);t.position.set(s*.66,4.45,-.25);t.rotation.z=s*.5;girl.add(t)}
 const mb=new T.Mesh(new RoundedBoxGeometry(3,.42,.8,4,.1),gold);mb.position.y=6.1;girl.add(mb);
 girl.traverse(o=>{if(o.isMesh)o.castShadow=true});ppl.add(girl);ppl.userData.girl=girl}
// ---- tarjeta con 0,5 g
const card=new T.Group();S.add(card);{const c=new T.Mesh(new RoundedBoxGeometry(8.6,.12,5.4,4,.05),new T.MeshPhysicalMaterial({color:'#7d1020',roughness:.35,clearcoat:.7}));c.castShadow=true;card.add(c);
 const f=new T.Mesh(new T.PlaneGeometry(8.3,5.1),new T.MeshPhysicalMaterial({roughness:.4,clearcoat:.6,map:tex(cv(860,530,(g)=>{g.fillStyle='#5e0c17';g.fillRect(0,0,860,530);g.strokeStyle='#ffce5c';g.lineWidth=6;g.strokeRect(24,24,812,482);g.fillStyle='#ffce5c';g.font='900 54px Inter';g.textAlign='left';g.fillText('LO LOGRASTE',60,120);g.font='900 84px Inter';g.font='900 110px Inter';g.fillText('0,5 g',56,380);g.font='900 44px Inter';g.fillText('DE ORO',62,450)}))}));f.rotation.x=-Math.PI/2;f.position.y=.066;card.add(f);
 const l=new T.Mesh(new RoundedBoxGeometry(2.5,.1,1.5,3,.04),gold);l.position.set(2.1,.1,.5);card.add(l)}
const slab=new T.Mesh(new T.CylinderGeometry(34,34,3,96),new T.MeshPhysicalMaterial({color:'#101218',roughness:.28,metalness:.55,envMapIntensity:.8}));slab.position.y=-1.5;slab.receiveShadow=true;S.add(slab);
// ---- cotas
const dim=new T.Group();S.add(dim);const dm1=new T.MeshBasicMaterial({color:'#38e0ff',toneMapped:false,depthTest:false,transparent:true}),dm2=new T.MeshBasicMaterial({color:'#ffc83d',toneMapped:false,depthTest:false,transparent:true});
function lab(s,c){const t=tex(cv(700,170,(g)=>{g.font='900 120px Inter';g.textAlign='center';g.textBaseline='middle';g.lineWidth=18;g.lineJoin='round';g.strokeStyle='#000';g.strokeText(s,350,88);g.fillStyle=c;g.fillText(s,350,88)}));const m=new T.Mesh(new T.PlaneGeometry(7,1.7),new T.MeshBasicMaterial({map:t,transparent:true,depthTest:false,toneMapped:false}));m.renderOrder=30;return m}
function cota(w,m,y,txt,col,ty){const g=new T.Group();const a=new T.Mesh(new T.BoxGeometry(1,.14,.02),m);g.add(a);const e=[-1,1].map(s=>{const q=new T.Mesh(new T.BoxGeometry(.14,1.3,.02),m);q.userData.s=s;g.add(q);return q});const l=lab(txt,col);l.position.y=ty;g.add(l);g.position.y=y;g.traverse(o=>o.renderOrder=29);g.userData={set:k=>{g.visible=k>0;a.scale.x=Math.max(.001,w*k);e.forEach(q=>q.position.x=q.userData.s*w*k/2);l.scale.setScalar(.6+.4*k);l.material.opacity=k}};dim.add(g);return g}
const c1=cota(8.5,dm1,HY+6.1,'8,5 cm','#38e0ff',1.6),c2=cota(7.5,dm2,HY-5.3,'7,5 cm','#ffc83d',-1.35);dim.position.x=HX+1.5;dim.rotation.y=Math.PI/2;
const gapM=new T.MeshBasicMaterial({color:'#ff2d3d',transparent:true,toneMapped:false,depthTest:false});const gap=new T.Mesh(new T.RingGeometry(3.75,HR,80),gapM);gap.renderOrder=28;gap.position.y=HY;dim.add(gap);const uno=lab('1 cm','#ff4d5a');uno.position.y=HY+2.75;uno.renderOrder=31;dim.add(uno);
// ---- teléfono
const RT=new T.WebGLRenderTarget(620,1102,{samples:4,colorSpace:T.SRGBColorSpace,type:T.HalfFloatType});const phone=new T.Group();S.add(phone);{const b=new T.Mesh(new RoundedBoxGeometry(33.5,58.5,2.6,8,1.25),new T.MeshPhysicalMaterial({color:'#17191e',metalness:.9,roughness:.25}));phone.add(b);
 const sc=new T.Mesh(new T.PlaneGeometry(31.4,55.8),new T.MeshBasicMaterial({map:RT.texture}));sc.position.z=1.32;phone.add(sc);phone.userData.sc=sc;
 const ui=new T.Mesh(new T.PlaneGeometry(31.4,55.8),new T.MeshBasicMaterial({transparent:true,toneMapped:false,map:tex(cv(628,1116,(g)=>{const q=g.createLinearGradient(0,800,0,1116);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(0,0,0,.75)');g.fillStyle=q;g.fillRect(0,800,628,316);g.fillStyle='rgba(255,255,255,.35)';g.fillRect(34,1072,560,7);g.fillStyle='#ff2d3d';g.fillRect(34,1072,210,7);g.fillStyle='#fff';
  const ic=(y,f)=>{g.save();g.translate(570,y);f();g.restore()};ic(560,()=>{g.fillStyle='#ff2d3d';g.beginPath();g.moveTo(0,24);g.bezierCurveTo(-46,-8,-22,-40,0,-16);g.bezierCurveTo(22,-40,46,-8,0,24);g.fill()});ic(660,()=>{g.beginPath();g.arc(0,0,24,0,7);g.fill();g.beginPath();g.moveTo(-20,8);g.lineTo(-26,30);g.lineTo(-2,20);g.fill()});ic(760,()=>{g.beginPath();g.moveTo(-26,-4);g.lineTo(28,-26);g.lineTo(8,28);g.lineTo(0,6);g.fill()})}))}));ui.position.z=1.36;phone.add(ui)}
// ---- utilidades de plano
const V=(x,y,z)=>new T.Vector3(x,y,z);
function cam(p,l,f=30){C.fov=f*FK;C.updateProjectionMatrix();bgFit();C.position.copy(p);C.lookAt(l)}
const A3=[box,hand,bar,map,ppl,card,slab,dim,phone];const only=(...a)=>A3.forEach(o=>o.visible=a.includes(o));
function barAt(x,y,z=0,rz=0,ry=0,rx=0){bar.position.set(x,y,z);bar.rotation.set(rx,ry,rz);bar.scale.setScalar(1)}
// mano sujetando: el extremo +x del lingote queda en x local -4.6, centro del lingote 2.5 sobre el eje del brazo
function holdAt(dx,dy,rz,g=1,hx=0){const ex=13; // extremo del lingote en reposo (centro -2)
 barAt(-2+dx,BY+dy,0,rz);const c=Math.cos(rz),s=Math.sin(rz);const bx=-2+dx+15*c,by=BY+dy+15*s;hand.rotation.set(0,0,rz*.5);hand.position.set(bx+4.3+hx,by-2.55,0);grip(g)}
const tr=t=>Math.sin(t*61)*.05+Math.sin(t*43+1)*.05;
const light=(k=1,c='#fff0d8',r=1)=>{key.intensity=42000*k;key.color.set(c);rim.intensity=9000*r};
let st={};
function reach(t){ // mano entra 0-0.9, cierra 0.9-1.3, sube temblando
 const e=ss(0,.85,t),g=ss(.75,1.15,t),l=ss(1.2,2.1,t);holdAt(0,l*1.9+l*tr(t)*1.6,l*.05+l*tr(t+3)*.05,g,lp(13,0,e))}
// ---- planos
const TIGHT={hook:1.72,port:1.5,sale:1.75,falso:1.35,mina:1.6,treinta:1.72,logro:1.7,vuelve:1.7,fin:1.4,cierre:1.35,tarjeta:1.3};
const SHOT={
 hook(t){bg('air',.75,-t*.2);light(1.1);only(box,hand,bar);const u=t/2.66;reach(t+.42);cam(V(lp(58,48,u),lp(33,27,u),lp(70,62,u)),V(lp(6,5,u),8.5,0),lp(27,24,u))},
 port(t){bg("air",.7);light(1.15);only(box,hand,bar);holdAt(0,1.6,.05,1);cam(V(56,30,62),V(7,13,0),30)},
 sale(t){bg('dark',1.2);light(1.25);only(box,hand,bar);const u=ss(0,1.3,t);holdAt(lp(14,34,u),.3,tr(t)*.03,1);cam(V(74,24,56),V(lp(17,30,u),8,0),30);},
 phone(t,u){ // pantalla = la misma escena "en el aeropuerto"
  bg('air',.95,t*.1);light(1);only(box,hand,bar);C.aspect=620/1102;holdAt(lp(0,2,ss(0,4,t%4)),1.4+tr(t)*1.8,.04+tr(t+2)*.06,1);cam(V(58,30,70),V(8,8,0),30);R.setRenderTarget(RT);R.render(S,C);R.setRenderTarget(null);C.aspect=W/H;
  only(phone);bg('dark',1.1,Math.sin(t)*.3);light(1.3);const z=ss(3.5,5.2,t);phone.position.set(0,0,0);phone.rotation.set(lp(-.1,0,z)+Math.sin(t*1.3)*.02,lp(lp(-.75,-.28,out(t/.8)),0,z),lp(.06,0,z));cam(V(0,lp(lp(-24,-2,out(t/.7)),1,z),lp(138,119,z)),V(0,-3*(1-z),0),30)},
 falso(t){bg('air',lp(1,.62,ss(0,.2,t)),0);light(1);only(box,hand,bar);const k=ss(1.3,2.7,t);holdAt(0,1.4,.04,1);cam(V(58,32,lp(74,84,t/3.8)),V(6,8,0),30);A3.forEach(o=>o.position.y+=0);
  const q=Math.floor(t*30);const on=t<1.25||(t<2.1&&((q*7919)%11)/11>(t-1.25)/.85);box.visible=hand.visible=bar.visible=on;if(t>1.25&&on){const j=((q*31)%7-3)*.5;for(const o of[box,hand,bar])o.position.x+=j}else box.position.x=0},
 mapa(t){bg('dark',.6);only(map);light(1.5,'#fff');const u=ss(0,2.5,t);const pin=map.userData.pin,d=out((t-1.0)/.35);pin.position.z=2.2+(1-d)*40;pin.visible=t>1;key.position.set(-50,110,40);cam(V(lp(10,5,u),lp(210,62,u),lp(110,50,u)),V(lp(0,1,u),0,lp(-6,-1,u)),30)},
 mina(t){bg('mine',1.1,-t*.3);light(1.1,'#ffd9a0',1.6);only(box,bar);barAt(-2,BY);const a=lp(.95,.7,t/2.1);cam(V(Math.sin(a)*82,lp(30,24,t/2.1),Math.cos(a)*82),V(0,9,0),lp(28,24,t/2.1))},
 cota(t){bg('mine',.5);light(1.15,'#ffe2b8',1.3);only(box,bar,dim);const u=ss(1.9,3.3,t);barAt(lp(-2,8.6,u),HY,0);c1.userData.set(out((t-.35)/.4));c2.userData.set(out((t-3.1)/.4));const g=ss(4.7,4.95,t);gap.visible=g>0;gapM.opacity=g*(.55+.3*Math.sin(t*9));const k=ss(0,1,t);cam(V(HX+64,HY+lp(14,.2,k),lp(26,1.2,k)),V(HX,HY-lp(1,3,k),0),26);uno.scale.setScalar(.01+.62*out((t-4.95)/.3));uno.visible=t>4.95},
 treinta(t){bg('mine',.8,t*.2);light(1.2,'#ffdcaa',1.5);only(box,hand,bar);const l=ss(0,.45,t)*(1-ss(.95,1.06,t));const b=t>1.06?Math.abs(Math.sin((t-1.06)*16))*Math.exp(-(t-1.06)*7)*.5:0;holdAt(0,l*2.4+l*tr(t)*2.4+b,l*.07+l*tr(t+1)*.07,t>1?lp(1,.4,ss(1,1.25,t)):1);cam(V(50,27,50),V(5,8,0),26)},
 logro(t){bg('mine',.9,-t*.2);light(1.25,'#ffe0b0',1.6);only(box,hand,bar);const u=ss(.1,1.9,t);holdAt(lp(2,31,u),lp(1,.3,u)+tr(t)*.6*(1-u),tr(t)*.03,1);cam(V(lp(62,78,u),25,lp(54,58,u)),V(lp(10,24,u),8,0),30)},
 gente(t){bg('dark',.9);light(1.6,'#fff',0);only(ppl);key.position.set(-30,130,70);const {B,Q,girl}=ppl.userData,o=new T.Object3D(),c=new T.Color();girl.visible=false;const wv=t*34;for(let i=0;i<NP;i++){const r=i/NC|0,q=i%NC,x=(q-(NC-1)/2)*4.1+((r%2)*1.2),z=-r*4.4,d=r*1.55+Math.abs(q-9.5)*.5,k=out((wv-d)/7);o.position.set(x,0,z);o.scale.set(1,Math.max(.001,k),1);o.updateMatrix();B.setMatrixAt(i,o.matrix);o.position.y=6.72*k;o.scale.setScalar(Math.max(.001,k));o.updateMatrix();Q.setMatrixAt(i,o.matrix);c.set('#ffb92e');B.setColorAt(i,c);Q.setColorAt(i,c)}B.count=Q.count=NP;for(const m of[B,Q]){m.instanceMatrix.needsUpdate=true;m.instanceColor.needsUpdate=true}const u=ss(0,3,t);cam(V(lp(5,14,u),lp(13,128,u),lp(26,112,u)),V(0,lp(5,0,u),lp(-20,-50,u)),38)},
 nina(t){SHOT.gente(9);bg('dark',.9);light(1.7,'#fff',0);const {B,Q,girl}=ppl.userData,c=new T.Color('#3a3f4c');for(let i=0;i<NP;i++){B.setColorAt(i,c);Q.setColorAt(i,c)}const o=new T.Object3D();o.scale.setScalar(.0001);o.updateMatrix();for(const i of[9,10,29,30]){B.setMatrixAt(i,o.matrix);Q.setMatrixAt(i,o.matrix)}girl.visible=true;girl.position.set(0,Math.abs(Math.sin(t*5))*.35*Math.exp(-t),1.5);girl.scale.setScalar(.98);girl.rotation.y=lp(-.5,.25,t/2.5);const u=ss(0,2.4,t);cam(V(lp(9,3,u),lp(9,6,u),lp(36,27,u)),V(0,3.0,0),30)},
 vuelve(t){bg('mine',.85);light(1.2,'#ffdcaa',1.5);only(box,hand,bar);const u=ss(1.7,3.5,t);holdAt(lp(31,0,u),lp(.3,0,u),0,1,0);if(t<1.7)bar.position.y+=0;cam(V(lp(80,62,u),27,lp(56,62,u)),V(lp(25,6,u),8,0),30)},
 tarjeta(t){bg('dark',1.2);light(1.3);only(slab,bar,card);barAt(0,1.55,-6,0,.12);const k=out((t-.15)/.5);card.position.set(lp(40,3,k),.5+(1-k)*6,8);card.rotation.set(.0,lp(1.6,-.12,k),0);card.scale.setScalar(1);const u=ss(.3,3,t);cam(V(lp(22,12,u),lp(50,40,u),lp(70,48,u)),V(lp(0,1,u),0,lp(2,4.5,u)),30)},
 fin(t){const k=1-ss(1.2,1.75,t)*.93;bg('mine',k);light(1.1*k,'#ffd9a0',1.4*k);only(box,bar);S.environmentIntensity=k;barAt(-2,BY);cam(V(56,26,lp(66,74,t/2.7)),V(4,9,0),28)},
 cierre(t){bg('dark',1.25,Math.sin(t*.6)*.4);light(1.35);only(box,hand,bar);const e=ss(.2,1.2,t);holdAt(0,0,0,0,lp(20,5.5,e)+Math.sin(t*3)*.25);cam(V(lp(64,58,t/3.3),29,lp(74,66,t/3.3)),V(8,4,0),30)}};
const fm=[];function fade(s){fm.length=0;for(const r of[box,hand,bar])r.traverse(o=>{if(o.isMesh&&!o.material.__f){o.material.__f=[o.material.transparent,o.material.opacity,o.material.blending,o.material.envMapIntensity];fm.push(o.material)}});for(const m of fm){if(m.blending==T.AdditiveBlending){m.envMapIntensity*=s}else{m.transparent=s<.999||m.transparent;m.opacity*=s}}}
function unfade(){for(const m of fm){[m.transparent,m.opacity,m.blending,m.envMapIntensity]=m.__f;delete m.__f;}fm.length=0}
await document.fonts.ready;
window.draw=(n,t)=>{box.position.set(0,0,0);key.position.set(40,110,60);key.target.position.set(4,6,0);S.environmentIntensity=1;grip(0);FK=TIGHT[n]||1;SHOT[n](t);R.render(S,C);if(fm.length)unfade()};
window.ready=1;
