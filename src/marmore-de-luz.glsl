// {"nome":"Mármore de luz","familia":"Tecidos e líquidos","descricao":"Faixas verticais de luz que se torcem devagar, entre o preto, o azul e o branco.","ordem":33,"params":{"grao":0.012,"cores":["#000000","#0a24ff","#18c8ff","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.06;vec2 q=vec2(p.x*1.6,p.y*.45);
 float w=fbm(q*1.5+vec2(0.,t))*3.+fbm(q*3.-vec2(t,0.))*1.2;
 float v=pow(.5+.5*sin(p.x*9.+w*3.),1.6);
 return paleta(v);}
