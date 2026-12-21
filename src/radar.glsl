// {"nome":"Radar","familia":"Geométricos e técnicos","descricao":"Tela de radar com anéis, um feixe varrendo em círculo e pontos que acendem quando ele passa.","ordem":104,"params":{"grao":0.008,"cores":["#020a06","#0d3b22","#2bff88","#d8ffe9"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.5;float r=length(p),a=atan(p.y,p.x);vec3 c=u_c0;float fw=fwidth(r);
 for(int i=1;i<5;i++){float R=float(i)*.1;c+=u_c1*(1.-smoothstep(0.,fw*1.3,abs(r-R)))*.6;}
 float den=step(r,.4);c+=u_c1*((1.-smoothstep(0.,fwidth(p.x)*1.3,abs(p.x)))+(1.-smoothstep(0.,fwidth(p.y)*1.3,abs(p.y))))*.35*den;
 float sw=mod(t-a,6.2832);c+=u_c2*exp(-sw*2.5)*den*.45;
 for(int i=0;i<6;i++){float fi=float(i);float ba=h21(vec2(fi,1.))*6.2832-3.1416;float br=.08+.3*h21(vec2(fi,2.));vec2 bp=br*vec2(cos(ba),sin(ba));
  c+=u_c3*exp(-mod(t-ba,6.2832)*1.2)*smoothstep(.012,.004,length(p-bp));}
 return c+u_c2*exp(-pow((r-mod(t*.2,1.)*.6)*30.,2.))*.25*step(r,.45);}
