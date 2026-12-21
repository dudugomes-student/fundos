// {"nome":"Gotas na janela","familia":"Luz e vidro","descricao":"Vidro de janela com gotas de chuva paradas, cada uma refletindo de cabeça para baixo as luzes desfocadas da rua.","ordem":74,"params":{"grao":0.01,"cores":["#0b1020","#1d2a4a","#ffb46b","#6bd0ff"],"escala":1,"velocidade":1}}
vec3 gj_luz(vec2 x){float t=T*.03;vec3 c=mix(u_c0,u_c1,smoothstep(-.6,.6,x.y));
 for(int i=0;i<7;i++){float fi=float(i);vec2 o=vec2(h21(vec2(fi,1.))-.5,h21(vec2(fi,2.))-.5)*vec2(1.6,1.)+.03*vec2(sin(t+fi),cos(t*.8+fi));
  float r=.1+.1*h21(vec2(fi,3.));c+=mix(u_c2,u_c3,h21(vec2(fi,4.)))*exp(-dot(x-o,x-o)/(r*r))*.55;}
 return c;}
vec3 fundo(vec2 uv,vec2 p){vec2 off=vec2(0.);float m=0.,aro=0.;
 for(int k=0;k<2;k++){float e=k==0?8.:19.;vec2 q=p*e+vec2(0.,k==0?T*.015:0.);vec2 id=floor(q),f=fract(q)-.5;float h=h21(id+float(k)*7.);
  vec2 o=(vec2(h21(id+1.3),h21(id+2.7))-.5)*.5;float r=.1+.18*h;vec2 d=f-o;float dl=length(d*vec2(1.,.9));
  float fw=fwidth(dl);float g=smoothstep(r,r-fw*1.5,dl)*step(.4,h);off+=-d/e*g*3.;m=max(m,g);aro+=smoothstep(r*.6,r,dl)*g;}
 vec3 fora=gj_luz(p)*.75;vec3 dentro=gj_luz(p+off)*1.2;
 return mix(fora,dentro,m)-aro*.1;}
