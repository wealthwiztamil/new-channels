/* film style: photo-real moving pictures with a few big words */
const drawK3=draw,needK3=clipNeed,initK3=window.init,sndK3=window.sounds;const FQ=[];let FM={};
const fu=(i,l)=>`film/${OPT.film}_${i}_${String(Math.max(0,Math.min((FM[i]||1)-1,Math.floor(l*30)))).padStart(4,'0')}.jpg`;
const cur=()=>D.ids[Math.max(0,D.ids.findLastIndex(i=>t>=T[i]-.06))];
clipNeed=async()=>{if(!OPT.film)return needK3();const i=cur();if(!FM[i])return;const u=fu(i,t-T[i]+.06);if(!IM[u]){await load(u);FQ.push(u);while(FQ.length>10)delete IM[FQ.shift()]}};
window.init=async d=>{await initK3(d);if(OPT.film)FM=await(await fetch(`film/${OPT.film}.json`)).json()};
const shadow=(b,c='rgba(0,0,0,.75)')=>{g.shadowColor=c;g.shadowBlur=b;g.shadowOffsetY=4};
const rich=(s,x,y,z,al,mw,p=1)=>{const ws=s.split(/(\*[^*]+\*)/).filter(Boolean).flatMap(q=>q[0]=='*'?q.slice(1,-1).split(/(?<= )/).map(w=>[w,AC]):q.split(/(?<= )/).map(w=>[w,'#fff']));font(z,800);let m=g.measureText(s.replace(/\*/g,'')).width;if(m>mw){z*=mw/m;font(z,800);m=mw}let cx=al=='c'?x-m/2:x;const n=ws.length;ws.forEach(([w,c],j)=>{const e=ss(cl(p*(n+1.5)-j*1));const ww=g.measureText(w).width;if(e>0){g.save();g.globalAlpha=e;shadow(20);g.fillStyle=c;g.textAlign='left';g.textBaseline='middle';g.fillText(w,cx,y+z*.06+(1-e)*26);g.restore()}cx+=ww});return m};
const FXR={rain(){g.save();g.strokeStyle='rgba(225,235,245,.30)';for(let i=0;i<150;i++){const r=v=>{const x=Math.sin(i*v)*43758.5;return x-Math.floor(x)},sp=1500+900*r(12.9),y=((r(78.2)*1300+t*sp)%1300)-120,x=r(37.7)*2050-40-y*.05,l=40+50*r(5.1);g.lineWidth=1+1.6*r(9.4);g.beginPath();g.moveTo(x,y);g.lineTo(x-l*.05,y+l);g.stroke()}g.restore();fx('wind',.1,.35);fx('drip',.3,.35)},
 motes(){for(let i=0;i<34;i++){const r=v=>{const x=Math.sin(i*v+1)*43758.5;return x-Math.floor(x)},x=(r(12.9)*1920+Math.sin(t*.3+i)*60+t*12)%1920,y=(r(78.2)*1080-t*(8+14*r(3.3))+Math.sin(t*.7+i*2)*18+2160)%1080,s=3+9*r(5.5);const q=g.createRadialGradient(x,y,0,x,y,s);q.addColorStop(0,`rgba(255,226,160,${.10+.3*(.5+.5*Math.sin(t*1.3+i))})`);q.addColorStop(1,'rgba(255,226,160,0)');g.fillStyle=q;g.fillRect(x-s,y-s,2*s,2*s)}},
 steam(){for(let i=0;i<16;i++){const u=((t*.22+i/16)%1),x0=[640,830,1010][i%3],x=x0+Math.sin(t*1.1+i*2+u*5)*34*u,y=560-u*330,s=36+90*u,q=g.createRadialGradient(x,y,0,x,y,s);q.addColorStop(0,`rgba(255,250,240,${.13*Math.sin(Math.PI*u)})`);q.addColorStop(1,'rgba(255,250,240,0)');g.fillStyle=q;g.fillRect(x-s,y-s,2*s,2*s)}},
 wave(){for(let i=0;i<4;i++){const u=((LT*1.1+i/4)%1);if(LT>LL*.9)return;g.save();g.translate(1430,330);g.strokeStyle=`rgba(255,240,215,${.55*(1-u)})`;g.lineWidth=10*(1-u)+2;g.beginPath();g.arc(-120,30,170+u*420,-.75,.62);g.stroke();g.restore()}fx('buzz',.5,.55)},
 bees(){fx('buzz',.4,.18)}};
