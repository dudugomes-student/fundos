// {"nome":"Ondas no toque","familia":"Tecidos e líquidos","interativo":true,"descricao":"Água rasa sobre azulejos. O cursor deixa um rastro de ondas e cada toque abre um anel.","ordem":17,"params":{"cores":["#0b5f86","#1aa3c9","#e9f7ff","#ffffff"],"velocidade":1,"grao":0.008,"escala":1}}
float onda(vec2 p){float t=T;
 float h=.010*sin(p.x*9.+t*1.3)*sin(p.y*7.-t*1.1)+.006*sin((p.x+p.y)*13.+t*2.);
 vec2 d=p-u_mouse;float l=length(d);h+=u_ativo*.018*sin(l*40.-t*7.)*exp(-l*6.);
 float tc=u_clique.z;float lc=length(p-u_clique.xy),r=tc*.5;
 h+=.035*exp(-tc*1.1)*sin((lc-r)*48.)*exp(-pow((lc-r)*8.,2.));
 return h;}
vec3 piso(vec2 p,vec2 uv){vec2 g=abs(fract(p*4.5)-.5);float lin=smoothstep(.47,.495,max(g.x,g.y));
 vec3 c=mix(u_c0,u_c1,smoothstep(-.2,1.1,uv.y+.15*sin(p.x*2.)));return mix(c,u_c2,lin*.22);}
vec3 fundo(vec2 uv,vec2 p){
 float e=.0025;float h=onda(p);vec2 g=vec2(onda(p+vec2(e,0.))-h,onda(p+vec2(0.,e))-h)/e;
 vec3 c=piso(p+g*.07,uv);
 vec3 n=normalize(vec3(-g*.8,1.));float sp=pow(max(0.,dot(n,normalize(vec3(-.35,.45,1.)))),60.);
 float k=1.-abs(ruido(p*7.+g*3.+T*.25)*2.-1.);c+=u_c3*pow(k,7.)*.22;
 c+=u_c3*sp*.7;c+=u_c3*.22*smoothstep(.15,.9,length(g));return c;}
