// {"nome":"Respiração","familia":"Gradientes vivos","descricao":"Círculo suave que cresce e encolhe no ritmo de uma respiração lenta, com halos em volta.","ordem":107,"params":{"grao":0.008,"cores":["#eef4f7","#dbe9f0","#9ccfd8","#ffffff"],"escala":1,"velocidade":1}}
vec3 fundo(vec2 uv,vec2 p){float t=T*.25;float b=.5+.5*sin(t*1.2);float R=.14+.08*b;float r=length(p);
 vec3 c=mix(u_c0,u_c1,uv.y*.4);
 for(int i=0;i<4;i++){float fi=float(i);float Ri=R*(1.+fi*.45);c=mix(c,mix(u_c2,u_c1,fi/4.),smoothstep(Ri+.012,Ri-.012,r)*(.35-fi*.07));}
 return mix(c,u_c3,smoothstep(R,R-.012,r)*.6);}
