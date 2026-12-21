// {"nome":"Azulejo holográfico","familia":"Luz e vidro","descricao":"Parede de azulejos com reflexo de arco-íris correndo na diagonal, cada peça num ângulo.","ordem":66,"params":{"grao":0.008,"cores":["#1a1a22","#c7b8ff","#9ef0e8","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.15;vec2 q=p*7.;vec2 id=floor(q),f=fract(q)-.5;float h=h21(id);
 float d=max(abs(f.x),abs(f.y));float fw=fwidth(q.x);float tile=smoothstep(.47,.47-fw*1.5,d);
 float s=dot(p,normalize(vec2(1.,.6)))*1.6+t+h*.25+(f.x-f.y)*.12;
 vec3 iri=.5+.5*cos(6.2832*(s*1.3+vec3(0.,.33,.67)));iri=mix(iri,mix(u_c1,u_c2,.5+.5*sin(s*2.)),.6);
 float brilho=pow(.5+.5*sin(s*1.4),5.);
 vec3 base=mix(u_c0*1.5,mix(u_c1,u_c2,.5+.5*sin(s*2.+h)),.22)*(.85+.25*(f.y+.5));
 vec3 c=mix(u_c0,base+iri*brilho*.75,tile);
 return c+u_c3*pow(brilho,6.)*tile*.35;}
