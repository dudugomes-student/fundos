// {"nome":"Falha digital","familia":"Gradientes vivos","descricao":"Degradê vivo que de vez em quando dá um tranco: faixas deslocadas, cores separadas e linhas de tela.","ordem":86,"params":{"grao":0.012,"cores":["#0c0a1e","#3d2bff","#ff3d7f","#ffe066"],"escala":1,"velocidade":1}}
vec3 fl_base(vec2 p){float t=T*.05;float n=fbm(p*1.5+vec2(t,-t));return paleta(smoothstep(.2,.8,n+.25*p.y));}
vec3 fundo(vec2 uv,vec2 p){float t=T;float fx=floor(uv.y*28.);float rj=step(.82,h21(vec2(floor(t*3.),7.)));
 float sh=(h21(vec2(fx,floor(t*12.)))-.5)*.18*step(.6,h21(vec2(fx*.3,floor(t*6.))))*rj;
 vec2 q=p+vec2(sh,0.);float sp=.006+.02*rj;
 vec3 c=vec3(fl_base(q+vec2(sp,0.)).r,fl_base(q).g,fl_base(q-vec2(sp,0.)).b);
 return c*(.92+.08*sin(gl_FragCoord.y/max(u_dpr,1.)*3.1416));}
