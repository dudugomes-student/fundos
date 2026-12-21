// {"nome":"Chuva","familia":"Luz e vidro","descricao":"Riscos de chuva caindo levemente inclinados em várias distâncias, sobre um céu escuro azulado.","ordem":119,"params":{"grao":0.012,"cores":["#070b14","#1a2638","#8fb3d9","#dce9f7"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*1.2;vec3 c=mix(u_c0,u_c1,uv.y*.6);
 for(int k=0;k<3;k++){float fk=float(k);vec2 q=p+vec2(p.y*.12,0.);q*=vec2(40.+fk*30.,3.+fk*2.);q.y+=t*(2.+fk);
  vec2 id=floor(q),f=fract(q);float h=h21(id+fk*13.);float xo=h21(id+5.)*.6+.2;
  float go=smoothstep(fwidth(q.x)*1.2+.03,0.,abs(f.x-xo))*smoothstep(0.,.5,f.y)*smoothstep(1.,.6,f.y)*step(.7,h);
  c+=mix(u_c2,u_c3,fk/2.)*go*(.25+.15*fk);}
 return c;}
