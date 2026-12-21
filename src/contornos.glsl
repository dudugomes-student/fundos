// {"nome":"Curvas de nível","familia":"Geométricos e técnicos","descricao":"Mapa de relevo em linhas finas que se deslocam, com as linhas do topo em destaque.","ordem":12,"params":{"cores":["#f4f5f8","#59607a","#ff7a1a","#dfe4ee"],"velocidade":1,"grao":0.0,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.03;float f=fbm(p*1.05+vec2(t,-t*.6))*1.3+.12*sin(p.x*1.2+t*2.);
 float v=f*13.;float w=fwidth(v);
 float dl=min(fract(v),1.-fract(v));float linha=1.-smoothstep(w*.4,w*1.3,dl);
 float vm=v/5.;float dm=min(fract(vm),1.-fract(vm))*5.;float maior=1.-smoothstep(w*.9,w*2.,dm);
 vec3 c=mix(u_c0,u_c3,smoothstep(.5,.25,f)*.5);
 vec3 lc=mix(u_c1,u_c2,smoothstep(.66,.78,f));
 c=mix(c,lc,linha*.55);c=mix(c,lc,maior);
 return c;}
