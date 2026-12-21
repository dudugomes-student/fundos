// {"nome":"Vazamento de luz","familia":"Gradientes vivos","descricao":"Luz difusa entrando por cima, com um morro escuro e granulado embaixo, como foto de filme.","ordem":38,"params":{"grao":0.03,"cores":["#0b0b0e","#9b6be0","#8c8a90","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.05;vec3 c=u_c0;
 vec2 l1=vec2(-.1+.15*sin(t),.35);c+=u_c2*exp(-dot(p-l1,p-l1)*2.2)*.75;
 vec2 l2=vec2(.25+.1*cos(t*.8),.55);c+=u_c1*exp(-dot(p-l2,p-l2)*4.)*.6;
 float morro=-.08+.12*sin(p.x*1.6+.6+t*.5)+.05*sin(p.x*3.7-t*.4);
 float s=smoothstep(morro-.12,morro+.06,p.y);
 c*=mix(.08,1.,s);c+=u_c3*exp(-pow((p.y-morro-.04)*7.,2.))*.12*s;
 c+=(h21(floor(gl_FragCoord.xy/max(u_dpr,1.))+floor(T*12.)*7.)-.5)*.06;
 return c;}
