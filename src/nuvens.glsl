// {"nome":"Nuvens","familia":"Gradientes vivos","descricao":"Céu azul com nuvens fofas passando, iluminadas por cima e mais escuras embaixo.","ordem":69,"params":{"grao":0.008,"cores":["#2f6fc0","#b9d8f5","#aeb9cf","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.02;vec3 ceu=mix(u_c1,u_c0,uv.y);
 vec2 q=vec2(p.x*1.2+t,p.y*2.2);float b=fbm(q*.8);
 float d=fbm(q*1.6+b*.8),d2=fbm(q*1.6+vec2(.04,-.07)+b*.8);
 float cob=smoothstep(.45,.75,d+.12*uv.y);float luz=clamp((d-d2)*7.+.55,0.,1.);
 return mix(ceu,mix(u_c2,u_c3,luz),cob);}
