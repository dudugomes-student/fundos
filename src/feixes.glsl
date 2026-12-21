// {"nome":"Feixes","familia":"Luz e vidro","descricao":"Faixas de luz suave atravessando o escuro na diagonal, como holofotes num palco.","ordem":51,"params":{"grao":0.014,"cores":["#05060c","#3b5bff","#b04dff","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.1;vec3 c=u_c0;vec2 d=normalize(vec2(1.,-.35)),n=vec2(-d.y,d.x);
 for(int i=0;i<9;i++){float fi=float(i);float h=h21(vec2(fi,2.)),h2=h21(vec2(fi,6.));
  float pos=(fract(h*3.+t*(.03+.05*h2))*2.-1.)*1.2;
  float x=dot(p,n)-pos;float w=.05+.16*h2;
  float b=exp(-x*x/(w*w))*(.3+.7*smoothstep(-1.2,1.,dot(p,d)+.7*sin(t*.6+fi*1.7)));
  c+=mix(u_c1,u_c2,h)*b*.55+u_c3*exp(-x*x/(w*w*.04))*b*.14;}
 return c*(.75+.4*fbm(p*2.+t*.3));}
