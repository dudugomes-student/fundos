// {"nome":"Pastel","familia":"Gradientes vivos","descricao":"Fundo quase branco com manchas pastel suaves se movendo devagar, para sites claros e calmos.","ordem":103,"params":{"grao":0.008,"cores":["#fbfbfd","#ffc8dd","#c8dcff","#cdf3e0"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.05;vec3 c=u_c0;
 vec2 a=vec2(-.4+.15*sin(t),.2+.1*cos(t*.8)),b=vec2(.35+.12*cos(t*.7),-.15+.1*sin(t)),d=vec2(.1*sin(t*.5),.3*cos(t*.6));
 c=mix(c,u_c1,.9*exp(-dot(p-a,p-a)*3.));c=mix(c,u_c2,.85*exp(-dot(p-b,p-b)*3.5));
 return mix(c,u_c3,.75*exp(-dot(p-d,p-d)*4.));}
