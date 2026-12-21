// {"nome":"Guilhoché","familia":"Geométricos e técnicos","descricao":"Roseta de linhas finas entrelaçadas, como a gravura de uma cédula, girando bem devagar sobre papel creme.","ordem":42,"params":{"grao":0.008,"cores":["#f4f1ea","#ebe4d4","#b0865a","#5a7a8a"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.05;float r=length(p),a=atan(p.y,p.x);float l=0.,l2=0.,l3=0.;
 for(int i=0;i<30;i++){float fi=float(i)/30.;
  float g=r-(.5+.09*sin(11.*a+fi*6.2832+t)+.03*sin(27.*a-fi*12.566));
  l+=1.-smoothstep(0.,fwidth(g)*1.2,abs(g));}
 for(int i=0;i<20;i++){float fi=float(i)/20.;
  float g=r-(.27+.07*sin(8.*a+fi*6.2832-t*1.3));
  l2+=1.-smoothstep(0.,fwidth(g)*1.2,abs(g));}
 for(int i=0;i<24;i++){float fi=float(i)/24.;
  float g=r-(.8+.1*sin(14.*a+fi*6.2832+t*.7));
  l3+=1.-smoothstep(0.,fwidth(g)*1.2,abs(g));}
 vec3 c=mix(u_c0,u_c1,uv.y*.4);
 c=mix(c,u_c2,clamp((l+l3*.7)*.3,0.,.85));
 return mix(c,u_c3,clamp(l2*.3,0.,.85));}
