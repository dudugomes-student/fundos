// {"nome":"Hiperespaço","familia":"Luz e vidro","descricao":"Riscos de luz saindo do centro em várias cores, como um salto para a velocidade da luz.","ordem":31,"params":{"grao":0.01,"cores":["#02030a","#3b6cff","#ff4fd8","#7dffd0"],"escala":1,"velocidade":1}}
vec3 hs_camada(vec2 p,float n,float sem,float t){float r=length(p),a=atan(p.y,p.x);
 float s=(a/6.2832+.5)*n;float id=floor(s),f=fract(s);
 float h=h21(vec2(id,sem)),h2=h21(vec2(id,sem+4.));
 float cab=fract(h*9.-t*(.15+.3*h2))*1.2;float len=.15+.4*h2;
 float v=smoothstep(cab-len,cab,r)*(1.-smoothstep(cab,cab+.01,r));
 float lin=exp(-pow((f-.5)*2.,2.)*5.)*step(.3,h);
 vec3 cor=h2<.33?u_c1:(h2<.66?u_c2:u_c3);
 return cor*v*lin*smoothstep(.02,.25,r);}
vec3 fundo(vec2 uv,vec2 p){float t=T*.6;
 vec3 c=u_c0+hs_camada(p,140.,3.,t)*1.2+hs_camada(p,260.,11.,t*1.3)*.8;
 c+=mix(u_c1,u_c3,.5)*exp(-dot(p,p)*30.)*.35;return c;}
