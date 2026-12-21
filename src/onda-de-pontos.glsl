// {"nome":"Onda de pontos","familia":"Geométricos e técnicos","descricao":"Campo de pontos em perspectiva ondulando como um mar digital até o horizonte.","ordem":77,"params":{"grao":0.006,"cores":["#04050b","#101530","#6a5cff","#39e6ff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.4;vec3 c=mix(u_c0,u_c1,uv.y*.6);
 for(int k=0;k<36;k++){float fk=float(k);float z=.8+fk*.22;float s=1./z;
  float wx=p.x/s;float xi=floor(wx*6.+.5)/6.;
  float hg=.14*sin(xi*2.+z*1.4-t*2.)+.08*sin(xi*.9-z*.9+t);
  float sy=.22-(.5-hg)*s;
  vec2 dp=vec2(xi*s-p.x,sy-p.y);float r=.011*s+.0015;
  float pt=smoothstep(r,r*.2,length(dp))*(1.-fk/36.);
  c+=mix(u_c2,u_c3,clamp(hg/.22+.5,0.,1.))*pt*1.2;}
 return c;}
