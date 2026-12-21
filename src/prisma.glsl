// {"nome":"Prisma","familia":"Luz e vidro","descricao":"Um feixe de luz branca entra num prisma de vidro e sai aberto em arco-íris.","ordem":62,"params":{"grao":0.01,"cores":["#05050a","#9aa6c8","#c8b6ff","#ffffff"],"escala":1,"velocidade":1}}
vec3 pr_esp(float x){return clamp(vec3(1.5-abs(x*4.-1.),1.5-abs(x*4.-2.),1.5-abs(x*4.-3.)),0.,1.);}
float pr_tri(vec2 p,float r){const float k=1.7320508;p.x=abs(p.x)-r;p.y=p.y+r/k;if(p.x+k*p.y>0.)p=vec2(p.x-k*p.y,-k*p.x-p.y)/2.;p.x-=clamp(p.x,-2.*r,0.);return -length(p)*sign(p.y);}
vec3 fundo(vec2 uv,vec2 p){float t=T*.1;vec3 c=u_c0+u_c2*.05*(1.-uv.y);vec2 o=vec2(-.05,-.01);
 if(p.x<o.x){float d=abs(p.y-o.y-(p.x-o.x)*.28);c+=u_c3*(exp(-d*d*6000.)*.9+exp(-d*d*250.)*.12);}
 else{vec2 q=p-o;float a=atan(q.y,q.x);float a0=-.04+.02*sin(t),a1=-.42+.03*sin(t*.7);
  float x=(a-a0)/(a1-a0);float m=smoothstep(-.04,.04,x)*smoothstep(1.04,.96,x);
  c+=pr_esp(1.-clamp(x,0.,1.))*m*(.75+.25*fbm(vec2(length(q)*6.-t,x*4.)))*exp(-length(q)*.6);}
 float d=pr_tri(p-o-vec2(0.,.0),.13);float fw=fwidth(d);
 c=mix(c,c*.6+u_c1*.18,smoothstep(fw,-fw,d));
 c+=u_c1*smoothstep(fw*1.5,0.,abs(d))*.7+u_c2*exp(-abs(d)*60.)*.15;
 return c;}
