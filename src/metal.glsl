// {"nome":"Metal líquido","familia":"Luz e vidro","descricao":"Uma superfície de cromo derretido refletindo um céu de estúdio.","ordem":24,"params":{"cores":["#0b0c10","#535868","#e9ecf3","#ffffff"],"velocidade":1,"grao":0.01,"escala":1}}
float alt(vec2 p){float t=T*.07;return fbm(p*.75+vec2(t,-t*.7)+.5*vec2(fbm(p*.6-t),fbm(p*.6+t+3.)));}
vec3 estudio(vec3 r){float y=r.y;
 vec3 c=mix(u_c0,u_c1,smoothstep(-.4,.2,y));c=mix(c,u_c2,smoothstep(.1,.55,y));
 c*=.86+.14*smoothstep(-.3,.3,sin(y*7.+r.x*1.5));
 c+=u_c3*pow(max(0.,dot(r,normalize(vec3(-.35,.55,.75)))),40.)*.9;return c;}
vec3 fundo(vec2 uv,vec2 p){
 float e=.004;float h=alt(p);vec2 g=vec2(alt(p+vec2(e,0.))-h,alt(p+vec2(0.,e))-h)/e;
 vec3 n=normalize(vec3(-g*.22,1.));vec3 r=reflect(vec3(0.,0.,-1.),n);
 return estudio(vec3(r.x,r.y,-r.z));}
