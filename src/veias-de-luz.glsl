// {"nome":"Veias de luz","familia":"Tecidos e líquidos","descricao":"Rede de veios luminosos que se ramificam sobre um fundo de cor viva.","ordem":32,"params":{"grao":0.01,"cores":["#b8285a","#e0558a","#ffb347","#fff3a8"],"escala":1,"velocidade":1}}
float vl_r(vec2 x){return 1.-abs(2.*fbm(x)-1.);}
vec3 fundo(vec2 uv,vec2 p){float t=T*.04;vec2 q=p*2.4;
 q+=.35*vec2(fbm(q*.8+t),fbm(q*.8-t+4.));
 float v=pow(vl_r(q+t*.5),10.)+pow(vl_r(q*1.9-t*.3+7.),12.)*.6;
 vec3 c=mix(u_c0,u_c1,.4+.3*fbm(q*.5));
 return c+u_c2*v*1.3+u_c3*pow(v,3.)*.8;}
