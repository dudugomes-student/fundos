// {"nome":"Seda","familia":"Tecidos e líquidos","interativo":true,"descricao":"Uma dobra de seda que gira devagar no escuro. O cursor puxa o pano para perto.","ordem":14,"params":{"cores":["#06050d","#4b33b8","#9a7fe8","#ffffff"],"velocidade":1,"grao":0.022,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.06;vec2 dm=p-u_mouse;p-=dm*.42*u_ativo*exp(-dot(dm,dm)*3.5);
 vec2 q=p+vec2(.2,0.);
 q+=.45*vec2(sin(q.y*1.6+t),cos(q.x*1.25-t*1.2));
 q+=.22*vec2(sin(q.y*2.8-t*.8+1.),cos(q.x*2.2+t+2.));
 float v=sin(q.x*1.35+q.y*.85+t*.5);
 float s=smoothstep(-.85,.95,v);
 vec3 c=mix(u_c0,u_c1,s);
 c=mix(c,u_c2,smoothstep(.55,1.,v)*.7);
 c+=u_c3*pow(max(1.-abs(v-.35),0.),14.)*.22;
 c*=1.-.6*pow(max(-v,0.),1.5);
 return c;}
