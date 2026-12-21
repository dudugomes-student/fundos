// {"nome":"Vidro fosco","familia":"Luz e vidro","descricao":"Manchas de cor se movendo atrás de um vidro jateado, com brilho suave passando na diagonal.","ordem":108,"params":{"grao":0.02,"cores":["#10121a","#ff6b9a","#5b8cff","#ffd36b"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.1;vec3 c=u_c0;
 vec2 a=vec2(.35*sin(t),.15*cos(t*1.3)),b=vec2(.3*cos(t*.8+2.),.2*sin(t*.9)),d=vec2(-.3+.1*sin(t*1.7),-.2);
 c+=u_c1*exp(-dot(p-a,p-a)*6.)*.6+u_c2*exp(-dot(p-b,p-b)*7.)*.55+u_c3*exp(-dot(p-d,p-d)*9.)*.45;
 c=mix(c,vec3(dot(c,vec3(.33))),.08)+.06;
 return c+.03*smoothstep(.3,0.,abs(p.x+p.y*.3-.2+.1*sin(t)));}
