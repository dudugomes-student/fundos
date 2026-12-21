// {"nome":"Plasma","familia":"Gradientes vivos","descricao":"Ondas de cor que se cruzam e se misturam sem parar, em degradê macio.","ordem":59,"params":{"grao":0.014,"cores":["#1b0f3b","#6a2cff","#ff5fa2","#ffd166"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.15;vec2 q=p*3.;
 float v=sin(q.x+t)+sin(q.y*1.2-t*.8)+sin((q.x+q.y)*.7+t*1.3)+sin(length(q+vec2(sin(t*.5),cos(t*.4))*2.)*1.5-t);
 return paleta(smoothstep(0.,1.,v*.125+.5));}
