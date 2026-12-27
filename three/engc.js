import * as THREE from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const W=1920,H=1080,V=(x,y,z=0)=>new THREE.Vector3(x,y,z),PI=Math.PI;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,p)=>a+(b-a)*p,ss=p=>{p=cl(p);return p*p*(3-2*p)},rnd=i=>{const x=Math.sin(i*127.1+3.3)*43758.5453;return x-Math.floor(x)};
const back=p=>{p=cl(p);const c=1.5;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(1440,810);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=.98;document.getElementById('c').appendChild(R.domElement);
const S=new THREE.Scene();S.environment=new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.6;S.background=new THREE.Color();
const cam=new THREE.PerspectiveCamera(30,W/H,.1,80);
const sun=new THREE.DirectionalLight('#fff1d8',3);sun.position.set(-5,9,9);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);Object.assign(sun.shadow.camera,{left:-6,right:6,top:8,bottom:-6,near:1,far:30});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun);S.add(new THREE.HemisphereLight('#ffffff','#445566',.45));
const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.55,...o}),D2=THREE.DoubleSide;
const add=(g,m,x=0,y=0,z=0,p=S)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p.add(o);return o};
const cyl=(r1,r2,h,n=40)=>new THREE.CylinderGeometry(r1,r2,h,n),rb=(a,b,c,r=.06)=>new RoundedBoxGeometry(a,b,c,4,r);
const alu=M('#c9d0d6',{metalness:.85,roughness:.34,side:D2}),steel=M('#e8edf1',{metalness:.95,roughness:.2,side:D2}),dark=M('#2b3038',{metalness:.7,roughness:.4}),blk=M('#15171b',{roughness:.6}),cutM=M('#ff7a3c',{side:D2,roughness:.7}),brass=M('#dba236',{metalness:.9,roughness:.3});
const backwall=add(new THREE.PlaneGeometry(60,60),M('#ffffff',{roughness:1}),0,0,-6);
// ---------- engine ----------
const EN=new THREE.Group();S.add(EN);
function cut(prof,mat,face,par,gap=PI){const g=new THREE.Group();par.add(g);const pts=[...prof,prof[0]].map(p=>new THREE.Vector2(...p));const L=new THREE.Mesh(new THREE.LatheGeometry(pts,72,gap/2,PI*2-gap),mat);L.castShadow=L.receiveShadow=true;g.add(L);const sh=new THREE.Shape(prof.map(p=>new THREE.Vector2(...p)));for(const s of[1,-1]){const f=new THREE.Mesh(new THREE.ShapeGeometry(sh,24),face);f.rotation.y=s*gap/2-PI/2;f.position.z=.004;f.receiveShadow=true;g.add(f)}return g}
const RR=.78,LL=2.5,TOP=4.02;const pinY=a=>RR*Math.cos(a)+Math.sqrt(LL*LL-RR*RR*Math.sin(a)**2),crownY=a=>pinY(a)+.52;
const fin=[[1.02,1.35],[1.02,TOP],[1.75,TOP],[1.75,TOP-.1]];for(let y=TOP-.1;y>2.1;y-=.3)fin.push([1.75,y],[1.22,y-.03],[1.22,y-.17],[1.75,y-.2]);fin.push([1.22,1.95],[1.22,1.35]);cut(fin,alu,cutM,EN);
cut([[0,TOP],[1.75,TOP],[1.75,TOP+.16],[1.3,TOP+.2],[1.3,TOP+.32],[1.75,TOP+.36],[1.75,TOP+.52],[1.3,TOP+.56],[1.3,TOP+.95],[0,TOP+.95]],alu,M('#e9843f',{side:D2,roughness:.7}),EN);
// crankcase, open to the front
cut([[1.22,1.36],[1.75,1.36],[1.75,1.2],[1.22,1.2]],alu,cutM,EN);
{const o=new THREE.Shape();o.absarc(0,0,1.72,0,PI*2);const h=new THREE.Path();h.absarc(0,0,1.5,0,PI*2,true);o.holes.push(h);const g=new THREE.ExtrudeGeometry(o,{depth:1.7,bevelEnabled:false,curveSegments:80});const m=add(g,[cutM,alu],0,0,-1.7,EN);const b=add(new THREE.CircleGeometry(1.52,64),M('#6d7780',{metalness:.6,roughness:.5}),0,0,-1.68,EN);
 const gap=add(new THREE.PlaneGeometry(2.04,.7),M('#6d7780',{metalness:.6,roughness:.5}),0,1.45,-1.0,EN);gap.visible=false;}
