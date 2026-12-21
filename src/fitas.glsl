// {"nome":"Fitas","familia":"Tecidos e líquidos","descricao":"Fitas de seda coloridas que ondulam e giram no ar, brilhando quando ficam de lado.","ordem":72,"params":{"grao":0.01,"cores":["#0c0a14","#7c5cff","#ff7eb6","#46d6ff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.12;vec3 c=mix(u_c0,u_c0*1.8+.01,uv.y);
 for(int i=0;i<4;i++){float fi=float(i);
  float y=.22*sin(p.x*1.6+t+fi*1.3)+.07*sin(p.x*4.+t*1.7+fi)+(fi-1.5)*.11;
  float larg=.05+.045*sin(p.x*2.3-t+fi*2.);float al=max(abs(larg),.004);
  float d=(p.y-y)/al;float fw=fwidth(p.y)/al;
  float m=smoothstep(1.,1.-fw*1.5,abs(d));
  float sh=.5+.5*d*sign(larg);float br=pow(clamp(1.-abs(larg)/.095,0.,1.),3.);
  vec3 cor=i==0?u_c1:(i==1?u_c2:(i==2?u_c3:mix(u_c1,u_c2,.5)));
  cor=mix(cor*(.5+.65*sh),vec3(1.),br*.55);
  c=mix(c,cor,m*.94);}
 return c;}
