// draws the black hole into a canvas from the precomputed light paths
const BH=(()=>{const cv=document.createElement('canvas');cv.width=1280;cv.height=720;const g=cv.getContext('webgl2',{preserveDrawingBuffer:true});g.getExtension('OES_texture_float_linear');
const vs=`#version 300 es
in vec2 p;out vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0,1);}`,fs=`#version 300 es
precision highp float;in vec2 v;out vec4 o;uniform sampler2D A,B;uniform float t,z,br,red;uniform vec2 c;
float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float band(float r,float a,float ph){float w=2.6*pow(r,-1.5);float q=a-ph*w*6.;vec2 u=vec2(cos(q),sin(q))*r;return .55*n(u*1.7+7.)+.3*n(u*4.3+3.)+.15*n(vec2(r*9.,q*1.5));}
vec4 disc(vec2 P){float r=length(P);if(r<2.7)return vec4(0);float a=atan(P.y,P.x),f1=fract(t/9.),f2=fract(t/9.+.5);float d=mix(band(r,a,f1),band(r,a,f2),abs(f1*2.-1.));
 float e=smoothstep(2.7,3.3,r)*smoothstep(10.3,6.2,r);float dop=pow(1.+.42*cos(a),3.);float k=clamp((r-2.7)/7.,0.,1.);vec3 col=mix(vec3(1.,.93,.78),vec3(1.,.55,.16),smoothstep(0.,.4,k));col=mix(col,vec3(.62,.13,.05),smoothstep(.35,1.,k));
 float I=(.35+1.5*d*d)*e*dop*(1.9-1.3*k);return vec4(col*I,clamp(e*(.35+d),0.,1.));}
vec4 pick(vec2 w){vec2 q=w*vec2(1280,720)-.5;ivec2 i=ivec2(floor(q));vec2 f=fract(q);vec4 k[4];k[0]=texelFetch(A,i,0);k[1]=texelFetch(A,i+ivec2(1,0),0);k[2]=texelFetch(A,i+ivec2(0,1),0);k[3]=texelFetch(A,i+ivec2(1,1),0);
 vec4 m=texelFetch(A,ivec2(q+.5),0),r=mix(mix(k[0],k[1],f.x),mix(k[2],k[3],f.x),f.y);bool x=true,y=true;for(int j=0;j<4;j++){if(distance(k[j].xy,m.xy)>1.5)x=false;if(distance(k[j].zw,m.zw)>1.5)y=false;}return vec4(x?r.xy:m.xy,y?r.zw:m.zw);}
void main(){vec2 u=(v-.5)/z+.5-c;u.y=1.-u.y;if(u.x<0.||u.x>1.||u.y<0.||u.y>1.){}vec2 w=clamp(u,.001,.999);vec4 a=pick(w),b=texture(B,w);
 vec3 col=vec3(0);if(b.w<.5){vec3 d=normalize(b.xyz+vec3((u.x-w.x)*1.24,-(u.y-w.y)*.7,0.));vec2 s=vec2(atan(d.x,d.z),asin(clamp(d.y,-1.,1.)));for(int i=0;i<3;i++){float S=60.+float(i)*70.;vec2 g=s*S,id=floor(g);float k=h(id+float(i)*17.);if(k>.94){vec2 q=fract(g)-.5;col+=vec3(.85,.92,1.)*smoothstep(.22,.0,length(q))*(k-.94)*13.*(.75+.25*sin(t*2.+k*90.));}}col+=vec3(.05,.045,.09)*n(s*5.)+vec3(.09,.05,.05)*pow(n(s*2.2+4.),3.);}
 vec4 x=length(a.xy)>2.6?disc(a.xy):vec4(0),y=length(a.zw)>2.6?disc(a.zw):vec4(0);col=col*(1.-y.a)+y.rgb;col=col*(1.-x.a*.85)+x.rgb;col=1.-exp(-col*1.25*br);col=mix(col,vec3(dot(col,vec3(.4)))*vec3(1.4,.25,.15),red);o=vec4(pow(col,vec3(.9)),1);}`;
const sh=(T,s)=>{const x=g.createShader(T);g.shaderSource(x,s);g.compileShader(x);if(!g.getShaderParameter(x,g.COMPILE_STATUS))console.error(g.getShaderInfoLog(x));return x};const P=g.createProgram();g.attachShader(P,sh(g.VERTEX_SHADER,vs));g.attachShader(P,sh(g.FRAGMENT_SHADER,fs));g.linkProgram(P);g.useProgram(P);
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(P,0,'p');g.vertexAttribPointer(g.getAttribLocation(P,'p'),2,g.FLOAT,false,0,0);
const M={};const U=n=>g.getUniformLocation(P,n);g.uniform1i(U('A'),0);g.uniform1i(U('B'),1);
return{cv,async load(k){const b=await(await fetch(`bh${k}.bin`)).arrayBuffer(),n=1280*720*4;M[k]=[0,1].map(i=>{const T=g.createTexture();g.bindTexture(g.TEXTURE_2D,T);g.texImage2D(g.TEXTURE_2D,0,g.RGBA32F,1280,720,0,g.RGBA,g.FLOAT,new Float32Array(b,i*n*4,n));for(const[a,v]of[[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,a,v);return T})},
draw(k,t,z=1,cx=0,cy=0,br=1,red=0){g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,M[k][0]);g.activeTexture(g.TEXTURE1);g.bindTexture(g.TEXTURE_2D,M[k][1]);g.uniform1f(U('t'),t);g.uniform1f(U('z'),z);g.uniform2f(U('c'),cx,cy);g.uniform1f(U('br'),br);g.uniform1f(U('red'),red);g.drawArrays(g.TRIANGLES,0,3)}}})();
