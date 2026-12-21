// {"nome":"Bolha de vidro","familia":"Luz e vidro","descricao":"Uma bolha de vidro grande flutuando no escuro, quase invisível, com a borda em arco-íris, um reflexo fino e o contorno respirando. O cursor empurra a bolha.","ordem":132,"params":{"grao":0.012,"cores":["#000000","#5d6270","#c9d0de","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.12;float asp=u_res.x/min(u_res.x,u_res.y);
 vec2 cen=vec2(asp>1.2?.16*asp:0.,.04)+vec2(.025*sin(t),.02*cos(t*1.3));cen+=(u_mouse-cen)*.06*u_ativo;
 vec2 q=p-cen;float a=atan(q.y,q.x),d=length(q);
 float R=.31*(1.+.03*sin(a*3.+t*1.4)+.018*sin(a*5.-t*1.1)+.01*sin(a*2.+t*.7));float e=d/R;float fw=fwidth(e);
 vec3 c=u_c0+u_c1*.05*exp(-d*d*4.);
 float dentro=1.-smoothstep(1.-fw,1.+fw,e);
 c+=u_c1*pow(clamp(e,0.,1.),4.)*dentro*.45+u_c2*pow(clamp(e,0.,1.),14.)*dentro*.25;
 vec3 iri=.5+.5*cos(6.2832*(a/6.2832*2.+e*.8+t*.2+vec3(0.,.33,.67)));
 float lado=smoothstep(.1,-.9,cos(a-.6));
 vec3 aro=vec3(exp(-pow((e-1.)*48.,2.)),exp(-pow((e-.985)*48.,2.)),exp(-pow((e-.97)*48.,2.)));
 c+=mix(u_c2*vec3(dot(aro,vec3(.33)))*.65,iri*aro*1.7,lado)*.85;
 c+=u_c3*exp(-pow((e-.995)*120.,2.))*.35;
 float arco=exp(-pow((e-.86)*55.,2.))*smoothstep(.15,.85,sin(a-.35))*dentro;c+=u_c3*arco*.45;
 vec2 br=q-R*vec2(-.34,.5);c+=u_c3*exp(-dot(br,br)*9000.)*.9;
 float baixo=exp(-pow((e-.93)*25.,2.))*smoothstep(.2,.9,-sin(a+.4))*dentro;c+=u_c2*baixo*.25;
 c+=iri*.12*smoothstep(1.12,1.,e)*smoothstep(.96,1.01,e)*lado;
 return c;}
