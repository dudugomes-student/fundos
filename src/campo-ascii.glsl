// {"nome":"Campo ASCII","familia":"Geométricos e técnicos","descricao":"Grade de caracteres que acendem conforme um campo de ruído, e se agitam em volta do cursor.","ordem":48,"params":{"grao":0,"cores":["#08090c","#2a3140","#8fa3c7","#ffffff"],"escala":1,"velocidade":1}}
float as_g(vec2 f,float L){f-=.5;vec2 a=abs(f);
 float ponto=step(length(f),.09),traco=step(a.y,.06)*step(a.x,.28),vert=step(a.x,.06)*step(a.y,.3);
 float xis=step(abs(a.x-a.y),.08)*step(max(a.x,a.y),.3);
 float cerq=max(step(abs(a.x-.13),.05)*step(a.y,.32),step(abs(a.y-.13),.05)*step(a.x,.32));
 return L<1.?0.:L<2.?ponto:L<3.?traco:L<4.?max(traco,vert):L<5.?xis:cerq;}
vec3 fundo(vec2 uv,vec2 p){float t=T*.12;vec2 tam=vec2(9.,13.)*max(u_dpr,1.);
 vec2 q=gl_FragCoord.xy/tam;vec2 cc=(floor(q)+.5)*tam;
 vec2 pc=(cc-.5*u_res)/min(u_res.x,u_res.y);
 float v=fbm(pc*2.2+vec2(t,-t*.5));
 v+=u_ativo*exp(-length(pc-u_mouse)*7.)*.55*(.6+.4*sin(T*6.-length(pc-u_mouse)*40.));
 v=clamp((v-.22)*2.,0.,.999);
 float g=as_g(fract(q),floor(v*6.));
 return mix(u_c0,mix(u_c1,u_c3,v),g)+u_c2*v*.04;}
