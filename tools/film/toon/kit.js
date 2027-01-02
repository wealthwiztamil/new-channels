// kit.js: stage, people and nature for the cartoon films. Everything is drawn here, nothing is loaded.
import * as THREE from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
export const T=THREE,V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z);
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t,ease=x=>{x=cl(x);return x*x*(3-2*x)},back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2},seg=(t,a,b)=>cl((t-a)/(b-a));
let sd=7;export const rnd=(a=0,b=1)=>{sd=(sd*16807)%2147483647;return a+(b-a)*sd/2147483647};
export const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.72,metalness:0,envMapIntensity:.3,...o});
export const mesh=(g,m,x=0,y=0,z=0,sh=1)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=!!sh;o.receiveShadow=true;return o};
export const ball=(r,m,x,y,z,sx=1,sy=1,sz=1)=>{const o=mesh(new THREE.SphereGeometry(r,32,24),m,x,y,z);o.scale.set(sx,sy,sz);return o};
export const box=(w,h,d,m,x,y,z)=>mesh(new THREE.BoxGeometry(w,h,d),m,x,y,z);
export const cyl=(a,b,h,m,x,y,z,n=24)=>mesh(new THREE.CylinderGeometry(a,b,h,n),m,x,y,z);
export const tube=(P,r,m,n=24,k=8)=>mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P),n,r,k),m);
export function stage(W,H,o={}){
  const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.NeutralToneMapping;R.toneMappingExposure=o.exp||.74;document.body.append(R.domElement);
  const s=new THREE.Scene(),c=new THREE.PerspectiveCamera(38,W/H,.1,400);const pm=new THREE.PMREMGenerator(R);s.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
  const top=new THREE.Color(o.top||'#2f8fe0'),bot=new THREE.Color(o.bot||'#ffe9c9');s.fog=new THREE.Fog(o.fog||'#cfe6ef',o.f0||26,o.f1||110);
  const sky=new THREE.Mesh(new THREE.SphereGeometry(200,32,16),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:{a:{value:top},b:{value:bot}},vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 p;uniform vec3 a,b;void main(){float h=clamp(p.y/200.*1.9+.06,0.,1.);gl_FragColor=vec4(mix(b,a,pow(h,.7)),1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}'}));s.add(sky);
  const hem=new THREE.HemisphereLight(o.hs||'#d6ecff',o.hg||'#8a7a45',0.9),sun=new THREE.DirectionalLight(o.sun||'#ffe0a8',3.0),rim=new THREE.DirectionalLight('#9fd0ff',1.1);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-9,right:9,top:12,bottom:-7,near:1,far:60});sun.shadow.bias=-.0004;sun.shadow.normalBias=.03;rim.position.set(-6,5,-8);s.add(hem,sun,sun.target,rim);
  const st={R,s,c,sun,hem,rim,sky,top,bot,look:V(0,1.2,0),cam:V(0,1.6,7),shake:0,upd:[],
    aim(x,y,z){sun.target.position.set(x,y,z);sun.position.set(x+(o.sx??7),y+11,z+(o.sz??8))}};st.aim(0,0,0);return st}
