// {"nome":"Gotas no lago","familia":"Tecidos e líquidos","descricao":"Superfície de lago vista de cima, com gotas caindo e abrindo ondas que se cruzam.","ordem":124,"params":{"grao":0.008,"cores":["#0a2a3f","#1c5f7f","#7fc8e0","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.6;vec2 g=vec2(0.);
 for(int i=0;i<9;i++){float fi=float(i);float ci=t*.35+fi*.37;float id=floor(ci),fr=fract(ci);
  vec2 o=vec2(h21(vec2(id,fi))-.5,h21(vec2(fi,id+3.))-.5)*vec2(1.6,1.);vec2 v=p-o;float d=length(v);float R=fr*.6;
  g+=v/max(d,1e-3)*sin((d-R)*80.)*exp(-pow((d-R)*14.,2.))*(1.-fr)*(1.-fr);}
 vec3 n=normalize(vec3(-g*.5,1.));vec3 c=mix(u_c0,u_c1,uv.y*.6+.2);
 c=mix(c,u_c2,clamp((1.-n.z)*6.,0.,.6));
 return c+u_c3*pow(max(dot(n,normalize(vec3(-.3,.5,.8))),0.),40.)*.7;}
