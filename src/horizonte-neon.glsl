// {"nome":"Horizonte neon","familia":"Geométricos e técnicos","descricao":"Pôr do sol retrô em faixas sobre um chão de grade que corre para o horizonte.","ordem":58,"params":{"grao":0.01,"cores":["#0b0420","#3a0f5c","#ff2fb4","#ffd36b"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.3;float hz=-.05;vec3 c;
 if(p.y>hz){float y=p.y-hz;c=mix(u_c1,u_c0,smoothstep(0.,.6,y));
  vec2 sp=p-vec2(0.,hz+.15);float sr=length(sp);float sol=smoothstep(.2,.2-fwidth(sr)*1.5,sr);
  float corte=sp.y<0.?step(fract(-sp.y*16.+t*.3),.15+(-sp.y)*2.5):0.;
  c=mix(c,mix(u_c2,u_c3,smoothstep(-.15,.18,sp.y)),sol*(1.-corte));
  c+=u_c2*exp(-sr*sr*10.)*.25;}
 else{float y=hz-p.y;float z=.12/y;float x=p.x*z;
  float lx=1.-smoothstep(0.,fwidth(x*6.)*1.4,.5-abs(fract(x*6.)-.5));
  float lz=1.-smoothstep(0.,fwidth(z*3.)*1.4,.5-abs(fract(z*3.+t)-.5));
  float g=max(lx,lz)*smoothstep(0.,.04,y);
  c=mix(u_c0*.6,u_c1*.5,smoothstep(.45,0.,y))+u_c2*g*1.1+u_c3*g*g*.15;}
 c+=u_c2*exp(-abs(p.y-hz)*28.)*.45;return c;}
