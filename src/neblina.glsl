// {"nome":"Neblina","familia":"Gradientes vivos","descricao":"Camadas de neblina passando devagar em faixas, num céu cinza-azulado de manhã cedo.","ordem":99,"params":{"grao":0.012,"cores":["#5f6d82","#aeb8c4","#dde3ea","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.03;vec3 c=mix(u_c1,u_c0,uv.y);
 for(int i=0;i<4;i++){float fi=float(i);float n=fbm(vec2(p.x*(1.+fi*.5)+t*(1.+fi),p.y*3.+fi*4.));
  float banda=smoothstep(.35,-.2,abs(p.y+.25-fi*.15))*smoothstep(.35,.75,n);
  c=mix(c,mix(u_c2,u_c3,fi/3.),banda*.55);}
 return c;}
