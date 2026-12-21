// {"nome":"Grão","familia":"Gradientes vivos","descricao":"Uma esfera de luz em grão grosso, como impressão em papel áspero.","ordem":8,"params":{"cores":["#0d0f14","#5b2a12","#ff7a1a","#ffe0c2"],"velocidade":1,"grao":0.0,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.1;vec2 o=vec2(.34+.12*sin(t),-.12+.1*cos(t*.8));
 float v=1.-smoothstep(0.,1.05,length((p-o)*vec2(1.,1.15)));
 v+=.14*sin(p.x*2.2+p.y*1.4+t*1.3);v=clamp(v,0.,1.);
 float n=h21(floor(gl_FragCoord.xy/max(u_dpr,1.))+floor(T*6.)*17.)-.5;
 return paleta(clamp(v+n*.42,0.,1.));}
