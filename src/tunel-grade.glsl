// {"nome":"Túnel de grade","familia":"Geométricos e técnicos","descricao":"Túnel quadrado de linhas finas em perspectiva, com riscos coloridos correndo pelas paredes.","ordem":52,"params":{"grao":0,"cores":["#fafafa","#d9dbe0","#22c55e","#ec4899"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.25;float d=max(abs(p.x),abs(p.y))+1e-4;float z=.1/d;
 bool hor=abs(p.x)>abs(p.y);float w=hor?p.y/abs(p.x):p.x/abs(p.y);float lado=hor?sign(p.x):2.*sign(p.y);
 float a=z*6.+t*3.,b=w*4.;
 float la=1.-smoothstep(0.,fwidth(a)*1.3,.5-abs(fract(a)-.5));
 float lb=1.-smoothstep(0.,fwidth(b)*1.3,.5-abs(fract(b)-.5));
 float neb=smoothstep(.02,.3,d);
 vec3 c=mix(u_c0,u_c1*.85,max(la,lb)*neb);
 float id=floor(b)+lado*10.;float h=h21(vec2(id,lado+4.));
 float s=fract(z*.5-t*(.3+.5*h)+h*7.);
 float raio=smoothstep(0.,.3,s)*(1.-smoothstep(.3,.32,s))*exp(-pow((fract(b)-.5)*4.,2.))*step(.5,h);
 return mix(c,mix(u_c2,u_c3,step(.75,h)),raio*neb*.95);}