const mask=add(new THREE.BoxGeometry(2.04,.5,1.7),M('#59636c',{metalness:.5,roughness:.6}),0,1.5,-1.9,EN);
// oil
const oilM=new THREE.MeshStandardMaterial({color:'#e0940f',transparent:true,opacity:.82,roughness:.1});{const s=new THREE.Shape();const a0=-PI+.62,a1=-.62;s.absarc(0,0,1.5,a0,a1,false);const g=new THREE.ExtrudeGeometry(s,{depth:1.6,bevelEnabled:false,curveSegments:40});const m=add(g,oilM,0,0,-1.62,EN);m.castShadow=false}
// crank
const CR=new THREE.Group();EN.add(CR);for(const z of[-.95,-.35]){const s=new THREE.Shape();s.moveTo(.3,.95);s.absarc(0,.78,.36,.3,PI-.3,false);s.lineTo(-.42,0);s.absarc(0,-.1,1.12,PI+.25,-.25,false);s.lineTo(.42,0);s.closePath();const g=new THREE.ExtrudeGeometry(s,{depth:.24,bevelEnabled:true,bevelSize:.03,bevelThickness:.03,curveSegments:32});add(g,dark,0,0,z-.12,CR)}
{const a=add(cyl(.27,.27,.7),steel,0,0,-.1,CR);a.rotation.x=PI/2;const b=add(cyl(.2,.2,.9),steel,0,RR,-.6,CR);b.rotation.x=PI/2;const c=add(cyl(.27,.27,.5),steel,0,0,-1.3,CR);c.rotation.x=PI/2;const m=add(cyl(.12,.12,.05),M('#ffd23f',{emissive:'#ffb300',emissiveIntensity:.5}),0,RR,0,CR);m.rotation.x=PI/2}
// rod
const RD=new THREE.Group();EN.add(RD);{const s=new THREE.Shape();s.moveTo(-.2,.25);s.lineTo(-.13,LL-.2);s.lineTo(.13,LL-.2);s.lineTo(.2,.25);s.closePath();add(new THREE.ExtrudeGeometry(s,{depth:.18,bevelEnabled:true,bevelSize:.03,bevelThickness:.03}),steel,0,0,-.69,RD);for(const[y,r,q]of[[0,.38,.21],[LL,.27,.14]]){const o=new THREE.Shape();o.absarc(0,0,r,0,PI*2);const h=new THREE.Path();h.absarc(0,0,q,0,PI*2,true);o.holes.push(h);add(new THREE.ExtrudeGeometry(o,{depth:.26,bevelEnabled:true,bevelSize:.02,bevelThickness:.02,curveSegments:32}),steel,0,y,-.73,RD)}}
// piston, cut open below the crown so that the rod shows
const PS=new THREE.Group();EN.add(PS);const pm=M('#f2f5f7',{metalness:.55,roughness:.3,side:D2});add(cyl(.99,.99,.34,64),pm,0,.35,0,PS);for(const y of[.27,.38,.47]){const r=add(new THREE.TorusGeometry(.985,.022,10,64),dark,0,y,0,PS);r.rotation.x=PI/2}cut([[.82,.2],[.99,.2],[.99,-.42],[.82,-.42]],pm,M('#b8c3cc',{side:D2}),PS,PI);{const p=add(cyl(.14,.14,1.7,28),steel,0,0,-.6,PS);p.rotation.z=PI/2}
// valves, springs, cams, plug, ports
const inC=new THREE.CatmullRomCurve3([V(-3.6,5.15,.12),V(-2.3,5.05,.12),V(-1.2,4.75,.12),V(-.5,4.42,.12),V(-.46,4.05,.12)]),exC=new THREE.CatmullRomCurve3([V(.46,4.05,.12),V(.5,4.42,.12),V(1.2,4.75,.12),V(2.2,4.8,.12),V(2.9,4.1,.12),V(3.3,3.0,.12)]);
const port=(c,col)=>{const m=new THREE.MeshStandardMaterial({color:col,transparent:true,opacity:.42,roughness:.12,side:D2,depthWrite:false});const o=add(new THREE.TubeGeometry(c,60,.33,24),m,0,0,0,EN);o.castShadow=false;o.renderOrder=3;return m};const inM=port(inC,'#4aa8ff'),exM=port(exC,'#c9c2b8');
const valve=(x,c)=>{const g=new THREE.Group();EN.add(g);g.position.set(x,TOP,.12);const m=M(c,{metalness:.6,roughness:.28});add(cyl(.05,.05,1.75,18),m,0,.88,0,g);const d=add(new THREE.LatheGeometry([[0,-.07],[.38,-.07],[.38,-.01],[.2,.07],[.05,.3],[0,.3]].map(a=>new THREE.Vector2(...a)),36),m,0,0,0,g);add(cyl(.22,.22,.07,28),dark,0,1.72,0,g);
 const h=[];for(let i=0;i<=90;i++){const a=i/90*PI*2*5;h.push(V(Math.cos(a)*.19,i/90,Math.sin(a)*.19))}const sp=add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(h),160,.028,8),M('#ffd23f',{metalness:.5,roughness:.3}),x,TOP+.96,.12,EN);
 const s=new THREE.Shape();s.absarc(0,0,.25,PI*.12,PI*.88,true);s.quadraticCurveTo(-.17,.42,-.08,.52);s.quadraticCurveTo(0,.58,.08,.52);s.quadraticCurveTo(.17,.42,.232,.092);const cg=new THREE.Group();cg.position.set(x,TOP+2.03,.0);EN.add(cg);add(new THREE.ExtrudeGeometry(s,{depth:.22,bevelEnabled:true,bevelSize:.015,bevelThickness:.015,curveSegments:30}),dark,0,0,0,cg);const q=add(cyl(.09,.09,.5),steel,0,0,.1,cg);q.rotation.x=PI/2;return{g,sp,cg}};
