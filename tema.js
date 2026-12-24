/* cabeçalho de Seda azul com menu de vidro nas páginas internas */
(async()=>{const h=document.querySelector("header.topo");if(!h||!window.Fundos)return;
const aqui=location.pathname,item=(u,t)=>`<a href="${u}"${aqui.includes("/"+u.split("/")[1]+"/")?' aria-current="page"':""}>${t}</a>`;
h.classList.add("cabecalho");
h.insertAdjacentHTML("afterbegin",`<canvas aria-hidden="true"></canvas><canvas aria-hidden="true"></canvas><div class="barra-site"><a class="marca" href="../index.html">Fundos</a><nav class="lente fosca menu" data-pelicula=".42" aria-label="Principal"><a href="../index.html#colecao">Coleção</a>${item("../plantas/index.html","Plantas")}${item("../estilos/index.html","Estilos")}${item("../glassmorfismo/index.html","Glassmorfismo")}</nav></div>`);
const f=(await(await fetch("../catalogo.json?v=6")).json()).find(x=>x.slug==="seda"),[a,b]=h.querySelectorAll("canvas");
f.glsl=f.glsl.replace("float t=T*.06;","float t=.54+.17*sin(T*.13);").replace("1.-.6*pow","1.-.38*pow").replace("vec2 q=p+vec2(.2,0.);","p.x=-p.x;p+=vec2(.75,-.1)+.022*vec2(sin(p.y*3.+T*.42),cos(p.x*2.6-T*.36));vec2 q=p+vec2(.2,0.);");
Fundos.montar(a,f,{cores:["#030c2b","#0a2a80","#2f78f6","#eaf3ff"],escala:1.4},{fps:30,inicio:9,ss:1.1});
if(window.Lente)Lente.montar(b,a,{zona:h,res:1.5})})();
