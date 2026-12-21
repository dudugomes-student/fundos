// {"nome":"Bokeh","familia":"Luz e vidro","descricao":"Luzes desfocadas de cidade à noite flutuando devagar, como no fundo de uma foto.","ordem":83,"params":{"grao":0.012,"cores":["#060812","#141a33","#ffb86b","#7fd1ff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.05;vec3 c=mix(u_c0,u_c1,uv.y*.7);
 for(int i=0;i<26;i++){float fi=float(i);float h=h21(vec2(fi,1.)),h2=h21(vec2(fi,2.)),h3=h21(vec2(fi,3.));
  vec2 o=vec2((h*2.-1.)*.9,h2-.5)+vec2(.15*sin(t*(1.+h3)+fi),.1*cos(t*(.8+h)+fi*2.));
  float r=.04+.11*h3;float d=length(p-o);float fw=fwidth(d);
  float disco=smoothstep(r,r-fw*2.-.004,d);float aro=exp(-pow((d-r*.95)/(r*.08),2.))*.35;
  c+=mix(u_c2,u_c3,h2)*(disco*.34+aro*disco)*(.6+.4*h);}
 return c;}