const vi=valve(-.46,'#4aa8ff'),ve=valve(.46,'#ff9a4a');
const plug=new THREE.Group();plug.position.set(0,TOP,.2);EN.add(plug);add(cyl(.07,.07,.3,20),steel,0,.06,0,plug);add(cyl(.17,.17,.18,6),steel,0,.55,0,plug);add(cyl(.09,.12,.6,24),M('#fffdf5',{roughness:.2}),0,.92,0,plug);add(cyl(.05,.05,.16,16),brass,0,1.28,0,plug);add(new THREE.BoxGeometry(.03,.12,.03),steel,.06,-.12,0,plug);
// gas grains and glow
const NG=190,gas=new THREE.InstancedMesh(new THREE.SphereGeometry(.055,10,8),new THREE.MeshStandardMaterial({roughness:.3,emissive:'#ffffff',emissiveIntensity:.18}),NG),O3=new THREE.Object3D(),COL=new THREE.Color();gas.frustumCulled=false;for(let i=0;i<NG;i++)gas.setColorAt(i,COL.set('#fff'));EN.add(gas);
const cvs=document.createElement('canvas');cvs.width=cvs.height=128;{const g=cvs.getContext('2d'),q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.35,'rgba(255,255,255,.5)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,128,128)}const puff=new THREE.CanvasTexture(cvs);
const SPR=Array.from({length:60},()=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:puff,transparent:true,depthWrite:false}));s.visible=false;s.renderOrder=4;S.add(s);return s});let si=0;const spr=(p,s,c,o,ad)=>{if(si>=60||o<.004)return;const q=SPR[si++];q.visible=true;q.position.copy(p);q.scale.setScalar(s);q.material.color.set(c);q.material.opacity=o;q.material.blending=ad?THREE.AdditiveBlending:THREE.NormalBlending};
const fireL=new THREE.PointLight('#ff8a2a',0,8);EN.add(fireL);
const tint=new THREE.MeshBasicMaterial({color:'#4aa8ff',transparent:true,opacity:0,depthWrite:false});const room=add(cyl(.98,.98,1,48),tint,0,0,0,EN);room.castShadow=false;room.receiveShadow=false;room.renderOrder=2;
function engine(ph,t,lit=1){ // ph counts strokes: 0-1 in, 1-2 squeeze, 2-3 fire, 3-4 out
 const c=((ph%4)+4)%4,a=ph*PI,py=pinY(a),cr=crownY(a);CR.rotation.z=-a;const px=RR*Math.sin(a),pc=RR*Math.cos(a);RD.position.set(px,pc,0);RD.rotation.z=Math.atan2(px,py-pc);PS.position.y=py;
 const li=c<1?Math.sin(PI*c):0,le=c>3?Math.sin(PI*(c-3)):0;for(const[v,l,o]of[[vi,li,.5],[ve,le,3.5]]){const d=.3*Math.pow(l,.6);v.g.position.y=TOP-d;const y1=TOP+1.7-d;v.sp.scale.y=y1-(TOP+.96);v.cg.rotation.z=PI-(c-o)*PI/2}
 inM.opacity=c<1?.6:.3;exM.opacity=c>3?.6:.3;
 const top=TOP-.1,h=Math.max(.06,top-cr);room.position.y=cr+h/2;room.scale.y=h;
 const inside=i=>{const r=Math.sqrt(rnd(i))*.88,g=rnd(i+300)*6.283+t*(.6+rnd(i));return V(Math.cos(g)*r,cr+.06+(h-.1)*((rnd(i+90)+Math.sin(t*2+i)*.04+1)%1),Math.abs(Math.sin(g)*r)*.9)};
 for(let i=0;i<NG;i++){let p=inside(i),s=.8+rnd(i+5)*.6,k=1;const fuel=i%4==0;if(c<1){const e=rnd(i+11)*.82,u=(c-e)/.16;if(u<0){p=inC.getPoint(cl(((t*.35+rnd(i+20))%1)*.5));k=li>.02?1:.0;p.y+=(rnd(i+1)-.5)*.4;p.z+=(rnd(i+2)-.5)*.3}else if(u<1){const q=inC.getPoint(.5+u*.5);p=u<.7?q:q.lerp(p,(u-.7)/.3)}COL.set(fuel?'#ffc21a':'#8fd0ff')}
  else if(c<2)COL.set(fuel?'#ffc21a':'#8fd0ff').lerp(new THREE.Color('#ff8a3a'),ss(c-1)*.7);
  else if(c<3){COL.set(i%3?'#ff7a1a':'#ffe08a').lerp(new THREE.Color('#8a7f78'),ss((c-2.45)/.55));s*=1.25}
  else{const e=rnd(i+11)*.8,u=(c-3-e)/.3;COL.set(i%2?'#6b6661':'#8a8580');if(u>=1)k=0;else if(u>0){const q=exC.getPoint(cl(u));p=u<.12?p.lerp(exC.getPoint(0),u/.12):q}}
  O3.position.copy(p);O3.scale.setScalar(s*k*lit+1e-4);O3.updateMatrix();gas.setMatrixAt(i,O3.matrix);gas.setColorAt(i,COL)}gas.instanceMatrix.needsUpdate=gas.instanceColor.needsUpdate=true;
 const f=c>=2&&c<3?Math.pow(1-(c-2),1.6)*cl((c-2)/.03):0;fireL.intensity=f*60*lit;fireL.position.set(0,cr+h*.6,.9);
 tint.color.set(c<1?'#4aa8ff':c<2?'#ffb03a':c<3?'#ff5a14':'#6b6661');tint.opacity=(c<1?.18:c<2?lerp(.2,.42,c-1):c<3?.22+.4*f:.35)*lit;
 if(f>0)for(let i=0;i<16;i++){const p=inside(i*7);p.z+=.3;spr(p.add(EN.position),(.8+rnd(i)*.8)*(.5+f*.7),i%3?'#ff7a1a':'#ffe9a0',.34*Math.sqrt(f)*lit,1)}
 if(c>3)for(let i=0;i<10;i++){const u=(t*.6+rnd(i))%1;spr(V(3.3+(rnd(i+3)-.5)*.5,3-u*2.2,.3).add(EN.position),.5+u*1.1,'#b9b4ae',.5*(1-u)*le,0)}return{c,cr,py,a}}
