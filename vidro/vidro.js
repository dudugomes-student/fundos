/* Vidro 3 — material de vidro líquido para a web (biblioteca de fundos).
   Uso: <a class="vidro">…</a>  ·  <a class="vidro forte">…</a>  ·  grupo que se funde: <div class="vidro-grupo">…</div>
   Script: carregue o vidro.js depois do conteúdo (e depois do motor.js, se houver fundo animado).

   Óptica (a mesma nos dois degraus):
   - a forma é um retângulo arredondado (ou a união suave de vários, no grupo);
   - a beirada tem um bisel convexo (perfil de "squircle"); no miolo o vidro é plano;
   - a luz atravessa de cima para baixo e entorta pela lei de Snell (índice 1,5) na superfície inclinada;
     o desvio vezes a altura do vidro naquele ponto dá o deslocamento do que aparece atrás;
   - cada cor entorta um pouco diferente (dispersão), o que dá a franja de prisma na beirada;
   - brilho: reflexo de Fresnel na beirada, mais forte do lado da luz, com a luz seguindo o cursor;
   - contorno: logo depois do brilho a beirada escurece (é o que separa o vidro do fundo);
   - difusão: a beirada é nítida e o miolo é bem mais desfocado, para o texto ler sobre qualquer coisa;
   - espessura: peça grande age como vidro grosso (mais lente, mais difusão, sombra mais funda);
   - sombra e tinta reagem ao que está atrás; peças grandes não trocam de tom, só reforçam a tinta;
   - toque: a luz nasce debaixo do dedo e chega aos vidros vizinhos, e a peça estica como gel;
   - entrada: Vidro.mostrar(el) e Vidro.esconder(el) formam e desfazem a lente, sem fade.

   Degraus (escolhidos sozinhos):
   1. Chromium (Chrome, Edge, Android): backdrop-filter com filtro SVG — vidro real sobre QUALQUER conteúdo.
   2. Outros (Safari, Firefox): o vidro é calculado em WebGL sobre o que dá para ler atrás dele
      (fundos animados da biblioteca, <canvas>, <img>, <video> da mesma origem).
   3. Sobre HTML comum nesses navegadores, ou sem WebGL: desfoque + brilho + tom (sem refração).
   Quem pede menos transparência no sistema recebe o botão sólido.                                    */
