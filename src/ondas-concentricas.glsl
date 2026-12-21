// {"nome":"Ondas concêntricas","familia":"Geométricos e técnicos","descricao":"Anéis que se abrem do centro com bordas irregulares, como ondas numa poça.","ordem":35,"params":{"grao":0.012,"cores":["#021018","#0b4f6c","#38c6f4","#f2fbff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.1;
 float r=length(p)+.06*(fbm(p*4.+t)-.5)+.03*(fbm(p*12.-t)-.5);
 float v=smoothstep(.15,.85,.5+.5*sin(r*22.-t*6.));
 return paleta(v);}