const sparkMesh=[];// spark
const spark=(k)=>{if(k<=0)return;const p=V(0,TOP-.14,.55).add(EN.position);spr(p,1.7*k,'#bfe6ff',.95*k,1);spr(p,.7*k,'#ffffff',1,1)};
// ---------- motorcycle ----------
const BK=new THREE.Group();BK.position.set(40,0,0);S.add(BK);const wheels=[],paint=M('#e02d1f',{metalness:.3,roughness:.22}),chainPts=[];
{const wh=(x)=>{const g=new THREE.Group();g.position.set(x,.95,0);BK.add(g);add(new THREE.TorusGeometry(.78,.19,18,56),blk,0,0,0,g);add(new THREE.TorusGeometry(.6,.045,10,48),steel,0,0,0,g);for(let i=0;i<10;i++){const s=add(cyl(.018,.018,1.16,8),steel,0,0,0,g);s.rotation.z=i*PI/10}const h=add(cyl(.13,.13,.34),dark,0,0,0,g);h.rotation.x=PI/2;const d=add(new THREE.TorusGeometry(.3,.04,8,36),steel,0,0,.14,g);wheels.push(g)};wh(-1.75);wh(1.75);
 const bar=(a,b,r,m,z=0)=>{const d=b.clone().sub(a),o=add(cyl(r,r,d.length(),18),m,0,0,0,BK);o.position.copy(a.clone().add(b).multiplyScalar(.5));o.position.z+=z;o.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());return o};
 for(const z of[-.24,.24]){bar(V(1.75,.95),V(1.12,2.55),.06,steel,z);bar(V(-1.75,.95),V(-.35,1.05),.075,dark,z);bar(V(-1.55,1.05),V(-.95,2.0),.06,brass,z)}
 bar(V(1.05,2.35),V(-.25,1.0),.08,dark);bar(V(1.0,2.4),V(-1.25,2.05),.07,dark);bar(V(-.3,1),V(-.95,2.05),.07,dark);
 const tank=add(new THREE.SphereGeometry(.62,40,28),paint,.38,2.38,0,BK);tank.scale.set(1.18,.62,.62);tank.rotation.z=.12;const st=add(rb(1.5,.2,.52,.09),blk,-.95,2.28,0,BK);st.rotation.z=.05;const tl=add(rb(.7,.2,.36,.08),paint,-1.65,2.28,0,BK);tl.rotation.z=.28;add(rb(.12,.12,.3,.03),M('#ff2a1a',{emissive:'#ff1a0a',emissiveIntensity:.8}),-1.98,2.36,0,BK);
 const hl=add(new THREE.SphereGeometry(.27,28,20),dark,1.36,2.42,0,BK);hl.scale.x=.8;const gl=add(new THREE.CircleGeometry(.22,32),M('#fff7d8',{emissive:'#ffe9a0',emissiveIntensity:1.2}),1.585,2.42,0,BK);gl.rotation.y=PI/2;
 const hb=bar(V(1.02,2.78,-.55),V(1.02,2.78,.55),.045,steel);const g1=bar(V(.94,2.78,.5),V(.9,2.78,.85),.07,blk);add(rb(.3,.2,.3,.05),blk,1.1,2.72,0,BK);
 const fd=add(new THREE.TorusGeometry(1.02,.09,10,40,1.5),paint,1.75,.95,0,BK);fd.rotation.z=.65;fd.scale.z=2;const rd=add(new THREE.TorusGeometry(1.06,.09,10,40,1.3),paint,-1.75,.95,0,BK);rd.rotation.z=1.1;rd.scale.z=2;
 // engine block with fins
 add(rb(.95,.62,.6,.12),alu,-.02,.98,0,BK);for(let i=0;i<7;i++){const f=add(rb(.62-.0*i,.055,.56,.02),alu,.2+i*.035,1.36+i*.095,0,BK);f.rotation.z=-.28}const cr=add(cyl(.27,.27,.66,36),steel,.12,.95,0,BK);cr.rotation.x=PI/2;
 const ex=add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(.55,1.75,.2),V(.95,1.4,.3),V(.75,.75,.36),V(-.1,.6,.42),V(-1,.68,.44)]),50,.075,14),steel,0,0,0,BK);bar(V(-.95,.68,.45),V(-2.15,.98,.45),.14,steel);
 const sp=add(cyl(.3,.3,.05,28),brass,-1.75,.95,.3,BK);sp.rotation.x=PI/2;const s2=add(cyl(.14,.14,.05,24),brass,-.35,.98,.34,BK);s2.rotation.x=PI/2;
 const road=add(new THREE.PlaneGeometry(60,26),M('#3a4049',{roughness:.95}),0,-.02,0,BK);road.rotation.x=-PI/2;road.castShadow=false}