(function(){
"use strict";
const V=window.Vidro=window.Vidro||{};
V.versao="3.0";
const PADRAO={ior:1.5,espessura:1,bisel:.62,croma:.07,desfoque:2.4,saturacao:1.45,brilho:1.1,contorno:.34,luz:-128};
const opcoes=el=>{const o={...PADRAO,...(V.opcoes||{})};const d=el.dataset;
  for(const k of Object.keys(PADRAO))if(d["vd"+k[0].toUpperCase()+k.slice(1)]!=null)o[k]=parseFloat(d["vd"+k[0].toUpperCase()+k.slice(1)]);return o};
const semTransp=matchMedia("(prefers-reduced-transparency: reduce)");
const calmo=matchMedia("(prefers-reduced-motion: reduce)");
const fino=matchMedia("(pointer: fine)");

const lim=(v,a,b)=>Math.min(b,Math.max(a,v));
const NITIDO=.28;   /* desfoque da beirada em relação ao do miolo */
/* mola (passo fixo de 1/120 s: igual em telas de 60 e 120 Hz). m = {x, v} */
function mola(m,alvo,k,c,dt){for(let r=dt;r>1e-5;r-=1/120){const h=Math.min(r,1/120);m.v+=(k*(alvo-m.x)-c*m.v)*h;m.x+=m.v*h}
  if(Math.abs(alvo-m.x)<5e-4&&Math.abs(m.v)<5e-3){m.x=alvo;m.v=0;return false}return true}
/* espessura conforme o tamanho: de 56 px (botão) a 260 px (painel) o vidro engrossa */
function porTamanho(o,F){const m=Math.max(...F.rs.map(R=>Math.min(R.w,R.h))),k=lim((m-56)/204,0,1);
  return{...o,tam:k,bisel:Math.min(1,o.bisel*(1+.5*k)),espessura:o.espessura*(1+.35*k),desfoque:o.desfoque*(1+.5*k)}}

/* ---------- 1. óptica ---------- */
/* distância com sinal até um retângulo arredondado (negativa dentro) */
function sdRet(px,py,R){const qx=Math.abs(px-R.cx)-(R.w/2-R.r),qy=Math.abs(py-R.cy)-(R.h/2-R.r);
  return Math.hypot(Math.max(qx,0),Math.max(qy,0))+Math.min(Math.max(qx,qy),0)-R.r}
/* união suave (as formas se fundem como gotas quando chegam perto) */
function sdUniao(px,py,rs,k){let d=sdRet(px,py,rs[0]);
  for(let i=1;i<rs.length;i++){const d2=sdRet(px,py,rs[i]);const h=Math.max(k-Math.abs(d-d2),0)/k;d=Math.min(d,d2)-h*h*k*.25}return d}
/* perfil do bisel: altura z(t) com t = distância à beirada / largura do bisel (0 na beirada, 1 no miolo) */
const alt=t=>Math.pow(1-Math.pow(1-t,4),.25);
const incl=t=>{const u=1-t,a=1-Math.pow(u,4);return a<=1e-6?1e4:Math.pow(u,3)/Math.pow(a,.75)};  // dz/dt
/* desvio de um raio vertical ao atravessar a superfície com inclinação s, num vidro de índice n */
function desvio(s,n){const ti=Math.min(Math.atan(s),1.35),tt=Math.asin(Math.sin(ti)/n);return{d:Math.tan(ti-tt),f:Math.sin(ti)}}

/* gera o campo para uma forma (lista de retângulos, coordenadas da caixa w×h):
   deslocamento (dx, dy em px) e intensidade de reflexo (0–1). O raio que bate na beirada inclinada
   entorta para fora: a beirada mostra, comprimido, o que está logo além dela (como no vidro de verdade). */
function campo(w,h,rs,o,k){
  const n=w*h,DX=new Float32Array(n),DY=new Float32Array(n),RF=new Float32Array(n),NX=new Float32Array(n),NY=new Float32Array(n),DE=new Float32Array(n);
  const menor=Math.min(...rs.map(R=>Math.min(R.r,R.h/2,R.w/2)));
  const b=Math.max(4,o.bisel*menor),T=o.espessura*b;let max=0;
  const sd=(x,y)=>rs.length>1?sdUniao(x,y,rs,k):sdRet(x,y,rs[0]);
  /* forma única e centrada: calcula um quarto e espelha (4× mais rápido) */
  const sim=rs.length===1&&Math.abs(rs[0].cx-w/2)<.01&&Math.abs(rs[0].cy-h/2)<.01,IW=sim?Math.ceil(w/2):w,IH=sim?Math.ceil(h/2):h;
  for(let j=0;j<IH;j++)for(let i=0;i<IW;i++){const x=i+.5,y=j+.5,d=sd(x,y);
    let dx=0,dy=0,f=0,gx=0,gy=0;
    if(d<0){const e=-d,t=Math.min(e/b,1);
      if(t<1){gx=sd(x+.5,y)-sd(x-.5,y);gy=sd(x,y+.5)-sd(x,y-.5);const gl=Math.hypot(gx,gy)||1;gx/=gl;gy/=gl;  // normal para fora
        const s=incl(t)*T/b,r=desvio(s,o.ior),m=alt(t)*T*r.d;dx=gx*m;dy=gy*m;f=r.f;if(m>max)max=m}}
    let p=j*w+i;DE[p]=d;DX[p]=dx;DY[p]=dy;RF[p]=f;NX[p]=gx;NY[p]=gy;
    if(sim){const i2=w-1-i,j2=h-1-j;
      p=j*w+i2;DE[p]=d;DX[p]=-dx;DY[p]=dy;RF[p]=f;NX[p]=-gx;NY[p]=gy;
      p=j2*w+i;DE[p]=d;DX[p]=dx;DY[p]=-dy;RF[p]=f;NX[p]=gx;NY[p]=-gy;
      p=j2*w+i2;DE[p]=d;DX[p]=-dx;DY[p]=-dy;RF[p]=f;NX[p]=-gx;NY[p]=-gy}}
  return{w,h,DX,DY,RF,NX,NY,DE,max:Math.max(max,1),b}
}
/* superfície em alta resolução (só forma e normais): para máscara e brilho ficarem nítidos em tela retina */
function superficie(w,h,rs,k,esc,b){const faixa=Math.max(6,b||20);const W=Math.round(w*esc),H=Math.round(h*esc),n=W*H,DE=new Float32Array(n),NX=new Float32Array(n),NY=new Float32Array(n);
  const sd=(x,y)=>rs.length>1?sdUniao(x,y,rs,k):sdRet(x,y,rs[0]);
  const sim=rs.length===1&&Math.abs(rs[0].cx-w/2)<.01&&Math.abs(rs[0].cy-h/2)<.01,IW=sim?Math.ceil(W/2):W,IH=sim?Math.ceil(H/2):H;
  for(let j=0;j<IH;j++)for(let i=0;i<IW;i++){const x=(i+.5)/esc,y=(j+.5)/esc,d=sd(x,y);let nx=0,ny=0;
    if(d<0&&d>-faixa){const gx=sd(x+.3,y)-sd(x-.3,y),gy=sd(x,y+.3)-sd(x,y-.3),gl=Math.hypot(gx,gy)||1;nx=gx/gl;ny=gy/gl}
    const de=d*esc;let p=j*W+i;DE[p]=de;NX[p]=nx;NY[p]=ny;
    if(sim){const i2=W-1-i,j2=H-1-j;p=j*W+i2;DE[p]=de;NX[p]=-nx;NY[p]=ny;p=j2*W+i;DE[p]=de;NX[p]=nx;NY[p]=-ny;p=j2*W+i2;DE[p]=de;NX[p]=-nx;NY[p]=-ny}}
  return{w:W,h:H,DE,NX,NY,esc}}
/* mapa em PNG (R = desvio x, G = desvio y, 128 = parado; B = quanto do miolo difuso aparece ali) */
function mapaPNG(C){const c=document.createElement("canvas");c.width=C.w;c.height=C.h;const x=c.getContext("2d"),im=x.createImageData(C.w,C.h),d=im.data;
  for(let p=0;p<C.w*C.h;p++){const o=p*4;d[o]=128+C.DX[p]/C.max*127;d[o+1]=128+C.DY[p]/C.max*127;const t=lim((-C.DE[p]/C.b-.12)/.7,0,1);d[o+2]=t*t*(3-2*t)*255;d[o+3]=255}
  x.putImageData(im,0,0);return c.toDataURL()}
/* brilho: Fresnel na beirada × direção da luz (ângulo em graus; -128 = de cima à esquerda). Também desenha a forma (alfa) para a máscara. */
function brilhoPNG(C,ang,forca,b,contorno){const c=document.createElement("canvas");c.width=C.w;c.height=C.h;const x=c.getContext("2d"),im=x.createImageData(C.w,C.h),d=im.data;
  const a=ang*Math.PI/180,lx=Math.cos(a),ly=Math.sin(a),E=C.esc;
  for(let p=0;p<C.w*C.h;p++){const de=C.DE[p];if(de>=0)continue;const e=-de/E;
    const linha=Math.exp(-e/1.1)*Math.min(1,-de*1.2),q=Math.max(0,1-e/b),macio=Math.exp(-e/(b*.55))*q*q*(3-2*q);   /* morre antes do miolo: sem degrau visível */
    const dot=C.NX[p]*lx+C.NY[p]*ly,lado=Math.pow(Math.max(dot,0),1.6),oposto=Math.pow(Math.max(-dot,0),2)*.45;
    const v=Math.min(1,(linha*.9+macio*.35)*(.18+lado+oposto)*forca),o=p*4;
    /* contorno escuro por baixo do brilho, mais forte do lado oposto à luz */
    const s=contorno*Math.exp(-e/(1.2+b*.1))*q*Math.min(1,-de*.8)*(.62+.38*Math.max(-dot,0)),a=v+s*(1-v);
    d[o]=d[o+1]=d[o+2]=a?v/a*255:0;d[o+3]=a*255}
  x.putImageData(im,0,0);return c.toDataURL()}
function mascara(C){const c=document.createElement("canvas");c.width=C.w;c.height=C.h;const x=c.getContext("2d"),im=x.createImageData(C.w,C.h),d=im.data;
  for(let p=0;p<C.w*C.h;p++){const a=Math.min(1,Math.max(0,.5-C.DE[p]));d[p*4+3]=a*255}x.putImageData(im,0,0);return c}
/* sombra da forma unida (o grupo não pode usar box-shadow, que é retangular) */
function sombraPNG(m,M,E){const c=document.createElement("canvas");c.width=m.width+2*M;c.height=m.height+2*M;const x=c.getContext("2d");
  x.shadowColor="rgba(0,0,0,.42)";x.shadowBlur=22*E;x.shadowOffsetX=1e4;x.shadowOffsetY=8*E;x.drawImage(m,M-1e4,M);
  x.shadowColor="rgba(0,0,0,.2)";x.shadowBlur=5*E;x.shadowOffsetY=2*E;x.drawImage(m,M-1e4,M);
  x.shadowColor="transparent";x.globalCompositeOperation="destination-out";x.drawImage(m,M,M);return c.toDataURL()}  /* sem sombra embaixo do vidro: ele enxergaria a própria sombra */
V._campo=campo;
/* maior deslocamento possível para um bisel (varre o perfil em 1D): define a margem sem tentativa e erro */
function deslMax(b,T,ior){let m=0;for(let i=1;i<200;i++){const t=i/200,r=desvio(incl(t)*T/b,ior),v=alt(t)*T*r.d;if(v>m)m=v}return m}

/* ---------- 2. degrau ---------- */
const chromium=!!(navigator.userAgentData&&navigator.userAgentData.brands&&navigator.userAgentData.brands.some(b=>/Chrom|Edge|Opera|Brave/i.test(b.brand)));
const forcado=+(new URLSearchParams(location.search).get("vidro")||document.documentElement.dataset.vidroDegrau||0);
V.degrau=forcado||(chromium?1:2);
document.documentElement.dataset.vidro=V.degrau;

const NS="http://www.w3.org/2000/svg";let svg;
function svgRaiz(){if(svg)return svg;svg=document.createElementNS(NS,"svg");svg.setAttribute("aria-hidden","true");
  svg.style.cssText="position:absolute;width:0;height:0;overflow:hidden;pointer-events:none";document.body.appendChild(svg);return svg}
let nid=0;

/* filtro SVG do degrau 1: beirada nítida com três deslocamentos (um por cor) + miolo difuso por cima, misturados pelo canal B do mapa → satura */
function filtroSVG(id){const f=document.createElementNS(NS,"filter");f.id=id;
  f.setAttribute("color-interpolation-filters","sRGB");f.setAttribute("filterUnits","userSpaceOnUse");f.setAttribute("primitiveUnits","userSpaceOnUse");
  f.innerHTML=`<feImage result="m" preserveAspectRatio="none"/>
<feGaussianBlur in="SourceGraphic" result="s"/>
<feGaussianBlur in="SourceGraphic" result="difuso"/>
<feColorMatrix in="m" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0" result="peso"/>
<feComposite in="difuso" in2="peso" operator="in" result="miolo"/>
<feDisplacementMap in="s" in2="m" xChannelSelector="R" yChannelSelector="G" result="d0"/>
<feColorMatrix in="d0" type="matrix" values="1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0" result="r"/>
<feDisplacementMap in="s" in2="m" xChannelSelector="R" yChannelSelector="G" result="d1"/>
<feColorMatrix in="d1" type="matrix" values="0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 1 0" result="g"/>
<feDisplacementMap in="s" in2="m" xChannelSelector="R" yChannelSelector="G" result="d2"/>
<feColorMatrix in="d2" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 1 0" result="b"/>
<feBlend in="r" in2="g" mode="screen" result="rg"/><feBlend in="rg" in2="b" mode="screen" result="rgb"/>
<feMerge result="tudo"><feMergeNode in="rgb"/><feMergeNode in="miolo"/></feMerge>
<feColorMatrix in="tudo" type="saturate"/>`;svgRaiz().appendChild(f);return f}

/* ---------- 3. degrau 2: WebGL sobre o que dá para ler atrás ---------- */
const FS=`#version 300 es
precision highp float;
uniform sampler2D u_fonte;uniform vec2 u_tam;uniform vec4 u_quad;   // quad: recorte da fonte (x,y,w,h) em uv
uniform vec4 u_ret[4];uniform float u_raio[4];uniform int u_n;uniform float u_k;
uniform float u_ior,u_esp,u_bis,u_croma,u_desf,u_sat,u_forca,u_luz,u_brilho,u_lod;uniform vec3 u_tinta;uniform float u_tintaA;
in vec2 v;out vec4 cor;
float sdr(vec2 p,vec4 R,float r){vec2 q=abs(p-R.xy)-(R.zw*.5-r);return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
float sd(vec2 p){float d=sdr(p,u_ret[0],u_raio[0]);for(int i=1;i<4;i++){if(i>=u_n)break;float d2=sdr(p,u_ret[i],u_raio[i]);float h=max(u_k-abs(d-d2),0.)/u_k;d=min(d,d2)-h*h*u_k*.25;}return d;}
float lodDe(float d){return max(0.,log2(max(1.,d*u_lod)));}
vec3 amostra(vec2 px,float l){vec2 uv=clamp(u_quad.xy+px/u_tam*u_quad.zw,0.,1.);return textureLod(u_fonte,uv,l).rgb;}   // mipmap: o desfoque grosso sai de graça
vec3 borrado(vec2 px,float df){float l=lodDe(df);vec3 c=amostra(px,l)*.2;float r=df*.9;        // mipmap + um anel de 8 amostras: desfoque liso
  for(int i=0;i<8;i++){float a=float(i)*.785398+.39;c+=amostra(px+vec2(cos(a),sin(a))*r,l)*.1;}return c;}
void main(){vec2 p=vec2(v.x,1.-v.y)*u_tam;float d=sd(p);if(d>.5)discard;
  float menor=1e4;for(int i=0;i<4;i++){if(i>=u_n)break;menor=min(menor,min(u_raio[i],min(u_ret[i].w*.5,u_ret[i].z*.5)));}
  float b=max(4.,u_bis*menor),T=u_esp*b*u_forca,e=-d,t=clamp(e/b,0.,1.);
  vec2 g=vec2(sd(p+vec2(.5,0))-sd(p-vec2(.5,0)),sd(p+vec2(0,.5))-sd(p-vec2(0,.5)));g=normalize(g+1e-6);
  float u=1.-t,a=1.-pow(u,4.),s=(a<=1e-6?1e4:pow(u,3.)/pow(a,.75))*T/b;
  float ti=min(atan(s),1.35),tt=asin(sin(ti)/u_ior),m=(t<1.?pow(a,.25)*T*tan(ti-tt):0.);
  vec2 dsl=g*m;
  float df=u_desf*mix(.28,1.,smoothstep(.12,.82,t)),l1=lodDe(df);   // beirada nítida, miolo difuso
  vec3 c=borrado(p+dsl,df);   // um desfoque só; a dispersão entra com uma amostra a mais por cor (17 + 2 leituras por pixel)
  if(u_croma>0.&&m>.5){c.r=mix(c.r,amostra(p+dsl*(1.-u_croma*2.),l1).r,.55);c.b=mix(c.b,amostra(p+dsl*(1.+u_croma*2.),l1).b,.55);}
  float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,u_sat);
  c=mix(c,u_tinta,u_tintaA);
  float la=radians(u_luz);vec2 L=vec2(cos(la),sin(la));float dt=dot(g,L);
  float rf=(exp(-e/1.1)*.9+exp(-e/(b*.55))*.35)*(.18+pow(max(dt,0.),1.6)+pow(max(-dt,0.),2.)*.45)*u_brilho;
  c=c+(1.-c)*clamp(rf,0.,1.);
  cor=vec4(c,clamp(.5-d,0.,1.));}`;
const VS=`#version 300 es
in vec2 a;out vec2 v;void main(){v=a*.5+.5;gl_Position=vec4(a,0,1);}`;
let G=null;
function gl2(){if(G!==null)return G;const cv=document.createElement("canvas");const gl=cv.getContext("webgl2",{premultipliedAlpha:false,alpha:true});
  if(!gl){G=false;return G}
  const pr=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,FS]]){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);
    if(!gl.getShaderParameter(o,gl.COMPILE_STATUS)){console.error("vidro:",gl.getShaderInfoLog(o));G=false;return G}gl.attachShader(pr,o)}
  gl.bindAttribLocation(pr,0,"a");gl.linkProgram(pr);gl.useProgram(pr);
  const bf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
  const tx=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tx);
  for(const[k,val]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,val);
  const U={};for(const n of["u_fonte","u_tam","u_quad","u_n","u_k","u_ior","u_esp","u_bis","u_croma","u_desf","u_sat","u_forca","u_luz","u_brilho","u_tinta","u_tintaA","u_lod"])U[n]=gl.getUniformLocation(pr,n);
  U.ret=[0,1,2,3].map(i=>gl.getUniformLocation(pr,`u_ret[${i}]`));U.raio=[0,1,2,3].map(i=>gl.getUniformLocation(pr,`u_raio[${i}]`));
  gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
  G={cv,gl,U,stage:document.createElement("canvas")};return G}

