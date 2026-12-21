// {"nome":"Mosaico aceso","familia":"Geométricos e técnicos","descricao":"Grade de quadrados escuros que acendem com brilho, um a um e em ondas que partem do centro.","ordem":64,"params":{"grao":0,"cores":["#07080c","#1a1f2e","#4f7cff","#b388ff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.5;vec2 q=p*14.;vec2 id=floor(q),f=fract(q)-.5;float h=h21(id);
 float r=length((id+.5)/14.);
 float on=pow(.5+.5*sin(t*(.4+h)+h*40.),14.)+.7*exp(-pow((r-fract(t*.08)*1.4)*9.,2.));
 float d=max(abs(f.x),abs(f.y))-.38;float fw=fwidth(q.x);
 float fill=smoothstep(fw,-fw,d),glow=exp(-max(d,0.)*14.);
 return u_c0+u_c1*fill*.35+mix(u_c2,u_c3,h)*(fill*.9+glow*.35)*on;}
