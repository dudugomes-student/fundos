// {"nome":"Céu granulado","familia":"Gradientes vivos","descricao":"Faixas de fim de tarde em grão grosso, mudando de lugar bem devagar.","ordem":26,"params":{"cores":["#1b2a4a","#6a5a8e","#f08a4b","#ffd6a6"],"velocidade":1,"grao":0,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.05;float y=uv.y+.05*sin(uv.x*3.+t)+.04*(fbm(vec2(uv.x*2.,t))-.5);
 float n=h21(floor(gl_FragCoord.xy/max(u_dpr,1.))+floor(T*6.)*11.)-.5;
 return paleta(clamp(1.-y+n*.16,0.,1.));}
