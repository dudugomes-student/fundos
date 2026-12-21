// {"nome":"Vitral","familia":"Luz e vidro","descricao":"Vitral de igreja em cores de joia, com o chumbo escuro entre as peças e a luz passando por trás.","ordem":80,"params":{"grao":0.012,"cores":["#0b0a0c","#1f5fd1","#d1362a","#f0b429"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.08;vec2 q=p*3.5;vec2 i=floor(q),f=fract(q);float d1=9.,d2=9.;vec2 idm=vec2(0.);
 for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y);vec2 o=vec2(h21(i+g),h21(i+g+9.1))*.8+.1;float d=length(g+o-f);if(d<d1){d2=d1;d1=d;idm=i+g;}else if(d<d2)d2=d;}
 float h=h21(idm+2.);vec3 cor=h<.33?u_c1:(h<.66?u_c2:u_c3);cor*=.55+.5*h21(idm+7.);
 vec2 L=vec2(.3*sin(t),.35);cor*=(.45+.9*exp(-dot(p-L,p-L)*1.8))*(.85+.3*fbm(q*3.));
 float e=d2-d1;float chumbo=1.-smoothstep(.05,.05+fwidth(e)*1.5,e);
 return mix(cor,u_c0,chumbo);}