/* onde a imagem inteira cairia na tela, com object-fit e object-position (a caixa pode mostrar só um recorte dela) */
function quadroDe(n,W,H){const r=n.getBoundingClientRect(),cs=getComputedStyle(n),fit=cs.objectFit;if(fit==="fill"||!W||!H)return r;
  const c=Math.max(r.width/W,r.height/H),k=Math.min(r.width/W,r.height/H),e=fit==="cover"?c:fit==="contain"?k:fit==="none"?1:Math.min(1,k),w=W*e,h=H*e;
  const ps=cs.objectPosition.split(" "),pos=(v,livre)=>v&&v.endsWith("%")?livre*parseFloat(v)/100:parseFloat(v)||0;
  return{left:r.left+pos(ps[0],r.width-w),top:r.top+pos(ps[1]||"50%",r.height-h),width:w,height:h}}
/* cor sólida por baixo de uma fonte: preenche o que passa da borda da foto (senão o vidro mostraria preto) */
function corSob(n){for(let p=n.parentElement;p;p=p.parentElement){const c=getComputedStyle(p).backgroundColor,m=c.match(/[\d.]+/g);if(m&&(m[3]===undefined||+m[3]>.5))return c}return"#fff"}

/* o que está atrás do elemento e dá para ler (canvas, img, vídeo da mesma origem) */
function fonteAtras(el){const r=el.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;
  if(x<0||y<0||x>innerWidth||y>innerHeight)return null;
  const pilha=document.elementsFromPoint(x,y);
  for(const n of pilha){if(n===el||el.contains(n)||n.closest(".vidro,.vidro-grupo"))continue;
    if(n.dataset.vidroIgnora!=null)return null;   /* canvas recortado (máscara): o que está nele ali não aparece na tela */
    if(n instanceof HTMLCanvasElement||n instanceof HTMLImageElement||n instanceof HTMLVideoElement)return n;
    const s=getComputedStyle(n);if(s.backgroundColor!=="rgba(0, 0, 0, 0)"||s.backgroundImage!=="none"||n===document.body)return null}
  return null}

