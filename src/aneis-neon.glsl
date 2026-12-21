// {"nome":"Anéis de neon","familia":"Luz e vidro","descricao":"Círculos de neon fora de centro que giram e se acendem em arcos coloridos.","ordem":39,"params":{"grao":0.008,"cores":["#000000","#ff3df2","#31f7ff","#ffe14d"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.2;vec3 c=u_c0;
 for(int i=0;i<5;i++){float fi=float(i);
  vec2 o=vec2(.08*fi*cos(t+fi)+.03*fi,.05*fi*sin(t*.8+fi));
  float R=.42-fi*.07;vec2 d=p-o;float r=length(d),a=atan(d.y,d.x);
  float arco=smoothstep(-.3,.6,sin(a+t*(1.+fi*.3)+fi*1.7));
  float g=exp(-abs(r-R)*90.)*1.2+exp(-abs(r-R)*14.)*.25;
  vec3 cor=mix(mix(u_c1,u_c2,.5+.5*sin(a+fi+t)),u_c3,.5+.5*sin(a*2.-t+fi*2.));
  c+=cor*g*arco;}
 return c;}
