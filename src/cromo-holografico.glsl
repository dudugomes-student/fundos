// {"nome":"Cromo holográfico","familia":"Tecidos e líquidos","descricao":"Metal líquido amassado com reflexo de arco-íris pastel, como papel holográfico.","ordem":45,"params":{"grao":0.008,"cores":["#1d1b2a","#c9a3e6","#9fd8e0","#efe0c8"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.06;vec2 q=p*1.6;
 vec2 w=vec2(fbm(q+t),fbm(q-t+3.));float h=fbm(q*1.2+w*2.2+vec2(t*.5,0.));
 vec2 gr=vec2(dFdx(h),dFdy(h))/max(abs(dFdx(p.x)),1e-6);
 vec3 n=normalize(vec3(-gr*.18,1.));
 vec3 c=mix(mix(u_c1,u_c2,.5+.5*sin(h*12.+n.x*3.)),u_c3,.5+.5*sin(h*7.-n.y*3.+1.));
 c=mix(c,u_c0,smoothstep(.25,.95,length(gr)*.16)*.85);
 c*=.8+.25*n.z;
 c+=pow(max(dot(n,normalize(vec3(-.4,.5,.8))),0.),28.)*.7;
 return c;}
