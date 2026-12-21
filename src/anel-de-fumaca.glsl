// {"nome":"Anel de fumaça","familia":"Luz e vidro","descricao":"Um anel de fumaça luminosa que respira e se desfaz nas bordas.","ordem":57,"params":{"grao":0.012,"cores":["#060509","#2c1d4a","#a06bff","#f1e8ff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.12;float r=length(p),a=atan(p.y,p.x);vec2 s=vec2(cos(a),sin(a));
 float n=fbm(s*1.5+vec2(r*3.-t,t*.5))+.5*fbm(s*4.+vec2(t,-r*6.));
 float R=.28+.06*(n-.6);
 float anel=exp(-pow((r-R)/(.05+.06*n),2.));
 float fumo=exp(-max(r-R,0.)*4.)*n*.5*smoothstep(R*.6,R,r);
 return u_c0+u_c1*fumo+u_c2*anel*n*1.2+u_c3*pow(anel*n,3.)*.8;}
