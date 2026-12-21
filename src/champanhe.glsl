// {"nome":"Champanhe","familia":"Luz e vidro","descricao":"Bolhas finas subindo em colunas num fundo dourado, como numa taça de espumante.","ordem":105,"params":{"grao":0.01,"cores":["#4a3108","#c9963a","#ffe2a0","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.3;vec3 c=mix(u_c0,u_c1,uv.y);
 for(int k=0;k<2;k++){float fk=float(k);float e=9.+fk*9.;vec2 q=vec2(p.x*e,p.y*e*.5-t*(2.+fk)*1.5);vec2 id=floor(q),f=fract(q)-.5;
  float h=h21(id+fk*7.);vec2 o=vec2((h21(id+1.)-.5)*.4+.1*sin(p.y*10.+h*6.),(h21(id+3.)-.5)*.6);
  float d=length(vec2(f.x-o.x,(f.y-o.y)*2.))/e;float r=(.005+.007*h)*(1.3-fk*.4);
  float b=(exp(-pow((d-r)/(r*.28),2.))*.85+smoothstep(r,0.,d)*.12+smoothstep(r*.45,r*.15,length(vec2(f.x-o.x+.3*r*e,(f.y-o.y)*2.-.3*r*e))/e)*.6)*step(.72,h);
  c+=mix(u_c2,u_c3,h)*b*(.75-.15*fk);}
 return c;}