/* ---------- 4. tom adaptativo: mede a claridade do que está atrás ---------- */
const lumCSS=c=>{const m=c.match(/[\d.]+/g);if(!m)return null;const a=m[3]===undefined?1:+m[3];if(a<.5)return null;
  const f=v=>{v/=255;return v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(+m[0])+.7152*f(+m[1])+.0722*f(+m[2])};
const amostra=document.createElement("canvas");amostra.width=amostra.height=6;const actx=amostra.getContext("2d",{willReadFrequently:true});
/* devolve {l: claridade 0–1, v: variação}. v alto = fundo agitado */
function claridade(el){const r=el.getBoundingClientRect();if(!r.width||r.bottom<0||r.top>innerHeight)return null;
  const x=Math.min(innerWidth-1,Math.max(0,r.left+r.width/2)),y=Math.min(innerHeight-1,Math.max(0,r.top+r.height/2));
  for(const n of document.elementsFromPoint(x,y)){if(n===el||el.contains(n)||n.closest(".vidro,.vidro-grupo"))continue;if(n.dataset.vidroIgnora!=null)continue;
    if(n instanceof HTMLCanvasElement||n instanceof HTMLImageElement||n instanceof HTMLVideoElement){
      try{const W=n.naturalWidth||n.videoWidth||n.width,H=n.naturalHeight||n.videoHeight||n.height;if(!W||!H)continue;const nr=quadroDe(n,W,H);
        const sx=(r.left-nr.left)/nr.width*W,sy=(r.top-nr.top)/nr.height*H,sw=r.width/nr.width*W,sh=r.height/nr.height*H;
        actx.clearRect(0,0,6,6);actx.drawImage(n,sx,sy,Math.max(1,sw),Math.max(1,sh),0,0,6,6);const d=actx.getImageData(0,0,6,6).data;
        let s=0,q=0;for(let i=0;i<d.length;i+=4){const l=lumCSS(`rgb(${d[i]},${d[i+1]},${d[i+2]})`);s+=l;q+=l*l}s/=36;return{l:s,v:Math.sqrt(Math.max(0,q/36-s*s))}}catch(e){return null}}
    const cs=getComputedStyle(n),L=lumCSS(cs.backgroundColor);
    /* degradê: média das cores opacas dele (a última camada é a base) */
    if(L==null&&/gradient/.test(cs.backgroundImage)){const g=(cs.backgroundImage.match(/rgba?\([^)]+\)/g)||[]).map(lumCSS).filter(v=>v!=null);if(g.length)return{l:g.reduce((a,b)=>a+b,0)/g.length,v:0}}
    if(L!=null)return{l:L,v:0}}
  return{l:lumCSS(getComputedStyle(document.documentElement).backgroundColor)??0,v:0}}
