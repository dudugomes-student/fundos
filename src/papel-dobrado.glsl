// {"nome":"Papel dobrado","familia":"Geométricos e técnicos","descricao":"Folha clara com vincos e dobras em facetas, a luz mudando devagar sobre cada plano.","ordem":65,"params":{"grao":0.01,"cores":["#d9d4cc","#bfb8ae","#8a8278","#fbfaf7"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.05;vec2 g=vec2(0.);
 for(int i=0;i<11;i++){float fi=float(i);float an=fi*2.39+.3*sin(t+fi);vec2 d=vec2(cos(an),sin(an));
  float off=(h21(vec2(fi,3.))-.5)*.8+.1*sin(t*.7+fi*1.3);float s=dot(p,d)-off;
  g+=d*(.16+.16*h21(vec2(fi,7.)))*s/(abs(s)+fwidth(s));}
 vec3 n=normalize(vec3(-g,1.));float dif=max(dot(n,normalize(vec3(-.4,.6,.7))),0.);
 vec3 c=mix(u_c1,u_c3,dif);c=mix(c,u_c2,pow(1.-dif,3.)*.5);
 return mix(u_c0,c,.95);}
