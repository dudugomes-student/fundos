// {"nome":"Labirinto neon","familia":"Geométricos e técnicos","descricao":"Labirinto de diagonais em neon, com pulsos de luz correndo pelos caminhos.","ordem":76,"params":{"grao":0.006,"cores":["#05030d","#00e5ff","#ff2bd6","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.3;vec2 q=p*10.;vec2 id=floor(q),f=fract(q);
 float h=h21(id);float d=(h<.5?abs(f.x-f.y):abs(f.x+f.y-1.))/1.4142;
 float fw=fwidth(q.x);float lin=1.-smoothstep(.03,.03+fw*1.5,d);float gl=exp(-d*16.)*.5;
 float pul=.5+.5*sin(length(id)*.6-t*4.);
 vec3 cor=mix(u_c1,u_c2,.5+.5*sin(id.x*.3+id.y*.2+t));
 return u_c0+cor*(lin*.9+gl*.45)*(.35+.65*pul)+u_c3*lin*pow(pul,10.)*.6;}
