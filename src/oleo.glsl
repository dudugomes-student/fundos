// {"nome":"Óleo","familia":"Tecidos e líquidos","descricao":"Mancha de óleo sobre água escura, com o reflexo de arco-íris se mexendo devagar.","ordem":115,"params":{"grao":0.01,"cores":["#0b0b0f","#2a1f4a","#1f4a4a","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.05;vec2 q=p*1.6;vec2 w=vec2(fbm(q+t),fbm(q-t+4.));float h=fbm(q*1.3+w*1.8);
 vec3 iri=.5+.5*cos(6.2832*(h*3.+t+vec3(0.,.33,.67)));
 vec3 c=mix(u_c0,iri*.8,.38*smoothstep(.3,.75,h));c=mix(c,mix(u_c1,u_c2,iri.r),.25);
 return c+u_c3*pow(smoothstep(.55,.8,h),3.)*.15;}