export function cloud(s,x,y,z,k=1){const g=new THREE.Group(),m=M('#ffffff',{roughness:1,emissive:'#c8dcec',emissiveIntensity:.35,fog:false});for(let i=0;i<7;i++){const b=ball(rnd(.9,1.7),m,(i-3)*1.05,rnd(-.2,.55)-Math.abs(i-3)*.17,rnd(-.5,.5),1,.78,1);b.castShadow=false;g.add(b)}g.position.set(x,y,z);g.scale.setScalar(k);s.add(g);return g}
export function hills(s,c,z,h,n=9){for(let i=0;i<n;i++){const b=ball(1,M(c,{roughness:1}),(i-n/2)*13+rnd(-4,4),-2,z+rnd(-6,6),rnd(10,15),h*rnd(.7,1.25),9);b.castShadow=false;s.add(b)}}
export function palm(s,x,z,h=5){const g=new THREE.Group(),P=[];for(let i=0;i<=6;i++)P.push(V(Math.sin(i/6*1.3)*.7,h*i/6,0));g.add(tube(P,.13,M('#8d6a45'),20,8));const t=P[6];for(let i=0;i<9;i++){const a=i/9*6.283,L=[];for(let j=0;j<=6;j++){const q=j/6;L.push(V(t.x+Math.cos(a)*q*1.9,t.y+.55*Math.sin(q*2.5)-q*q*.9,Math.sin(a)*q*1.9))}const f=tube(L,.13,M(i%2?'#3f9b3c':'#58b548'),12,5);f.scale.y=1;g.add(f)}for(let i=0;i<4;i++)g.add(ball(.16,M('#6f8f2c'),t.x+Math.cos(i*1.6)*.22,t.y-.12,Math.sin(i*1.6)*.22));g.position.set(x,0,z);g.rotation.y=rnd(0,6);s.add(g);return g}
export function bush(s,x,y,z,r,c){const g=new THREE.Group();for(let i=0;i<6;i++)g.add(ball(r*rnd(.55,.9),M(i%2?c:new THREE.Color(c).offsetHSL(.01,.02,.06)),rnd(-r,r)*.8,rnd(0,r)*.7,rnd(-r,r)*.8));g.position.set(x,y,z);s.add(g);return g}
const TM={value:0};export const clock=t=>{TM.value=t};
export function blades(s,pts,h,c1,c2,w=.05){const g=new THREE.ConeGeometry(w,1,4,4);g.translate(0,.5,0);const m=M('#ffffff',{roughness:.85,side:2});m.onBeforeCompile=q=>{q.uniforms.tm=TM;q.vertexShader='uniform float tm;\n'+q.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
 vec3 ip=vec3(instanceMatrix[3][0],0.,instanceMatrix[3][2]);float k=position.y*position.y;transformed.x+=k*(.22*sin(tm*1.9+ip.x*.55+ip.z*.35)+.12+.1*sin(ip.x*37.+ip.z*19.));transformed.z+=k*.16*sin(ip.x*23.-ip.z*11.);`)};
  const I=new THREE.InstancedMesh(g,m,pts.length),q=new THREE.Object3D(),a=new THREE.Color(c1),b=new THREE.Color(c2),c=new THREE.Color();pts.forEach((p,i)=>{q.position.set(p[0],p[1]||0,p[2]);q.scale.set(1,h*rnd(.7,1.2),1);q.rotation.y=rnd(0,6);q.updateMatrix();I.setMatrixAt(i,q.matrix);I.setColorAt(i,c.copy(a).lerp(b,rnd()))});I.receiveShadow=true;I.castShadow=false;s.add(I);return I}
export function water(s,w,d,x,y,z,c='#3f9fb5'){const g=new THREE.PlaneGeometry(w,d,50,50);g.rotateX(-Math.PI/2);const m=new THREE.MeshPhysicalMaterial({color:c,roughness:.12,metalness:.05,clearcoat:1,envMapIntensity:1.1});m.onBeforeCompile=q=>{q.uniforms.tm=TM;q.vertexShader='uniform float tm;\n'+q.vertexShader.replace('#include <beginnormal_vertex>','vec3 objectNormal=normalize(vec3(.10*sin(position.x*2.3+tm*1.6)+.07*sin(position.z*3.7-tm*2.1),1.,.1*cos(position.z*2.6+tm*1.9)+.06*sin(position.x*4.1+tm)));')};const o=mesh(g,m,x,y,z,0);s.add(o);return o}
// small bits that fly: mud, drops, stones, leaves
export function burst(st,x,y,z,c,n=24,k=1,r=.07,t0=0){const g=new THREE.Group(),P=[];for(let i=0;i<n;i++){const b=ball(r*rnd(.5,1.5),M(c,{roughness:.4}),0,0,0);const a=rnd(0,6.28),v=rnd(.6,1.6)*k;P.push([b,Math.cos(a)*v,rnd(2.2,5)*k**.7,Math.sin(a)*v]);g.add(b)}g.position.set(x,y,z);g.visible=false;st.s.add(g);return t=>{const q=t-t0;g.visible=q>0&&q<1.5;if(g.visible)P.forEach(([b,a,v,d])=>{b.position.set(a*q,Math.max(-.1,v*q-5.5*q*q),d*q);b.scale.setScalar(cl(1.5-q))})}}
const A0=V(),A1=V(),A2=V(),UP=V(0,1,0);
function limb(g,r1,r2,m1,m2){const a=mesh(new THREE.CylinderGeometry(r1,r1,1,20),m1),b=mesh(new THREE.CylinderGeometry(r2,r1,1,20),m2||m1),j=ball(r1*1.0,m1,0,0,0),e=ball(r2*1.0,m2||m1,0,0,0);g.add(a,b,j,e);
  const put=(o,p,q)=>{o.position.copy(p).add(q).multiplyScalar(.5);A2.copy(q).sub(p);o.scale.y=Math.max(.001,A2.length());o.quaternion.setFromUnitVectors(UP,A2.normalize())};
  return(p,q,L,bend)=>{A0.copy(q).sub(p);const d=Math.min(A0.length(),2*L*.999);A0.normalize();const e2=p.clone().addScaledVector(A0,d),h=Math.sqrt(Math.max(0,L*L-d*d/4));A1.copy(bend).addScaledVector(A0,-bend.dot(A0)).normalize();const k=p.clone().addScaledVector(A0,d/2).addScaledVector(A1,h);put(a,k,p);put(b,e2,k);j.position.copy(k);e.position.copy(e2);return[e2,k]}}
function hand(m,r){const g=new THREE.Group();g.add(ball(r,m,0,0,0,1,1.05,.72));for(let i=0;i<4;i++){const f=mesh(new THREE.CapsuleGeometry(r*.27,r*.75,4,10),m,(i-1.5)*r*.5,r*1.15,0);f.rotation.z=-(i-1.5)*.16;g.add(f)}const t=mesh(new THREE.CapsuleGeometry(r*.28,r*.6,4,10),m,-r*.95,r*.25,r*.1);t.rotation.z=.9;g.add(t);return g}
/** person(o): a cartoon person. P holds the wishes (where the hands are, how the face is); step() moves softly towards them. */
export function person(st,o){
  const g=new THREE.Group(),S=o.h,sk=M(o.skin,{roughness:.55}),B=new THREE.Group(),Hd=new THREE.Group();g.add(B);B.add(Hd);st.s.add(g);
  const hip=.47*S,sh=.72*S,hr=.17*S*(o.head||1),bw=.135*S*(o.fat||1);
  // body
  const prof=[[.0,hip-.07*S],[bw*.86,hip-.06*S],[bw*1.06,hip],[bw*1.1,hip+.08*S],[bw*.98,hip+.16*S],[bw*.78,sh-.005*S],[bw*.42,sh+.045*S],[0,sh+.05*S]].map(p=>new THREE.Vector2(...p));
  const sp=new THREE.SplineCurve(prof),lg=new THREE.LatheGeometry(sp.getPoints(36),48);if(o.stripes){const c=[],P=lg.attributes.position,C=o.stripes.map(x=>new THREE.Color(x));for(let i=0;i<P.count;i++){const a=Math.atan2(P.getX(i),P.getZ(i)),k=Math.floor(((a/6.2832+1)%1)*12)%C.length;const q=C[k];c.push(q.r,q.g,q.b)}lg.setAttribute('color',new THREE.Float32BufferAttribute(c,3))}
  const body=mesh(lg,M(o.stripes?'#fff':o.shirt,{vertexColors:!!o.stripes}));body.scale.z=.84;B.add(body);B.add(cyl(hr*.33,hr*.4,.1*S,sk,0,sh+.06*S,0));
  const pants=M(o.pants);B.add(ball(bw*1.04,pants,0,hip-.035*S,0,1,.62,.86));
  const arm=[limb(g,.041*S,.034*S,M(o.sleeve||o.shirt),sk),limb(g,.041*S,.034*S,M(o.sleeve||o.shirt),sk)],leg=[limb(g,.062*S,.046*S,pants,o.short?sk:pants),limb(g,.062*S,.046*S,pants,o.short?sk:pants)];
  const hands=[hand(sk,.052*S),hand(sk,.052*S)],feet=[0,1].map(()=>{const f=new THREE.Group(),m=M(o.shoe);f.add(ball(.062*S,m,0,.02*S,.045*S,.86,.62,1.5));if(o.curl)f.add(tube([V(0,.02*S,.12*S),V(0,.05*S,.17*S),V(0,.1*S,.165*S),V(0,.1*S,.135*S)],.022*S,m,14,8),ball(.026*S,M('#ffd23f',{metalness:.5,roughness:.3}),0,.105*S,.125*S));return f});g.add(...hands,...feet);
  // head
  Hd.position.set(0,sh+.09*S,0);const C=new THREE.Group();C.position.y=hr*.92;Hd.add(C);const hx=1,hy=1.06,hz=.94;C.add(ball(hr,sk,0,0,0,hx,hy,hz));
  const on=(u,v,k=1)=>{const x=u*hr,y=v*hr,q=1-(x/(hr*hx))**2-(y/(hr*hy))**2;return V(x,y,Math.sqrt(Math.max(.02,q))*hr*hz*k)};
  for(const e of[-1,1])C.add(ball(hr*.2,sk,e*hr*.97,-.02*hr,-.05*hr,.55,1,.8));
  C.add(ball(hr*(o.nose||.15),M(o.nosec||o.skin,{roughness:.35}),0,-.1*hr,hr*.97));
  if(o.cheek)for(const e of[-1,1]){const p=on(e*.56,-.24,1.0);const k=ball(hr*.15,M(o.cheek,{roughness:.7}),p.x,p.y,p.z*.985,1,.9,.3);k.lookAt(k.position.clone().multiplyScalar(2));k.castShadow=false;C.add(k)}
  const eyes=[-1,1].map(e=>{const q=new THREE.Group(),p=on(e*.34,.2,.9);q.position.copy(p);q.rotation.y=e*.16;const r=hr*.245;q.add(ball(r,M('#ffffff',{roughness:.15}),0,0,0,.92,1.08,.72));const ir=new THREE.Group();const a=ball(r*.56,M(o.iris||'#5a3318',{roughness:.2}),0,0,0,1,1,.35),b=ball(r*.34,M('#0b0605',{roughness:.1}),0,0,r*.11,1,1,.35),h=ball(r*.14,M('#ffffff',{emissive:'#fff',emissiveIntensity:.9}),-r*.16,r*.2,r*.2,1,1,.5);for(const x of[a,b,h])x.castShadow=false;ir.add(a,b,h);q.add(ir);
    const lid=mesh(new THREE.SphereGeometry(r*1.09,24,16,0,6.2832,0,Math.PI/2),sk);const lw=new THREE.Group();lw.scale.set(.95,1.1,.8);lw.add(lid);q.add(lw);C.add(q);const br=mesh(new THREE.CapsuleGeometry(hr*.052,hr*.33,4,10),M(o.brow||'#1d120c'));br.rotation.z=Math.PI/2;const bg=new THREE.Group();bg.add(br);C.add(bg);return{q,ir,lid,bg,e,r}});
  // mouth
  const N=20,RW=5;const sheet=(c,k)=>{const q=new THREE.BufferGeometry(),ix=[],W=RW+1;for(let i=0;i<N;i++)for(let j=0;j<RW;j++){const a=i*W+j;ix.push(a,a+1,a+W,a+W,a+1,a+W+1)}q.setIndex(ix);q.setAttribute('position',new THREE.BufferAttribute(new Float32Array((N+1)*W*3),3));const m=mesh(q,new THREE.MeshBasicMaterial({color:c,side:2,toneMapped:false}),0,0,0,0);m.frustumCulled=false;C.add(m);return(i,u,up,lo)=>{for(let j=0;j<=RW;j++){const p=on(u,mix(up,lo,j/RW),k);q.attributes.position.setXYZ(i*W+j,p.x,p.y,p.z)}q.attributes.position.needsUpdate=true}};
  const dark=sheet('#4a0d12',1.016),tee=sheet('#fff8ec',1.026),ton=sheet('#e8606a',1.022);
  function mouth(op,sm,wd){const w=.34*wd,y0=(o.my||-.44);for(let i=0;i<=N;i++){const k=i/N*2-1,u=k*w,b=Math.sqrt(Math.max(0,1-k*k)),c=y0+sm*(k*k-.35)*.17,up=c+.02+op*b*.1,lo=c-.02-op*b*.3;dark(i,u,up,lo);const e=Math.min(1,op*4);tee(i,u*.94,up-.004,Math.max(lo,up-.085*e*b));ton(i,u*.66,Math.max(lo,Math.min(up,lo+.14*op*b)),lo+.003)}}
  const X={g,B,Hd,C,hr,S,on,hands,feet,spin:0};if(o.dress)o.dress(X);
  const D={x:0,y:0,z:0,ry:0,lean:0,tilt:0,sq:1,crouch:0,hy:0,hp:0,hr:0,ex:0,ey:0,brow:0,bt:0,lid:.16,smile:.5,open:0,wide:1,lx:.17,ly:.34,lz:.1,rx:-.17,ry2:.34,rz:.1,lt:0,rt:0,walk:0,flx:0,fly:0,frx:0,fry:0},P={...D},c={...D},v={};X.P=P;X.c=c;X.base=D;
  X.pose=q=>Object.assign(P,q);X.rest=()=>{const k=['x','y','z','ry'];for(const n in D)if(!k.includes(n))P[n]=D[n]};X.snap=()=>{for(const n in D){c[n]=P[n];v[n]=0}};
  const fast={open:60,lid:45,x:1e9,y:1e9,z:1e9,walk:1e9,ex:30,ey:30,sq:26};let ph=0;const off=rnd(0,9);
  X.step=(t,dt)=>{for(const n in D){const w=fast[n]||13;if(w>1e8){c[n]=P[n];continue}if(w>20){c[n]+=(P[n]-c[n])*(1-Math.exp(-w*.55*dt));continue}const k=2;for(let i=0;i<k;i++){const h=dt/k,a=w*w*(P[n]-c[n])-2*w*(n==='open'||n==='lid'?1:.62)*(v[n]||0);v[n]=(v[n]||0)+a*h;c[n]+=v[n]*h}}
    const br=Math.sin(t*2.1+off)*.006*S;ph+=c.walk*dt*7;const w=Math.min(1,Math.abs(c.walk)),bob=Math.abs(Math.sin(ph))*.035*S*w;
    g.position.set(c.x,c.y+bob-c.crouch*S,c.z);g.rotation.y=c.ry;g.rotation.z=X.roll||0;g.scale.set(1/Math.sqrt(c.sq),c.sq,1/Math.sqrt(c.sq));
    B.rotation.set(c.lean,0,c.tilt+Math.sin(ph)*.05*w);B.position.y=br;body.scale.x=1+br*.8;
    const bm=new THREE.Matrix4().makeRotationFromEuler(B.rotation),tr=p=>p.applyMatrix4(bm).add(B.position);
    for(const e of[0,1]){const s=e?-1:1,sw=Math.sin(ph+(e?Math.PI:0))*w;
      const a=tr(V(s*bw*.78,sh-.03*S,0)),hx_=e?c.rx:c.lx,hy_=e?c.ry2:c.ly,hz_=e?c.rz:c.lz;const q=V(hx_*S,(hy_+.02*Math.sin(t*1.7+off+e))*S,hz_*S+sw*.13*S);const[en,el]=arm[e](a,q,.175*S,V(s*.75,-.35,-.65));const hn=hands[e];hn.position.copy(en);A2.copy(en).sub(el).normalize();hn.quaternion.setFromUnitVectors(UP,A2);hn.rotateY((e?c.rt:c.lt)+(e?Math.PI:0));
      const l=V(s*.062*S,hip-.05*S,0).add(V(0,B.position.y,0)),f=V(s*.075*S+(e?c.frx:c.flx)*S,.045*S+c.crouch*S+Math.max(0,Math.cos(ph+(e?Math.PI:0)))*.09*S*w+(e?c.fry:c.fly)*S-bob,Math.sin(ph+(e?Math.PI:0))*.15*S*w);const[fe]=leg[e](l,f,.225*S,V(s*.25,0,1));feet[e].position.set(fe.x,fe.y-.045*S,fe.z);feet[e].rotation.set(-Math.sin(ph+(e?Math.PI:0))*.3*w,s*.22,0)}
    Hd.rotation.set(c.hp-c.lean*.5,c.hy,c.hr);
    const bl=((t*.31+off)%1)<.035?1:0;eyes.forEach(E=>{const L=cl(Math.max(c.lid,bl));E.lid.rotation.x=mix(-1.25,.42,L);E.ir.position.set(c.ex*E.r*.34,c.ey*E.r*.36,E.r*.66);E.ir.rotation.set(-c.ey*.3,c.ex*.35,0);const p=on(E.e*.34,.5+c.brow*.13,1.05);E.bg.position.copy(p);E.bg.rotation.set(0,E.e*.3,-E.e*c.bt*.5)});
    mouth(cl(c.open,0,1.25),c.smile,c.wide);if(X.extra)X.extra(t,dt,c)};
  return X}
const gold=()=>M('#ffc928',{metalness:.65,roughness:.28});
/** Kattiyangaran, our own street play jester */
export const joker=st=>person(st,{h:1.9,skin:'#b9743f',stripes:['#e0263c','#ffc21f','#1b8f6b'],shirt:'#e0263c',sleeve:'#ffc21f',pants:'#3f2b8c',shoe:'#e0263c',curl:1,my:-.5,cheek:'#ff6f7d',nose:.17,nosec:'#f0503c',brow:'#17100c',fat:1.12,head:1.06,dress(X){
  const{C,B,hr,S}=X,a=M('#e0263c'),b=M('#ffc21f'),c=M('#1b8f6b');
  // cap: a leaning cone in rings with bells
  const cap=new THREE.Group(),n=7;let px=0,py=hr*.56;for(let i=0;i<n;i++){const q=i/n,r=hr*(1.03-.86*q**.85),r2=hr*(1.03-.86*((i+1)/n)**.85),h=hr*.235;const m=cyl(r2,r,h*1.06,[a,b,c][i%3],px,py+h/2,-hr*.05,32);const t=-.10*i*.6;m.rotation.z=t;cap.add(m);px+=Math.sin(-t)*h*1.0;py+=Math.cos(t)*h*.97}
  cap.add(ball(hr*.17,gold(),px,py+hr*.06,-hr*.05));const br=mesh(new THREE.TorusGeometry(hr*.99,hr*.13,14,40),gold(),0,hr*.56,-hr*.03);br.rotation.x=Math.PI/2-.08;cap.add(br);for(let i=0;i<12;i++){const t=i/12*6.283;cap.add(ball(hr*.075,i%2?a:c,Math.sin(t)*hr*1.1,hr*.56+Math.cos(t)*hr*.08,Math.cos(t)*hr*1.1-hr*.03))}C.add(cap);X.cap=cap;
  // moustache
  X.mus=[-1,1].map(e=>{const g=new THREE.Group(),m=M('#17100c',{roughness:.6});g.add(tube([V(e*.02*hr,-.29*hr,.98*hr),V(e*.22*hr,-.31*hr,.97*hr),V(e*.45*hr,-.36*hr,.84*hr),V(e*.66*hr,-.3*hr,.72*hr),V(e*.74*hr,-.16*hr,.7*hr),V(e*.66*hr,-.08*hr,.78*hr)],hr*.055,m,24,8));C.add(g);return g});
  // forehead mark, collar, belt with bells
  const tk=X.on(0,.44,1.01);C.add(ball(hr*.065,M('#c4122a'),tk.x,tk.y,tk.z,.8,1.5,.35));
  for(let i=0;i<9;i++){const t=i/9*6.283,p=mesh(new THREE.ConeGeometry(.045*S,.11*S,4),[b,a,c][i%3],Math.sin(t)*.105*S,.735*S,Math.cos(t)*.095*S);p.rotation.set(Math.cos(t)*2.25,0,-Math.sin(t)*2.25);B.add(p);B.add(ball(.014*S,gold(),Math.sin(t)*.15*S,.705*S,Math.cos(t)*.135*S))}
  const bt=mesh(new THREE.TorusGeometry(.158*S,.018*S,10,40),gold(),0,.5*S,0);bt.rotation.x=Math.PI/2;bt.scale.y=.86;B.add(bt);X.extra=(t,dt,c)=>{cap.rotation.z=-c.hr*.25+Math.sin(t*5)*.012}}});
/** Chinnu, the boy who believes nothing */
export const boy=st=>person(st,{h:1.28,skin:'#a8683a',shirt:'#ffb01f',pants:'#2468c9',short:1,shoe:'#f4f4f4',nose:.13,head:1.34,brow:'#140d09',iris:'#4a2a14',dress(X){const{C,B,hr,S}=X,m=M('#1a110d',{roughness:.5});const h=mesh(new THREE.SphereGeometry(hr*1.045,32,20,0,6.2832,0,1.42),m,0,hr*.05,-hr*.07);h.scale.set(1.01,1.06,.99);h.rotation.x=-.34;C.add(h);for(let i=0;i<11;i++){const a=(i-5)*.25,q=mesh(new THREE.ConeGeometry(hr*.17,hr*.52,10),m,Math.sin(a)*hr*.72,hr*(.86+.2*Math.cos(a)),hr*(.3-.5*(i%2)));q.rotation.set(.5-(i%2)*.9,0,-a*1.1+.2);C.add(q)}
  for(const e of[-1,1]){const t=tube([V(e*.085*S,.76*S,-.03*S),V(e*.095*S,.72*S,.095*S),V(e*.1*S,.6*S,.125*S),V(e*.105*S,.52*S,.1*S)],.017*S,M('#d8324a'),16,8);B.add(t)}const bag=box(.24*S,.25*S,.1*S,M('#d8324a'),0,.62*S,-.15*S);B.add(bag);B.add(box(.17*S,.1*S,.03*S,M('#ff6b57'),0,.58*S,-.21*S))}});
