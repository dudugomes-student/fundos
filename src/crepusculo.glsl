// {"nome":"Crepúsculo","familia":"Gradientes vivos","descricao":"Céu passando do laranja do horizonte ao azul da noite, com as primeiras estrelas e morros escuros embaixo.","ordem":113,"params":{"grao":0.01,"cores":["#0b1033","#3c3b7a","#f08a5d","#ffd59e"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float y=uv.y;vec3 c=mix(u_c2,mix(u_c1,u_c0,smoothstep(.35,1.,y)),smoothstep(0.,.45,y));
 vec2 g=p*90.;vec2 id=floor(g);float h=h21(id);vec2 o=fract(g)-.5-(vec2(h21(id+1.),h21(id+2.))-.5)*.6;
 c+=vec3(1.)*step(.975,h)*exp(-dot(o,o)*80.)*smoothstep(.45,.95,y)*(.6+.4*sin(T*1.5+h*40.));
 float morro=-.28+.07*sin(p.x*2.+1.)+.04*sin(p.x*5.3)+.03*fbm(vec2(p.x*3.,0.));
 c+=u_c3*exp(-pow((p.y-morro)*6.,2.))*.25*exp(-p.x*p.x*2.);
 float fw=fwidth(p.y);return mix(c,u_c0*.35,smoothstep(fw,-fw,p.y-morro));}
