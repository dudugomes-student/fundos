// {"nome":"Fios","familia":"Geométricos e técnicos","interativo":true,"descricao":"Linhas finas como cordas esticadas. O cursor abre espaço entre elas e as que passam perto acendem.","ordem":20,"params":{"cores":["#0a0b10","#6d7488","#ff7a1a","#ffffff"],"velocidade":1,"grao":0.01,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.35;vec2 d=p-u_mouse;
 float perto=u_ativo*exp(-dot(d*vec2(.8,1.6),d*vec2(.8,1.6))*16.);
 float y=p.y+.012*sin(p.x*3.+t+p.y*5.)-sign(d.y)*.07*perto;
 float N=34.;float v=y*N;float w=fwidth(v);
 float dl=min(fract(v),1.-fract(v));float lin=1.-smoothstep(w*.35,w*1.2,dl);
 vec3 c=u_c0;c=mix(c,mix(u_c1,u_c2,smoothstep(.05,.5,perto*2.)),lin*.9);
 return c;}
