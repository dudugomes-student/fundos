// {"nome":"Brasa elétrica","familia":"Luz e vidro","descricao":"Um núcleo de luz branca que pulsa e muda de forma, com halo azul em volta.","ordem":36,"params":{"grao":0.018,"cores":["#000006","#0a1fd6","#17c8ff","#f5fbff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.15;float a=atan(p.y,p.x);float r=length(p*vec2(.9,1.05));
 float bord=.28+.06*sin(a*3.+t*2.)+.05*(fbm(vec2(a*1.5,t))-.5)+.04*sin(a*5.-t*1.3);
 float x=r/bord;
 float v=mix(smoothstep(2.4,.9,x)*.78,1.,smoothstep(1.05,.9,x));
 return paleta(v);}