/* há texto passando atrás do vidro? (a sombra fica mais forte para separar) */
const faixaTxt=document.createRange();
function textoAtras(el){const r=el.getBoundingClientRect(),y=r.top+r.height/2;
  for(const fx of[.2,.5,.8]){const x=r.left+r.width*fx;if(x<0||x>innerWidth||y<0||y>innerHeight)continue;
    const n=document.elementsFromPoint(x,y).find(n=>n!==el&&!el.contains(n)&&!n.contains(el)&&!n.closest(".vidro,.vidro-grupo"));if(!n)continue;
    for(const c of n.childNodes){if(c.nodeType!==3||!c.data.trim())continue;faixaTxt.selectNodeContents(c);
      for(const q of faixaTxt.getClientRects())if(q.right>r.left&&q.left<r.right&&q.bottom>r.top&&q.top<r.bottom)return true}}
  return false}

/* ---------- 5. cada vidro ---------- */
const todos=new Set();
/* ex, ey: esticada atual do gel, descontada para medir o tamanho em repouso */
function forma(el,ex=1,ey=1){const r=el.getBoundingClientRect();if(!r.width||!r.height)return{w:0,h:0,rs:[]};
  const w=Math.max(1,Math.round(r.width/ex)),h=Math.max(1,Math.round(r.height/ey));
  if(el.classList.contains("vidro-grupo")){const fs=[...el.querySelectorAll(":scope > .vidro")];
    return{w,h,rs:fs.map(f=>{const q=f.getBoundingClientRect(),s=getComputedStyle(f);const fw=q.width/ex,fh=q.height/ey;
      return{cx:(q.left-r.left)/ex+fw/2,cy:(q.top-r.top)/ey+fh/2,w:fw,h:fh,r:Math.min(parseFloat(s.borderTopLeftRadius)||fh/2,fh/2,fw/2)}})}}
  const s=getComputedStyle(el);return{w,h,rs:[{cx:w/2,cy:h/2,w,h,r:Math.min(parseFloat(s.borderTopLeftRadius)||0,h/2,w/2)}]}}

