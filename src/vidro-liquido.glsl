// {"nome":"Vidro líquido","familia":"Luz e vidro","descricao":"Gotas de vidro que se fundem e entortam o que está atrás, com borda que pega luz. Uma gota segue o cursor.","ordem":4,"interativo":true,"params":{"cores":["#0e1a2b","#2c5a85","#ff7a1a","#f2f4f8"],"velocidade":1,"grao":0.008,"escala":1}}
float smin(float a,float b,float k){float h=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,h)-k*h*(1.-h);}
float caixa(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
vec3 cena(vec2 p){
 float t=T*.05;vec3 c=mix(u_c0,u_c1,smoothstep(-.9,.9,p.y+.35*sin(p.x*1.3+t)));
 vec2 o1=vec2(sin(t*.7)*.75,cos(t*.6)*.35),o2=vec2(cos(t*.5+2.)*.8,sin(t*.8+1.)*.3),o3=vec2(sin(t*.4+4.)*.6,-.32);
 c=mix(c,u_c2,.92*exp(-dot(p-o1,p-o1)*3.2));
 c=mix(c,u_c3,.85*exp(-dot(p-o2,p-o2)*5.));
 c=mix(c,u_c2*.8+u_c3*.2,.6*exp(-dot(p-o3,p-o3)*6.));
 float lin=smoothstep(.47,.5,abs(fract(p.x*2.6-p.y*1.2+t*.5)-.5));c=mix(c,c*1.22+.04,lin*.5);
 return c;}
vec2 gota(){return mix(vec2(sin(T*.09)*.62,-.22+.08*cos(T*.13)),u_mouse,u_ativo);}
float forma(vec2 p){float t=T*.22;p*=1.45;
 vec2 a=vec2(sin(t*.8)*.38,cos(t*.6)*.12+.06),b=vec2(cos(t*.5+1.)*.5,sin(t*.7)*.2-.04);
 float d=caixa(p-a,vec2(.36,.17),.17);d=smin(d,length(p-b)-.15,.16);
 return smin(d,length(p-gota()*1.45)-.12,.15)/1.45;}
vec3 fundo(vec2 uv,vec2 p){
 float d=forma(p);vec2 e=vec2(.0025,0.);
 vec2 g=vec2(forma(p+e)-forma(p-e),forma(p+e.yx)-forma(p-e.yx))/(2.*e.x);vec2 n=g/max(length(g),1e-4);
 float sb=forma(p+vec2(-.02,.045));vec3 fora=cena(p)*(1.-.32*exp(-max(sb,0.)*18.)*step(0.,d));
 float borda=clamp(1.+d/.075,0.,1.);float curva=borda*borda;
 vec2 off=n*curva*.085+(p-vec2(0.,.02))*-.03*(1.-curva);
 vec3 dentro=vec3(cena(p+off*.9).r,cena(p+off).g,cena(p+off*1.12).b);
 dentro=mix(dentro,vec3(1.),.05);
 vec2 L=normalize(vec2(-.55,.84));float aro=pow(curva,2.4);
 dentro+=.75*pow(max(dot(n,L),0.),1.6)*aro;dentro*=1.-.28*pow(max(dot(n,-L),0.),1.6)*aro;
 float fio=1.-smoothstep(0.,.006,abs(d+.003));dentro+=fio*.28;
 float a=1.-smoothstep(-fwidth(d),fwidth(d),d);
 return mix(fora,dentro,a);}
