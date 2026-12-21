// {"nome":"Cortina","familia":"Tecidos e líquidos","descricao":"Cortina de veludo com dobras verticais balançando de leve e a luz batendo nas cristas.","ordem":109,"params":{"grao":0.012,"cores":["#2a0a14","#6e1a2f","#b83a52","#ffd0d8"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.2;float x=p.x*9.+.6*sin(p.y*1.5+t)+.3*sin(p.y*3.-t*1.3);
 float dd=cos(x)+.8*cos(x*2.3+1.);float luz=.55+.45*dd/1.8;
 vec3 c=mix(u_c0,u_c1,luz);c=mix(c,u_c2,pow(max(luz,0.),4.)*.6);
 c*=.85+.2*smoothstep(-.6,.6,p.x);return c+u_c3*pow(max(luz,0.),18.)*.25;}
