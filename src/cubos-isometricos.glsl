// {"nome":"Cubos isométricos","familia":"Geométricos e técnicos","descricao":"Padrão de cubos empilhados em perspectiva isométrica, com as três faces em tons diferentes.","ordem":118,"params":{"grao":0.006,"cores":["#1b1d24","#3d4f7a","#6e86c9","#e6ecff"],"escala":1,"velocidade":1}}
vec4 ci_hx(vec2 p){vec2 r=vec2(1.,1.7320508),h=r*.5;vec2 a=mod(p,r)-h,b=mod(p-h,r)-h;vec2 g=dot(a,a)<dot(b,b)?a:b;return vec4(g,p-g);}
float ci_raio(vec2 g,float an){vec2 d=vec2(cos(an),sin(an));return dot(g,d)>0.?abs(g.x*d.y-g.y*d.x):9.;}
vec3 fundo(vec2 uv,vec2 p){float t=T*.1;vec2 q=p*7.;vec4 H=ci_hx(q);vec2 g=H.xy;float a=atan(g.y,g.x);
 vec3 c=(a>.5236&&a<2.618)?u_c3:((a>=2.618||a<-1.5708)?u_c2:u_c1);
 c*=.9+.1*sin(t+H.z*.4+H.w*.3);
 float fw=fwidth(q.x);vec2 ag=abs(g);float borda=.5-max(dot(ag,vec2(.5,.8660254)),ag.x);
 float e=min(borda,min(ci_raio(g,.5236),min(ci_raio(g,2.618),ci_raio(g,-1.5708))));
 return mix(c,u_c0,1.-smoothstep(0.,fw*1.3+.008,e));}
