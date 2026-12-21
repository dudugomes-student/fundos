// {"nome":"Silhueta","familia":"Partículas","modo":"pontos","interativo":true,"descricao":"Um busto feito de milhares de pontos de luz. O cursor abre caminho entre eles e um toque espalha tudo, que volta ao lugar.","ordem":13,"params":{"cores":["#000000","#cfd6e6","#ffffff","#ff7a1a"],"velocidade":1,"grao":0,"escala":1,"pontos":110000}}
float smin(float a,float b,float k){float h=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,h)-k*h*(1.-h);}
float corpo(vec2 p){
 float cab=length((p-vec2(0.,.19))*vec2(1.,.8))-.15;
 vec2 q=abs(p-vec2(0.,-.07))-vec2(.05,.1);float pes=length(max(q,0.))+min(max(q.x,q.y),0.);
 float omb=length((p-vec2(0.,-.52))*vec2(.56,1.))-.33;
 return smin(smin(cab,pes,.06),omb,.09);}
void ponto(float id,out vec2 pos,out float tam,out vec4 cor){
 vec2 ij=vec2(mod(id,331.),floor(id/331.));vec2 r=vec2(h21(ij+vec2(.37,1.9)),h21(ij*1.13+vec2(7.93,3.1)));
 vec2 p=(r-.5)*vec2(1.2,1.02)-vec2(0.,.03);
 float d=corpo(p),borda=exp(-abs(d)*38.);
 float fica=d<0.?mix(.3,1.,borda):0.;
 vec2 ro=p-vec2(-.035,.16);fica*=1.-.75*exp(-dot(ro,ro)*95.);
 if(h21(ij+vec2(13.1,4.7))>fica){pos=vec2(9.);tam=0.;cor=vec4(0.);return;}
 float s=h21(ij*.97+vec2(2.3,19.5)),t=T;
 vec2 q=p*(1.+.012*sin(t*.8))+.0035*vec2(sin(t*1.3+id*.37),cos(t*1.1+id*.53));
 vec2 dm=q-u_mouse;float l=length(dm);vec2 dir=dm/max(l,1e-4);
 vec2 lado=vec2(-dir.y,dir.x)*(s-.5);
 q+=(dir+lado*1.4)*u_ativo*.075*exp(-l*l*110.);
 float tc=u_clique.z;vec2 dc=q-u_clique.xy;float lc=length(dc);
 q+=dc/max(lc,1e-4)*(.06+.12*s)*exp(-tc*3.2)*smoothstep(0.,.06,tc)*exp(-lc*3.)*step(tc,3.);
 pos=q;tam=mix(1.,2.4,s*s);
 float brilho=(.35+.65*borda)*(.75+.25*sin(t*2.+id));
 cor=vec4(mix(u_c1,u_c2,borda),brilho);
 cor.rgb=mix(cor.rgb,u_c3,u_ativo*exp(-l*l*60.)*.7);}
