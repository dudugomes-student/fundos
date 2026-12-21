// {"nome":"Cetim","familia":"Tecidos e líquidos","descricao":"Pano claro em dobras lentas, com luz quente entrando de um lado.","ordem":1,"params":{"cores":["#b9bcc6","#dcdee5","#fbfbfd","#f4a364"],"velocidade":1,"grao":0.012,"escala":1}}
vec2 torce(vec2 q){float t=T*.055;
 q+=.55*vec2(sin(q.y*1.10+t+.6),cos(q.x*.95-t*.8));
 q+=.34*vec2(sin(q.y*1.90-t*1.1+2.1),cos(q.x*1.70+t+.9));
 q+=.17*vec2(sin(q.y*3.10+t*.9+4.),cos(q.x*2.80-t*1.2+3.));return q;}
float alt(vec2 p){vec2 q=torce(p);float f=q.x*1.25+q.y*.95;float s=sin(f*1.55);
 return .62*(1.-sqrt(s*s+.006))+.20*sin(f*.8+q.y*1.3)+.10*sin(q.x*3.1-q.y*2.2);}
vec3 fundo(vec2 uv,vec2 p){
 vec2 q=p*2.3+vec2(.35,.1);float e=.004;float h=alt(q);
 vec2 g=vec2(alt(q+vec2(e,0.))-h,alt(q+vec2(0.,e))-h)/e;vec3 n=normalize(vec3(-g*.55,1.));
 float luz=.60+.52*dot(n.xy,normalize(vec2(-.50,.62)))-.10*(1.-h);
 luz+=.16*pow(clamp(dot(n.xy,vec2(-.63,.78)),0.,1.),3.);luz=clamp(luz,0.,1.);
 vec3 c=mix(u_c0,u_c1,smoothstep(0.,.55,luz));c=mix(c,u_c2,smoothstep(.50,.96,luz));
 float q1=exp(-pow((uv.x+.05)*2.05,2.));c=mix(c,u_c3*mix(.88,1.06,luz),q1*.62);return c;}
