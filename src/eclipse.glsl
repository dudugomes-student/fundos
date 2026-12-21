// {"nome":"Eclipse","familia":"Luz e vidro","descricao":"Disco escuro na frente de uma luz forte, com a coroa acesa de um lado e a borda brilhando.","ordem":41,"params":{"grao":0.012,"cores":["#05060f","#a8401a","#ff9a4a","#fff2d6"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.2;vec2 q=p-vec2(0.,-.02);float R=.3,d=length(q),a=atan(q.y,q.x);
 vec2 L=normalize(vec2(-.35,1.));float lado=.5+.5*dot(q/max(d,1e-3),L);
 float n=fbm(vec2(a*2.,t)+d*3.);
 float co=exp(-max(d-R,0.)*(9.-3.*n))*lado;
 float aro=exp(-pow((d-R)*90.,2.))*(.35+.65*lado);
 vec3 c=u_c0+u_c1*co*.9+u_c2*co*co*.9+u_c3*aro*1.2;
 vec3 dentro=u_c0*1.4+u_c1*.04*(1.-d/R);
 return mix(dentro,c,smoothstep(R-.003,R+.002,d));}
