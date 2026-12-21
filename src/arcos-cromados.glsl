// {"nome":"Arcos cromados","familia":"Luz e vidro","descricao":"Faixas curvas de metal escuro com reflexo quente e frio correndo pelas bordas.","ordem":28,"params":{"grao":0.01,"cores":["#050506","#2a2c33","#f0b27a","#9cc7ff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.12;
 vec2 d=p-vec2(-1.1,-.95);float r=length(d),a=atan(d.y,d.x);
 float k=r/.2+.12*sin(a*3.+t);float id=floor(k),f=fract(k);
 float perfil=sin(f*3.1416);float sombra=smoothstep(0.,.08,f)*smoothstep(1.,.9,f);
 float faixa=exp(-pow((a-.8-.2*sin(t+id*.7))*2.6,2.));
 float brilho=pow(perfil,4.)*faixa;
 vec3 c=u_c0+u_c1*pow(perfil,1.5)*.55*sombra;
 vec3 reflexo=mix(u_c2,u_c3,smoothstep(.25,.75,f));
 c+=reflexo*brilho*1.5*sombra;
 c+=vec3(1.)*pow(perfil,24.)*faixa*.55*sombra;
 c*=.55+.45*smoothstep(-.2,.6,sin(a*1.5+id*.9-t*.5));
 return c;}
