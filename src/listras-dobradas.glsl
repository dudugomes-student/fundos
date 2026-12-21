// {"nome":"Listras dobradas","familia":"Geométricos e técnicos","descricao":"Listras diagonais em duas cores que se dobram e ondulam devagar, com um toque de cor no canto.","ordem":61,"params":{"grao":0.008,"cores":["#111214","#f2efe9","#ff5a1f","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.06;vec2 q=p+.28*vec2(fbm(p*1.1+t),fbm(p*1.1-t+7.))-.14;
 float s=(q.x*.8+q.y)*9.;float tri=abs(fract(s)-.5);float w=fwidth(s);
 float banda=smoothstep(.25-w,.25+w,tri);
 vec3 c=mix(u_c0,u_c1,banda);
 c=mix(c,u_c2,smoothstep(.55,1.,uv.x+(1.-uv.y)-.6)*banda*.85);
 return c*(.9+.15*fbm(q*3.));}
