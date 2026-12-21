// {"nome":"Anéis de oceano","familia":"Gradientes vivos","descricao":"Degradê radial em tons de mar, com anéis suaves que se abrem do centro claro.","ordem":53,"params":{"grao":0.01,"cores":["#0d5f73","#1a9aa8","#7fd3d6","#eafcfb"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.15;vec2 q=p-vec2(.05*sin(t*.5),.04*cos(t*.4));float r=length(q);
 float v=1.-smoothstep(0.,.95,r);float an=.5+.5*sin(r*38.-t*3.);
 return paleta(clamp(v+.06*(an-.5),0.,1.));}
