// {"nome":"Galáxia","familia":"Luz e vidro","descricao":"Galáxia espiral inclinada, com braços de poeira girando em volta de um núcleo claro.","ordem":75,"params":{"grao":0.01,"cores":["#03040a","#3b3f9a","#e3a3ff","#fff3d9"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.03;vec2 q=p*vec2(1.,1.7);float ca=cos(.35),sa=sin(.35);q=vec2(q.x*ca-q.y*sa,q.x*sa+q.y*ca);
 float r=length(q),a=atan(q.y,q.x);float lr=log(r+.02);
 float braco=.5+.5*cos(2.*(a-lr*2.4)+t*2.);
 float tw=a-lr*2.4+t;vec2 s=vec2(cos(tw),sin(tw))*(r*4.+.3);
 float poeira=fbm(s*2.+3.);
 float dens=pow(braco,2.)*exp(-r*3.2)*(.35+.9*poeira);
 float nuc=exp(-r*r*70.);
 vec3 c=u_c0+u_c1*dens*1.3+u_c2*dens*dens*1.6+u_c3*(nuc*1.3+dens*nuc);
 vec2 g=p*80.;vec2 id=floor(g);float h=h21(id);vec2 o=fract(g)-.5-(vec2(h21(id+1.),h21(id+2.))-.5)*.6;
 return c+u_c3*step(.97,h)*exp(-dot(o,o)*90.)*.7;}
