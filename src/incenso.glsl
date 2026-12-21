// {"nome":"Incenso","familia":"Tecidos e líquidos","descricao":"Fios finos de fumaça subindo e se abrindo devagar sobre um fundo escuro.","ordem":85,"params":{"grao":0.012,"cores":["#0a0a0d","#16161c","#9fa8c8","#e8d8ff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.15;vec3 c=mix(u_c0,u_c1,uv.y*.5);
 for(int i=0;i<3;i++){float fi=float(i);float y=p.y+.5;
  float x=p.x-(fi-1.)*.02-.18*y*y*(fbm(vec2(y*1.5-t,fi*3.))-.5)*3.-.05*sin(y*6.-t*3.+fi);
  float w=.003+.03*y*y;float fio=exp(-x*x/(w*w))*smoothstep(1.3,.2,y)*smoothstep(0.,.05,y);
  fio*=.5+.8*fbm(vec2(x*20.,y*4.-t*2.+fi));
  c+=mix(u_c2,u_c3,fi*.5)*fio*.55;}
 return c;}
