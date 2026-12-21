// {"nome":"Camadas de onda","familia":"Gradientes vivos","descricao":"Faixas onduladas empilhadas em degradê de cor, cada uma com sombra suave sobre a de trás.","ordem":92,"params":{"grao":0.01,"cores":["#fde9d4","#f7a78b","#c0628f","#3f3170"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.1;vec3 c=u_c0;
 for(int i=0;i<6;i++){float fi=float(i);float y=.35-fi*.14+.05*sin(p.x*(2.+fi*.4)+t*(1.+fi*.2)+fi)+.03*sin(p.x*5.-t+fi*2.);
  float d=p.y-y;float fw=fwidth(d);float m=smoothstep(fw,-fw,d);
  c*=1.-.22*exp(-max(d,0.)*28.)*(1.-m);
  c=mix(c,paleta((fi+1.)/6.)*(.93+.07*smoothstep(-.12,0.,d)),m);}
 return c;}
