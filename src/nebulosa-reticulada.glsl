// {"nome":"Nebulosa reticulada","familia":"Geométricos e técnicos","descricao":"Nuvem de gás desenhada em quadradinhos de retícula, com estrelas piscando; acende perto do cursor.","ordem":54,"params":{"grao":0,"cores":["#0b0508","#5a1030","#ff2e63","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.05;float tam=7.*max(u_dpr,1.);vec2 q=gl_FragCoord.xy/tam;vec2 cc=(floor(q)+.5)*tam;
 vec2 pc=(cc-.5*u_res)/min(u_res.x,u_res.y);
 float n=fbm(pc*1.6+vec2(fbm(pc*1.2+t),fbm(pc*1.2-t+4.))*1.4);
 n=smoothstep(.3,.8,n)+u_ativo*exp(-length(pc-u_mouse)*6.)*.6;n=clamp(n,0.,1.);
 vec2 f=abs(fract(q)-.5);float sq=step(max(f.x,f.y),.45*n);
 vec3 c=u_c0+mix(u_c1,u_c2,n)*sq*(.25+.9*n);
 float h=h21(floor(q));c+=u_c3*step(.996,h)*step(max(f.x,f.y),.35)*(.5+.5*sin(T*2.+h*90.));
 return c;}
