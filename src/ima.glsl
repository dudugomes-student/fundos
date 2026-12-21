// {"nome":"Ímã de pontos","familia":"Geométricos e técnicos","interativo":true,"descricao":"Grade de pontos que incha como uma lente perto do cursor e ganha cor.","ordem":19,"params":{"cores":["#f3f4f7","#2b2f38","#ff7a1a","#f3f4f7"],"velocidade":1,"grao":0,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 vec2 d=p-u_mouse;float k=u_ativo*exp(-dot(d,d)*6.);
 vec2 q=p-d*k*.45;
 float N=26.;vec2 g=q*N,f=fract(g)-.5;
 float onda=.5+.5*sin(length(q)*7.-T*1.2);
 float r=.07+.05*onda+.24*k;
 float px=fwidth(g.x)*.8;float dd=length(f);
 float ponto=1.-smoothstep(r-px,r+px,dd);
 return mix(u_c0,mix(u_c1,u_c2,smoothstep(.15,.6,k)),ponto);}
