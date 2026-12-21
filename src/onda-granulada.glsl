// {"nome":"Onda granulada","familia":"Gradientes vivos","interativo":true,"descricao":"Céu claro, faixa azul e chão escuro em grão grosso. A onda sobe onde o cursor passa.","ordem":15,"params":{"cores":["#f7f8ff","#6c97ff","#2346d6","#0d2a17"],"velocidade":1,"grao":0,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.15;float bump=u_ativo*.16*exp(-pow((p.x-u_mouse.x)*3.2,2.));
 float y1=-.04+.11*sin(p.x*2.2+t)+.05*sin(p.x*4.1-t*1.3)+bump;
 float y2=y1-.27+.07*sin(p.x*1.6-t*.7+1.)+bump*.5;
 float n=h21(floor(gl_FragCoord.xy/max(u_dpr,1.))+floor(T*8.)*13.)-.5;
 float e=n*.16;
 vec3 c=u_c0;
 c=mix(c,u_c1,smoothstep(y1+.18,y1-.05,p.y+e));
 c=mix(c,u_c2,smoothstep(y1-.06,y1-.32,p.y+e)*.9);
 c=mix(c,u_c3,smoothstep(y2+.06,y2-.14,p.y+e*1.3));
 return c+n*.07;}
