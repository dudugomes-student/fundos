// {"nome":"Raios de luz","familia":"Luz e vidro","descricao":"Feixes de luz entrando por cima no escuro, com poeira brilhando dentro deles.","ordem":22,"params":{"cores":["#090c13","#172033","#f3d9ad","#ffffff"],"velocidade":1,"grao":0.018,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 vec2 o=vec2(-.55,.8);vec2 d=p-o;float a=atan(d.y,d.x),r=length(d);
 float raio=fbm(vec2(a*7.,T*.06))*.85+.35*fbm(vec2(a*21.,T*.12));raio=pow(raio,2.4)*1.6;
 float at=exp(-r*1.1);
 vec3 c=mix(u_c0,u_c1,uv.y*.7);
 c+=u_c2*raio*at;c+=u_c3*exp(-r*r*7.)*.35;
 float po=step(.9975,h21(floor(gl_FragCoord.xy/(2.*u_dpr))+floor(T*1.5)*3.));c+=u_c3*po*raio*at*1.5;
 return c;}
