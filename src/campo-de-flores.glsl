// {"nome":"Campo de flores","familia":"Gradientes vivos","descricao":"Colinas cobertas de florzinhas rosadas em pontilhado, sob um céu rosa claro com brilhos flutuando.","ordem":131,"params":{"grao":0.008,"cores":["#6e1f4a","#b8457a","#f3c6d9","#fdf1f5"],"escala":1,"velocidade":1}}
vec3 cf_flor(vec2 q,float s,vec3 base,float som){vec2 id=floor(q),f=fract(q)-.5;float h=h21(id+s);
 vec2 j=(vec2(h21(id+1.+s),h21(id+2.+s))-.5)*.4;float r=.26+.2*h;float fw=fwidth(q.x)*1.2;
 float pt=smoothstep(r,r-fw,length(f-j));float luz=smoothstep(r,-r,dot(f-j,vec2(.6,-.8)))*.35;
 vec3 cor=h<.3?u_c3:(h<.62?u_c2:(h<.85?mix(u_c1,u_c2,.5):u_c1));cor=mix(cor*som,vec3(1.),luz*step(.3,h));
 return mix(base,cor,pt*step(.12,h));}
vec3 fundo(vec2 uv,vec2 p){float t=T*.1;vec3 c=mix(u_c2,u_c3,smoothstep(-.35,.45,p.y));
 for(int i=0;i<14;i++){float fi=float(i);vec2 o=vec2(h21(vec2(fi,1.))*1.8-.9,h21(vec2(fi,2.))*.7-.1+.03*sin(t*2.+fi));
  float d=length(p-o);c+=u_c3*(exp(-d*d*30000.)*.9+exp(-d*d*1500.)*.15)*(.5+.5*sin(T*1.7+fi*3.));}
 for(int k=0;k<4;k++){float fk=float(k);
  float y0=-.04-fk*.11+.07*sin(p.x*(1.6+fk*.8)+fk*2.1+t*.3)+.06*(fbm(vec2(p.x*(1.2+fk),fk*3.))-.5);
  if(p.y<y0){float e=26.+fk*12.;float fundoh=smoothstep(0.,.3,y0-p.y);
   vec3 base=mix(u_c1,u_c0,.4+fk*.15+fundoh*.4);float som=1.-.45*fundoh;
   vec3 cc=cf_flor(p*e+fk*17.,fk*5.,base,som);cc=cf_flor(p*e+fk*17.+.5,fk*5.+9.,cc,som);
   c=cc;}
  else c*=1.-.14*exp(-(p.y-y0)*35.);}
 return c;}