const lines3=Array.from({length:9},(_,i)=>{const o=add(new THREE.PlaneGeometry(1.1,.12),new THREE.MeshBasicMaterial({color:'#ffe08a'}),0,0,1.35,BK);o.rotation.x=-PI/2;o.castShadow=false;return o});
const chN=74,chain=new THREE.InstancedMesh(rb(.075,.05,.05,.015),M('#ffd23f',{emissive:'#ff9d00',emissiveIntensity:.25,metalness:.6,roughness:.35}),chN);chain.frustumCulled=false;BK.add(chain);
function bike(t,v){wheels.forEach(w=>w.rotation.z=-v);lines3.forEach((l,i)=>l.position.x=9-((v*.87535+i*2.2)%19.8));const x0=-1.75,x1=-.35,r0=.3,r1=.14,L=1.4,P=2*L+PI*(r0+r1);for(let i=0;i<chN;i++){let u=((i/chN*P-v*r0)%P+P)%P,x,y,a=0;if(u<L){x=x0+u;y=.95+lerp(r0,r1+.03,u/L);a=-.1}else if(u<L+PI*r1){const g=PI/2-(u-L)/r1;x=x1+Math.cos(g)*r1;y=.98+Math.sin(g)*r1;a=g-PI/2}else if(u<2*L+PI*r1){const q=(u-L-PI*r1)/L;x=x1-q*L;y=.96-lerp(r1,r0,q);a=.1}else{const g=-PI/2-(u-2*L-PI*r1)/r0;x=x0+Math.cos(g)*r0;y=.95+Math.sin(g)*r0;a=g-PI/2}O3.position.set(x,y,.37);O3.rotation.set(0,0,a);O3.scale.setScalar(1);O3.updateMatrix();chain.setMatrixAt(i,O3.matrix)}O3.rotation.set(0,0,0);chain.instanceMatrix.needsUpdate=true}

