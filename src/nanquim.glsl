// {"nome":"Nanquim","familia":"Tecidos e líquidos","descricao":"Mancha de tinta nanquim se espalhando em papel claro, com bordas lavadas e miolo escuro.","ordem":49,"params":{"grao":0.01,"cores":["#f7f6f3","#ecebe6","#6b6d73","#121317"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.04;vec2 q=p*1.8;
 vec2 w=vec2(fbm(q*1.4+t),fbm(q*1.4-t+5.));
 float n=fbm(q+w*1.6+vec2(0.,t));
 float foco=1.-smoothstep(.1,.6,length(p*vec2(.7,1.2)));
 float k=n*.7+foco*.35;
 vec3 c=mix(u_c0,u_c1,(1.-uv.y)*.3);
 c=mix(c,u_c2,smoothstep(.5,.62,k)*.7);
 c=mix(c,u_c3,smoothstep(.6,.74,k)*.9);
 return c;}
