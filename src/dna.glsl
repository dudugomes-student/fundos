// {"nome":"DNA","familia":"Geométricos e técnicos","descricao":"Dupla hélice de DNA girando na horizontal, feita de pontos de luz ligados por degraus.","ordem":101,"params":{"grao":0.006,"cores":["#050814","#0b1530","#3bc9ff","#b06bff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.4;vec3 c=mix(u_c0,u_c1,uv.y*.6);float k=9.,A=.16;
 for(int s=0;s<2;s++){float ph=float(s)*3.1416;float xi=(floor(p.x*28.)+.5)/28.;float a=xi*k+t+ph;
  vec2 pt=vec2(xi,A*sin(a));float z=cos(a);float r=.008+.005*(z*.5+.5);float d=length(p-pt);
  c+=mix(s==0?u_c2:u_c3,vec3(1.),.2*z)*(smoothstep(r,r*.5,d)*(.45+.55*(z*.5+.5))+exp(-d*d/(r*r*6.))*.2);}
 float xr=(floor(p.x*14.)+.5)/14.;float a=xr*k+t;float y1=A*sin(a),y2=-y1;
 float deg=step(min(y1,y2),p.y)*step(p.y,max(y1,y2))*(1.-smoothstep(.0015,.0015+fwidth(p.x)*1.5,abs(p.x-xr)));
 return c+mix(u_c2,u_c3,smoothstep(y2,y1,p.y))*deg*.35*(.5+.5*abs(sin(a)));}
