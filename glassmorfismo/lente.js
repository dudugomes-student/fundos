/* Lente de vidro — o fundo e o vidro são desenhados no mesmo shader (WebGL2).
   Uso:  Lente.montar(canvas, fonte)      fonte: <img>, <video> ou <canvas>
         ou <canvas data-lente> logo depois da fonte, na mesma área
         <a class="lente">…</a>           transparente
         <a class="lente fosca">…</a>     fosca no miolo, nítida na beirada
   O canvas pinta a fonte cobrindo a área; cada .lente sobre ele refrata essa pintura.
   A luz do cursor atravessa o vidro. O vidro não sai do lugar (arrastar é opcional: data-solta). */
(()=>{
const VQ=`#version 300 es
uniform vec4 u_q;out vec2 v;void main(){vec2 p=vec2(gl_VertexID&1,gl_VertexID>>1);v=p;gl_Position=vec4(mix(u_q.xy,u_q.zw,p),0.,1.);}`;
/* fonte → cena, cobrindo a área, com deriva lenta */
const FC=`#version 300 es
precision highp float;uniform sampler2D u_t,u_an;uniform vec4 u_uv,u_tr;in vec2 v;out vec4 c;
/* u_tr = centro (x, y), raio e proporção; raio negativo = sem troca. A cena nova chega numa onda larga que dobra a imagem, como vidro */
void main(){vec2 s=vec2(v.x,1.-v.y);if(u_tr.z<0.){c=vec4(texture(u_t,u_uv.xy+s*u_uv.zw).rgb,1.);return;}
  vec2 pr=vec2(u_tr.w,1.),d=(s-u_tr.xy)*pr;float l=length(d),x=clamp((u_tr.z-l)/.62,0.,1.),o=sin(x*3.14159);vec2 n=d/max(l,1e-4)/pr;
  vec3 novo=texture(u_t,u_uv.xy+(s-n*o*.085)*u_uv.zw).rgb;vec2 a=s+n*o*.05;vec3 velho=texture(u_an,vec2(a.x,1.-a.y)).rgb;
  c=vec4(mix(velho,novo,smoothstep(.12,.88,x)),1.);c.rgb+=(1.-c.rgb)*c.rgb*o*o*.35;}`;
/* desfoque gaussiano separável */
const FB=`#version 300 es
precision highp float;uniform sampler2D u_t;uniform vec2 u_d;in vec2 v;out vec4 c;
void main(){vec3 s=vec3(0.);float w=0.;for(int i=-9;i<=9;i++){float k=exp(-float(i*i)/32.);s+=texture(u_t,v+u_d*float(i)).rgb*k;w+=k;}c=vec4(s/w,1.);}`;
const FL=`#version 300 es
precision highp float;
uniform sampler2D u_cena,u_borr;uniform vec2 u_tela,u_c,u_m,u_cur;uniform float u_r,u_dpr,u_fosco,u_toque,u_luz,u_pad,u_zoom,u_forca,u_bis,u_pel;
in vec2 v;out vec4 cor;
float sd(vec2 p){vec2 q=abs(p)-u_m+u_r;return length(max(q,0.))+min(max(q.x,q.y),0.)-u_r;}
vec3 cena(vec2 p){return textureLod(u_cena,vec2(p.x,u_tela.y-p.y)/u_tela,0.).rgb;}
vec3 borr(vec2 p){return texture(u_borr,vec2(p.x,u_tela.y-p.y)/u_tela).rgb;}
float R,B;
/* quanto a beirada puxa a luz para o outro lado: arco de círculo, zero no miolo */
float puxa(float e){float q=clamp(e/B,0.,1.);return 1.-sqrt(max(1.-(1.-q)*(1.-q),0.));}
void main(){
  vec2 p=(v-.5)*2.*(u_m+u_pad);float d=sd(p);R=min(u_m.x,u_m.y);B=u_bis>0.?min(u_bis,R):max(R*.30,min(R*.62,18.*u_dpr));
  /* fora: como no neomorfismo, sombra macia de um lado e claridade macia do outro. Nenhum traço. */
  const vec2 SOL=vec2(-.55,-.835);
  vec4 fora=vec4(0.);if(d>-1.5){float ds=max(sd(p+SOL*R*.13),0.)/(R*.20),dc=max(sd(p-SOL*R*.06),0.)/(R*.20);
    float a=.34*exp(-ds*ds*1.1)*smoothstep(-.5,.75,-dot(p,SOL)/length(p)),b=.13*exp(-dc*dc*1.1)*smoothstep(.05,.9,dot(p,SOL)/length(p));
    vec3 ao=borr(u_c+p);ao=mix(vec3(1.),ao/max(max(ao.r,max(ao.g,ao.b)),.02),.6);fora=vec4(vec3(.02,.05,.06)*a+ao*b,a+b*.8);if(d>.5){cor=fora;return;}}
  vec2 h=vec2(.6,0.);vec2 n=normalize(vec2(sd(p+h)-sd(p-h),sd(p+h.yx)-sd(p-h.yx))+1e-6);
  float e=max(-d,0.),q=clamp(e/B,0.,1.);
  /* 1. refração: 10 amostras no trecho coberto pelo pixel, cada uma numa cor do espectro */
  float A=(u_bis>0.?min(R,B*2.6):R)*mix(1.14,.60,smoothstep(.45,1.,-n.y))*u_forca;   /* em cima puxa menos: a beirada de cima fica no céu */
  vec2 base=p*mix(1.,u_zoom,smoothstep(0.,1.,min(R/max(u_m.x,1.),1.)));
  vec3 s=vec3(0.),w=vec3(0.);
  for(int i=0;i<10;i++){float t=(float(i)+.5)/10.;vec3 k=clamp(1.5-abs(4.*vec3(t)-vec3(1.,2.,3.)),0.,1.);
    float m=A*puxa(max(e+(fract(float(i)*.618)-.5)*1.1,0.))*(1.+(t-.5)*.075);
    s+=cena(u_c+base-n*m)*k;w+=k;}
  vec3 c=s/w;
  /* 2. fosco: miolo difuso, beirada continua nítida */
  if(u_fosco>0.){vec3 f=borr(u_c+base-n*A*puxa(e)*.6);float l=dot(f,vec3(.2126,.7152,.0722));f=mix(vec3(l),f,1.28);f=f*(.72+.28*f);
    c=mix(c,f,u_fosco*smoothstep(.42,1.05,q));}
  /* 3. superfície e reflexo do ambiente: o céu entra por cima, a própria cena por baixo */
  float g=1.-q,tz=sqrt(max(1.-g*g*.90,0.));vec3 N=vec3(n*g*.949,tz);
  float lado=dot(n,SOL),fr=.02+.60*pow(1.-tz,2.);vec3 am=borr(u_c+p+n*R*(.5+1.2*g));
  c=mix(c,mix(am,vec3(.96,.985,1.),.18+.34*max(lado,0.)),fr*.38);
  /* 4. volume: a luz vem do alto à esquerda e se espalha pela curva inteira; do outro lado, sombra. Sem fio, sulco ou anel. */
  float curva=g*g*(3.-2.*g),luz=smoothstep(-.15,1.,lado),som=smoothstep(-.15,1.,-lado);
  vec3 viz=am/max(max(am.r,max(am.g,am.b)),.02),tinta=mix(vec3(1.),viz,.55);   /* o brilho puxa a cor do que está em volta */
  c+=(1.-c)*tinta*luz*curva*.42;c*=1.-som*curva*.30;
  c+=(1.-c)*som*exp(-pow((q-.62)/.30,2.))*.13;   /* luz que atravessa e pousa no lado oposto, bem espalhada */
  c=mix(c,vec3(.012,.035,.115),u_pel*smoothstep(0.,1.1,q));   /* película: painel com texto, legível sobre qualquer fundo */
  /* 5. luz do cursor: ponto de luz logo acima do vidro, nas duas faces */
  if(u_luz>.002){vec2 dl=u_cur-p;float r2=dot(dl,dl)/(R*R);vec3 L=normalize(vec3(dl,R*.62)),H=normalize(L+vec3(0.,0.,1.)),Nt=vec3(-N.xy,N.z);
    float perto=exp(-r2*.9);
    float esp=pow(max(dot(N,H),0.),46.)*.85+pow(max(dot(Nt,H),0.),30.)*.42*g;
    c+=u_luz*(1.-.8*u_pel)*(1.-c)*vec3(1.,.985,.95)*1.25*(esp*exp(-r2*.22)+curva*perto*.42+exp(-r2*2.6)*(.13+.16*u_toque));}
  c+=(1.-c)*u_toque*.05;
  float a=clamp(.5-d,0.,1.);cor=vec4(clamp(c,0.,1.)*a,a)+fora*(1.-a);}`;
const lim=(x,a,b)=>x<a?a:x>b?b:x,calmo=matchMedia("(prefers-reduced-motion:reduce)");
function mola(m,alvo,k,c,dt){m.v+=((alvo-m.x)*k-m.v*c)*dt;m.x+=m.v*dt}
const M=x=>({x,v:0});
const raio=(el,R)=>{const b=getComputedStyle(el).borderTopLeftRadius,n=parseFloat(b)||0;return b.includes("%")?Math.min(R,n/50*R):Math.min(R,n*el.getBoundingClientRect().width/el.offsetWidth*Math.min(devicePixelRatio||1,2))};
function montar(cv,fonte,op={}){
  const gl=cv.getContext("webgl2",{alpha:false,antialias:false,powerPreference:"high-performance"});
  if(!gl){document.documentElement.classList.add("sem-lente");return null}
  const prog=(f)=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,VQ],[gl.FRAGMENT_SHADER,f]]){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(o));gl.attachShader(p,o)}
    gl.linkProgram(p);const u={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(p,i).name;u[a]=gl.getUniformLocation(p,a)}return{p,u}};
  const tex=(f=gl.LINEAR)=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,f],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.MIRRORED_REPEAT],[gl.TEXTURE_WRAP_T,gl.MIRRORED_REPEAT]])gl.texParameteri(gl.TEXTURE_2D,k,v);return t};
  const alvo=()=>({t:tex(),f:gl.createFramebuffer(),w:0,h:0});
  const tam=(a,w,h)=>{if(a.w===w&&a.h===h)return;a.w=w;a.h=h;gl.bindTexture(gl.TEXTURE_2D,a.t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,null);gl.bindFramebuffer(gl.FRAMEBUFFER,a.f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,a.t,0)};
  let C,Bl,L;try{C=prog(FC);Bl=prog(FB);L=prog(FL)}catch(x){console.error(x);document.documentElement.classList.add("sem-lente");return null}
  const cena=alvo(),tela=alvo(),b1=alvo(),b2=alvo(),antes=alvo();let tr=null;gl.bindVertexArray(gl.createVertexArray());
  let tf=tex(gl.LINEAR_MIPMAP_LINEAR),viva=false,sujo=true,morto=false,vis=true,pausa=false,parado=false,des=0,ult=0,relogio=0,W=0,H=0,dpr=1;
  const zona=op.zona||cv.parentElement,cur={x:0,y:0,dentro:false},P={x:M(0),y:M(0),l:M(0)};
  let topo=1;const E=new Map(),liga=el=>{if(E.has(el))return;const o={el,t:M(0),dx:M(0),dy:M(0),ax:0,ay:0,seg:null};E.set(el,o);
    el.addEventListener("pointerdown",ev=>{o.ap=true;o.andou=false;o.ini={x:ev.clientX,y:ev.clientY};cur.dentro=true;if("solta"in el.dataset){o.seg={x:ev.clientX-o.ax,y:ev.clientY-o.ay};el.setPointerCapture(ev.pointerId);E.delete(el);E.set(el,o);el.style.zIndex=++topo}});
    el.addEventListener("pointermove",ev=>{if(o.seg&&o.b){const z=zona.getBoundingClientRect(),x=ev.clientX-o.seg.x,y=ev.clientY-o.seg.y;if(!o.andou){if(Math.hypot(ev.clientX-o.ini.x,ev.clientY-o.ini.y)<12)return;o.andou=true}
      o.ax=lim(x,z.left-o.b.x+12,z.right-o.b.x-o.b.w-12);o.ay=lim(y,z.top-o.b.y+12,z.bottom-o.b.y-o.b.h-12)}});
    for(const n of["pointerup","pointercancel","lostpointercapture"])el.addEventListener(n,()=>{o.ap=false;o.seg=null});
    el.addEventListener("click",ev=>{if(o.andou){ev.preventDefault();ev.stopPropagation();o.andou=false}},true);
    if("solta"in el.dataset)el.addEventListener("keydown",ev=>{const k={ArrowLeft:[-24,0],ArrowRight:[24,0],ArrowUp:[0,-24],ArrowDown:[0,24]}[ev.key];if(k&&o.b){ev.preventDefault();const z=zona.getBoundingClientRect();o.ax=lim(o.ax+k[0],z.left-o.b.x+12,z.right-o.b.x-o.b.w-12);o.ay=lim(o.ay+k[1],z.top-o.b.y+12,z.bottom-o.b.y-o.b.h-12)}});
    el.addEventListener("dragstart",ev=>ev.preventDefault())};
  const procura=()=>zona.querySelectorAll(".lente").forEach(liga);procura();
  const mo=new MutationObserver(procura);mo.observe(zona,{childList:true,subtree:true});
  zona.addEventListener("pointermove",e=>{if(!cur.dentro&&P.l.x<.03){P.x=M(e.clientX);P.y=M(e.clientY)}cur.x=e.clientX;cur.y=e.clientY;cur.t=performance.now();cur.dentro=true},{passive:true});
  zona.addEventListener("pointerdown",e=>{if(e.pointerType==="touch"){P.x=M(e.clientX);P.y=M(e.clientY)}cur.x=e.clientX;cur.y=e.clientY;cur.t=performance.now();cur.dentro=true},{passive:true});
  zona.addEventListener("pointerleave",()=>cur.dentro=false);addEventListener("pointerup",e=>{if(e.pointerType==="touch")cur.dentro=false});
  function fonteNova(f){fonte=f;viva=f instanceof HTMLVideoElement||f instanceof HTMLCanvasElement;sujo=true}
  fonteNova(fonte);   /* fundo animado: relê a cada quadro */
  const lado=()=>[fonte.videoWidth||fonte.naturalWidth||fonte.width,fonte.videoHeight||fonte.naturalHeight||fonte.height];
  function sobe(){const[a]=lado();if(!a)return false;gl.bindTexture(gl.TEXTURE_2D,tf);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,fonte);gl.generateMipmap(gl.TEXTURE_2D);return true}
  const quad=(u,x0,y0,x1,y1)=>{gl.uniform4f(u,x0,y0,x1,y1);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)};
  function passo(dt){
    for(const o of E.values()){mola(o.t,o.ap?1:0,o.ap?420:170,o.ap?34:15,dt);mola(o.dx,o.ax,calmo.matches?900:210,calmo.matches?60:21,dt);mola(o.dy,o.ay,calmo.matches?900:210,calmo.matches?60:21,dt)}
    mola(P.x,cur.x,520,45,dt);mola(P.y,cur.y,520,45,dt);mola(P.l,cur.dentro?1:0,cur.dentro?160:50,cur.dentro?25:14,dt)}
  function desenha(){
    const r=cv.getBoundingClientRect();dpr=Math.min(devicePixelRatio||1,op.res||2);const w=Math.max(1,Math.round(r.width*dpr)),h=Math.max(1,Math.round(r.height*dpr));
    if(w!==W||h!==H){cv.width=W=w;cv.height=H=h}
    if(sujo||viva){if(!sobe())return;sujo=false}
    tam(cena,w,h);tam(tela,w,h);const bw=Math.max(2,Math.round(r.width/5)),bh=Math.max(2,Math.round(r.height/5));tam(b1,bw,bh);tam(b2,bw,bh);
    gl.disable(gl.BLEND);gl.activeTexture(gl.TEXTURE0);
    /* cena */
    const[fw,fh]=lado(),der=!viva&&op.deriva!==false&&!calmo.matches,z=der?1.07:1,k=Math.max(w/fw,h/fh)*z,uw=w/(fw*k),uh=h/(fh*k),s=der?1:0,mx=(1-uw)/2,my=(1-uh)/2,fx=op.foco?op.foco[0]:.5;
    const ox=lim(lim(fx-uw/2,0,1-uw)+s*Math.sin(relogio*.11)*.022,0,1-uw),oy=lim(my+s*Math.cos(relogio*.083)*.014,0,1-uh);
    gl.useProgram(C.p);gl.uniform1i(C.u.u_t,0);gl.uniform1i(C.u.u_an,2);
    if(tr){const p=Math.min(1,(performance.now()-tr.t)/1250),e=p<.5?2*p*p:1-Math.pow(2-2*p,2)/2,q=w/h,far=Math.hypot(Math.max(tr.x,1-tr.x)*q,Math.max(tr.y,1-tr.y));
      gl.uniform4f(C.u.u_tr,tr.x,tr.y,e*(far+.62),q);gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,antes.t);gl.activeTexture(gl.TEXTURE0);if(p>=1)tr=null}
    else gl.uniform4f(C.u.u_tr,0,0,-1,1);
    gl.bindTexture(gl.TEXTURE_2D,tf);
    if(op.recorte){const q=fonte.getBoundingClientRect();gl.uniform4f(C.u.u_uv,(r.left-q.left)/q.width,(r.top-q.top)/q.height,r.width/q.width,r.height/q.height)}   /* canvas menor que a fonte: mostra só o pedaço certo */
    else gl.uniform4f(C.u.u_uv,ox,oy,uw,uh);gl.bindFramebuffer(gl.FRAMEBUFFER,cena.f);gl.viewport(0,0,w,h);quad(C.u.u_q,-1,-1,1,1);
    gl.bindFramebuffer(gl.FRAMEBUFFER,b1.f);gl.viewport(0,0,bw,bh);quad(C.u.u_q,-1,-1,1,1);
    gl.useProgram(Bl.p);const db=(op.desfoque||15)/20;   /* px de tela por passo, em texels do quadro de 1/5 */
    for(const[de,pa,x,y]of[[b1,b2,db/bw,0],[b2,b1,0,db/bh]]){gl.bindTexture(gl.TEXTURE_2D,de.t);gl.bindFramebuffer(gl.FRAMEBUFFER,pa.f);gl.uniform2f(Bl.u.u_d,x,y);quad(Bl.u.u_q,-1,-1,1,1)}
    /* tela */
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER,cena.f);gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,tela.f);gl.blitFramebuffer(0,0,w,h,0,0,w,h,gl.COLOR_BUFFER_BIT,gl.NEAREST);gl.bindFramebuffer(gl.FRAMEBUFFER,tela.f);gl.viewport(0,0,w,h);const feitos=[];
    gl.useProgram(L.p);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,b1.t);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,cena.t);
    const U=L.u;gl.uniform1i(U.u_cena,0);gl.uniform1i(U.u_borr,1);gl.uniform2f(U.u_tela,w,h);gl.uniform1f(U.u_dpr,dpr);
    for(const o of E.values()){const el=o.el;if(!el.isConnected){E.delete(el);continue}
      /* gel: estica na direção em que anda, cresce um pouco ao toque */
      const vx=lim(o.dx.v/2600,-.16,.16),vy=lim(o.dy.v/2600,-.16,.16),bw0=el.offsetWidth,t=o.t.x,cres=calmo.matches?0:t*Math.min(10,bw0*.06)/Math.max(el.offsetHeight,1),sx=1+cres+Math.abs(vx)-Math.abs(vy)*.55,sy=1+cres+Math.abs(vy)-Math.abs(vx)*.55;
      const mexe=Math.abs(sx-1)+Math.abs(sy-1)+Math.abs(o.dx.x)+Math.abs(o.dy.x)>.0008;el.style.transform=mexe?`translate(${o.dx.x.toFixed(2)}px,${o.dy.x.toFixed(2)}px) scale(${sx.toFixed(4)},${sy.toFixed(4)})`:"";
      const b=el.getBoundingClientRect();if(!b.width||el.closest("[inert]"))continue;o.b={x:b.left-o.dx.x,y:b.top-o.dy.x,w:b.width,h:b.height};
      if(feitos.some(q=>b.left<q.right&&b.right>q.left&&b.top<q.bottom&&b.bottom>q.top)){gl.bindFramebuffer(gl.READ_FRAMEBUFFER,tela.f);gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,cena.f);gl.blitFramebuffer(0,0,w,h,0,0,w,h,gl.COLOR_BUFFER_BIT,gl.NEAREST);gl.bindFramebuffer(gl.FRAMEBUFFER,tela.f)}   /* uma lente refrata a outra */
      feitos.push(b);const cx=(b.left+b.width/2-r.left)*dpr,cy=(b.top+b.height/2-r.top)*dpr,mx=b.width/2*dpr,my=b.height/2*dpr,R=Math.min(mx,my),pad=Math.min(R*.5,60*dpr);
      if(cy+my+pad<0||cy-my-pad>h)continue;
      const cxr=(P.x.x-r.left)*dpr-cx,cyr=(P.y.x-r.top)*dpr-cy,dist=Math.hypot(Math.max(Math.abs(cxr)-mx,0),Math.max(Math.abs(cyr)-my,0))/dpr;
      gl.uniform2f(U.u_c,cx,cy);gl.uniform2f(U.u_m,mx,my);gl.uniform1f(U.u_r,raio(el,R));gl.uniform1f(U.u_pad,pad);gl.uniform1f(U.u_bis,(+el.dataset.bisel||0)*dpr);gl.uniform1f(U.u_pel,+el.dataset.pelicula||0);gl.uniform1f(U.u_fosco,el.classList.contains("fosca")?1:0);
      gl.uniform1f(U.u_toque,lim(t,0,1.2));gl.uniform1f(U.u_forca,1+.12*t);gl.uniform1f(U.u_zoom,.80);gl.uniform2f(U.u_cur,cxr,cyr);gl.uniform1f(U.u_luz,P.l.x*lim(1-dist/150,0,1)*(.75+.35*t));
      quad(U.u_q,(cx-mx-pad)/w*2-1,1-(cy-my-pad)/h*2,(cx+mx+pad)/w*2-1,1-(cy+my+pad)/h*2)}
    gl.disable(gl.BLEND);gl.useProgram(C.p);gl.bindTexture(gl.TEXTURE_2D,tela.t);gl.uniform4f(C.u.u_tr,0,0,-1,1);gl.uniform4f(C.u.u_uv,0,1,1,-1);gl.bindFramebuffer(gl.FRAMEBUFFER,null);quad(C.u.u_q,-1,-1,1,1);
  }
  function quadro(a){if(morto)return;requestAnimationFrame(quadro);if(!vis||pausa||document.hidden){ult=a;return}let dt=Math.min((a-ult)/1000,.05);ult=a;relogio+=dt;for(;dt>0;dt-=1/240)passo(Math.min(dt,1/240));
    /* economia: sem ninguém mexendo, desenha a 30 quadros por segundo; com fonte parada e sem deriva, nem desenha */
    const mola1=o=>Math.abs(o.v)>.5,ativo=sujo||tr||cur.dentro&&a-cur.t<900||P.l.x>.01&&!cur.dentro||[...E.values()].some(o=>o.ap||Math.abs(o.t.v)>.01||mola1(o.dx)||mola1(o.dy));
    if(!ativo){if(!viva&&(calmo.matches||op.deriva===false)){if(parado)return;parado=true}else if(a-des<(op.passo||31))return}else parado=false;
    des=a;desenha()}
  new ResizeObserver(()=>{parado=false;des=0}).observe(cv);
  new IntersectionObserver(l=>vis=l[0].isIntersecting).observe(cv);
  cv.addEventListener("webglcontextlost",()=>{morto=true;document.documentElement.classList.add("sem-lente")});
  document.documentElement.classList.add("com-lente");requestAnimationFrame(a=>{ult=a;quadro(a)});
  return{fonte:fonteNova,
    /* guarda a cena atual; a próxima chega numa onda a partir de (x, y), em px da janela */
    troca(x,y){if(!cena.w||calmo.matches)return;const r=cv.getBoundingClientRect();tam(antes,cena.w,cena.h);gl.bindFramebuffer(gl.READ_FRAMEBUFFER,cena.f);gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,antes.f);gl.blitFramebuffer(0,0,cena.w,cena.h,0,0,cena.w,cena.h,gl.COLOR_BUFFER_BIT,gl.NEAREST);
      tr={x:(x-r.left)/r.width,y:(y-r.top)/r.height,t:performance.now()}},pausar(p){pausa=!!p;parado=false;des=0;sujo=true},desmontar(){morto=true;mo.disconnect()},op}}
window.Lente={montar,versao:"1.7"};
/* montagem pela marcação: <canvas data-lente> logo depois da fonte (canvas, img ou video) */
document.querySelectorAll("canvas[data-lente]").forEach(c=>{const f=c.previousElementSibling,vai=()=>c._lente=montar(c,f,{zona:c.parentElement});
  f instanceof HTMLImageElement&&!f.complete?f.addEventListener("load",vai,{once:true}):vai()});
})();
