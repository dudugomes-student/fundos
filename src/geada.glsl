// {"nome":"Geada","familia":"Luz e vidro","descricao":"Janela embaçada de inverno: cristais de gelo nas bordas e luzes desfocadas ao fundo.","ordem":46,"params":{"grao":0.012,"cores":["#0d1424","#2a3a5c","#f0a85a","#dce8f5"],"escala":1,"velocidade":1}}
float gd_r(vec2 x){return 1.-abs(2.*fbm(x)-1.);}
vec3 fundo(vec2 uv,vec2 p){float t=T*.05;
 vec3 c=mix(u_c1,u_c0,uv.y);
 for(int i=0;i<9;i++){float fi=float(i);vec2 o=vec2(h21(vec2(fi,1.))-.5,h21(vec2(fi,2.))*.5-.3)*vec2(1.4,1.);
  o.x+=.04*sin(t+fi);float r=.05+.07*h21(vec2(fi,3.));float d=length(p-o);
  float b=smoothstep(r,r*.6,d)*.6+exp(-pow((d-r*.92)*60.,2.))*.25;
  c+=mix(u_c2,u_c3,h21(vec2(fi,4.)))*b*.45;}
 float m=smoothstep(.3,.78,length(p*vec2(.75,1.1))+.22*(fbm(p*3.)-.5));
 float cr=pow(gd_r(p*6.+3.),9.)*.9+pow(gd_r(p*14.),12.)*.6+pow(gd_r(p*30.+7.),14.)*.4;
 vec3 gelo=mix(c*1.4+u_c3*.12,u_c3,clamp(cr,0.,1.));
 return mix(c,gelo,m*.9);}
