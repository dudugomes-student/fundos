// {"nome":"Onda de voz","familia":"Luz e vidro","descricao":"Lente de luz no centro feita de ondas sobrepostas que respiram, como um assistente falando.","ordem":34,"params":{"grao":0.01,"cores":["#050508","#8b5cf6","#ffd28a","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.8;vec3 c=u_c0;float env=exp(-p.x*p.x*9.);
 for(int i=0;i<3;i++){float fi=float(i);
  float amp=(.2-.045*fi)*env*(.6+.4*sin(t*.7+fi*2.));
  float y=amp*sin(p.x*(9.+fi*3.)+t*(1.+fi*.3)+fi*2.);
  float d=abs(p.y-y*.5)-abs(y)*.5;
  vec3 cor=i==0?u_c1:(i==1?u_c2:u_c3);
  c+=cor*(smoothstep(.006,-.006,d)*.45+exp(-max(d,0.)*25.)*.35)*env;}
 c+=u_c3*exp(-dot(p,p)*14.)*.2;return c;}