class Vidro{
  constructor(el){this.el=el;this.o=opcoes(el);
    /* com texto em cima, o vidro desfoca mais (leitura); vazio, é lente quase limpa */
    if(el.dataset.vdDesfoque==null&&el.textContent.trim())this.o.desfoque=Math.max(this.o.desfoque,8);
    this.mf={x:1,v:0};this.alvoForca=1;this.mp={x:1,v:0};this.alvoP=1;   /* força da lente; presença (0 = ainda não existe) */
    this.gx={x:1,v:0};this.gy={x:1,v:0};this.tx={x:0,v:0};this.ty={x:0,v:0};this.aperto=null;this.vx=this.vy=0;
    this.luz=this.o.luz;this.alvoLuz=this.luz;this.cacheBrilho=new Map();
    this.grupo=el.classList.contains("vidro-grupo");this.k=parseFloat(el.dataset.vdUniao||18);
    this.maxForca=1.45;el.classList.add("vd-vivo");todos.add(this);
    /* a camada é maior que o elemento (margem M): o vidro precisa enxergar além da própria beirada para refratar */
    this.partes=(this.grupo?["vd-sombra","vd-camada"]:["vd-camada"]).map(c=>{const s=document.createElement("span");s.className=c;s.setAttribute("aria-hidden","true");return s});
    /* trocar o texto do botão (textContent, innerHTML) apaga as camadas: elas voltam sozinhas, antes de a tela pintar */
    this.repoe();new MutationObserver(()=>this.repoe()).observe(el,{childList:true});
    agenda(this);this.eventos()}
  get forca(){return lim(this.mf.x,0,this.maxForca)*lim(this.mp.x,0,1.15)}
  repoe(){for(const s of[...this.partes,this.tela])if(s&&s.parentNode!==this.el)this.el.prepend(s)}
  monta(){const F=forma(this.el,this.gx.x,this.gy.x);if(!F.rs.length)return;const chave=JSON.stringify([F.w,F.h,F.rs.map(r=>[r.cx,r.cy,r.w,r.h,r.r].map(v=>Math.round(v)))]);
    if(chave===this.chave)return;this.chave=chave;this.F=F;
    const o=this.e=porTamanho(this.o,F),menor=Math.min(...F.rs.map(R=>Math.min(R.r,R.h/2,R.w/2))),T=o.espessura*Math.max(4,o.bisel*menor);
    const b0=Math.max(4,o.bisel*menor),M=Math.ceil(deslMax(b0,o.espessura*b0,o.ior)*(1+o.croma)*this.maxForca+3*o.desfoque*NITIDO+Math.max(0,3*o.desfoque-b0*.4)*.6+2);
    const rsM=F.rs.map(R=>({...R,cx:R.cx+M,cy:R.cy+M}));this.C=campo(F.w+2*M,F.h+2*M,rsM,o,this.k);
    this.M=M;this.cacheBrilho.clear();
    const esc=Math.min(Math.max(devicePixelRatio||1,1),2);this.S=superficie(this.C.w,this.C.h,rsM,this.k,esc,b0);
    const st=this.el.style;st.setProperty("--vd-m",M+"px");st.setProperty("--vd-e",(1+.9*o.tam).toFixed(2));this._b=null;st.setProperty("--vd-brilho",`url(${this.brilho()})`);
    /* recorte: forma única usa uma máscara vetorial; o grupo usa a máscara da forma unida */
    if(this.grupo){const m=mascara(this.S);st.setProperty("--vd-mascara",`url(${m.toDataURL()})`);st.setProperty("--vd-sombra-img",`url(${sombraPNG(m,30*this.S.esc,this.S.esc)})`)}
    else{const R=F.rs[0],W=F.w+2*M,H=F.h+2*M;   /* máscara vetorial: nítida e de graça (clip-path não recorta o backdrop arredondado no Chrome) */
      st.setProperty("--vd-mascara",`url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' width='${W}' height='${H}' viewBox='0 0 ${W} ${H}'><rect x='${M}' y='${M}' width='${F.w}' height='${F.h}' rx='${R.r}' fill='white'/></svg>`)}")`)}
    if(V.degrau===1)this.montaSVG();else if(V.degrau===2)this.montaGL()}
  brilho(){const a=Math.round(this.luz/15)*15;if(!this.cacheBrilho.has(a))this.cacheBrilho.set(a,brilhoPNG(this.S,a,this.o.brilho,this.C.b,this.o.contorno));return this.cacheBrilho.get(a)}
  montaSVG(){if(!this.f){this.id="vd"+(nid++);this.f=filtroSVG(this.id);this.el.style.setProperty("--vd-filtro",`url(#${this.id})`)}
    const{w,h}=this.C,f=this.f;f.setAttribute("x",0);f.setAttribute("y",0);f.setAttribute("width",w);f.setAttribute("height",h);
    const im=f.querySelector("feImage");im.setAttribute("x",0);im.setAttribute("y",0);im.setAttribute("width",w);im.setAttribute("height",h);im.setAttribute("href",mapaPNG(this.C));
    this._p=null;this.escalaSVG()}
  escalaSVG(){if(!this.f||!this.C)return;const p=lim(this.mp.x,0,1);
    if(p!==this._p){this._p=p;const g=this.f.querySelectorAll("feGaussianBlur"),d=this.e.desfoque*p;g[0].setAttribute("stdDeviation",(d*NITIDO).toFixed(2));g[1].setAttribute("stdDeviation",d.toFixed(2));
      this.f.querySelector('feColorMatrix[type="saturate"]').setAttribute("values",(1+(this.e.saturacao-1)*p).toFixed(3))}
    const S=2*this.C.max*this.forca,c=this.o.croma,ds=this.f.querySelectorAll("feDisplacementMap");
    ds[0].setAttribute("scale",(S*(1-c)).toFixed(2));ds[1].setAttribute("scale",S.toFixed(2));ds[2].setAttribute("scale",(S*(1+c)).toFixed(2))}
  montaGL(){this.fonte=fonteAtras(this.el);this.sob=this.fonte?corSob(this.fonte):"#fff";const g=this.fonte&&gl2();
    if(!g){this.el.classList.remove("vd-gl");if(this.tela){this.tela.remove();this.tela=null}return}
    if(!this.tela){this.tela=document.createElement("canvas");this.tela.className="vd-tela";this.tela.setAttribute("aria-hidden","true");this.el.prepend(this.tela)}
    this.el.classList.add("vd-gl");this.desenhaGL()}
  desenhaGL(){const g=G,el=this.el,fonte=this.fonte;if(!g||!fonte||!this.tela||!this.F)return;
    const r=el.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;
    const dpr=Math.min(devicePixelRatio||1,2),W=Math.round(this.F.w*dpr),H=Math.round(this.F.h*dpr);
    const FW=fonte.naturalWidth||fonte.videoWidth||fonte.width,FH=fonte.naturalHeight||fonte.videoHeight||fonte.height;if(!FW||!FH)return;const fr=quadroDe(fonte,FW,FH);if(!fr.width)return;
    const mg=this.C.max*1.6+this.e.desfoque*3+4;   // margem: o vidro puxa conteúdo de fora da própria caixa
    const ex={x:r.left-mg,y:r.top-mg,w:r.width+2*mg,h:r.height+2*mg};
    const sx=(ex.x-fr.left)/fr.width*FW,sy=(ex.y-fr.top)/fr.height*FH,sw=ex.w/fr.width*FW,sh=ex.h/fr.height*FH;
    const st=g.stage,EW=Math.round(ex.w*dpr),EH=Math.round(ex.h*dpr);if(st.width!==EW||st.height!==EH){st.width=EW;st.height=EH}
    const sc=st.getContext("2d");sc.fillStyle=this.sob;sc.fillRect(0,0,EW,EH);try{sc.drawImage(fonte,sx,sy,sw,sh,0,0,EW,EH)}catch(e){return}
    const gl=g.gl,U=g.U;if(g.cv.width<W)g.cv.width=W;if(g.cv.height<H)g.cv.height=H;gl.viewport(0,0,W,H);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);
    try{gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,st);gl.generateMipmap(gl.TEXTURE_2D)}catch(e){this.fonte=null;return}
    gl.uniform1f(U.u_lod,dpr*.9);
    gl.uniform1i(U.u_fonte,0);gl.uniform2f(U.u_tam,this.F.w,this.F.h);gl.uniform4f(U.u_quad,mg/ex.w,mg/ex.h,r.width/ex.w,r.height/ex.h);
    const rs=this.F.rs.slice(0,4);gl.uniform1i(U.u_n,rs.length);gl.uniform1f(U.u_k,this.k);
    rs.forEach((R,i)=>{gl.uniform4f(U.ret[i],R.cx,R.cy,R.w,R.h);gl.uniform1f(U.raio[i],R.r)});
    const o=this.e,p=lim(this.mp.x,0,1);gl.uniform1f(U.u_ior,o.ior);gl.uniform1f(U.u_esp,o.espessura);gl.uniform1f(U.u_bis,o.bisel);gl.uniform1f(U.u_croma,o.croma);
    gl.uniform1f(U.u_desf,o.desfoque*p);gl.uniform1f(U.u_sat,1+(o.saturacao-1)*p);gl.uniform1f(U.u_forca,this.forca);gl.uniform1f(U.u_luz,this.luz);gl.uniform1f(U.u_brilho,0);   /* o brilho vem do CSS, igual nos dois degraus */
    gl.uniform3f(U.u_tinta,1,1,1);gl.uniform1f(U.u_tintaA,0);
    gl.drawArrays(gl.TRIANGLES,0,3);
    const t=this.tela;if(t.width!==W||t.height!==H){t.width=W;t.height=H}const c=t.getContext("2d");c.clearRect(0,0,W,H);c.drawImage(g.cv,0,g.cv.height-H,W,H,0,0,W,H)}
  tom(){const el=this.el,c=claridade(el);if(!c)return;const st=el.style,L=lim(c.l+.5*c.v,0,1);
    /* sombra: forte sobre texto ou fundo agitado, leve sobre fundo claro e liso */
    const s=textoAtras(el)?1.3:c.v>.12?1.15:L>.42?.6:1;if(s!==this._s){this._s=s;st.setProperty("--vd-s",s)}
    if(el.dataset.tomFixo!=null)return;   /* data-tom + data-tom-fixo: o tom é decidido por quem monta a página */
    const atual=el.dataset.tom,grande=this.F&&this.F.rs.length&&Math.max(...this.F.rs.map(R=>Math.min(R.w,R.h)))>=120;
    /* peça pequena vira com folga (não pisca no meio do caminho); a grande guarda o tom em que nasceu */
    let novo=atual;if(!atual)novo=L>.42?"claro":"escuro";else if(!grande){if(atual==="escuro"&&L>.46)novo="claro";else if(atual==="claro"&&L<.38)novo="escuro"}
    if(atual!==novo)el.dataset.tom=novo;
    /* a tinta acompanha o fundo sem degraus */
    const a=(novo==="escuro"?.26+.4*L:.3+.5*lim(1-L/.6,0,1)).toFixed(2);if(a!==this._a){this._a=a;st.setProperty("--vd-a",a)}}
  eventos(){const el=this.el;
    el.addEventListener("pointerdown",e=>{if(e.button)return;acende(e,this);if(calmo.matches)return;
      const r=el.getBoundingClientRect();this.aperto={dx:e.clientX-r.left+this.tx.x,dy:e.clientY-r.top+this.ty.x,x:e.clientX,y:e.clientY};this.alvoForca=this.maxForca-.05;el.classList.add("vd-aperto");anima()});
    el.addEventListener("pointermove",e=>{if(!fino.matches&&e.pointerType!=="touch")return;const r=el.getBoundingClientRect();
      this.alvoLuz=Math.atan2(e.clientY-(r.top+r.height/2),e.clientX-(r.left+r.width/2))*180/Math.PI;anima()});
    el.addEventListener("pointerleave",()=>{this.alvoLuz=this.o.luz;anima()})}
  solta(){if(!this.aperto)return;this.aperto=null;this.alvoForca=1;this.el.classList.remove("vd-aperto");anima()}
  /* o vidro está sendo arrastado pela página: a velocidade dele estica o gel */
  velocidade(){if(calmo.matches)return;const r=this.el.getBoundingClientRect(),t=performance.now(),x=r.left+r.width/2-this.tx.x,y=r.top+r.height/2-this.ty.x;
    if(this._pt&&t-this._pt<100){const dt=Math.max(4,t-this._pt)/1000;this.vx+=((x-this._px)/dt-this.vx)*.35;this.vy+=((y-this._py)/dt-this.vy)*.35}
    this._pt=t;this._px=x;this._py=y}
  gel(dt){const F=this.F;let ax=1,ay=1,tx=0,ty=0;
    if(this.aperto&&F){const r=this.el.getBoundingClientRect(),dx=this.aperto.x-(r.left-this.tx.x)-this.aperto.dx,dy=this.aperto.y-(r.top-this.ty.x)-this.aperto.dy;
      const s=1+Math.min(.06,6/Math.max(F.w,F.h)),ex=.07*Math.tanh(Math.abs(dx)/90),ey=.07*Math.tanh(Math.abs(dy)/90);
      ax=s*(1+ex-ey*.6);ay=s*(1+ey-ex*.6);tx=7*Math.tanh(dx/70);ty=7*Math.tanh(dy/70)}
    if(performance.now()-(this._pt||0)>50){this.vx*=.75;this.vy*=.75;if(Math.abs(this.vx)+Math.abs(this.vy)<8)this.vx=this.vy=0}
    const ex=.14*Math.tanh(Math.abs(this.vx)/1400),ey=.14*Math.tanh(Math.abs(this.vy)/1400);ax*=1+ex-ey*.6;ay*=1+ey-ex*.6;
    const v=[mola(this.gx,ax,300,17,dt),mola(this.gy,ay,300,17,dt),mola(this.tx,tx,300,19,dt),mola(this.ty,ty,300,19,dt)].some(Boolean)||Math.abs(this.vx)+Math.abs(this.vy)>8;
    const st=this.el.style;if(v||this._gel){st.scale=v?`${this.gx.x.toFixed(4)} ${this.gy.x.toFixed(4)}`:this.gx.x===1&&this.gy.x===1?"":`${this.gx.x} ${this.gy.x}`;
      st.translate=v||this.tx.x||this.ty.x?`${this.tx.x.toFixed(2)}px ${this.ty.x.toFixed(2)}px`:"";this._gel=v}
    return v}
  passo(dt){if(!this.C)return false;let mexeu=mola(this.mf,this.alvoForca,320,20,dt);
    const pv=mola(this.mp,this.alvoP,this.alvoP?150:320,this.alvoP?19:36,dt);if(pv||this._pv){const p=lim(this.mp.x,0,1);this.el.style.setProperty("--vd-p",p.toFixed(3));mexeu=true;
      if(!pv){this.el.classList.remove("vd-surge");this.el.style.removeProperty("--vd-p");if(!this.alvoP)this.el.hidden=true;if(this.fim){this.fim();this.fim=null}}}this._pv=pv;
    if(this.gel(dt))mexeu=true;
    let dl=((this.alvoLuz-this.luz+540)%360)-180;if(Math.abs(dl)>.5){this.luz+=dl*(1-Math.exp(-13*dt));mexeu=true}else this.luz=this.alvoLuz;
    if(V.degrau===1&&(mexeu||this._mx))this.escalaSVG();this._mx=mexeu;const b=this.brilho();if(b!==this._b){this._b=b;this.el.style.setProperty("--vd-brilho",`url(${b})`)}
    return mexeu}
  /* entrada e saída pela lente */
  presenca(alvo){return new Promise(ok=>{if(this.fim)this.fim();this.fim=ok;const el=this.el;
    if(calmo.matches){this.mp={x:1,v:0};this.alvoP=1;el.hidden=!alvo;if(alvo){this.monta();this.tom()}this.fim=null;ok();return}
    if(alvo&&el.hidden){el.hidden=false;this.mp={x:0,v:0}}this.alvoP=alvo;el.classList.add("vd-surge");el.style.setProperty("--vd-p",lim(this.mp.x,0,1));
    this.monta();if(alvo)this.tom();this._pv=true;anima()})}
}
/* toque: um ponto de luz só, na posição do dedo; cada vidro perto dele mostra o pedaço que lhe cabe */
const T={x:0,y:0,g:{x:0,v:0},r:{x:0,v:0},alvo:0,perto:[]};
function acende(e){T.x=e.clientX;T.y=e.clientY;T.alvo=1;T.r={x:calmo.matches?1:.12,v:0};
  for(const v of T.perto)v.el.style.removeProperty("--vd-g");
  T.perto=[...todos].filter(v=>{const r=v.el.getBoundingClientRect();return r.width&&Math.hypot(Math.max(r.left-T.x,0,T.x-r.right),Math.max(r.top-T.y,0,T.y-r.bottom))<150});anima()}
