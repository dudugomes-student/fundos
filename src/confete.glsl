// {"nome":"Confete","familia":"Geométricos e técnicos","descricao":"Confetes coloridos caindo e girando sobre fundo claro, para páginas de comemoração.","ordem":129,"params":{"grao":0.004,"cores":["#fdfbf7","#ff5d73","#3ec1d3","#ffc93c"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.3;vec3 c=u_c0;
 for(int k=0;k<2;k++){float fk=float(k);float e=7.+fk*5.;vec2 q=vec2(p.x*e,p.y*e+t*(3.+fk*1.5));vec2 id=floor(q),f=fract(q)-.5;float h=h21(id+fk*9.);
  vec2 o=(vec2(h21(id+1.),h21(id+2.))-.5)*.5;vec2 d=f-o;float an=T*(1.+h*2.)+h*6.;d=vec2(d.x*cos(an)-d.y*sin(an),d.x*sin(an)+d.y*cos(an));
  float vira=abs(cos(T*(1.5+h)+h*9.));vec2 b=abs(d)-vec2(.14,.06*vira+.01);float dd=max(b.x,b.y);float fw=fwidth(q.x);
  float m=smoothstep(fw,-fw,dd)*step(.55,h);c=mix(c,(h<.7?u_c1:(h<.85?u_c2:u_c3))*(.75+.25*vira),m);}
 return c;}
