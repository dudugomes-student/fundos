// {"nome":"Nebulosa","familia":"Luz e vidro","descricao":"Nuvens de gás coloridas no espaço, com estrelas piscando devagar.","ordem":25,"params":{"cores":["#04050a","#2b4a9a","#d9733a","#ffffff"],"velocidade":1,"grao":0.012,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.02;float f=fbm(p*1.6+vec2(t,0.)+fbm(p*2.-t));float g=fbm(p*3.+5.+t);
 vec3 c=u_c0+u_c1*pow(f,3.)*1.9+u_c2*pow(g*f,2.)*1.6;
 vec2 cel=floor(gl_FragCoord.xy/(2.*u_dpr));float s=h21(cel);
 c+=u_c3*step(.9965,s)*(.55+.45*sin(T*1.5+s*80.));return c;}
