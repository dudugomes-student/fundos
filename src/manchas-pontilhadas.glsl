// {"nome":"Manchas pontilhadas","familia":"Gradientes vivos","interativo":true,"descricao":"Manchas feitas de pontinhos sobre o preto, com borda em cor. Uma das manchas segue o cursor.","ordem":16,"params":{"cores":["#020308","#2f5dff","#9aa3b5","#ffffff"],"velocidade":1,"grao":0,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.12;float s=0.;
 for(int i=0;i<5;i++){float fi=float(i);
  vec2 o=vec2(sin(t*(.6+fi*.17)+fi*2.1)*.65,cos(t*(.5+fi*.13)+fi*1.3)*.38);
  float r=.17+.05*sin(fi*2.7);s+=r*r/max(dot(p-o,p-o),1e-4);}
 vec2 dm=p-u_mouse;s+=u_ativo*.035/max(dot(dm,dm),1e-4);
 float n=h21(floor(gl_FragCoord.xy/max(u_dpr,1.))+floor(T*10.)*7.);
 float v=smoothstep(.45,2.4,s)*.82;float on=step(n,v);
 float aro=exp(-pow((s-1.)*1.4,2.));
 vec3 c=u_c0;
 c=mix(c,u_c1,on*(.3+.7*aro));
 c=mix(c,u_c2,on*smoothstep(1.4,3.5,s)*.6);
 return c;}
