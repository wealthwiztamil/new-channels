/* realistic engine minute; labels follow the moving parts */
let EM=null;const eI=window.init;window.init=async d=>{await eI(d);EM=await(await fetch('film/enr_m.json')).json()};
const PI2=Math.PI*2,pinz=p=>{const a=p/96*2*PI2;return .275*Math.cos(a)+Math.sqrt(.9025-(.275*Math.sin(a))**2)};
const eS=()=>{const a=EM.m[ID];return a&&a[Math.max(0,Math.min(a.length-1,Math.floor((LT+.06)*30)))]};
const ept=(n,mv)=>{const [p,z,cx,cy]=eS(),q=EM.p[n];let x=q[0],y=q[1];if(mv=='piston')y-=(pinz(p)-pinz(12))*305;if(mv=='rod')y-=(pinz(p)-pinz(12))*150;return[960+(x-cx)*z,540+(y-cy)*z]};
const call=(w,n,s,tx0,ty,mv)=>{const a=K(w),p=ss(P(a,.45));if(p<=0)return;fx('pop',a,.6);const[x,y]=ept(n,mv);g.save();shadow(12);g.strokeStyle=AC;g.lineWidth=5;g.beginPath();g.moveTo(x,y);g.lineTo(lerp(x,tx0,p),lerp(y,ty,p));g.stroke();g.fillStyle='#fff';g.beginPath();g.arc(x,y,11,0,7);g.fill();g.fillStyle=AC;g.beginPath();g.arc(x,y,7,0,7);g.fill();g.restore();if(p>.6){g.save();g.globalAlpha=(p-.6)/.4;font(54,700);const m=g.measureText(s).width+56,L=tx0<700;g.fillStyle='rgba(12,12,16,.86)';rr(L?tx0-m:tx0,ty-44,m,88,16);g.fill();g.fillStyle=AC;g.fillRect(L?tx0-6:tx0,ty-34,6,68);tx(s,(L?tx0-m:tx0)+m/2,ty+2,54,'#fff','center',0,700);g.restore()}};
const side=(no,h,L)=>{const p=ss(P(.05,.5));g.save();g.globalAlpha=p;const v=g.createLinearGradient(1060,0,1500,0);v.addColorStop(0,'rgba(8,8,12,0)');v.addColorStop(1,'rgba(8,8,12,.72)');g.fillStyle=v;g.fillRect(1060,0,860,1080);g.restore();const e=B(.05,.45);if(e>0){fx('ding',.05,.7);at(1360,300,e,()=>{g.fillStyle=AC;g.beginPath();g.arc(0,0,72,0,7);g.fill();tx(String(no),0,2,100,'#15131c','center')});rich(h,1460,300,h.length>9?78:92,'l',430,P(.1,.5))}L.forEach(([w,s],j)=>{const a=K(w),q=P(a,.5);if(q>0){fx('swish',a,.5);rich(s,1290,470+j*110,62,'l',600,q)}})};
const names=['இழுக்கும்','அழுத்தும்','வெடிக்கும்','தள்ளும்'],cyc=()=>{const p=((eS()[0]%96)+96)%96,c=Math.floor(p/24);const v=g.createLinearGradient(1060,0,1500,0);v.addColorStop(0,'rgba(8,8,12,0)');v.addColorStop(1,'rgba(8,8,12,.72)');g.fillStyle=v;g.fillRect(1060,0,860,1080);names.forEach((n,i)=>{const on=i==c,q=ss(P(.15+i*.12,.4));g.save();g.globalAlpha=q;const y=280+i*150;g.fillStyle=on?AC:'rgba(255,255,255,.12)';rr(1330,y-58,520,116,20);g.fill();tx((i+1)+'  '+n,1370,y+3,on?70:62,on?'#15131c':'#fff','left',460,on?800:600);g.restore()})};
const hd=s=>{const p=P(.1,.5);g.save();shadow(16);g.restore();rich(s,70,1000,70,'l',1100,p)};
book({
a1:{t:[['ஆக்ஸிலரேட்டரை','Accelerator முறுக்கினா...'],['உள்ள','*உள்ளே என்ன நடக்குது?*',104]],art(){fx('revs',.1,1)}},
a2:{t:[['என்ஜினை','வாங்க, *வெட்டிப் பார்க்கலாம்*'],['வெல்கம்','*Nattu Boltu*',110]]},
b1:{t:[],art(){call('சிலிண்டர்','cyl','Cylinder',1330,430);call('பிஸ்டன். ','piston','Piston',1330,570,'piston');call('கனெக்டிங்','rod','Connecting rod',1330,730,'rod');call('கிராங்க்','crank','Crankshaft',1330,900)}},
b2:{t:[],art(){call('இன்டேக்','intake','காத்து உள்ளே',430,760);call('எக்ஸாஸ்ட்','exhaust','புகை வெளியே',1260,760);call('ஸ்பார்க்','plug','Spark plug',1260,170)}},
c0:{t:[],art(){cyc()}},
c1:{t:[],art(){fx('suck',.5,.8);side(1,'*இழுக்கும்*',[['இன்டேக் வால்வ்','Valve *திறக்கும்*'],['பிஸ்டன்','Piston *கீழே* ↓']])}},
c2:{t:[],art(){fx('suck',.2,.8);side(1,'*இழுக்கும்*',[[0,'Valve *திறக்கும்*'],['காத்தும்','*காத்து + Petrol* உள்ளே'],])}},
d1:{t:[],art(){fx('squeeze',1.4,.9);side(2,'*அழுத்தும்*',[['டூ வால்வ்ஸும்','2 valve-உம் *மூடும்*'],['பிஸ்டன்','Piston *மேலே* ↑'],['பிரஸ்','கலவை *அழுத்தப்படும்*']])}},
e1:{t:[],art(){fx('zap',1.6,1);fx('blast',1.75,.9);const q=(LT-1.62)/.16;if(q>0&&q<1){g.fillStyle=`rgba(255,226,170,${.55*(1-q)})`;g.fillRect(0,0,1920,1080)}side(3,'*வெடிக்கும்!*',[['ஸ்பார்க்','*தீப்பொறி!*'],['மிக்ஸ்சர்','கலவை *பத்தும்*'],['பிஸ்டனை','Piston-ஐ *கீழே தள்ளும்* ↓']])}},
f1:{t:[],art(){fx('puff',2.2,.9);side(4,'*தள்ளும்*',[['எக்ஸாஸ்ட் வால்வ்','Valve *திறக்கும்*'],['பிஸ்டன்','Piston *மேலே* ↑'],['புகையை','புகை *வெளியே*']])}},
g1:{t:[],art(){cyc();const p=ss(P(K('ஃபோர் டைம்ஸ்'),.4)),q=ss(P(K('டூ ரவுண்ட்'),.4));if(p>0){fx('pop',K('ஃபோர் டைம்ஸ்'),.6);g.save();g.globalAlpha=p;tx('Piston: 4 தடவை',1590,900,58,'#fff','center',560,700);g.restore()}if(q>0){fx('ding',K('டூ ரவுண்ட்'),.6);g.save();g.globalAlpha=q;tx('Crankshaft: 2 சுற்று',1590,985,58,AC,'center',560,800);g.restore()}}}
,h1:{t:[['சப்ஸ்கிரைப்','*Follow, Subscribe* பண்ணுங்க',110],['தேங்க்','நன்றி!']]}
},Object.fromEntries('abcdefgh'.split('').map(c=>[c,{ac:'#ffb52e',bg:'floor'}])),{film:'nr1',v1:1,tag:'Nattu Boltu'});
