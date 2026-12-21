// {"nome":"Metal escovado","familia":"Luz e vidro","descricao":"Chapa de alumínio escovado com riscos finos e uma faixa de brilho passando devagar.","ordem":127,"params":{"grao":0.008,"cores":["#5d6066","#9ea2a8","#d9dce0","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.05;float esc=ruido(vec2(p.x*3.,p.y*900.))*.5+ruido(vec2(p.x,p.y*300.))*.5;
 float banda=exp(-pow((p.x*.4+p.y-.1*sin(t))*2.6,2.));
 vec3 c=mix(u_c0,u_c1,.45+.3*esc);c=mix(c,u_c2,banda*.6+esc*.1);
 return c+u_c3*banda*banda*.25;}
