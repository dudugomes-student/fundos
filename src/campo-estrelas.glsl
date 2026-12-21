// {"nome":"Campo de estrelas","familia":"Luz e vidro","descricao":"Estrelas em camadas de profundidade vindo devagar na direção de quem olha.","ordem":50,"params":{"grao":0.006,"cores":["#02030a","#0c1430","#bcd2ff","#ffe7c2"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.06;vec3 c=mix(u_c0,u_c1,.6*(1.-smoothstep(0.,.9,length(p))));
 for(int i=0;i<4;i++){float fi=float(i);float z=fract(fi*.25+t);float esc=mix(30.,3.,z);
  float fade=smoothstep(0.,.3,z)*smoothstep(1.,.8,z);
  vec2 q=p*esc+fi*17.3;vec2 id=floor(q),f=fract(q)-.5;float h=h21(id+fi*7.);
  vec2 o=(vec2(h21(id+3.1),h21(id+5.7))-.5)*.7;float d=length(f-o);
  float tam=.02+.05*h*z;float s=tam*tam/(d*d+tam*tam*.25)*smoothstep(.5,.3,d);
  c+=mix(u_c2,u_c3,h21(id+9.))*s*step(.55,h)*fade*.9;}
 return c;}
