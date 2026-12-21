// {"nome":"Retícula","familia":"Geométricos e técnicos","descricao":"Grade de pontos que crescem e encolhem como uma onda passando.","ordem":11,"params":{"cores":["#f3f4f7","#2b2f38","#ff7a1a","#f3f4f7"],"velocidade":1,"grao":0.0,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float cel=14.*u_dpr;vec2 g=gl_FragCoord.xy/cel;vec2 id=floor(g),f=fract(g)-.5;
 vec2 q=((id+.5)*cel-.5*u_res)/min(u_res.x,u_res.y)*u_esc;float t=T*.2;
 float v=.5+.5*sin(length(q-vec2(-.35,.25))*4.5-t*1.5);v=mix(v,fbm(q*1.4+t*.2),.6);
 float r=mix(.05,.47,smoothstep(.15,.85,v));float d=length(f)-r;
 float a=1.-smoothstep(-.8/cel*u_dpr,.8/cel*u_dpr,d);
 return mix(u_c0,mix(u_c1,u_c2,smoothstep(.64,.74,v)),a);}
