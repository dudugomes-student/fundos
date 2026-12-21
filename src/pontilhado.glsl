// {"nome":"Pontilhado","familia":"Geométricos e técnicos","descricao":"Ondas desenhadas em pontilhado de impressora antiga, em dois tons e um destaque.","ordem":10,"params":{"cores":["#101217","#8a93a6","#ff7a1a","#f2f4f8"],"velocidade":1,"grao":0.0,"escala":1}}
float b2(vec2 a){a=floor(a);return fract(a.x/2.+a.y*a.y*.75);}
float b8(vec2 a){return (b2(.25*a)*.25+b2(.5*a))*.25+b2(a);}
vec3 fundo(vec2 uv,vec2 p){
 float px=3.*u_dpr;vec2 cel=floor(gl_FragCoord.xy/px);
 vec2 q=((cel+.5)*px-.5*u_res)/min(u_res.x,u_res.y)*u_esc;float t=T*.12;
 float v=.5+.42*sin(length(q-vec2(.3,-.1))*5.5-t*2.)+.65*(fbm(q*1.5+t*.3)-.5);v=clamp(v,0.,1.);
 float on=step(b8(cel)*.98+.01,v);
 vec3 c=mix(u_c0,u_c1,on);
 return mix(c,u_c2,on*step(b8(cel+3.)*.25+.74,v));}
