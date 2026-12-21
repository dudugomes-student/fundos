// {"nome":"Espiral quadrada","familia":"Geométricos e técnicos","descricao":"Quadrados concêntricos girando em defasagem, formando uma espiral hipnótica em duas cores.","ordem":112,"params":{"grao":0.006,"cores":["#101014","#e9e6df","#c9a35b","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.2;float r=length(p);float an=r*4.+t;vec2 q=vec2(cos(an)*p.x-sin(an)*p.y,sin(an)*p.x+cos(an)*p.y);
 float s=max(abs(q.x),abs(q.y))*22.;float w=fwidth(s);float b=smoothstep(.25-w,.25+w,abs(fract(s)-.5));
 vec3 c=mix(u_c0,u_c1,b);return mix(c,u_c2,smoothstep(.1,.6,r)*b*.5);}
