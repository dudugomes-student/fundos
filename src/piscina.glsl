// {"nome":"Piscina","familia":"Tecidos e líquidos","descricao":"Fundo de piscina de azulejos vistos através da água, com a rede de luz e as linhas tremendo.","ordem":84,"params":{"grao":0.008,"cores":["#2a7fa6","#57c3e6","#1e8fc4","#f2fdff"],"escala":1,"velocidade":1}}
vec2 pc_h(vec2 p){return vec2(h21(p),h21(p+19.7));}
float pc_b(vec2 q,float t){vec2 i=floor(q),f=fract(q);float d1=9.,d2=9.;
 for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y);vec2 o=.5+.4*sin(t+6.2832*pc_h(i+g));float d=length(g+o-f);if(d<d1){d2=d1;d1=d;}else if(d<d2)d2=d;}return d2-d1;}
vec3 fundo(vec2 uv,vec2 p){float t=T*.3;vec2 w=.015*vec2(sin(p.y*9.+t*2.),cos(p.x*8.-t*1.7));
 vec2 q=(p+w)*9.;vec2 f=abs(fract(q)-.5);float ld=.5-max(f.x,f.y);float rej=1.-smoothstep(0.,fwidth(q.x)*1.5+.012,ld);
 vec3 c=mix(u_c1,u_c0,rej*.6);c=mix(c,u_c2,.2+.15*fbm(p*2.+t*.1));
 float l=exp(-pc_b(p*3.5+w*5.,t)*10.);
 return c+u_c3*l*.55;}
