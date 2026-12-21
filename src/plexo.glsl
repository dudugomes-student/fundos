// {"nome":"Plexo","familia":"Geométricos e técnicos","descricao":"Rede de pontos ligados por linhas finas que se esticam e se soltam enquanto os pontos flutuam.","ordem":73,"params":{"grao":0.006,"cores":["#060a14","#0e1a33","#4aa3ff","#e6f3ff"],"escala":1,"velocidade":1}}
vec2 px_pt(vec2 id,float t){vec2 h=vec2(h21(id),h21(id+5.3));return id+.5+.38*sin(t*(.4+h)+h*6.2832);}
float px_seg(vec2 p,vec2 a,vec2 b){vec2 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h);}
float px_l(vec2 q,vec2 a,vec2 b,float px){return smoothstep(1.45,.8,length(a-b))*smoothstep(px*1.6,0.,px_seg(q,a,b));}
vec3 fundo(vec2 uv,vec2 p){float t=T*.3;vec2 q=p*6.;vec2 id=floor(q);vec3 c=mix(u_c0,u_c1,uv.y*.6);
 vec2 P[9];int k=0;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){P[k]=px_pt(id+vec2(x,y),t);k++;}
 float px=fwidth(q.x),lin=0.,pts=0.;
 for(int i=0;i<9;i++){float d=length(q-P[i]);pts+=smoothstep(.06+px,.06-px,d)+.2*exp(-d*d*30.);if(i!=4)lin+=px_l(q,P[4],P[i],px);}
 lin+=px_l(q,P[1],P[3],px)+px_l(q,P[1],P[5],px)+px_l(q,P[7],P[3],px)+px_l(q,P[7],P[5],px);
 return c+u_c2*clamp(lin,0.,1.)*.55+u_c3*clamp(pts,0.,1.);}
