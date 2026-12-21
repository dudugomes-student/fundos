// {"nome":"Linho","familia":"Tecidos e líquidos","descricao":"Tecido de linho cru com a trama dos fios aparente e variações naturais de cor.","ordem":94,"params":{"grao":0.01,"cores":["#8c7f6c","#cfc3b0","#e6dccb","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){vec2 q=p*230.;float n=fbm(p*8.);float k=clamp(1./(fwidth(q.x)*1.5),0.,1.);
 float fx=.5+.5*sin(q.x+3.*ruido(vec2(p.y*12.,p.x*.5)));float fy=.5+.5*sin(q.y+3.*ruido(vec2(p.x*12.,p.y*.5+7.)));
 float irr=ruido(vec2(q.x*.08,p.y*4.))*.5+ruido(vec2(p.x*4.,q.y*.08))*.5;
 vec3 c=mix(u_c1,u_c2,.55+(n-.5)*.5+(irr-.5)*.25);
 c*=1.-.09*k*(fx+fy-1.);
 c=mix(c,u_c0,smoothstep(.75,1.,irr)*.18);
 vec2 l=p-vec2(.35,.3);return c*(.9+.15*exp(-dot(l,l)*2.));}
