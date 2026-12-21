// {"nome":"Vórtice","familia":"Gradientes vivos","descricao":"Redemoinho de cor puxando tudo para o centro, que gira devagar sem parar.","ordem":79,"params":{"grao":0.012,"cores":["#1a1b4b","#4b6cff","#b98bff","#f5e9ff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.1;float r=length(p),a=atan(p.y,p.x);
 float tw=a+.9/(r+.15)+t;vec2 s=vec2(cos(tw),sin(tw))*r;
 float n=fbm(s*3.+vec2(t,0.)+r*2.);
 return paleta(smoothstep(.2,.9,n*.9+.25*(1.-r)))*(.85+.3*exp(-r*r*4.));}
