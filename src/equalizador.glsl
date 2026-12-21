// {"nome":"Equalizador","familia":"Geométricos e técnicos","descricao":"Barras de som espelhadas subindo e descendo no ritmo, com reflexo mais fraco embaixo.","ordem":81,"params":{"grao":0.006,"cores":["#07070c","#6d5dfc","#2de2e6","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.8;float n=48.;float x=uv.x*n;float id=floor(x),f=fract(x);
 float h=.08+.32*pow(ruido(vec2(id*.35,t)),1.5)*(1.-pow(abs(uv.x-.5)*2.,2.)*.6);
 float y=abs(p.y);float bx=abs(f-.5);
 float bar=smoothstep(.32,.32-fwidth(x)*1.5,bx)*smoothstep(h,h-fwidth(y)*1.5,y);
 float k=clamp(y/max(h,1e-3),0.,1.);vec3 cor=mix(mix(u_c1,u_c2,k),u_c3,smoothstep(.75,1.,k)*.5);
 return u_c0+cor*bar*(p.y<0.?.4:1.)+u_c1*exp(-y*y*40.)*.08;}
