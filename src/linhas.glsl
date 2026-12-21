// {"nome":"Linhas em onda","familia":"Geométricos e técnicos","descricao":"Uma fita de linhas finas ondulando devagar, passando de uma cor para outra.","ordem":23,"params":{"cores":["#f4f5f8","#2c5a85","#ff7a1a","#f4f5f8"],"velocidade":1,"grao":0,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 float t=T*.2;vec3 c=u_c0;float w=fwidth(p.y);
 for(int i=0;i<26;i++){float fi=float(i)/25.;
  float y=.17*sin(p.x*2.1+t+fi*1.6)+.07*sin(p.x*3.7-t*.8+fi*3.)+(fi-.5)*.34;
  float l=1.-smoothstep(w*.3,w*1.4,abs(p.y-y));
  c=mix(c,mix(u_c1,u_c2,fi),l*.85);}
 return c;}
