// {"nome":"Moiré","familia":"Geométricos e técnicos","descricao":"Dois padrões de linhas finas que se cruzam e giram, criando ondas de interferência que mudam o tempo todo.","ordem":111,"params":{"grao":0,"cores":["#0a0a0a","#f5f5f5","#ff5a36","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.05;float a1=t;vec2 q1=vec2(cos(a1)*p.x-sin(a1)*p.y,sin(a1)*p.x+cos(a1)*p.y);
 vec2 c2=vec2(.1*sin(t*2.),.08*cos(t*1.7));float s1=length(p-c2)*160.,s2=q1.x*150.;
 float m=(.5+.5*cos(s1))*(.5+.5*cos(s2));
 float k=clamp(1.5/max(fwidth(s1),fwidth(s2)),0.,1.);
 return mix(u_c0,mix(u_c1,u_c2,smoothstep(.2,1.,uv.x)*.6),mix(.25,m,k*.95));}
