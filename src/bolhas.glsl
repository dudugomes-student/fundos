// {"nome":"Bolhas","familia":"Tecidos e líquidos","descricao":"Gotas brilhantes que se aproximam, se fundem e se separam de novo, como lâmpada de lava.","ordem":56,"params":{"grao":0.01,"cores":["#0e0b1f","#3b2a7a","#ff6fb5","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.2;float f=0.;vec2 g=vec2(0.);
 for(int i=0;i<7;i++){float fi=float(i);vec2 o=vec2(sin(t*(.5+.13*fi)+fi*2.1)*.55,cos(t*(.4+.11*fi)+fi*1.3)*.32);
  float r=.09+.04*h21(vec2(fi,1.));vec2 d=p-o;float dd=max(dot(d,d),1e-5);float k=r*r/dd;f+=k;g+=-2.*k*d/dd;}
 float w=fwidth(f);float m=smoothstep(1.-w,1.+w,f);
 vec2 gg=-g*.03;gg/=max(1.,length(gg));gg*=1.-smoothstep(1.6,4.,f);vec3 n=normalize(vec3(gg*1.2,sqrt(max(1.-dot(gg,gg),0.))+.08));
 vec3 bg=mix(u_c0,u_c1,uv.y*.6+.2);
 vec3 bol=mix(u_c2,u_c1,.3+.3*n.y)+u_c3*pow(max(dot(n,normalize(vec3(-.5,.6,.6))),0.),20.)*.8+u_c3*.2*(1.-n.z);
 return mix(bg,bol,m)+u_c2*smoothstep(.4,1.,f)*(1.-m)*.25;}
