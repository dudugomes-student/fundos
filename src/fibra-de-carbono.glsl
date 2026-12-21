// {"nome":"Fibra de carbono","familia":"Tecidos e líquidos","descricao":"Trama de fibra de carbono escura com o brilho mudando de direção conforme a luz passa.","ordem":126,"params":{"grao":0.008,"cores":["#0b0c0e","#2a2d33","#8b93a3","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){vec2 q=p*22.;vec2 id=floor(q),f=fract(q);float dir=mod(id.x+floor(id.y*.5)+id.y,2.);
 float fib=dir<.5?f.x:f.y;float bump=sin(fib*3.1416);
 float luz=.5+.5*sin(p.x*2.+p.y*1.5+T*.1);float lz=dir<.5?luz:1.-luz;
 vec3 c=mix(u_c0,u_c1,bump*.6)*(.7+.6*lz);
 return c+u_c2*pow(bump,6.)*.25*lz+u_c3*pow(bump,20.)*.06*lz;}
