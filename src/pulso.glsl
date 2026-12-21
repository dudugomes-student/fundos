// {"nome":"Pulso","familia":"Geométricos e técnicos","descricao":"Traço de eletrocardiograma correndo sobre papel quadriculado escuro, com a ponta acesa e o rastro apagando.","ordem":100,"params":{"grao":0.006,"cores":["#04120f","#0b2a24","#22e39a","#d9fff0"],"escala":1,"velocidade":1}}
float pu_ecg(float x){x=fract(x);return .1*exp(-pow((x-.2)/.03,2.))-.12*exp(-pow((x-.36)/.008,2.))+exp(-pow((x-.4)/.012,2.))-.25*exp(-pow((x-.43)/.01,2.))+.25*exp(-pow((x-.65)/.05,2.));}
vec3 fundo(vec2 uv,vec2 p){float t=T*.35;float L=.5*u_res.x/min(u_res.x,u_res.y);
 vec2 g1=abs(fract(p*20.)-.5),g2=abs(fract(p*4.)-.5);float fw=fwidth(p.x);
 float grade=(1.-smoothstep(0.,fw*20.*1.2,.5-max(g1.x,g1.y)))*.35+(1.-smoothstep(0.,fw*4.*1.5,.5-max(g2.x,g2.y)))*.7;
 vec3 c=u_c0+u_c1*grade*.6;
 float x=p.x*1.2;float y=pu_ecg(x)*.22-.05;float dy=(pu_ecg(x+.002)-pu_ecg(x-.002))/.004*.264;
 float d=abs(p.y-y)/sqrt(1.+dy*dy);
 float cab=mix(-L,L,fract(t*.5));float atras=cab-p.x;
 float fade=atras>=0.?exp(-atras*2.2):.12*exp(-(atras+2.*L)*1.);
 float lin=smoothstep(.0035+fw,.001,d);
 c+=u_c2*(lin*.9+exp(-d*70.)*.35)*fade;
 vec2 hp=vec2(cab,pu_ecg(cab*1.2)*.22-.05);float dh=length(p-hp);
 return c+u_c3*(smoothstep(.009,.004,dh)+exp(-dh*dh*900.)*.6);}
