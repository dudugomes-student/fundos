// {"nome":"Sombra de folhas","familia":"Gradientes vivos","descricao":"Parede quente de fim de tarde com a sombra de folhas e galhos balançando ao vento.","ordem":82,"params":{"grao":0.014,"cores":["#6b5a54","#e8c9a8","#f4d9b9","#fff1dc"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.25;vec2 q=p*2.2+vec2(.04*sin(t),.03*cos(t*.8));float sb=0.;
 for(int i=0;i<22;i++){float fi=float(i);vec2 o=vec2(h21(vec2(fi,1.))*3.4-1.7,h21(vec2(fi,2.))*1.9-.6)+.05*vec2(sin(t+fi),cos(t*1.3+fi));
  float an=h21(vec2(fi,3.))*6.28+.2*sin(t*.7+fi);vec2 d=q-o;d=vec2(d.x*cos(an)-d.y*sin(an),d.x*sin(an)+d.y*cos(an));
  float fo=length(d*vec2(1.,2.6))-.22-.04*sin(d.x*12.);sb=max(sb,smoothstep(.07,-.07,fo));}
 sb=max(sb,smoothstep(.07,0.,abs(q.y-.55-.15*sin(q.x*1.3+.3*sin(t))))*.8);
 vec2 l=p-vec2(.3,.2);vec3 parede=mix(u_c1,u_c2,uv.x*.6+uv.y*.4)+u_c3*.15*exp(-dot(l,l)*3.);
 return mix(parede,u_c0,sb*.55);}
