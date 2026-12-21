// {"nome":"Aurora","familia":"Luz e vidro","descricao":"Cortinas de luz em céu escuro, com raios finos que sobem e se mexem devagar.","ordem":6,"params":{"cores":["#05070d","#2fd4a3","#4fa3ff","#d94f8a"],"velocidade":1,"grao":0.014,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.05;vec3 c=mix(u_c0*1.6+.01,u_c0,smoothstep(0.,1.,uv.y));
 for(int i=0;i<3;i++){float fi=float(i);
  float base=-.16+fi*.15+.26*(fbm(vec2(p.x*.55+t*(.6+fi*.25)+fi*7.,t*.25+fi))-.5)+.06*sin(p.x*2.+t*2.+fi);
  float dy=p.y-base;
  float cort=exp(-max(dy,0.)*(3.2+fi))*smoothstep(-.015,.05,dy);
  float raio=.45+.55*fbm(vec2(p.x*11.+fi*3.,t*.9+fi*2.));
  vec3 cor=i==0?u_c1:(i==1?u_c2:u_c3);
  c+=cor*cort*raio*(.85-.08*fi);
  if(i==0)c+=u_c1*.10*exp(min(dy,0.)*5.)*(1.-cort);}
 return c;}
