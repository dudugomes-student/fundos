// {"nome":"Funil de fios","familia":"Geométricos e técnicos","descricao":"Funil de centenas de fios finos girando em volta de um eixo, estreito no meio e aberto em cima e embaixo, em preto e prata.","ordem":130,"params":{"grao":0.008,"cores":["#000000","#3a3a3a","#cfcfcf","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.12;vec3 c=u_c0;float y=p.y+.3;
 float R=sqrt(.005+pow(y*(y>0.?.95:2.4),2.));
 float fw=fwidth(p.x)*1.2+.0007;float fr=0.,tr=0.;
 for(int i=0;i<100;i++){float fi=float(i);float th=fi*.06283+t+y*(y>0.?2.4:-4.)+.05*sin(fi*1.7);
  float x=R*sin(th);float z=cos(th);float l=1.-smoothstep(0.,fw,abs(p.x-x));
  fr+=l*step(0.,z)*(.45+.55*z);tr+=l*step(z,0.)*(.3+.2*(-z));}
 float m=smoothstep(.95,.35,abs(y-.2));
 c+=u_c2*clamp(fr,0.,1.2)*m*.85+u_c1*clamp(tr,0.,1.)*m*.9;
 c+=u_c3*pow(clamp(fr,0.,1.),3.)*.25*m;
 c+=u_c2*exp(-pow((y)*8.,2.))*exp(-p.x*p.x*60.)*.25;
 vec2 g=p*80.;vec2 id=floor(g);float h=h21(id);vec2 o=fract(g)-.5;
 return c+u_c3*step(.985,h)*exp(-dot(o,o)*120.)*.35;}
