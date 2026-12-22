// {"nome":"Bolha de vidro","familia":"Luz e vidro","descricao":"Uma bola de vidro maciço num estúdio escuro: a luz entra, atravessa e sai pelo outro lado, com faixas de luz na beirada e a cor abrindo só onde o vidro entorta mais.","ordem":132,"params":{"grao":0.008,"cores":["#000000","#4d5788","#c6cff0","#ffffff"],"escala":1,"velocidade":1}}
/* Bola de vidro maciço num estúdio escuro. O raio entra (Snell), atravessa, reflete por dentro e sai;
   reflexo por Fresnel exato, cinco comprimentos de onda, luz absorvida pela espessura. Sem cursor. */
float caixa(vec3 d,vec3 n,vec3 r,vec2 h,float s){float k=dot(d,n);if(k<=.02)return 0.;vec3 u=cross(n,r);
 vec2 q=abs(vec2(dot(d,r),dot(d,u))/k)-h;float e=length(max(q,0.))+min(max(q.x,q.y),0.);return smoothstep(s,-s,e);}
vec3 estudio(vec3 d,float s){float g=.26*sin(T*.11);float cg=cos(g),sg=sin(g);d.xz=mat2(cg,-sg,sg,cg)*d.xz;
 /* fundo do estúdio: um clarão largo e baixo atrás da bola; o vidro mostra ele de cabeça para baixo */
 float tras=smoothstep(.35,-1.,d.z);vec3 c=u_c1*(.012+tras*(.62*exp(-pow((d.y+.46)*3.1,2.))+.05*exp(-pow((d.y-.5)*2.,2.))));
 vec3 n=normalize(vec3(-.93,.12,-.30));vec3 r=normalize(cross(vec3(0,1,0),n));float a=caixa(d,n,r,vec2(.17,2.2),.06+s);
 c+=u_c3*a*5.4*smoothstep(.86,.1,abs(d.y-.12))*(1.+.5*d.y);
 n=normalize(vec3(.9,.05,-.44));r=normalize(cross(vec3(0,1,0),n));a=caixa(d,n,r,vec2(.06,2.4),.045+s);
 c+=mix(u_c2,u_c3,.3)*a*5.6*smoothstep(.9,.15,abs(d.y+.05));
 n=normalize(vec3(.12,.93,.22));a=caixa(d,n,vec3(1,0,0),vec2(.7,.22),.42+s);c+=mix(u_c2,u_c3,.6)*a*1.15;
 n=normalize(vec3(-.25,-.92,-.3));a=caixa(d,n,normalize(cross(n,vec3(0,0,1))),vec2(.8,.2),.45+s);c+=u_c2*a*.75;
 return c;}
float fres(float ci,float n){float s2=(1.-ci*ci)/(n*n);if(s2>=1.)return 1.;float ct=sqrt(1.-s2);
 float a=(ci-n*ct)/(ci+n*ct),b=(ct-n*ci)/(ct+n*ci);return .5*(a*a+b*b);}
vec3 onda(vec3 q){float t=T*.16;return .02*vec3(sin(q.y*2.7+t)+sin(q.z*2.1-t*.8),sin(q.z*2.4-t*1.1)+sin(q.x*2.9+t*.7),sin(q.x*2.2+t*.9)+sin(q.y*3.1-t));}
vec3 vidro(vec2 q,mat3 M,vec3 e){
 vec3 ro=vec3(0,0,6.),rd=normalize(vec3(q,0.)-ro),o=(ro*M)/e,d=(rd*M)/e;
 float A=dot(d,d),B=dot(o,d),D=B*B-A*(dot(o,o)-1.);D=max(D,0.);vec3 h=o+d*(-B-sqrt(D))/A;
 vec3 rw=rd*M,n0=normalize(h/e);vec3 n=normalize(n0+onda(h)*(dot(n0,-rw)));float ci=clamp(dot(n,-rw),.001,1.),bor=pow(1.-ci,2.);
 vec3 col=estudio(M*reflect(rw,n),.02+.05*bor)*fres(ci,1.5),soma=vec3(0.),peso=vec3(0.);
 for(int i=0;i<5;i++){float x=float(i)*.25,ior=1.468+.062*x;vec3 w=max(vec3(0.),1.-abs(x*2.-vec3(0.,1.,2.)));peso+=w;
  vec3 dr=refract(rw,n,1./ior),P=h;float en=1.-fres(ci,ior),L=0.;
  for(int j=0;j<3;j++){vec3 dd=dr/e,oo=P;float tt=-2.*dot(oo,dd)/dot(dd,dd);P=normalize(oo+dd*tt);L+=tt;
   vec3 m=normalize(P/e);m=normalize(m+onda(P)*max(dot(m,dr),0.));float c2=clamp(dot(m,dr),.001,1.),f=fres(c2,1./ior);
   vec3 ab=exp(-L*(vec3(.2)-.16*normalize(u_c2+.02)));
   if(f<.999){vec3 sai=refract(dr,-m,ior);soma+=w*ab*en*(1.-f)*estudio(M*sai,.03+.08*bor);}
   en*=f;if(en<.004)break;dr=reflect(dr,m);}}
 return col+soma/peso;}
vec3 filme(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
vec3 fundo(vec2 uv,vec2 p){float asp=u_res.x/min(u_res.x,u_res.y),t=T*.12;
 vec2 cen=vec2(asp>1.2?.16*asp:0.,.04)+vec2(.008*sin(t),.012*cos(t*1.3));float R=.33;vec2 q=(p-cen)/R;
 float a=t*.6;mat3 M=mat3(cos(a),sin(a),0.,-sin(a),cos(a),0.,0.,0.,1.)*mat3(1.,0.,0.,0.,cos(a*.7),sin(a*.7),0.,-sin(a*.7),cos(a*.7));
 vec3 e=vec3(1.022,.985,1.)+.012*vec3(sin(t*1.7),cos(t*1.3),sin(t));
 /* silhueta exata do elipsoide: distância pelo discriminante, para a borda sair lisa */
 vec3 ro=vec3(0,0,6.),rd=normalize(vec3(q,0.)-ro),o=(ro*M)/e,d=(rd*M)/e;float B=dot(o,d),D=B*B/dot(d,d)-dot(o,o)+1.;
 float fw=max(fwidth(D),1e-5),cob=clamp(D/fw+.5,0.,1.);
 vec3 c=u_c0+u_c1*(.10*exp(-dot(q+vec2(0.,.35),q+vec2(0.,.35))*.42));
 float l=length(q);
 if(cob>0.){vec3 v=vidro(q,M,e);c=mix(c,u_c0*.5+filme(v*1.05),cob);}
 /* halo: a luz forte da beirada vaza um pouco para fora, como numa lente de câmera */
 if(cob<1.&&l<1.5){vec3 v=min(vidro(q/l*.985,M,e),vec3(3.));float f=max(l-1.,0.);c+=v*(.05*exp(-f*26.)+.022*exp(-f*7.))*(1.-cob)*smoothstep(1.5,1.2,l);}
 return c;}
