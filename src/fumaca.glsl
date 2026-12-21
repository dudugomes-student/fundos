// {"nome":"Fumaça","familia":"Tecidos e líquidos","descricao":"Fumaça escura que se enrola devagar, com um fio de cor quente.","ordem":2,"params":{"cores":["#0a0c11","#363b48","#8c93a5","#ff7a1a"],"velocidade":1,"grao":0.02,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 p*=1.35;float t=T*.06;
 vec2 q=vec2(fbm(p+vec2(0.,t)),fbm(p+vec2(5.2,1.3)-t*.7));
 vec2 r=vec2(fbm(p+3.5*q+vec2(1.7,9.2)+t*.5),fbm(p+3.5*q+vec2(8.3,2.8)-t*.4));
 float f=fbm(p+3.*r);
 float fio=smoothstep(.45,.85,f);
 vec3 c=mix(u_c0,u_c1,smoothstep(.15,.6,f));
 c=mix(c,u_c2,fio*fio*.85);
 c=mix(c,u_c3,smoothstep(.55,.85,r.y)*smoothstep(.4,.65,f)*.75);
 return c*(.75+.45*smoothstep(.3,.8,length(q)));}
