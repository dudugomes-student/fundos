// {"nome":"Buraco negro","familia":"Luz e vidro","descricao":"Sombra negra com anel de fótons dourado, a luz do disco curvada por cima e o disco de acreção atravessando na frente. Fica à direita em telas largas e inclina com o cursor.","ordem":40,"params":{"grao":0.008,"cores":["#000000","#5a2306","#e08a2e","#fff0cf"],"escala":1,"velocidade":1}}
vec2 bn_rot(vec2 v,float a){float c=cos(a),s=sin(a);return vec2(c*v.x-s*v.y,s*v.x+c*v.y);}
float bn_fios(float r,float a,float t){float ang=a+t*.05/pow(max(r,.06),1.5);
 vec2 s=vec2(cos(ang),sin(ang));
 return pow(fbm(s*1.8+vec2(r*34.,0.)),1.6)*1.4+fbm(s*4.+vec2(r*90.,7.))*.5;}
vec3 bn_calor(float x){vec3 c=mix(u_c3,u_c2,smoothstep(0.,.3,x));return mix(c,u_c1,smoothstep(.3,1.,x));}
vec3 fundo(vec2 uv,vec2 p){float t=T;
 float asp=u_res.x/min(u_res.x,u_res.y);
 vec2 cen=vec2(asp>1.2?.22*asp:0.,0.);cen=mix(cen,u_mouse,u_ativo*.25);
 vec2 q=bn_rot(p-cen,.22);float R=.12,d=length(q);
 vec2 qs=q*(1.+R*R*2.5/max(dot(q,q),1e-4));
 vec2 g=qs*70.;vec2 id=floor(g);float h=h21(id);vec2 o=fract(g)-.5-(vec2(h21(id+3.1),h21(id+7.7))-.5)*.6;
 vec3 c=u_c0+u_c3*step(.965,h)*exp(-dot(o,o)*120.)*(.55+.45*sin(t*2.+h*50.))*.6;
 float inc=.13+.05*u_mouse.y*u_ativo;
 vec2 dp=vec2(q.x,q.y/inc);float rd=length(dp),ad=atan(dp.y,dp.x);
 float banda=smoothstep(R*1.25,R*1.6,rd)*(1.-smoothstep(R*3.2,R*5.5,rd));
 float dop=.65+.55*(-dp.x/max(rd,1e-3));
 vec3 disco=bn_calor(clamp((rd-R*1.3)/(R*4.),0.,1.))*bn_fios(rd,ad,t)*banda*dop*1.4;
 float al=atan(q.y,q.x);float rl=R*1.3+(d-R*1.04)*3.2;
 float bandaL=smoothstep(R*1.02,R*1.1,d)*(1.-smoothstep(R*1.45,R*1.9,d));
 float pesoL=mix(.55,1.,smoothstep(-.2,.6,q.y/max(d,1e-3)));
 c+=bn_calor(clamp((rl-R*1.3)/(R*4.),0.,1.))*bn_fios(rl,al,t)*bandaL*pesoL*(.75+.45*(-q.x/max(d,1e-3)))*1.3;
 c+=disco*step(0.,q.y);
 c*=smoothstep(R*.985,R*1.005,d);
 c+=u_c3*exp(-pow((d-R*1.01)*220.,2.))*.85+u_c2*exp(-pow((d-R*1.01)*60.,2.))*.25;
 c+=disco*step(q.y,0.);
 c+=u_c2*exp(-d*d*18.)*.06;
 return c;}
