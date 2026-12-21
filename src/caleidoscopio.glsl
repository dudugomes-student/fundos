// {"nome":"Caleidoscópio","familia":"Gradientes vivos","descricao":"Padrões de cor espelhados em oito gomos girando devagar, como olhar por um caleidoscópio.","ordem":121,"params":{"grao":0.01,"cores":["#0d0221","#261447","#ff3864","#2de2e6"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.06;float r=length(p),a=atan(p.y,p.x);float s=6.2832/8.;a=mod(a+t*.2,s);a=abs(a-s*.5);
 vec2 q=vec2(cos(a),sin(a))*r+vec2(t*.3,0.);
 float v=fbm(q*4.+fbm(q*2.+t)*1.5);float l=smoothstep(.45,.5,v)-smoothstep(.62,.67,v);
 return mix(paleta(v),u_c3,l*.35)*(.8+.3*smoothstep(.9,0.,r));}
