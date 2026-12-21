// {"nome":"Globo de pontos","familia":"Geométricos e técnicos","descricao":"Planeta feito de pontos girando devagar, com os continentes acesos e um halo azul em volta.","ordem":110,"params":{"grao":0.006,"cores":["#04070f","#0b1428","#3b82f6","#9fe1ff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.08;float R=.36;float d=length(p);vec3 c=mix(u_c0,u_c1,uv.y*.5);
 c+=u_c2*exp(-max(d-R,0.)*10.)*.25*smoothstep(R*.9,R,d);
 float z=sqrt(max(R*R-d*d,0.))/R;vec3 n=vec3(p/R,z);
 float lat=asin(clamp(n.y,-1.,1.)),lon=atan(n.x,n.z)+t;
 float nl=30.;float latc=floor(lat/3.1416*nl+.5)/nl*3.1416;
 float nlon=max(floor(cos(latc)*nl*2.),1.);float lonc=floor(lon/6.2832*nlon+.5)/nlon*6.2832;
 vec3 pc=vec3(cos(latc)*sin(lonc-t),sin(latc),cos(latc)*cos(lonc-t));
 float dd=length(n-pc)*R;
 float terra=step(.47,fbm(vec2(cos(lonc),sin(lonc))*1.6+vec2(latc*2.,3.)));
 float r=.0055+.0025*z;float ponto=smoothstep(r,r*.4,dd)*step(d,R)*(.35+.65*z);
 return c+mix(u_c2*.5,u_c3,terra)*ponto*(terra*.85+.35);}
