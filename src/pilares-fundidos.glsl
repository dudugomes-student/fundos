// {"nome":"Pilares fundidos","familia":"Gradientes vivos","descricao":"Colunas de cor derretida escorrendo na vertical, como metal em brasa.","ordem":30,"params":{"grao":0.014,"cores":["#0a0200","#7a1e00","#ff7a00","#ffd27a"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.08;float x=p.x*2.2;
 float n=fbm(vec2(x*1.3,p.y*.12+t));float m=fbm(vec2(x*4.+n*2.,p.y*.35-t*.7));
 float v=smoothstep(.15,.95,.55*n+.65*m);
 float bar=.5+.5*sin(x*3.+n*4.+t);v*=.6+.6*bar;
 return paleta(clamp(v,0.,1.));}
