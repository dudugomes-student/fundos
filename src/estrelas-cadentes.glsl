// {"nome":"Estrelas cadentes","familia":"Luz e vidro","descricao":"Céu noturno com estrelas piscando e, de vez em quando, uma estrela cadente cortando na diagonal.","ordem":125,"params":{"grao":0.008,"cores":["#02030b","#121a3a","#8fb8ff","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T;vec3 c=mix(u_c0,u_c1,1.-uv.y);
 vec2 g=p*70.;vec2 id=floor(g);float h=h21(id);vec2 o=fract(g)-.5-(vec2(h21(id+1.),h21(id+2.))-.5)*.6;
 c+=u_c3*step(.96,h)*exp(-dot(o,o)*90.)*(.5+.5*sin(t*1.5+h*50.))*.8;
 vec2 dir=normalize(vec2(-1.,-.45));
 for(int i=0;i<3;i++){float fi=float(i);float ci=t*.18+fi*.33;float i2=floor(ci),fr=fract(ci);
  float on=step(.35,h21(vec2(i2,fi)));vec2 a=vec2(h21(vec2(i2,fi+1.))*1.4-.5,.45-h21(vec2(i2,fi+2.))*.3);
  vec2 pa=p-(a+dir*fr*1.2);float al=dot(pa,-dir),pe=abs(pa.x*dir.y-pa.y*dir.x);
  float tr=step(0.,al)*smoothstep(.25,0.,al)*exp(-pe*pe*90000.)*on*smoothstep(0.,.1,fr)*smoothstep(1.,.6,fr);
  c+=mix(u_c2,u_c3,smoothstep(.25,0.,al))*tr*1.3+u_c3*exp(-dot(pa,pa)*20000.)*on*smoothstep(0.,.1,fr)*smoothstep(1.,.6,fr);}
 return c;}
