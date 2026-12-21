// {"nome":"Neon","familia":"Luz e vidro","descricao":"Letreiros de neon em formas simples acesos numa parede escura, com brilho e uma piscada de vez em quando.","ordem":122,"params":{"grao":0.014,"cores":["#07060c","#ff2fb4","#2fe5ff","#ffffff"],"escala":1,"velocidade":1}}
float ne_g(float d,float w){return exp(-d*d/(w*w));}
vec3 ne_luz(float d,vec3 cor,float f){return (cor*(ne_g(d,.006)*1.1+ne_g(d,.03)*.5+ne_g(d,.12)*.15)+vec3(1.)*ne_g(d,.0025)*.7)*f;}
vec3 fundo(vec2 uv,vec2 p){float t=T;vec3 c=u_c0*(.8+.4*fbm(p*3.));
 float f1=step(.06,h21(vec2(floor(t*9.),1.)))*.85+.15;float f2=.92+.08*sin(t*40.);
 float d1=abs(length(p-vec2(-.32,.04))-.16);
 vec2 q=p-vec2(.28,.06);float d2=abs(length(max(abs(q)-vec2(.15,.06),0.))-.05);
 float d3=abs(p.y+.22-.012*sin(p.x*28.))+max(abs(p.x)-.45,0.);
 c+=ne_luz(d1,u_c1,f1)+ne_luz(d2,u_c2,f2)+ne_luz(d3,mix(u_c1,u_c2,.5),f2)*.7;
 return c;}
