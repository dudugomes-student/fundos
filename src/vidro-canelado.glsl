// {"nome":"Vidro canelado","familia":"Luz e vidro","descricao":"Cores passando atrás de um vidro de canaletas verticais, como divisória de escritório.","ordem":5,"params":{"cores":["#eef0f4","#ff7a1a","#6f8fb8","#2b2f38"],"velocidade":1,"grao":0.01,"escala":1}}
vec3 atras(vec2 p){float t=T*.08;vec3 c=u_c0;
 vec2 a=vec2(sin(t)*.6,cos(t*.8)*.3),b=vec2(cos(t*.7+2.)*.7,sin(t*.9+1.)*.35),d=vec2(sin(t*.5+4.)*.5,-.28+.1*cos(t*.6));
 c=mix(c,u_c1,exp(-dot(p-a,p-a)*2.4));c=mix(c,u_c2,exp(-dot(p-b,p-b)*2.8));c=mix(c,u_c3,.9*exp(-dot(p-d,p-d)*5.));return c;}
vec3 fundo(vec2 uv,vec2 p){
 float N=9.;float f=fract(p.x*N)-.5;float k=f*f;
 vec2 off=vec2(-f*2.2/N,.02*f);
 vec3 c=vec3(atras(p+off*.94).r,atras(p+off).g,atras(p+off*1.08).b);
 c*=.93+.14*(1.-4.*k);
 c+=.10*smoothstep(.18,.46,-f);
 float aa=fwidth(p.x*N);c*=1.-.22*smoothstep(.5-aa*2.,.5,abs(f));
 return c;}
