// {"nome":"Chuva de dados","familia":"Geométricos e técnicos","descricao":"Colunas de caracteres caindo com a ponta acesa e um rastro que vai apagando.","ordem":68,"params":{"grao":0,"cores":["#020604","#0b3d1f","#26ff7a","#d8ffe6"],"escala":1,"velocidade":1}}
float cd_glifo(vec2 f,float s){vec2 g=floor(f*vec2(4.,6.));if(g.x<0.||g.y<0.||g.x>3.||g.y>5.)return 0.;return step(.5,h21(g+s*13.));}
vec3 fundo(vec2 uv,vec2 p){float t=T*.6;vec2 tam=vec2(11.,16.)*max(u_dpr,1.);vec2 q=gl_FragCoord.xy/tam;vec2 id=floor(q),f=fract(q);
 float h=h21(vec2(id.x,1.));float filas=u_res.y/tam.y;
 float cab=fract(-t*(.5+h)*.12+h*7.)*filas*1.4;float dist=cab-(filas-id.y);
 float rastro=dist>0.?exp(-dist*.14):0.;
 float s=floor(T*(2.+h*4.)+h21(id)*10.);float gl=cd_glifo(f*vec2(1.25,1.15)-vec2(.12,.08),h21(id)+s);
 return u_c0+mix(u_c1,u_c2,rastro)*gl*rastro+u_c3*gl*step(0.,dist)*step(dist,1.);}
