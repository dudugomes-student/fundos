// {"nome":"Aquarela","familia":"Gradientes vivos","descricao":"Manchas de aquarela em papel, com a tinta mais escura nas bordas e a textura do papel aparecendo.","ordem":88,"params":{"grao":0.006,"cores":["#f7f3ea","#3b8fd9","#e8608a","#f2b33d"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.02;vec3 c=u_c0*(.96+.06*fbm(p*40.));
 for(int i=0;i<3;i++){float fi=float(i);vec2 o=vec2(sin(fi*2.1+t)*.35,cos(fi*1.7+t*.8)*.18);
  float n=fbm((p-o)*2.2+fi*5.+t);float d=length((p-o)*vec2(.9,1.2))-.32+(n-.5)*.35;
  float m=smoothstep(.02,-.02,d);float borda=exp(-abs(d)*40.)*m;
  vec3 cor=i==0?u_c1:(i==1?u_c2:u_c3);
  c*=mix(vec3(1.),mix(vec3(1.),cor,.55+.25*fbm(p*6.+fi)+.35*borda),m);}
 return c;}
