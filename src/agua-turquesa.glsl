// {"nome":"Água turquesa","familia":"Tecidos e líquidos","descricao":"Água clara em redemoinhos, com veios de luz mudando de forma sem parar.","ordem":21,"params":{"cores":["#086aa8","#27b3e6","#8fe3ff","#ffffff"],"velocidade":1,"grao":0.01,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.05;p*=1.6;
 vec2 q=p+vec2(fbm(p+t),fbm(p-t+5.2));
 vec2 r=p+1.9*vec2(fbm(q*1.5+t*.7+1.7),fbm(q*1.5-t*.5+7.1));
 float f=fbm(r*1.3);
 float veio=pow(1.-abs(fract(f*5.)-.5)*2.,10.);
 vec3 c=mix(u_c0,u_c1,smoothstep(.25,.7,f));
 c=mix(c,u_c2,smoothstep(.58,.9,f)*.85);
 c+=u_c3*veio*.22*smoothstep(.35,.7,f);return c;}
