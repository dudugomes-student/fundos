// {"nome":"Mármore clássico","familia":"Tecidos e líquidos","descricao":"Pedra de mármore branco com veios cinza e fios dourados, quase parada.","ordem":78,"params":{"grao":0.008,"cores":["#f4f2ee","#dcd8d1","#6d6a66","#c8a25a"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.01;vec2 q=p*1.4+t;
 vec2 w=vec2(fbm(q*1.2),fbm(q*1.2+4.3));float n=fbm(q*2.+w*2.5);
 float v1=pow(1.-abs(sin((q.x+q.y*.4+n*2.6)*4.)),18.);
 float v2=pow(1.-abs(sin((q.x*.6-q.y+n*3.4)*7.)),36.)*.6;
 vec3 c=mix(u_c0,u_c1,smoothstep(.3,.8,n)*.5);
 c=mix(c,u_c2,clamp(v1*.7+v2*.5,0.,1.));
 return mix(c,u_c3,pow(v1,3.)*.6);}
