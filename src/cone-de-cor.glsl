// {"nome":"Cone de cor","familia":"Gradientes vivos","descricao":"Degradê cônico de quatro cores girando devagar em volta de um centro claro.","ordem":95,"params":{"grao":0.012,"cores":["#ff7a59","#ffcf5c","#5ee6c5","#6c7bff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.08;vec2 q=p+.08*vec2(sin(t*1.3),cos(t));float a=atan(q.y,q.x)/6.2832+.5+t*.5;
 float x=fract(a+fbm(p*1.5+t)*.15);
 vec3 c=x<.25?mix(u_c0,u_c1,x*4.):x<.5?mix(u_c1,u_c2,(x-.25)*4.):x<.75?mix(u_c2,u_c3,(x-.5)*4.):mix(u_c3,u_c0,(x-.75)*4.);
 float r=length(q);return mix(c,vec3(1.),exp(-r*r*14.)*.25);}
