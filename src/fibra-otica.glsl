// {"nome":"Fibra ótica","familia":"Luz e vidro","descricao":"Feixe de fibras finas se abrindo em leque de baixo para cima, com pontos de luz correndo por elas.","ordem":106,"params":{"grao":0.006,"cores":["#03040a","#3b6cff","#c04dff","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.3;vec3 c=u_c0;float fw=fwidth(p.x);
 for(int i=0;i<24;i++){float fi=float(i);float h=h21(vec2(fi,1.));float an=(fi/23.-.5)*2.4;
  float y=p.y+.5;float x0=sin(an)*(y*.35+y*y*.75)+.05*sin(y*4.+fi+t*.5)*y;
  float d=abs(p.x-x0)/sqrt(1.+pow(sin(an)*(.35+1.5*y),2.));
  float lin=(1.-smoothstep(0.,fw*1.2,d))*.55*smoothstep(1.3,0.,y);
  float s=fract(y*.8-t*(.3+.4*h)+h);float pt=exp(-pow((s-.5)*30.,2.))*exp(-d*d*6e4);
  c+=mix(u_c1,u_c2,h)*(lin+exp(-d*90.)*.05*smoothstep(1.3,0.,y))+u_c3*pt*1.2;}
 return c;}
