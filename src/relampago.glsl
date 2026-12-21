// {"nome":"Relâmpago","familia":"Luz e vidro","descricao":"Céu de tempestade em que raios caem de vez em quando, clareando tudo por um instante.","ordem":60,"params":{"grao":0.016,"cores":["#05060d","#1b2240","#8fb4ff","#ffffff"],"escala":1,"velocidade":1}}
float rl_x(float y,float sem){float x=0.,a=.22;for(int i=0;i<5;i++){x+=a*(ruido(vec2(y*(2.+float(i)*2.7),sem+float(i)*3.1))-.5);a*=.55;}return x;}
vec3 fundo(vec2 uv,vec2 p){float t=T*.6;vec3 c=mix(u_c0,u_c1,uv.y*.6)*(.8+.3*fbm(p*1.5+t*.05));
 for(int k=0;k<3;k++){float fk=float(k);float ci=t*.45+fk*.37;float id=floor(ci),fr=fract(ci);
  float fl=exp(-fr*7.)*step(.4,h21(vec2(id,fk)))*(.6+.4*step(.5,fract(fr*9.)));
  vec2 q=p-vec2((h21(vec2(id,fk+5.))-.5)*1.1,0.);float fim=-.55+.45*h21(vec2(id,fk+9.));
  float d=abs(q.x-rl_x(q.y,fk*11.+id*1.7));
  float d2=abs(q.x-rl_x(q.y,fk*11.+id*1.7)-rl_x(q.y*1.7,id+40.)*1.4*max(.15-q.y,0.)*4.);
  float m=smoothstep(fim,fim+.06,q.y)*smoothstep(.75,.5,q.y);
  float m2=smoothstep(fim+.25,fim+.32,q.y)*smoothstep(.15,.05,q.y);
  c+=u_c2*(.009/(d+.006))*fl*m+u_c3*smoothstep(.0045,0.,d)*1.3*fl*m;
  c+=u_c2*(.005/(d2+.005))*fl*m2*.6;
  c+=u_c1*fl*.35*exp(-dot(q,q)*2.);}
 return c;}
