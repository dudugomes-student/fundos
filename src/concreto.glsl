// {"nome":"Concreto","familia":"Tecidos e líquidos","descricao":"Parede de concreto aparente com poros e manchas, iluminada de lado por uma luz suave.","ordem":93,"params":{"grao":0.012,"cores":["#6f6c68","#a9a6a1","#c9c6c0","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.02;float n=fbm(p*3.)*.6+fbm(p*12.)*.3+fbm(p*40.)*.1;
 vec3 c=mix(u_c1,u_c2,n);float poro=step(.985,h21(floor(p*220.)))*.6+step(.993,h21(floor(p*120.)+3.))*.8;
 c=mix(c,u_c0,poro*.5);vec2 l=p-vec2(-.3+.1*sin(t),.4);
 return c*(.82+.3*exp(-dot(l,l)*1.5))+u_c3*.04*exp(-dot(l,l)*3.);}
