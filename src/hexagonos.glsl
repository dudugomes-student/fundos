// {"nome":"Hexágonos","familia":"Geométricos e técnicos","descricao":"Colmeia de hexágonos de contorno fino, com peças que acendem e uma onda de luz passando.","ordem":89,"params":{"grao":0,"cores":["#06080d","#1b2433","#ffb020","#ff5f3a"],"escala":1,"velocidade":1}}
vec4 hx_g(vec2 p){vec2 r=vec2(1.,1.7320508),h=r*.5;vec2 a=mod(p,r)-h,b=mod(p-h,r)-h;vec2 g=dot(a,a)<dot(b,b)?a:b;return vec4(g,p-g);}
vec3 fundo(vec2 uv,vec2 p){float t=T*.4;vec4 H=hx_g(p*9.);vec2 g=abs(H.xy);float e=.5-max(dot(g,vec2(.5,.8660254)),g.x);
 float id=h21(floor(H.zw*10.+.5));float borda=1.-smoothstep(0.,fwidth(e)*1.5+.01,e);
 float pul=pow(.5+.5*sin(t*(.6+id)+id*30.),26.)+.6*exp(-pow((length(H.zw/9.)-fract(t*.1)*1.4)*8.,2.));
 return u_c0+u_c1*borda*.6+mix(u_c2,u_c3,id)*(smoothstep(0.,.15,e)*pul*.45+borda*pul*.8);}
