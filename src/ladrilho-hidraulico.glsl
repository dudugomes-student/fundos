// {"nome":"Ladrilho hidráulico","familia":"Geométricos e técnicos","descricao":"Piso de ladrilho hidráulico brasileiro, com círculos, pétalas e cantos coloridos e a junta entre as peças.","ordem":117,"params":{"grao":0.01,"cores":["#efe6d6","#2f5d62","#c9533b","#e8b04b"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){vec2 q=p*4.;vec2 f=fract(q)-.5;vec2 a=abs(f);float fw=fwidth(q.x)*1.2;vec3 c=u_c0;
 c=mix(c,u_c1,smoothstep(fw,-fw,abs(length(f)-.32)-.03));
 c=mix(c,u_c2,smoothstep(fw,-fw,length(vec2(a.x+a.y-.36,(a.x-a.y)*1.8))-.09));
 c=mix(c,u_c1,smoothstep(fw,-fw,length(a-.5)-.2));c=mix(c,u_c3,smoothstep(fw,-fw,length(a-.5)-.12));
 c=mix(c,u_c3,smoothstep(fw,-fw,length(f)-.08));c=mix(c,u_c2,smoothstep(fw,-fw,abs(a.x+a.y-.14)-.015));
 c=mix(c,c*.8,1.-smoothstep(0.,fw,.5-max(a.x,a.y)-.004));
 return c*(.96+.05*fbm(p*12.))*(.95+.08*smoothstep(-.5,.5,p.x+p.y+.2*sin(T*.05)));}
