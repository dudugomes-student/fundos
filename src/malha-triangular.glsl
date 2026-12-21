// {"nome":"Malha triangular","familia":"Geométricos e técnicos","descricao":"Manchas em tons de cinza sobre uma grade de triângulos, com pontos marcando as bordas.","ordem":37,"params":{"grao":0,"cores":["#26272a","#45474b","#8d9096","#e9eaec"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.05;vec2 q=p*9.;
 float b=fbm(p*1.6+vec2(t,-t*.7));float w=fwidth(b);
 vec3 c=mix(u_c0,u_c1,smoothstep(.4-w,.4+w,b));c=mix(c,u_c2,smoothstep(.52-w,.52+w,b));
 float lin=0.;for(int k=0;k<3;k++){float an=float(k)*1.0472;vec2 n=vec2(-sin(an),cos(an));
  float x=dot(q,n)/.866;float fw=fwidth(x);lin=max(lin,1.-smoothstep(0.,fw*1.2,abs(fract(x+.5)-.5)));}
 c=mix(c,u_c0*.8,lin*.55);
 vec2 L=vec2(q.x-q.y*.57735,q.y*1.1547);vec2 fl=floor(L);float dv=9.;
 for(int j=0;j<2;j++)for(int i=0;i<2;i++){vec2 v=fl+vec2(i,j);dv=min(dv,length(q-vec2(v.x+v.y*.5,v.y*.866)));}
 float borda=1.-smoothstep(.0,.05,min(abs(b-.4),abs(b-.52)));
 c=mix(c,u_c3,(1.-smoothstep(.07,.1,dv))*borda);
 return c;}
