// {"nome":"Lanterna","familia":"Luz e vidro","interativo":true,"descricao":"Um mapa de relevo no escuro que só aparece onde a luz bate. A luz segue o cursor.","ordem":18,"params":{"cores":["#06070b","#141822","#d6deee","#ff7a1a"],"velocidade":1,"grao":0.015,"escala":1}}
vec3 fundo(vec2 uv,vec2 p){
 vec2 L=mix(vec2(sin(T*.13)*.5,cos(T*.11)*.22),u_mouse,u_ativo);
 float d=length(p-L),luz=exp(-d*d*8.);
 float f=fbm(p*1.25+T*.01)*11.;float w=fwidth(f);
 float lin=1.-smoothstep(0.,w*1.4,min(fract(f),1.-fract(f)));
 vec3 c=mix(u_c0,u_c1,.5+.5*uv.y);
 c=mix(c,u_c2,lin*(.07+.9*luz));
 c+=u_c3*luz*.12+u_c2*luz*.05;return c;}
