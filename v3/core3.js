let D,T,E,W=1920,H=1080,t=0,C={};const S=document.getElementById('s'),PL=document.getElementById('pool');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,p)=>a+(b-a)*p;
const out=p=>1-Math.pow(1-p,4),io=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
const back=p=>{p=cl(p);const c=1.5;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const P=(a,d=.6)=>cl((t-a)/d),O=(a,d=.6)=>out(P(a,d)),I=(a,d=.8)=>io(P(a,d)),B=(a,d=.55)=>P(a,d)<=0?0:back(P(a,d));
const rnd=i=>{const x=Math.sin(i*127.1+3.3)*43758.5453;return x-Math.floor(x)},wob=(f,a=1,p=0)=>Math.sin(t*f+p)*a;
const up=(a,y=50,d=.6)=>`opacity:${cl(P(a,d*.5))};transform:translateY(${(1-O(a,d))*y}px);`;
const n=(x,d=0)=>x.toLocaleString('en-IN',{minimumFractionDigits:d,maximumFractionDigits:d}),us=(x,d=0)=>x.toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
const box=(x,y,w,st,h='')=>`<div class=ab style="left:${x}px;top:${y}px;width:${w}px;${st}">${h}</div>`;
const svg=h=>`<svg width=${W} height=${H} viewBox="0 0 ${W} ${H}">${h}</svg>`;
// weight of a word when spoken: Tamil syllables, or letters in English
const syl=s=>{let k=0;for(let i=0;i<s.length;i++){const c=s[i];if(c>='\u0b85'&&c<='\u0bb9')k+=s[i+1]=='\u0bcd'?0:1;else if(/[a-z0-9]/i.test(c))k+=.38;else if(/[.,?!]/.test(c))k+=.7}return k};
const A=(id,f=0)=>T[id]+(D.len[id]||0)*f;                     // moment inside a spoken line
const K=(id,w,q=0)=>{const s=D.say[id],i=s.indexOf(w,q);if(i<0){console.error('word?',id,w);return T[id]}return A(id,syl(s.slice(0,i))/syl(s))}; // when a word is spoken
const FX={};const fx=(k,a,g=1)=>{if(a>=0)FX[k+'@'+a.toFixed(2)]=[k,+a.toFixed(3),g]}; // sounds, collected for the mix
const cur=()=>D.ids.filter(i=>t>=T[i]-.06).pop()||D.ids[0];
const hex=c=>[1,3,5].map(i=>parseInt(c.substr(i,2),16)),sh=(c,k)=>'rgb('+hex(c).map(v=>Math.round(k<1?v*k:v+(255-v)*(k-1))).join()+')';
const mixc=(a,b,p)=>{a=hex(a);b=hex(b);return'#'+a.map((v,i)=>Math.round(lerp(v,b[i],p)).toString(16).padStart(2,'0')).join('')};
// solid 3D block: left x, base y, depth centre z
const cube=(x,y,z,w,h,d,c,txt='',o=1)=>{if(h<.5)return'';const f=(l,tp,ww,hh,tr,k,q='')=>`<div class=f style="left:${l}px;top:${tp}px;width:${ww}px;height:${hh}px;transform:${tr};background:${sh(c,k)};${o<1?`opacity:${o};`:''}">${q}</div>`;
 return f(x-d/2,y-h,d,h,`translateZ(${z}px) rotateY(-90deg)`,.72)+f(x+w-d/2,y-h,d,h,`translateZ(${z}px) rotateY(90deg)`,.6)+f(x,y-h-d/2,w,d,`translateZ(${z}px) rotateX(90deg)`,1.28)+f(x,y-h,w,h,`translateZ(${z+d/2}px)`,1,txt)};
const flat=(x,y,z,w,h,st,q='',tr='')=>`<div class=f style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;transform:translateZ(${z}px) ${tr};${st}">${q}</div>`;
const stage=(h,rx=-14,ry=-18,z=0,dx=0,dy=0,pp=2000)=>`<div style="position:absolute;inset:0;perspective:${pp}px;perspective-origin:50% 40%"><div style="position:absolute;inset:0;transform-style:preserve-3d;transform-origin:50% 60%;transform:translate3d(${dx}px,${dy}px,${z}px) rotateX(${rx}deg) rotateY(${ry}deg)">${h}</div></div>`;
// a thick card that tips into place
const card=(x,y,w,h,a,c,q,o={})=>{const p=P(a,.7);if(p<=0)return'';const b=back(p),r=(o.ry||0)+(1-b)*(o.from||-60)+wob(.9,1.6,x);return`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;perspective:1600px;opacity:${cl(p*5)}"><div style="width:100%;height:100%;transform:rotateY(${r}deg) rotateX(${(o.rx||4)+wob(.7,1,x)}deg) scale(${lerp(.75,1,b)*(o.s||1)});background:${c};border-radius:34px;box-shadow:0 3px 0 ${sh(c,.86)},0 7px 0 ${sh(c,.8)},0 12px 0 ${sh(c,.72)},0 44px 50px rgba(0,0,0,.2);position:relative;overflow:hidden">${q}</div></div>`};
// 3D pictures live in fixed elements so that they never flash
let used=0;const pool=[];const im=(k,x,y,s,a=-9,o={})=>{const p=P(a,.55);if(p<=0)return;let e=pool[used];if(!e){e=document.createElement('img');e.decoding='sync';e.className='ab';PL.append(e);pool.push(e)}used++;const u='em/'+k+'.png';if(e.dataset.k!=u){e.src=u;e.dataset.k=u}
 e.style.cssText=`left:${x-s/2}px;top:${y-s/2}px;width:${s}px;height:${s}px;opacity:${cl(p*5)*(o.o??1)};transform:rotate(${o.r||0}deg) scale(${back(p)*(o.fx||1)},${back(p)});z-index:${o.z||0};filter:${o.f||'drop-shadow(0 18px 14px rgba(0,0,0,.22))'}`};
const nb=c=>c.replace(/(\S+-\S+)/g,'<span style="white-space:nowrap">$1</span>');
let scene=()=>'';
window.init=async d=>{D=d;T=d.T;E=d.dur;await document.fonts.ready;await Promise.all([...document.fonts].map(f=>f.load().catch(()=>0)));await Promise.all(d.pics.map(k=>{const i=new Image();i.src='em/'+k+'.png';return i.decode()}));if(window.pre)await window.pre()};
window.seek=x=>{t=x;used=0;const h=scene();S.innerHTML=h;for(let i=used;i<pool.length;i++)pool[i].style.opacity=0};
window.sounds=()=>{for(let x=0;x<E;x+=.4)seek(x);return Object.values(FX)};
