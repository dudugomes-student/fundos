// {"nome":"Fogo","familia":"Gradientes vivos","descricao":"Chamas subindo da base da tela, com o miolo claro e as pontas se desfazendo em vermelho.","ordem":71,"params":{"grao":0.014,"cores":["#050101","#7a1503","#ff6a00","#ffe7a3"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.5;vec2 q=vec2(p.x*2.,p.y*1.4);
 float n=fbm(q*2.-vec2(0.,t*1.6))*.65+fbm(q*4.5-vec2(0.,t*2.6))*.35;
 float f=clamp(n*1.25-(p.y+.5)*1.1-abs(p.x)*.5+.3,0.,1.);
 return paleta(pow(f,1.2));}
