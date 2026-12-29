/* samples: realistic moving pictures behind the dolls (z_ clips) and the tall 1080x1920 layout for Shorts */
const FN={logo_fintech:142,logo_gtc:140,logo_wallet:151,logo_vazhi:151,logo_nattu:110,logo_kalam:119,vaz_a1:294,vaz_b2:223,vaz_b3:166,vaz_b4:151,vaz_c1:123,vaz_c2:264,una_b1:100,una_a1:227,vaz_c3:226,vaz_c4:208,vaz_e2:196};
const cf5=cf;cf=(b,lt,L)=>{const v=b.clip[0];if(!v.startsWith('z_'))return cf5(b,lt,L);return[v,Math.min(FN[v.slice(2)]-1,Math.max(0,Math.floor((lt+.1)*(b.clip[2]||26))+(b.clip[1]||0)))]};
const doll=(...a)=>man(...a);
const shade=(a=.35)=>{g.fillStyle=`rgba(10,6,18,${a})`;g.fillRect(0,0,1920,1080)};
const title5=(s,sub,i,c)=>({h:'',w:['big',{s,sub,i,snd:'chime',z:120,c:c||YL}]});
const TALL=()=>OPT.tall;const CX=()=>g.canvas;
const init5=window.init;window.init=async d=>{if(OPT.tall){const c=document.getElementById('c');c.width=1080;c.height=1920}await init5(d)};
const wrap2=(s,z,mw)=>{font(z);const W0=s.split(' ');let L=[''],hot=0;for(const w of W0){const n=L[L.length-1],q=(n?n+' ':'')+w;if(g.measureText(q.replace(/\*/g,'')).width>mw&&n)L.push(w);else L[L.length-1]=q}
 return L.map(l=>{let o=l;if(hot)o='*'+o;const c=(o.match(/\*/g)||[]).length;hot=c%2;return hot?o+'*':o})};
const head5=(s,a)=>{if(!s)return;const lt=t-a;let z=100,L=wrap2(s,z,980);if(L.length>2){z=84;L=wrap2(s,z,990)}const gr=g.createLinearGradient(0,0,0,460);gr.addColorStop(0,'rgba(12,6,18,.8)');gr.addColorStop(1,'rgba(12,6,18,0)');g.fillStyle=gr;g.fillRect(0,0,1080,460);let j=0;L.forEach((l,m)=>{font(z);let x=540-g.measureText(l.replace(/\*/g,'')).width/2,hot=0;for(const part of l.split(/(\*|\s+)/)){if(part=='*'){hot=!hot;continue}if(!part)continue;const p=cl((lt-.04*j++)/.3),ww=g.measureText(part).width;g.globalAlpha=cl(p*2);g.textAlign='left';g.textBaseline='middle';const Y=(L.length>1?180:230)+m*z*1.28+(1-back(p))*30;g.lineWidth=18;g.lineJoin='round';g.strokeStyle='#1b1520';g.strokeText(part,x,Y);g.fillStyle=hot?YL:'#fff';g.fillText(part,x,Y);x+=ww}});g.globalAlpha=1};
const cover=(im,cx,y0,h)=>{const s=h/1080,w=1920*s;let x=540-cx*s;x=Math.min(0,Math.max(1080-w,x));g.drawImage(im,x,y0,w,h)};
const draw5=draw;
draw=()=>{if(!OPT.tall)return draw5();const n=Math.max(0,D.ids.findLastIndex(i=>t>=T[i]-.06)),i=D.ids[n],b=BOOK[i],c=i[0],ch=CHAP[c],lt=t-T[i];ID=i;LT=lt;LL=D.len[i];AC=ch.ac;const w=b.w,same=n&&D.ids[n-1][0]==c;
 g.setTransform(1,0,0,1,0,0);
 if(b.keys&&b.cs)calcX(b.cs,w[1],b.keys,1080,1920);
 else if(b.keys){g.fillStyle='#8a5a34';g.fillRect(0,0,1080,1920);
  const wd=IM[KD()+'/k01.webp'];if(wd)g.drawImage(wd,3,0,18,1080,0,0,1080,1920);
  g.save();g.beginPath();g.rect(0,290,1080,790);g.clip();g.translate(-545,290);g.scale(.8,.8);calcScene(w[1],b.keys);g.restore();
  g.save();g.beginPath();g.rect(280,1080,520,840);g.clip();g.translate(276,1062);g.scale(.79,.79);calcScene(w[1],b.keys);g.restore();}
 else{if(b.clip){const im=IM[cu(...cf(b,lt))];if(b.sky){g.fillStyle=b.sky;g.fillRect(0,0,1080,1920);if(b.gnd){g.fillStyle=b.gnd;g.fillRect(0,1000,1080,920)}if(!b.gnd)g.drawImage(im,Math.round(im.width*.97),6,6,6,0,0,1080,1920);cover(im,b.cx||960,b.cy||330,b.ch||1080)}else cover(im,b.cx||960,0,1920)}
  else{const im=IM['bgs/'+ch.bg+(w?'_b':'')+'.webp'];cover(im,960+Math.sin(t*.13)*40,-20,1960)}
  const m=(b.ppl||[])[0],left=n%2;
  if(m){const e=ss(lt/.45),X=left?330:750;(b.ppl.length>1?b.ppl.slice(0,2):[m]).forEach((p,j)=>{const two=b.ppl.length>1,x0=two?(j?800:290):X;man(p[0],p[1],x0+(1-e)*(x0>540?1:-1)*(same?0:600),x0>540?1:0,two?.98:1.12,1835)})}
  if(w)(N2[w[0]]||V1[w[0]])(w[1],...(b.tat||(b.clip?[40,1180,1000,520]:[40,430,1000,m?590:900])));
 }
 if(b.tover)b.tover();head5(b.h,T[i]);
 g.fillStyle='rgba(0,0,0,.3)';g.fillRect(0,1908,1080,12);g.fillStyle=YL;g.fillRect(0,1908,1080*t/D.dur,12);
 if(same&&lt<.12){g.fillStyle=`rgba(255,255,255,${.34*(1-lt/.12)})`;g.fillRect(0,0,1080,1920)}
 for(const[k,a]of (window.TRX?[]:CS.slice(1))){const q=(t-a+.34)/.68;if(q>0&&q<1){const y=lerp(-2600,2600,q);g.fillStyle=CHAP[k].ac;g.beginPath();g.moveTo(0,y-300);g.lineTo(1080,y-700);g.lineTo(1080,y+1700);g.lineTo(0,y+2100);g.fill();g.fillStyle=YL;g.beginPath();g.moveTo(0,y+2100);g.lineTo(1080,y+1700);g.lineTo(1080,y+1780);g.lineTo(0,y+2180);g.fill()}FX['whoosh@'+a.toFixed(2)]=['whoosh',+(a-.34).toFixed(3),.8]}
 const fo=cl((D.dur-t)/.5);if(fo<1){g.fillStyle=`rgba(0,0,0,${1-fo})`;g.fillRect(0,0,1080,1920)}};
