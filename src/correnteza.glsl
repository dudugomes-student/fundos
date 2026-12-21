// {"nome":"Correnteza","familia":"Tecidos e líquidos","descricao":"Linhas finas coloridas seguindo uma correnteza que se dobra em redemoinhos.","ordem":63,"params":{"grao":0.008,"cores":["#070812","#2b6cff","#22e3c4","#ff7ad9"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.05;vec2 q=p*1.5;
 vec2 w=vec2(fbm(q+vec2(t,0.)),fbm(q+vec2(0.,-t)+5.));vec2 w2=vec2(fbm(q+w*1.8+1.7),fbm(q+w*1.8+9.2));
 float v=fbm(q+w2*2.);float s=v*15.;float fw=fwidth(s);
 float lin=1.-smoothstep(0.,max(fw*1.3,.02),.5-abs(fract(s)-.5));
 vec3 cor=mix(u_c1,mix(u_c2,u_c3,smoothstep(.5,.7,v)),smoothstep(.3,.55,v));
 return u_c0+cor*(lin*.85+.1*smoothstep(.3,.7,v));}
