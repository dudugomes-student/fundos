// {"nome":"Células","familia":"Geométricos e técnicos","descricao":"Mosaico de células que se deslocam devagar, cada uma num tom, separadas por linhas escuras.","ordem":55,"params":{"grao":0.008,"cores":["#0f1115","#2d3a8c","#6a5acd","#a7c7ff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.12;vec2 q=p*4.;vec2 i=floor(q),f=fract(q);float d1=9.,d2=9.;vec2 idm=vec2(0.);
 for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y);vec2 o=vec2(h21(i+g),h21(i+g+9.1));o=.5+.42*sin(t+6.2832*o);
  float d=length(g+o-f);if(d<d1){d2=d1;d1=d;idm=i+g;}else if(d<d2)d2=d;}
 vec3 c=paleta(.2+.75*h21(idm+3.3))*(.8+.3*(1.-d1));
 float e=d2-d1;float borda=1.-smoothstep(.02,.02+fwidth(e)*1.5,e);
 return mix(c,u_c0,borda*.9);}
