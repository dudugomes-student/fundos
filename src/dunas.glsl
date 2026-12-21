// {"nome":"Dunas","familia":"Gradientes vivos","descricao":"Camadas de dunas de areia com a crista iluminada de um lado e sombra do outro, no fim da tarde.","ordem":67,"params":{"grao":0.014,"cores":["#6b3a2a","#c46a3c","#f0a868","#fde7c6"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.02;vec3 c=mix(u_c3,u_c2,smoothstep(.5,-.1,p.y)*.6);
 for(int k=0;k<4;k++){float fk=float(k);float x=p.x*(1.+fk*.4)+fk*3.1+t*(1.+fk*.5);
  float y0=.2-fk*.17+.08*sin(x*1.7)+.04*sin(x*3.9+1.)+.05*(fbm(vec2(x*.8,fk))-.5);
  if(p.y<y0){float sl=cos(x*1.7)*.136+cos(x*3.9+1.)*.156;float lado=smoothstep(-.06,.06,sl);
   vec3 sombra=mix(u_c0,u_c1,.3+fk*.15),luz=mix(u_c1,u_c2,.5+fk*.1);
   c=mix(sombra,luz,lado)*(1.-.25*smoothstep(0.,.25,y0-p.y));}}
 return c;}