function luzToque(dt){if(!T.perto.length)return false;const a=mola(T.g,T.alvo,T.alvo?260:90,T.alvo?30:19,dt),b=mola(T.r,1,70,16,dt);
  for(const v of T.perto){const r=v.el.getBoundingClientRect(),st=v.el.style,M=v.M||0;
    st.setProperty("--vd-x",((T.x-r.left)/v.gx.x+M).toFixed(1)+"px");st.setProperty("--vd-y",((T.y-r.top)/v.gy.x+M).toFixed(1)+"px");
    st.setProperty("--vd-r",(T.r.x*170).toFixed(1)+"px");st.setProperty("--vd-g",lim(T.g.x,0,1).toFixed(3))}
  if(!a&&!T.alvo){for(const v of T.perto)v.el.style.removeProperty("--vd-g");T.perto=[];return false}
  return a||b}
addEventListener("pointermove",e=>{if(!T.alvo)return;T.x=e.clientX;T.y=e.clientY;for(const v of todos)if(v.aperto){v.aperto.x=e.clientX;v.aperto.y=e.clientY}anima()},{passive:true});
for(const n of["pointerup","pointercancel","blur"])addEventListener(n,()=>{T.alvo=0;for(const v of todos)v.solta();anima()});
/* laço: animações curtas (pressionar, luz) e, no degrau 2, o redesenho sobre fundos que se mexem */
let pedido=0,antes=0;
function anima(){if(!pedido){antes=0;pedido=requestAnimationFrame(quadro)}}
function quadro(agoraQ){pedido=0;const dt=antes?lim((agoraQ-antes)/1000,.001,.05):1/60;antes=agoraQ;let continua=luzToque(dt);
  for(const v of todos){if(v.passo(dt))continua=true;
    if(V.degrau===2&&v.tela){const vivo=v.fonte instanceof HTMLCanvasElement||v.fonte instanceof HTMLVideoElement;
      /* fundo animado: redesenha no ritmo do motor (30 quadros/s), não a cada quadro da tela */
      const agora=performance.now();if(!vivo||agora-(v._ult||0)>=32){v._ult=agora;v.desenhaGL()}if(vivo)continua=true}}
  if(continua&&!pedido)pedido=requestAnimationFrame(quadro)}
