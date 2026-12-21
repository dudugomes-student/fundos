// {"nome":"Manchas","familia":"Gradientes vivos","descricao":"Manchas macias que se juntam e se separam como lâmpada de lava.","ordem":9,"params":{"cores":["#eceef3","#c8d0e0","#ff7a1a","#ffc08a"],"velocidade":1,"grao":0.012,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.15;float s=0.;
 for(int i=0;i<6;i++){float fi=float(i);
  vec2 o=vec2(sin(t*(.5+fi*.13)+fi*1.7)*.72,cos(t*(.4+fi*.11)+fi*2.3)*.4);
  float r=.17+.06*sin(fi*3.1);s+=r*r/max(dot(p-o,p-o),1e-4);}
 float w=fwidth(s)+.04;
 vec3 c=mix(u_c0,u_c1,smoothstep(.15,.9,s)*.45);
 c=mix(c,u_c2,smoothstep(1.-w,1.+w,s));
 c=mix(c,u_c3,smoothstep(1.3,4.,s)*.7);
 return c;}
