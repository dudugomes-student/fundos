// {"nome":"Vento","familia":"Geométricos e técnicos","descricao":"Riscos finos de vento correndo em correntes que mudam de direção, como um mapa de meteorologia.","ordem":47,"params":{"grao":0.008,"cores":["#050b14","#1c4e6e","#5fd3ff","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.15;float an=.35+(fbm(p*.9+t*.02)-.5)*1.8;
 vec2 d=vec2(cos(an),sin(an));vec2 e=vec2(-d.y,d.x);
 float s=dot(p,d),u=dot(p,e)*60.;
 float h=h21(vec2(floor(u),1.)),h2=h21(vec2(floor(u),5.));
 float tr=pow(fract(s*(1.+h2)-t*(.5+h)+h*9.),8.)*step(.45,h);
 float lin=exp(-pow((fract(u)-.5)*3.5,2.));
 float forca=fbm(p*2.-t*.1);
 vec3 c=mix(u_c0,u_c1,forca*.55);
 return c+mix(u_c2,u_c3,smoothstep(.5,.8,forca))*tr*lin*1.3;}
