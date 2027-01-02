import * as K from './kit.js';
import f1 from './f1.js';import f2 from './f2.js';import f3 from './f3.js';
const {V,cl,mix,ease}=K,FP=24,q=new URLSearchParams(location.search),F={1:f1,2:f2,3:f3}[q.get('f')],W=+(q.get('w')||720);
const ev=[];let now=0;const S=F.build({ev:(n,g=1)=>ev.push([+now.toFixed(3),n,g])});const st=S.st;st.R.setSize(W,W*16/9);
const D=window.DUR||S.beats.map(b=>b.d),start=[];let T=0;D.forEach(d=>{start.push(T);T+=d});let fr=-1,cb=-1;const op=[];
const syl=(b,t)=>{const f=5.6,i=Math.floor(t*f),x=t*f-i,h=Math.abs(Math.sin((i+1)*12.9898+b*78.2)*43758.5)%1;return h<.12?0:Math.sin(Math.PI*x)**.8*(.35+.65*h)};
const cam=st.cam.clone(),look=st.look.clone();
window.total=()=>Math.round(T*FP);window.info=()=>({start,D,ev,op,who:S.beats.map(b=>b.w)});
window.to=i=>{while(fr<i){fr++;const t=now=fr/FP;let b=0;while(b<D.length-1&&t>=start[b+1])b++;const B=S.beats[b],x=t-start[b],k=x/D[b];if(b!==cb){cb=b;for(const P of[S.J,S.C])P.rest();B.once&&B.once()}
  B.go&&B.go(x,k,D[b]);const e=window.ENV?(window.ENV[b][Math.floor(x*FP)]||0):(x<D[b]-.35&&!(B.hush&&x<B.hush)?syl(b,x):0);const sp=S[B.w];sp.P.open=Math.max(sp.P.open*0,e*(B.loud||1));op.push([+e.toFixed(2),B.w]);if(B.mute)B.mute(x,k);S.J.step(t,1/FP);S.C.step(t,1/FP);K.clock(t);S.tick&&S.tick(t,x,k,b);
  const hd=st.hard;st.hard=0;const c=1-Math.exp(-(hd||(B.cut&&x<.05)?1e3:(B.cs||3.2))/FP);cam.lerp(st.cam,c);look.lerp(st.look,c)}
 const h=st.shake;st.shake*=.82;st.c.position.copy(cam).add(V(Math.sin(fr*3.1)*h,Math.cos(fr*4.3)*h,0)).add(V(Math.sin(fr*.03)*.03,Math.cos(fr*.041)*.02,0));st.c.lookAt(look);st.R.render(st.s,st.c)};
window.jpg=()=>st.R.domElement.toDataURL('image/jpeg',.93);window.ok=1;
