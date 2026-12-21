// {"nome":"Campo magnético","familia":"Geométricos e técnicos","descricao":"Linhas de força finas saindo de um polo e chegando no outro, correndo devagar como num ímã.","ordem":116,"params":{"grao":0.006,"cores":["#05060c","#2a3a8a","#7fd0ff","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.2;vec2 a=vec2(.22+.03*sin(t),0.);vec2 nu=p-a,de=p+a;
 vec2 q=vec2(nu.x*de.x+nu.y*de.y,nu.y*de.x-nu.x*de.y);float th=atan(q.y,q.x);
 float s=th/6.2832*28.+t*.5;float w=min(fwidth(s),.3);float lin=1.-smoothstep(0.,w*1.3,.5-abs(fract(s)-.5));
 float fo=smoothstep(2.,10.,1./(length(nu)+.05)+1./(length(de)+.05));
 return u_c0+mix(u_c1,u_c2,fo)*lin*(.4+.3*fo)+u_c3*(exp(-dot(nu,nu)*900.)+exp(-dot(de,de)*900.));}
