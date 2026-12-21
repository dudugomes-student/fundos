// {"nome":"Cáusticas","familia":"Luz e vidro","descricao":"Rede de luz de fundo de piscina, desenhada pelas bordas de células que se mexem devagar.","ordem":27,"params":{"grao":0.01,"cores":["#03060c","#0a2740","#1aa8ff","#e8fbff"],"escala":1,"velocidade":1}}
vec2 cx_h(vec2 p){return vec2(h21(p),h21(p+19.7));}
float cx_bordas(vec2 q,float t){vec2 i=floor(q),f=fract(q);float d1=9.,d2=9.;
 for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y);vec2 o=cx_h(i+g);o=.5+.4*sin(t+6.2832*o);
  float d=length(g+o-f);if(d<d1){d2=d1;d1=d;}else if(d<d2)d2=d;}
 return d2-d1;}
vec3 fundo(vec2 uv,vec2 p){float t=T*.35;
 vec2 q=p*3.2+.25*vec2(fbm(p*2.+t*.2),fbm(p*2.-t*.2+5.));
 float e=cx_bordas(q,t),e2=cx_bordas(q*1.9+3.,t*1.3);
 float l=exp(-e*9.)+.45*exp(-e2*11.);
 vec3 c=mix(u_c0,u_c1,.25+.25*uv.y);
 return c+u_c2*l*1.1+u_c3*pow(l,4.)*.8;}
