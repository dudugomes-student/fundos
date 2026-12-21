// {"nome":"Fractal","familia":"Geométricos e técnicos","descricao":"Conjunto de Julia que muda de forma devagar, com espirais infinitas de cor quente sobre o escuro.","ordem":120,"params":{"grao":0.008,"cores":["#05030f","#3a1c71","#d76d77","#ffaf7b"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.04;vec2 k=vec2(-.745+.02*cos(t),.11+.02*sin(t*1.3));vec2 z=p*2.4;float n=0.;
 for(int i=0;i<100;i++){z=vec2(z.x*z.x-z.y*z.y,2.*z.x*z.y)+k;if(dot(z,z)>16.)break;n+=1.;}
 float v=(n-log2(log2(max(dot(z,z),1.0001)))+4.)/100.;
 return n>=99.?u_c0:paleta(clamp(pow(max(v,0.),.4)*1.35,0.,1.));}