draw=()=>{if(!OPT.film)return drawK3();const n=Math.max(0,D.ids.findLastIndex(i=>t>=T[i]-.06)),i=D.ids[n],b=BOOK[i],c=i[0],ch=CHAP[c],lt=t-T[i];ID=i;LT=lt;LL=D.len[i];AC=ch.ac;
 if(b.keys)calcScene(b.w[1],b.keys);
 else{const im=IM[fu(i,lt+.06)];if(im&&im.naturalWidth)g.drawImage(im,0,0,1920,1080);(b.fx||[]).forEach(k=>FXR[k]());
  const v=g.createLinearGradient(0,b.mid?0:430,0,1080);if(b.art&&!(b.t||[]).length){v.addColorStop(0,'rgba(0,0,0,0)')}else if(b.mid){v.addColorStop(0,'rgba(6,6,12,.34)');v.addColorStop(.5,'rgba(6,6,12,.52)');v.addColorStop(1,'rgba(6,6,12,.5)')}else{v.addColorStop(0,'rgba(6,6,12,0)');v.addColorStop(.6,'rgba(6,6,12,.5)');v.addColorStop(1,'rgba(6,6,12,.84)')}g.fillStyle=v;g.fillRect(0,0,1920,1080);
  if(b.art)b.art();const L=b.t||[];if(!L.length){}else if(b.mid){const zs=L.map(q=>q[2]||110),H=zs.reduce((a,z)=>a+z*1.5,0);let y=(b.my||540)-H/2;L.forEach(([k,s],j)=>{const z=zs[j],p=P(k===0?.1:K(k),b.slow||.7);y+=z*.75;if(p>0){fx(j?'swish':'chime',k===0?.1:K(k),.5);rich(s,960,y,z,'c',1700,p)}y+=z*.75})}
  else{const zs=L.map(q=>q[2]||92),x0=b.no?290:100;let Y=1000;const seen=L.map(([k])=>k===0?.1:K(k));for(let j=L.length-1;j>=0;j--){const z=zs[j],p=P(seen[j],.55);const y=Y-z*.6;if(p>0){fx('swish',seen[j],.5);rich(L[j][1],x0,y,z,'l',1920-x0-90,p)}Y-=z*1.36}
   const p=ss(P(.12,.5));if(!b.no){g.fillStyle=AC;rr(68,lerp(1000,Y+10,p),9,(990-Y)*p,5);g.fill()}else{const e=B(.05,.45);if(e>0){fx('ding',.05,.7);at(180,Y+(1000-Y)/2-4,e,()=>{g.save();shadow(30,'rgba(0,0,0,.6)');g.fillStyle=AC;g.beginPath();g.arc(0,0,84,0,7);g.fill();g.restore();tx(String(b.no),0,2,120,'#15131c','center')})}}}}
 const T0=OPT.tag;if(T0&&c!='a'){font(30,600);g.save();g.globalAlpha=.8;shadow(10);tx(T0,1860,56,32,'#fff','right',0,600);g.restore()}
 g.fillStyle='rgba(255,255,255,.18)';g.fillRect(0,1074,1920,6);g.fillStyle=AC;g.fillRect(0,1074,1920*t/D.dur,6);
 /* soft dissolves through black between chapters */
 const pv=n&&D.ids[n-1][0]!=c;if(pv&&lt<.3){g.fillStyle=`rgba(0,0,0,${1-ss(lt/.3)})`;g.fillRect(0,0,1920,1080)}const nx=D.ids[n+1];if(nx&&nx[0]!=c){const q=(T[nx]-t)/.18;if(q<1){g.fillStyle=`rgba(0,0,0,${1-cl(q)})`;g.fillRect(0,0,1920,1080)}}
 const a=cl(t/.4),z=cl((D.dur-t)/.8),o=Math.min(a,z);if(o<1){g.fillStyle=`rgba(0,0,0,${1-o})`;g.fillRect(0,0,1920,1080)}};
window.sounds=async()=>{if(!OPT.film)return sndK3();const o=draw;for(let x=0;x<D.dur;x+=.2){t=x;draw()}return Object.values(FX)};