/* montar custa alguns milissegundos por vidro: a fila monta aos poucos, sem travar a página */
const fila=new Set();let filaPedido=0;
function agenda(v){fila.add(v);if(!filaPedido)filaPedido=requestAnimationFrame(processa)}
function processa(){filaPedido=0;const t0=performance.now();
  for(const v of fila){fila.delete(v);v.monta();if(performance.now()-t0>10)break}
  if(fila.size)filaPedido=requestAnimationFrame(processa);anima()}
function remonta(){for(const v of todos)agenda(v)}
function retom(){for(const v of todos)v.tom()}

V.iniciar=function(raiz=document){
  if(semTransp.matches){document.documentElement.dataset.vidro="0";return}
  const els=[...raiz.querySelectorAll(".vidro-grupo, .vidro:not(.vidro-grupo > .vidro)")].filter(e=>!e.classList.contains("vd-vivo"));
  for(const e of els)new Vidro(e);
  /* no grupo, os filhos não têm vidro próprio: o grupo desenha a forma unida */
  if(!V._ouvindo){V._ouvindo=true;const ro=new ResizeObserver(remonta);for(const v of todos)ro.observe(v.el);V._ro=ro;
    addEventListener("scroll",()=>{if(V.degrau===2)for(const v of todos)if(v.tela)v.desenhaGL();clearTimeout(V._t);V._t=setTimeout(()=>{retom();if(V.degrau===2)remonta()},120)},{passive:true});
    addEventListener("resize",()=>{clearTimeout(V._t);V._t=setTimeout(()=>{remonta();retom()},120)});
    setInterval(retom,700);}else for(const v of todos)V._ro.observe(v.el);
  retom();anima();
  /* fundos animados: o degrau 2 redesenha a cada quadro enquanto houver vidro visível sobre eles */
  if(V.degrau===2&&!V._intervalo)V._intervalo=setInterval(()=>{for(const v of todos)if(!v.tela||!v.fonte){v.montaGL();anima()}},1500);
};
V.remontar=()=>{for(const v of todos)v.chave=null;remonta()};
/* muda os parâmetros da óptica de todos os vidros (ou de um) e remonta */
V.ajustar=(novos,el)=>{for(const v of todos)if(!el||v.el===el){Object.assign(v.o,novos);v.chave=null;agenda(v)}};
V.PADRAO=PADRAO;
/* para vidros que se mexem (arrastar, morph animado): chame a cada quadro */
V.atualizar=el=>{for(const v of todos)if(v.el===el||v.el.contains(el)){v.monta();v.velocidade();if(V.degrau===2)v.desenhaGL()}anima()};
/* entrada e saída: a lente se forma no lugar. O elemento começa com o atributo hidden. Devolvem uma promessa. */
const muda=(el,a)=>{for(const v of todos)if(v.el===el)return v.presenca(a);el.hidden=!a;return Promise.resolve()};
V.mostrar=el=>muda(el,1);V.esconder=el=>muda(el,0);
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",()=>V.iniciar());else V.iniciar();
})();
