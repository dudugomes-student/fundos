// {"nome":"Pixelado","familia":"Geométricos e técnicos","descricao":"Degradê em blocos grandes de pixel com retícula de quatro cores, no estilo dos jogos 8 bits.","ordem":123,"params":{"grao":0,"cores":["#1b1b3a","#693668","#d74e09","#f2bb05"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.08;float tam=14.*max(u_dpr,1.);vec2 cel=floor(gl_FragCoord.xy/tam);vec2 cc=(cel+.5)*tam;
 vec2 pc=(cc-.5*u_res)/min(u_res.x,u_res.y);
 float v=fbm(pc*1.8+vec2(t,-t*.6))*.8+.25*(pc.y+.5);
 float b=fract(cel.x*.5+cel.y*cel.y*.75);
 float n=floor(clamp(v,0.,.999)*4.+(b-.5)*.6);
 vec3 c=paleta(clamp(n/3.,0.,1.));vec2 f=fract(gl_FragCoord.xy/tam);
 return mix(c*.85,c,step(.06,f.x)*step(.06,f.y));}
