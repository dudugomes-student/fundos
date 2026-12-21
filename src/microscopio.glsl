// {"nome":"Microscópio","familia":"Tecidos e líquidos","descricao":"Células claras flutuando devagar como vistas num microscópio, com membrana e núcleo aparentes.","ordem":102,"params":{"grao":0.01,"cores":["#eaf3f1","#d4e8e4","#6fb7b0","#3a6f8f"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.04;vec3 c=mix(u_c0,u_c1,.5+.5*fbm(p*2.));
 for(int i=0;i<16;i++){float fi=float(i);vec2 o=vec2(fract(.5+fi*.7548777)*1.9-.95,fract(.5+fi*.5698403)*1.05-.52)+.06*vec2(sin(t*(1.+fi*.1)+fi),cos(t+fi*2.));
  float r=.06+.06*h21(vec2(fi,3.));vec2 d=p-o;float dl=length(d)+.005*sin(atan(d.y,d.x)*5.+t*3.+fi);
  float m=smoothstep(r,r-.01,dl),mem=exp(-pow((dl-r)/.006,2.));
  float nuc=smoothstep(r*.35,r*.3,length(d-vec2(.2*r*sin(fi),.15*r*cos(fi))));
  c=mix(c,mix(c,u_c2,.35),m);c+=u_c2*mem*.5;c=mix(c,u_c3,nuc*.6);}
 return c;}
