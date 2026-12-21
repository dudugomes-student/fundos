// {"nome":"Grade iluminada","familia":"Geométricos e técnicos","descricao":"Grade fina escura onde uma lanterna acende as linhas e os cruzamentos; segue o cursor.","ordem":98,"params":{"grao":0.006,"cores":["#08090d","#2a2f3a","#7aa2ff","#c9d6ff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.1;vec2 L=mix(vec2(.25*sin(t),.15*cos(t*.8)),u_mouse,u_ativo);
 vec2 q=p*14.;vec2 g=abs(fract(q)-.5);float fw=fwidth(q.x);
 float lin=1.-smoothstep(0.,fw*1.2,.5-max(g.x,g.y));
 float cruz=(1.-smoothstep(0.,fw*2.5,.5-g.x))*(1.-smoothstep(0.,fw*2.5,.5-g.y));
 float luz=exp(-dot(p-L,p-L)*9.);
 return u_c0+u_c1*lin*.35+u_c2*lin*luz*1.1+u_c3*cruz*luz*1.2+u_c3*luz*.06;}
