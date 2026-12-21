// {"nome":"Malha de cores","familia":"Gradientes vivos","descricao":"Quatro cores que se misturam e trocam de lugar sem pressa.","ordem":7,"params":{"cores":["#ff7a1a","#ffd2a8","#e7ebf3","#8ea3c4"],"velocidade":1,"grao":0.018,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.12;vec2 w=p+.28*vec2(fbm(p*1.2+t),fbm(p*1.2-t+4.))-.14;
 vec2 a=vec2(sin(t*.9),cos(t*.7))*.55,b=vec2(cos(t*.6+2.),sin(t*.8+1.))*.6,c=vec2(sin(t*.5+4.),cos(t*.9+3.))*.5,d=vec2(cos(t*.7+5.),sin(t*.4+2.))*.65;
 float wa=1./pow(dot(w-a,w-a)+.05,1.6),wb=1./pow(dot(w-b,w-b)+.05,1.6),wc=1./pow(dot(w-c,w-c)+.05,1.6),wd=1./pow(dot(w-d,w-d)+.05,1.6);
 return (u_c0*wa+u_c1*wb+u_c2*wc+u_c3*wd)/(wa+wb+wc+wd);}
