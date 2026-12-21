// {"nome":"Tinta na água","familia":"Tecidos e líquidos","descricao":"Tintas que se espalham na água e se dobram como mármore, com veios claros entre elas.","ordem":3,"params":{"cores":["#eef0f4","#1f3a5f","#ff7a1a","#8fb3d9"],"velocidade":1,"grao":0.01,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.045;vec2 w=p*1.15;
 w+=.85*vec2(fbm(w*.9+t),fbm(w*.9-t+3.1));
 w+=.45*vec2(fbm(w*1.8-t*.6+7.),fbm(w*1.8+t*.4+1.3));
 float v=fbm(w*1.05)*5.5;
 float s=sin(v*3.14159);float aa=fwidth(s)*1.5+.02;
 float veio=smoothstep(.04,.04+aa+.18,abs(s));
 float k=fract(v*.5)*3.;
 vec3 tinta=mix(u_c1,u_c2,smoothstep(.85,1.15,k));tinta=mix(tinta,u_c3,smoothstep(1.85,2.15,k));tinta=mix(tinta,u_c1,smoothstep(2.85,3.,k));
 tinta=mix(tinta,u_c0,.18*(1.-smoothstep(.3,1.,abs(s))));
 return mix(u_c0,tinta,veio);}
