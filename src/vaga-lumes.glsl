// {"nome":"Vaga-lumes","familia":"Luz e vidro","descricao":"Pontinhos de luz verde-amarela flutuando e piscando devagar numa noite de mato.","ordem":114,"params":{"grao":0.012,"cores":["#020805","#0b1f14","#d7ff6b","#fff3a0"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.15;vec3 c=mix(u_c0,u_c1,1.-uv.y);
 for(int i=0;i<40;i++){float fi=float(i);vec2 h=vec2(h21(vec2(fi,1.)),h21(vec2(fi,2.)));
  vec2 o=(h-.5)*vec2(1.9,1.)+.08*vec2(sin(t*(1.+h.x)+fi),cos(t*(.8+h.y)+fi*1.7));
  float pisca=pow(.5+.5*sin(T*(.8+h.x)+fi*3.),4.);float d=length(p-o);
  c+=mix(u_c2,u_c3,h.y)*(exp(-d*d*9000.)*1.2+exp(-d*d*500.)*.35)*pisca;}
 return c;}
