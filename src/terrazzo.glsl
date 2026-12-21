// {"nome":"Terrazzo","familia":"Geométricos e técnicos","descricao":"Piso de granilite: fundo creme com lascas de pedra coloridas de tamanhos variados.","ordem":91,"params":{"grao":0.008,"cores":["#efe9df","#d97757","#3d5a80","#9aa58a"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){vec3 c=u_c0*(.97+.05*fbm(p*30.));
 for(int k=0;k<2;k++){float e=k==0?7.:16.;vec2 q=p*e+float(k)*9.;vec2 i=floor(q),f=fract(q);float d1=9.;vec2 idm=vec2(0.);
  for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y);vec2 o=vec2(h21(i+g),h21(i+g+4.))*.8+.1;vec2 v=g+o-f;
   float an=atan(v.y,v.x);float d=length(v)*(1.+.1*sin(an*5.+h21(i+g)*6.)+.07*sin(an*3.-h21(i+g)*9.));if(d<d1){d1=d;idm=i+g;}}
  float h=h21(idm+float(k)*3.);float r=.18+.15*h21(idm+8.);float fw=fwidth(d1);
  float m=smoothstep(r,r-fw*1.5,d1)*step(.5,h);c=mix(c,h<.65?u_c1:(h<.85?u_c2:u_c3),m);}
 return c*(.96+.08*smoothstep(-.4,.6,p.x+p.y+.2*sin(T*.05)));}
