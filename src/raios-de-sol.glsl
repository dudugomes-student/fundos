// {"nome":"Raios de sol","familia":"Geométricos e técnicos","descricao":"Sol retrô nascendo na base da tela com raios em leque girando bem devagar.","ordem":96,"params":{"grao":0.012,"cores":["#f29e4c","#f7c873","#e36b3d","#fff4dc"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.04;vec2 q=p-vec2(0.,-.35);float a=atan(q.y,q.x)+t;float r=length(q);
 float s=a*12./3.1416;float w=fwidth(s);float raio=smoothstep(.25-w,.25+w,abs(fract(s)-.5));
 vec3 c=mix(u_c0,u_c1,raio);c=mix(c,u_c2,smoothstep(.4,1.2,r)*.5);
 c=mix(c,u_c3,smoothstep(.17,.17-fwidth(r)*1.5,r));
 return c+u_c3*exp(-r*5.)*.2;}