const VW={full:[120,V(6.0,4.4,20.6),V(4.6,2.65,0)],fullc:[120,V(6.0,4.4,20.6),V(4.6,2.65,0)],top:[120,V(3.4,5.6,10.6),V(2.3,4.75,0)],crank:[60,V(3.6,1.6,13.2),V(2.7,1.35,0)],bike:[40,V(42.6,3.0,12.4),V(42.0,1.75,0)],chain:[40,V(39.6,1.9,6.4),V(39.95,1.3,0)]};
const BG={full:'#1c5a6c',crank:'#5a4632',bike:'#0e7480',chain:'#1e8a72'},SB=['#1f7fd0','#7446c8','#dd3d18','#4d5661'];
window.VWn=Object.fromEntries(Object.entries(VW).map(([k,v])=>[k,v[0]]));
window.clip=(k,f)=>{const[n,a,b]=VW[k],u=f/n,isB=k=='bike'||k=='chain';si=0;SPR.forEach(q=>q.visible=false);cam.fov=30;cam.position.copy(a);cam.lookAt(b);cam.updateProjectionMatrix();cam.updateMatrixWorld();let ph=k=='crank'?u*2:u*4;const bg=BG[k]||SB[Math.floor(ph%4)];
 EN.visible=!isB;BK.visible=isB;backwall.position.x=isB?40:0;backwall.position.z=isB?-5:-6;backwall.material.color.set(bg);S.background.set(bg);sun.position.set((isB?40:0)-5,9,9);sun.target.position.set(isB?40:0,1.5,0);sun.target.updateMatrixWorld();
 if(isB)bike(f/30,u*2.5133);else{const T0=f/30*1.6;engine(ph,T0,k=='crank'?.25:1);if(ph>1.9&&ph<2.03)spark(.6+.4*Math.sin(f*9))}
 R.render(S,cam)};
window.pts=k=>{clip(k,k=='top'?15:15);const q={cyl:V(1.75,3.4,0),piston:V(-.5,PS.position.y+.35,.85),crank:V(.6,-.7,-.2),rod:V(RD.position.x*.5,RD.position.y+1.2,0),intake:V(-.46,5.6,.2),exhaust:V(.46,5.6,.2),plug:V(0,4.95,.35),cam:V(.46,TOP+2.2,.2),fins:V(1.7,3.0,0),oil:V(0,-1.15,.05),inport:V(-2.4,5.05,.3),export:V(2.6,4.5,.4),chamber:V(0,3.6,.5),spring:V(-.46,5.3,.3)};return Object.fromEntries(Object.entries(q).map(([n,v])=>{const p=v.project(cam);return[n,[Math.round((p.x+1)*960),Math.round((1-p.y)*540)]]}))};window.ready=1;
