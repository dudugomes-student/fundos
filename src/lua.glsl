// {"nome":"Lua","familia":"Luz e vidro","descricao":"Lua cheia com mares e crateras, um halo frio em volta e nuvens finas passando na frente.","ordem":90,"params":{"grao":0.01,"cores":["#05070f","#18213a","#c9cfdc","#fbfaf2"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.02;vec2 q=p-vec2(.18,.12);float R=.17,d=length(q);float fw=fwidth(d);
 vec3 c=mix(u_c0,u_c1,uv.y*.7)+u_c2*exp(-max(d-R,0.)*6.)*.35*smoothstep(R*.9,R,d);
 vec2 s=q/R;float z=sqrt(max(1.-dot(s,s),0.));vec3 n=vec3(s,z);float luz=max(dot(n,normalize(vec3(-.5,.3,.8))),0.);
 float mar=fbm(s*2.5+3.)*.7+fbm(s*9.)*.3;
 vec3 sup=mix(u_c2,u_c3,smoothstep(.35,.7,mar))*(.25+.85*luz);
 c=mix(c,sup,smoothstep(R,R-fw*1.5,d));
 float nv=fbm(vec2(p.x*1.5+t*2.,p.y*3.))*smoothstep(.35,-.2,p.y+.05);
 return mix(c,u_c1*1.3+u_c2*.1,smoothstep(.5,.8,nv)*.6);}
