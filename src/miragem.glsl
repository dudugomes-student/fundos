// {"nome":"Miragem","familia":"Gradientes vivos","descricao":"Horizonte de deserto com o ar quente tremendo perto do chão e o sol alto no céu.","ordem":128,"params":{"grao":0.012,"cores":["#7fb2e5","#c98a4b","#f3d9b1","#fff6e0"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.6;float hz=-.05;float ds=.012*sin(p.y*90.+t*3.+sin(p.x*7.)*2.)*smoothstep(.15,-.1,p.y-hz);
 vec2 q=p+vec2(ds,0.);vec3 c;
 if(q.y>hz)c=mix(u_c2,u_c0,smoothstep(0.,.5,q.y-hz));
 else{float y=hz-q.y;c=mix(mix(u_c2,u_c3,.5),u_c1,smoothstep(0.,.3,y));
  c=mix(c,mix(u_c2,u_c0,.5),.35*smoothstep(.08,0.,y)*(.5+.5*sin(q.x*30.+t)));}
 vec2 s=q-vec2(.25,hz+.18);return c+u_c3*exp(-dot(s,s)*60.)*.6;}
