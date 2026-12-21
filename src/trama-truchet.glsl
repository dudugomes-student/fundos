// {"nome":"Trama truchet","familia":"Geométricos e técnicos","descricao":"Malha de arcos finos sorteados, com uma onda diagonal de contraste passando por cima.","ordem":43,"params":{"grao":0,"cores":["#f6f6f7","#e6e7eb","#2b2e36","#ff7a1a"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.1;vec2 q=p*22.;vec2 id=floor(q),f=fract(q)-.5;
 if(h21(id)<.5)f.x=-f.x;
 float d=min(abs(length(f-.5)-.5),abs(length(f+.5)-.5));
 float lin=1.-smoothstep(.02,.02+fwidth(d)*1.5,d);
 float onda=.5+.5*sin((p.x+p.y)*6.-t*3.);
 vec3 c=mix(u_c0,u_c1,onda*.5);
 return mix(c,u_c2,lin*(.25+.75*onda));}
