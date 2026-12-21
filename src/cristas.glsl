// {"nome":"Cristas","familia":"Geométricos e técnicos","descricao":"Linhas brancas empilhadas formando cristas que sobem no meio, como um gráfico de pulsos em preto.","ordem":87,"params":{"grao":0.006,"cores":["#000000","#6f6f78","#f2f2f2","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.3;vec3 c=u_c0;
 for(int k=0;k<36;k++){float fk=float(k);float base=.34-fk*.021;
  float wx=p.x*2.6;float env=exp(-wx*wx*.45);
  float hg=(.012+.2*env)*fbm(vec2(wx*1.6,fk*.45)+vec2(0.,t*.35))*(.7+.5*fk/36.);
  float d=p.y-(base+hg);float fw=fwidth(d);
  if(d<0.)c=u_c0;
  c=mix(c,mix(u_c1,u_c2,fk/36.),1.-smoothstep(0.,fw*1.4+.0006,abs(d)));}
 return c;}
