import {stage,joker,boy,mesh,M,T,cloud,hills,palm,blades,rnd,clock,V} from './kit.js';
const st=stage(720,1280);const g=mesh(new T.PlaneGeometry(200,200),M('#7fa64a',{roughness:1}),0,0,0,0);g.rotation.x=-Math.PI/2;st.s.add(g);cloud(st.s,-9,15,-40,2);hills(st.s,'#6d9f5b',-60,7);palm(st.s,-4,-14);
const P=[];for(let i=0;i<2500;i++)P.push([rnd(-9,9),0,rnd(-12,-2)]);blades(st.s,P,.6,'#5fae2f','#b6d84a');
const J=joker(st),C=boy(st);J.P.x=-.55;C.P.x=.75;J.P.ry=.3;C.P.ry=-.35;
window.pose=(a,b)=>{J.rest();C.rest();J.pose(a);C.pose(b);for(let i=0;i<60;i++){J.step(i/24,1/24);C.step(i/24,1/24)}clock(1);st.c.position.set(0,1.55,5.4);st.c.lookAt(0,1.1,0);st.R.render(st.s,st.c)};window.ok=1
