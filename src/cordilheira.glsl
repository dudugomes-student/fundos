// {"nome":"Cordilheira","familia":"Geométricos e técnicos","descricao":"Camadas de montanhas em névoa, desenhadas com pontilhado de retícula, como uma gravura impressa.","ordem":44,"params":{"grao":0,"cores":["#eef3f8","#a9c3dd","#4f7fae","#1b3556"],"escala":1,"velocidade":1}}
float cd_b2(vec2 a){a=floor(a);return fract(a.x/2.+a.y*a.y*.75);}
float cd_b8(vec2 a){return (cd_b2(.25*a)*.25+cd_b2(.5*a))*.25+cd_b2(a);}
vec3 fundo(vec2 uv,vec2 p){float t=T*.02;
 float v=clamp(.05+(.5-uv.y)*.25,0.,1.);
 for(int k=0;k<5;k++){float fk=float(k);
  float y=.28-fk*.14+(.16-.015*fk)*(fbm(vec2(p.x*(1.2+fk*.35)+fk*13.+t*(1.+fk),fk))-.5)*2.;
  if(p.y<y){v=.18+fk*.2-(y-p.y)*(.9-fk*.1);v=clamp(v,0.,1.);}}
 vec2 px=gl_FragCoord.xy/(2.*max(u_dpr,1.));
 float n=floor(v*3.+cd_b8(px)*.999);
 return paleta(clamp(n/3.,0.,1.));}
