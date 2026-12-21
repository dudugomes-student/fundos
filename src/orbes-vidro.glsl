// {"nome":"Orbes de vidro","familia":"Luz e vidro","descricao":"Grade de contas de vidro, cada uma uma lente que inverte a faixa de luz que passa atrás.","ordem":29,"params":{"grao":0.01,"cores":["#07050f","#3a1f7a","#a66bff","#ffffff"],"escala":1,"velocidade":1}}
vec3 ob_cena(vec2 x){float t=T*.15;float y=x.y-.25*sin(x.x*1.3+t)-.1*sin(x.x*3.1-t*1.4);
 float l=exp(-y*y*60.);return u_c0+u_c1*.25*(.5+.5*sin(x.x*.7+t))+u_c2*l*.9+u_c3*l*l*.4;}
vec3 fundo(vec2 uv,vec2 p){vec2 q=p*4.;float lin=floor(q.y);float desl=mod(lin,2.)*.5;q.x+=desl;
 vec2 cel=floor(q),l=fract(q)-.5;vec2 cen=(cel+.5-vec2(desl,0.))/4.;
 float R=.47,d=length(l)/R;vec3 fora=ob_cena(p)*.55;
 float z=sqrt(max(1.-d*d,0.));
 vec3 dentro=ob_cena(cen-(l/4.)*1.7)*(.75+.35*z);
 dentro+=u_c1*pow(clamp(d,0.,1.),5.)*.45;
 vec3 N=normalize(vec3(l/R,z+.001));
 dentro+=u_c3*pow(max(dot(N,normalize(vec3(-.45,.6,.65))),0.),36.)*.7;
 float a=1.-smoothstep(1.-fwidth(d)*1.5,1.,d);
 float som=exp(-max(d-1.,0.)*10.)*(1.-a);
 return mix(fora*(1.-.4*som),dentro,a);}
