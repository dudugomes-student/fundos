// {"nome":"Órbitas","familia":"Geométricos e técnicos","descricao":"Órbitas finas inclinadas em volta de uma estrela, com planetas pequenos girando em velocidades diferentes.","ordem":97,"params":{"grao":0.006,"cores":["#05060a","#3a3f55","#7cc4ff","#ffd27a"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.15;vec3 c=u_c0;vec2 q=vec2(p.x,p.y/.42);float r=length(q);float fr=fwidth(r)*.42;
 for(int i=0;i<7;i++){float fi=float(i);float R=.12+fi*.085;
  c+=u_c1*(1.-smoothstep(0.,fr*1.2,abs(r-R)*.42))*.5;
  float an=t*(1.6/(1.+fi))+fi*2.3;vec2 pl=vec2(cos(an),sin(an)*.42)*R;float dp=length(p-pl);float rp=.006+.004*h21(vec2(fi,2.));
  c+=mix(u_c2,u_c3,h21(vec2(fi,5.)))*(smoothstep(rp,rp-fwidth(dp)*1.5,dp)+.25*exp(-dp*dp/(rp*rp*12.)));}
 return c+u_c3*exp(-dot(p,p)*300.)+u_c2*exp(-dot(p,p)*30.)*.25;}
