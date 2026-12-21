// {"nome":"Mar","familia":"Gradientes vivos","descricao":"Mar aberto no pôr do sol, com ondas em perspectiva e o reflexo do sol tremendo na água.","ordem":70,"params":{"grao":0.01,"cores":["#0a1a2e","#4b4f7a","#f39a6b","#fff1d6"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.2;float hz=.08;vec3 c;
 if(p.y>hz){float y=p.y-hz;c=mix(u_c2,u_c1,smoothstep(0.,.5,y));vec2 s=p-vec2(.15,hz+.06);float sr=length(s);
  c=mix(c,u_c3,smoothstep(.065,.065-fwidth(sr)*1.5,sr));c+=u_c3*exp(-sr*7.)*.35;}
 else{float y=hz-p.y;float z=.1/(y+.02);vec2 w=vec2(p.x*z,z);
  float on=fbm(w*vec2(1.5,3.)+vec2(0.,t))*.6+fbm(w*vec2(4.,8.)-vec2(t*.5,t))*.4;
  float ref=exp(-pow((p.x-.15)*(2.+y*14.),2.))*smoothstep(.4,.75,on+.2)*exp(-y*3.);
  c=mix(mix(u_c1,u_c2,.35),u_c0,smoothstep(0.,.35,y))*(.75+.5*on);
  c+=u_c3*ref*1.2+u_c2*ref*.3;}
 return c;}
